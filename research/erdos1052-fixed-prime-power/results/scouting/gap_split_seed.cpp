#include <gmpxx.h>
#include <algorithm>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <unordered_map>

using Integer = mpz_class;
using Ratio = mpq_class;

constexpr unsigned precision = 160;
const Integer scale = Integer(1) << precision;
Integer twiceScale = 2 * scale;
Ratio upperRatio = 2;
const Integer maxSearch = Integer(1) << 118;
std::vector<std::pair<Integer, unsigned>> pureCandidates;
std::vector<Integer> mersenneCandidates;
std::vector<Integer> boundaries;
std::vector<std::vector<Integer>> tailCaps;
std::vector<Integer> forbidden;
std::vector<Integer> selected;
Ratio initialRatio, gapThreshold;
Integer nodeThreshold;
unsigned cap3, gapExponent;
uint64_t nodes = 0, nodeLimit = 0;
uint64_t splitIndex = 0, splitCount = 1, splitTask = 0;
unsigned splitDepth = 0;
unsigned deepest = 0, maxBits = 0;

Integer ceilDivision(const Integer &a, const Integer &b) {
    Integer result;
    mpz_cdiv_q(result.get_mpz_t(), a.get_mpz_t(), b.get_mpz_t());
    return result;
}

Integer nextable(const Integer &r, const Integer &low) {
    Integer step = 2 * r;
    Integer p = ceilDivision(low + 1, step) * step - 1;
    const unsigned shortPrimes[] = {3, 5, 7, 11, 13, 17, 19, 23, 29, 31};
    while (true) {
        bool survives = true;
        for (auto k : shortPrimes) {
            if (p > k && mpz_divisible_ui_p(p.get_mpz_t(), k)) {
                survives = false;
                break;
            }
        }
        if (survives) return p;
        p += step;
    }
}

Integer capChain(const Integer &weight, const Integer &p) {
    return weight + ceilDivision(2 * weight, p - 1);
}

bool possiblePrime(const Integer &p) {
    static std::unordered_map<unsigned long, bool> memo;
    if (!p.fits_ulong_p()) return mpz_probab_prime_p(p.get_mpz_t(), 10) != 0;
    auto u = p.get_ui();
    auto hit = memo.find(u);
    if (hit != memo.end()) return hit->second;
    bool result = mpz_probab_prime_p(p.get_mpz_t(), 10) != 0;
    if (memo.size() < 2000000) memo.emplace(u, result);
    return result;
}

Ratio classicBound(const Integer &p) {
    Ratio ratio(p + 1, p - 1);
    ratio.canonicalize();
    return ratio;
}

Ratio terminalChainBound(const Integer &p, unsigned depth) {
    if (depth == 0) return classicBound(p);
    Integer first = nextable(p, 2 * p - 1);
    Ratio lower = terminalChainBound(first, depth - 1);
    Ratio higher = classicBound(first + 2 * p);
    return Ratio(p + 1, p) * std::max(lower, higher);
}

Integer multiplyUpper(const Integer &bound, const Ratio &ratio) {
    return ceilDivision(bound * ratio.get_num(), ratio.get_den());
}

void setupCandidates() {
    for (unsigned e = 2; e < 128; ++e) {
        Integer p = (Integer(1) << e) - 1;
        if (std::find(forbidden.begin(), forbidden.end(), p) == forbidden.end() && possiblePrime(p)) {
            mersenneCandidates.push_back(p);
            boundaries.push_back(p);
        }
    }
    Integer qpow = 1;
    for (unsigned w = 1; w <= cap3; ++w) {
        qpow *= 3;
        for (unsigned b = 1; b < 128; ++b) {
            Integer p = (qpow << b) - 1;
            if (std::find(forbidden.begin(), forbidden.end(), p) == forbidden.end() && possiblePrime(p)) {
                pureCandidates.emplace_back(p, w);
                boundaries.push_back(p);
            }
        }
    }
    std::vector<Ratio> mersCaps;
    for (const auto &p : mersenneCandidates) mersCaps.push_back(terminalChainBound(p, 4));
    std::vector<Ratio> pureCaps;
    for (const auto &[p, w] : pureCandidates) pureCaps.push_back(terminalChainBound(p, 4));
    std::sort(boundaries.begin(), boundaries.end());
    boundaries.erase(std::unique(boundaries.begin(), boundaries.end()), boundaries.end());
    boundaries.push_back(Integer(1) << 140);
    for (const auto &cutoff : boundaries) {
        // For b>=128 a pure-3 candidate p is larger than 2^127. At most cap3 fit.
        std::vector<Integer> row(cap3 + 1, scale);
        for (unsigned w = 1; w <= cap3; ++w)
            row[w] = capChain(row[w - 1], Integer(1) << 127);
        for (unsigned i = 0; i < pureCandidates.size(); ++i) {
            const auto &[p, w] = pureCandidates[i];
            if (p < cutoff) continue;
            for (unsigned b = cap3; b >= w; --b) {
                Integer alt = multiplyUpper(row[b - w], pureCaps[i]);
                if (alt > row[b]) row[b] = alt;
            }
        }
        for (auto &v : row) {
            for (unsigned i = 0; i < mersenneCandidates.size(); ++i)
                if (mersenneCandidates[i] >= cutoff) v = multiplyUpper(v, mersCaps[i]);
            // Mersenne starts with exponent at least 128 have reciprocal log mass
            // at most sum 2^(2-e)=2^-125, and thus weight at most 1+2^-124.
            v += ceilDivision(v, Integer(1) << 124);
        }
        tailCaps.push_back(std::move(row));
    }
}

Ratio exactRho() {
    Ratio ratio = initialRatio;
    for (const auto &p : selected) {
        ratio *= Ratio(p + 1, p);
    }
    ratio.canonicalize();
    return ratio;
}

bool branch(unsigned qslots, const std::vector<Integer> &slots,
            const Integer &lo, const Integer &hi, const Integer &start, unsigned depth);

bool possibleNext(unsigned qslots, const std::vector<Integer> &slots,
                  const Integer &lo, const Integer &hi, const Integer &cutoff,
                  const Integer &end, unsigned depth, unsigned qspend, unsigned offset,
                  const Integer &odd, std::vector<bool> &consumed) {
    Integer p = 2 * odd - 1;
    if (p >= end) return true;
    if (p < cutoff) {
        unsigned a = mpz_sizeinbase(Integer(cutoff + 1).get_mpz_t(), 2);
        unsigned b = mpz_sizeinbase(Integer(p + 1).get_mpz_t(), 2);
        if (a > b) p = ((p + 1) << (a - b)) - 1;
        while (p < cutoff) p = 2 * p + 1;
    }
    while (p < end) {
        if (std::find(forbidden.begin(), forbidden.end(), p) == forbidden.end() && possiblePrime(p)) {
            Integer nextLo = lo + lo / p;
            if (nextLo <= twiceScale) {
                Integer nextHi = hi + ceilDivision(hi, p);
                std::vector<Integer> remaining;
                remaining.reserve(slots.size() + 1);
                for (unsigned i = 0; i < slots.size(); ++i)
                    if (!consumed[i]) remaining.push_back(slots[i]);
                remaining.push_back(p);
                selected.push_back(p);
                if (!branch(qslots - qspend, remaining, nextLo, nextHi, p + 1, depth + 1))
                    return false;
                selected.pop_back();
            }
        }
        p = 2 * p + 1;
    }
    for (unsigned i = offset; i < slots.size(); ++i) {
        Integer nextOdd = odd * slots[i];
        if (2 * nextOdd - 1 >= end) break;
        consumed[i] = true;
        if (!possibleNext(qslots, slots, lo, hi, cutoff, end, depth, qspend, i + 1, nextOdd, consumed))
            return false;
        consumed[i] = false;
    }
    return true;
}

bool branch(unsigned qslots, const std::vector<Integer> &slots,
            const Integer &lo, const Integer &hi, const Integer &start, unsigned depth) {
    if (splitDepth && depth == splitDepth && splitIndex++ % splitCount != splitTask) return true;
    Integer cutoff = start;
    if (++nodes > nodeLimit) throw std::runtime_error("node limit");
    if (nodes % 1000000 == 0) {
        std::cerr << "nodes=" << nodes << " split=" << splitIndex << " deepest=" << deepest
                  << " max_bits=" << maxBits << "\n";
    }
    deepest = std::max(deepest, depth);
    maxBits = std::max(maxBits, (unsigned)mpz_sizeinbase(cutoff.get_mpz_t(), 2));
    if (lo > twiceScale) return true;
    if (hi > nodeThreshold) {
        Ratio r = exactRho();
        if (r > upperRatio) return true;
        if (r > gapThreshold) {
            std::cout << "near gap rho=" << r << " selected=";
            for (auto &p : selected) std::cout << p << " ";
            std::cout << "\n";
            return false;
        }
    }
    // If even the lower rounded abundance would exceed 2 after multiplication,
    // a candidate cannot be the least new member of an admissible configuration.
    Integer firstAdmissible = ceilDivision(lo, twiceScale - lo);
    if (firstAdmissible > cutoff) cutoff = firstAdmissible;
    size_t index = std::lower_bound(boundaries.begin(), boundaries.end(), cutoff) - boundaries.begin();
    if (index >= tailCaps.size()) throw std::runtime_error("tail cache boundary");
    Integer bound = ceilDivision(hi * tailCaps[index][qslots], scale);
    for (const auto &r : slots) bound = capChain(bound, nextable(r, cutoff));
    if (bound <= nodeThreshold) return true;
    if (cutoff > maxSearch) throw std::runtime_error("search value limit");
    Integer end = 2 * cutoff;
    Integer odd = 1;
    std::vector<bool> consumed(slots.size());
    for (unsigned spend = 0; spend <= qslots; ++spend) {
        if (!possibleNext(qslots, slots, lo, hi, cutoff, end, depth, spend, 0, odd, consumed))
            return false;
        odd *= 3;
    }
    return branch(qslots, slots, lo, hi, end, depth + 1);
}

int main(int argc, char **argv) {
    unsigned e = argc > 1 ? std::stoul(argv[1]) : 5;
    gapExponent = argc > 2 ? std::stoul(argv[2]) : 90;
    nodeLimit = argc > 3 ? std::stoull(argv[3]) : 10000000;
    splitDepth = argc > 4 ? std::stoul(argv[4]) : 0;
    splitCount = argc > 5 ? std::stoull(argv[5]) : 1;
    splitTask = argc > 6 ? std::stoull(argv[6]) : 0;
    if (gapExponent >= precision || splitCount == 0 || splitTask >= splitCount) return 2;
    if (e == 4) {
        cap3 = 3;
        forbidden = {3, 7, 41};
        initialRatio = Ratio(32, 27);
    } else if (e == 5) {
        cap3 = 5;
        forbidden = {3, 31, 61};
        initialRatio = Ratio(256, 243);
    } else if (e == 7) {
        cap3 = 5;
        forbidden = {3, 23, 137, 547};
        initialRatio = Ratio(256, 243);
    } else if (e == 11) {
        cap3 = 8;
        forbidden = {3, 7, 17, 67, 83, 331, 661};
        initialRatio = Ratio(8192, 6561);
    } else if (e == 13) {
        cap3 = 9;
        forbidden = {3, 5, 7, 13, 17, 19, 103, 617, 398581};
        initialRatio = Ratio(32768, 19683);
    } else if (e == 19) {
        cap3 = 14;
        forbidden = {3, 5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917};
        initialRatio = Ratio(8388608, 4782969);
    } else return 2;
    if (argc > 7) {
        unsigned d = std::stoul(argv[7]);
        std::vector<unsigned> newForced;
        if (d == 0) {
            --cap3;
        } else if (d == 1) {
            newForced = {5};
            --cap3;
        } else if (d == 2) {
            newForced = {17};
            cap3 -= 2;
        } else if (d == 3) {
            newForced = {11, 43, 257};
            cap3 -= 2;
        } else if (d == 4) {
            newForced = {7, 11, 83, 331, 65537};
            cap3 -= 4;
        } else if (d == 5 && e == 11) {
            newForced = {5, 19};
            cap3 -= 4;  // 3^3 from the seed and one extra 3 from 5+1.
        } else return 2;
        for (auto p : newForced) {
            if (std::find(forbidden.begin(), forbidden.end(), Integer(p)) != forbidden.end()) {
                std::cout << "proved forced collision p=" << p << "\n";
                return 0;
            }
            initialRatio *= Ratio(p + 1, p);
            forbidden.push_back(p);
        }
    }
    const Integer denom = Integer(1) << gapExponent;
    unsigned subtreeWeight = argc > 8 ? std::stoul(argv[8]) : 0;
    if (subtreeWeight > 0) {
        if (e != 11 || (subtreeWeight != 1 && subtreeWeight != 2 && subtreeWeight != 4))
            return 2;
        Integer numerator = 1;
        for (unsigned i = 0; i < subtreeWeight; ++i) numerator *= 3;
        const Integer power = Integer(1) << (mpz_sizeinbase(numerator.get_mpz_t(), 2) - 1);
        Ratio middle(numerator, power);
        upperRatio = middle + Ratio(1, denom);
        cap3 = subtreeWeight - 1;
        initialRatio = 1;
        gapThreshold = middle - Ratio(1, denom);
        twiceScale = ceilDivision(upperRatio.get_num() * scale, upperRatio.get_den());
    } else {
        gapThreshold = Ratio(2 * denom - 1, denom);
    }
    nodeThreshold = gapThreshold.get_num() * scale / gapThreshold.get_den();
    setupCandidates();
    try {
        bool verdict = branch(cap3, {}, initialRatio.get_num() * scale / initialRatio.get_den(),
                              ceilDivision(initialRatio.get_num() * scale, initialRatio.get_den()), 3, 0);
        std::cout << (verdict ? "proved " : "witness ") << "nodes=" << nodes << " splits=" << splitIndex
                  << " max_bits=" << maxBits << "\n";
        return verdict ? 0 : 1;
    } catch (const std::exception &ex) {
        std::cout << "incomplete: " << ex.what() << " nodes=" << nodes
                  << " splits=" << splitIndex << " max_bits=" << maxBits << "\n";
        return 2;
    }
}
