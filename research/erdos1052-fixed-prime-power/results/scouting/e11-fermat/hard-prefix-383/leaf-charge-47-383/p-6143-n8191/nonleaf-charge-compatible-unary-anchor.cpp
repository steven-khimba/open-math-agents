#include <climits>
#include <gmpxx.h>
#include <cstdlib>
#include <fstream>
#include <unordered_set>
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
const Integer twiceScale = 2 * scale;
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
bool logOrdinals = false;
bool chargeScreenedParents = false;
uint64_t ordinalNodeLimit = 0;
uint64_t deferredOrdinals = 0;
std::unordered_set<uint64_t> certifiedOrdinals;
unsigned splitDepth = 0;
unsigned scopeDepth = 0;
uint64_t scopeIndex = 0;
uint64_t scopeOrdinal = 0;
unsigned deepest = 0, maxBits = 0;
bool forcedFermat = false;
bool fixedOptionalCharge = false;
unsigned optionalReserve = 0;
unsigned optionalPositiveKind = 0;
unsigned nonleafPositiveKind = 0;
unsigned requiredChargeShape = 0;
unsigned selectedPositiveVertices = 0;
unsigned selectedChargeShape = 0;
Integer firstPositiveComponent;
std::vector<unsigned> reachableOptionalCharge;
unsigned leafCount = 0;
unsigned earlyNonpure = 0;
std::vector<Integer> prescribed;
std::vector<unsigned> prescribedCharges;
std::vector<Ratio> prescribedCaps;

unsigned outstandingCharge() {
    unsigned reserve = 0;
    for (unsigned i = leafCount-2; i < prescribedCharges.size(); ++i)
        reserve += prescribedCharges[i];
    return reserve;
}
bool largeFifthAllowed = false;
const Integer fermatChargeCeiling = Integer(1) << 92;
Integer optionalChargeCeiling = fermatChargeCeiling;
Integer nonleafChargeCeiling = fermatChargeCeiling;
Integer requiredChargedLeaf;
Ratio requiredChargedLeafCap;
Integer removedNonleafMin;
Integer removedNonleafMax = Integer(1) << 92;
Integer excludedDescendant, requiredCarrierAtom;
const Integer fermatForkCeiling = Integer(1) << 64;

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

Integer firstParentLowerBound(const Integer &root, const Integer &cutoff,
                              unsigned budget, bool screen) {
    Integer candidate = nextable(root, cutoff);
    if (!screen) return candidate;
    if (requiredChargeShape == 2 && selectedPositiveVertices == 1 && root == firstPositiveComponent)
        budget = 0;
    unsigned screened = 0;
    for (;;) {
        Integer shift = candidate+1;
        unsigned charge = 0;
        while (mpz_divisible_ui_p(shift.get_mpz_t(), 3)) {
            shift /= 3;
            ++charge;
        }
        bool allowed = charge <= budget && (!charge || !nonleafPositiveKind || charge == nonleafPositiveKind);
        if (allowed && (screened++ == 4 || possiblePrime(candidate))) return candidate;
        candidate = nextable(root, candidate+1);
    }
}

Integer pathDenominator(const Integer &p, bool allowCharge) {
    for (unsigned m : {2, 4, 6, 8, 12, 16, 18}) {
        unsigned charge = m % 9 == 0 ? 2 : m % 3 == 0 ? 1 : 0;
        if (charge && (!allowCharge || (nonleafPositiveKind && charge != nonleafPositiveKind))) continue;
        if (possiblePrime(m*p-1)) return 6*(m*p-2)/(m+2);
    }
    return 6*(22*p-2)/24;
}

Integer parentHorizon(const std::vector<Integer> &slots, const Integer &cutoff) {
    Integer multiplier = slots.empty() ? Integer(22) : std::min(Integer(32), Integer(2*slots.front()));
    return multiplier*cutoff-1;
}

// A parent below 16L of an open label r>=11 cannot include a future ordinary child.
void parentPathSubsets(const std::vector<Integer> &slots, const Integer &cutoff,
                       const Integer &horizon, const Integer &odd, unsigned offset,
                       std::vector<unsigned> &children, std::vector<Integer> &denominators) {
    if (!children.empty()) {
        Integer p = 2 * odd - 1;
        if (p < cutoff) {
            unsigned a = mpz_sizeinbase(Integer(cutoff + 1).get_mpz_t(), 2);
            unsigned b = mpz_sizeinbase(Integer(p + 1).get_mpz_t(), 2);
            if (a > b) p = ((p + 1) << (a - b)) - 1;
            while (p < cutoff) p = 2 * p + 1;
        }
        Integer limit = 0;
        for (auto index : children) limit = std::max(limit, denominators[index]);
        const auto count = static_cast<unsigned long>(children.size());
        limit = ceilDivision(limit, Integer(count)) + 1;
        if (limit > horizon) limit = horizon;
        for (; p < limit; p = 2*p + 1) {
            if (std::find(forbidden.begin(), forbidden.end(), p) != forbidden.end() || !possiblePrime(p)) continue;
            Integer factor = count*(p-1);
            for (auto index : children) if (factor < denominators[index]) denominators[index] = factor;
            break;
        }
    }
    for (unsigned i = offset; i < slots.size(); ++i) {
        Integer next = odd * slots[i];
        if (2 * next - 1 >= horizon) break;
        children.push_back(i);
        parentPathSubsets(slots, cutoff, horizon, next, i+1, children, denominators);
        children.pop_back();
    }
}

Integer jointParentBound(Integer bound, const std::vector<Integer> &slots, const Integer &cutoff, unsigned qslots, bool screen) {
    const Integer horizon = parentHorizon(slots, cutoff);
    std::vector<Integer> denominators;
    denominators.reserve(slots.size());
    for (const auto &root : slots) denominators.push_back(firstParentLowerBound(root, horizon, qslots, screen)-1);
    std::vector<unsigned> children;
    Integer odd = 1;
    for (unsigned j = 0; j <= qslots && 2*odd-1 < horizon; ++j) {
        if (!j || !nonleafPositiveKind || j == nonleafPositiveKind)
            parentPathSubsets(slots, cutoff, horizon, odd, 0, children, denominators);
        odd *= 3;
    }
    for (const auto &d : denominators) bound += ceilDivision(2*bound, d);
    return bound;
}
void firstParentGroups(const std::vector<Integer> &slots, const Integer &cutoff,
                       const Integer &horizon, const Integer &odd, unsigned offset,
                       unsigned chosen, std::unordered_map<unsigned, Integer> &earliest) {
    if (chosen) {
        Integer p = 2*odd-1;
        if (p < cutoff) {
            unsigned a = mpz_sizeinbase(Integer(cutoff + 1).get_mpz_t(), 2);
            unsigned b = mpz_sizeinbase(Integer(p + 1).get_mpz_t(), 2);
            if (a > b) p = ((p + 1) << (a - b)) - 1;
            while (p < cutoff) p = 2*p+1;
        }
        auto old = earliest.find(chosen);
        Integer limit = old == earliest.end() ? horizon : old->second;
        for (; p < limit; p = 2*p+1) {
            if (std::find(forbidden.begin(), forbidden.end(), p) != forbidden.end() || !possiblePrime(p)) continue;
            earliest[chosen] = p;
            break;
        }
    }
    for (unsigned i = offset; i < slots.size(); ++i) {
        Integer next = odd * slots[i];
        if (2*next-1 >= horizon) break;
        firstParentGroups(slots, cutoff, horizon, next, i+1, chosen | (1u<<i), earliest);
    }
}

struct ParentChoice {
    unsigned mask;
    unsigned charge;
    Integer denominator;
};

const std::vector<Integer> &matchActuallyReachable(
        unsigned mask, unsigned budget, const std::vector<std::vector<ParentChoice>> &choices,
        std::unordered_map<unsigned, std::vector<Integer>> &memo) {
    if (auto old = memo.find(mask); old != memo.end()) return old->second;
    std::vector<Integer> result(budget+1);
    for (const auto &choice : choices[__builtin_ctz(mask)]) {
        if ((mask & choice.mask) != choice.mask) continue;
        const auto &before = matchActuallyReachable(mask ^ choice.mask, budget, choices, memo);
        for (unsigned j = choice.charge; j <= budget; ++j) {
            const Integer &gain = before[j-choice.charge];
            Integer candidate = gain + ceilDivision(6*gain, choice.denominator);
            if (candidate > result[j]) result[j] = candidate;
        }
    }
    return memo.emplace(mask, std::move(result)).first->second;
}

Integer budgetMatchingBound(const std::vector<Integer> &leaves, const std::vector<Integer> &slots,
                            const Integer &cutoff, unsigned budget, bool screen) {
    const Integer horizon = parentHorizon(slots, cutoff);
    std::vector<std::unordered_map<unsigned, Integer>> earliest(budget+1);
    std::vector<Integer> beyond(slots.size());
    for (unsigned i = 0; i < slots.size(); ++i) {
        beyond[i] = firstParentLowerBound(slots[i], horizon, budget, screen);
        earliest[0][1u<<i] = beyond[i];
    }
    Integer odd = 1;
    for (unsigned j = 0; j <= budget && 2*odd-1 < horizon; ++j, odd *= 3) {
        if (!j || !nonleafPositiveKind || j == nonleafPositiveKind)
            firstParentGroups(slots, cutoff, horizon, odd, 0, 0, earliest[j]);
    }
    std::vector<std::vector<ParentChoice>> choices(slots.size());
    unsigned marker = 0;
    if (screen && requiredChargeShape && selectedPositiveVertices == 1) {
        auto it = std::lower_bound(slots.begin(), slots.end(), firstPositiveComponent);
        if (it != slots.end() && *it == firstPositiveComponent) marker = 1u << (it-slots.begin());
    }
    for (unsigned j = 0; j <= budget; ++j) {
        for (const auto &[mask, label] : earliest[j]) {
            if (j && screen && requiredChargeShape == 1 && selectedPositiveVertices == 0) continue;
            if (j && marker && static_cast<bool>(mask & marker) != (requiredChargeShape == 1)) continue;
            unsigned least = __builtin_ctz(mask);
            bool allowLaterCharge = budget > j && !(requiredChargeShape == 2 && (mask & marker));
            Integer denominator = label < horizon ? pathDenominator(label, allowLaterCharge) : Integer(3*(label-1));
            if (j == 0 && (mask & (mask-1)) == 0 && label < horizon)
                denominator = std::min(denominator, Integer(3*(beyond[least]-1)));
            choices[least].push_back({mask, j, denominator});
        }
    }
    std::unordered_map<unsigned, std::vector<Integer>> memo;
    memo.emplace(0, leaves);
    return matchActuallyReachable((1u << slots.size())-1, budget, choices, memo).back();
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
        if (optionalPositiveKind && w != optionalPositiveKind) continue;
        for (unsigned b = 1; b < 128; ++b) {
            Integer p = (qpow << b) - 1;
            if (forcedFermat && p >= optionalChargeCeiling) break;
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
        if (!forcedFermat) {
            for (unsigned w = 1; w <= cap3; ++w)
                row[w] = capChain(row[w - 1], Integer(1) << 127);
        }
        unsigned reachable = 1u;
        for (unsigned i = 0; i < pureCandidates.size(); ++i) {
            const auto &[p, w] = pureCandidates[i];
            if (p < cutoff) continue;
            reachable |= reachable << w;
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
        reachableOptionalCharge.push_back(reachable);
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
    if (!prescribed.empty() && offset && qspend + outstandingCharge() + optionalReserve > qslots) return true;
    if (offset && qspend && nonleafPositiveKind && qspend != nonleafPositiveKind) return true;
    bool joinsFirstPositive = false;
    if (requiredChargeShape && selectedPositiveVertices == 1) {
        for (size_t i = 0; i < slots.size(); ++i)
            if (consumed[i] && slots[i] == firstPositiveComponent) joinsFirstPositive = true;
    }
    bool chargedNonleaf = offset && qspend;
    unsigned shapeDepth = scopeDepth ? scopeDepth : splitDepth;
    if (p < cutoff) {
        unsigned a = mpz_sizeinbase(Integer(cutoff + 1).get_mpz_t(), 2);
        unsigned b = mpz_sizeinbase(Integer(p + 1).get_mpz_t(), 2);
        if (a > b) p = ((p + 1) << (a - b)) - 1;
        while (p < cutoff) p = 2 * p + 1;
    }
    while (p < end) {
        if (forcedFermat && qspend && p >= fermatChargeCeiling) break;
        bool newLeaf = forcedFermat && offset == 0;
        bool optionalLeaf = newLeaf && leafCount >= 2 + prescribed.size();
        bool chargedOptionalLeaf = optionalLeaf && qspend;
        if (chargedOptionalLeaf && p >= optionalChargeCeiling) break;
        if (chargedNonleaf && p >= nonleafChargeCeiling) break;
        if (fixedOptionalCharge && optionalLeaf && qspend > optionalReserve) break;
        if (optionalLeaf && qspend && optionalPositiveKind && qspend != optionalPositiveKind) break;
        bool allowedRank = true;
        if (newLeaf) {
            if (leafCount == 2) allowedRank = p == 23 || p == 31;
            if (leafCount == 3) allowedRank = p == 31 || p == 47 || p == 53 || p == 71;
            if (leafCount == 4 && !largeFifthAllowed) allowedRank = p <= 191;
        }
        if (newLeaf && leafCount-2 < prescribed.size()) {
            allowedRank = allowedRank && p == prescribed[leafCount-2];
        }
        unsigned shape = chargedNonleaf ? (joinsFirstPositive ? 1 : 2)
                        : chargedOptionalLeaf && selectedPositiveVertices == 1 ? 2 : 0;
        bool allowedShape = !requiredChargeShape || !shape || depth < shapeDepth || shape == requiredChargeShape;
        if (allowedRank && allowedShape && (!chargedOptionalLeaf || !requiredChargedLeaf || p == requiredChargedLeaf)
            && std::find(forbidden.begin(), forbidden.end(), p) == forbidden.end()
            && possiblePrime(p)) {
            Integer nextLo = lo + lo / p;
            if (nextLo <= twiceScale) {
                Integer nextHi = hi + ceilDivision(hi, p);
                std::vector<Integer> remaining;
                remaining.reserve(slots.size() + 1);
                for (unsigned i = 0; i < slots.size(); ++i)
                    if (!consumed[i]) remaining.push_back(slots[i]);
                remaining.push_back(p);
                selected.push_back(p);
                bool nonpure = forcedFermat && p <= fermatForkCeiling && offset != 0
                    && (qspend != 0 || std::count(consumed.begin(), consumed.end(), true) >= 2);
                bool oldFifthAllowed = largeFifthAllowed;
                if (newLeaf && leafCount == 3) largeFifthAllowed = p == 31;
                if (newLeaf) ++leafCount;
                if (fixedOptionalCharge && optionalLeaf) optionalReserve -= qspend;
                if (nonpure) ++earlyNonpure;
                Integer previousComponent;
                unsigned previousShape = selectedChargeShape;
                bool changesComponent = requiredChargeShape && (joinsFirstPositive || (chargedOptionalLeaf && selectedPositiveVertices == 0));
                if (changesComponent) {
                    previousComponent = firstPositiveComponent;
                    firstPositiveComponent = p;
                }
                if (requiredChargeShape && (chargedNonleaf || chargedOptionalLeaf)) {
                    ++selectedPositiveVertices;
                    if (shape) selectedChargeShape = shape;
                }
                bool verdict = branch(qslots - qspend, remaining, nextLo, nextHi, p + 1, depth + 1);
                if (requiredChargeShape && (chargedNonleaf || chargedOptionalLeaf)) --selectedPositiveVertices;
                if (changesComponent) firstPositiveComponent = previousComponent;
                selectedChargeShape = previousShape;
                if (newLeaf) --leafCount;
                if (fixedOptionalCharge && optionalLeaf) optionalReserve += qspend;
                if (nonpure) --earlyNonpure;
                largeFifthAllowed = oldFifthAllowed;
                if (!verdict)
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

bool searchBranch(unsigned qslots, const std::vector<Integer> &slots,
                  const Integer &lo, const Integer &hi, const Integer &start, unsigned depth);

bool branch(unsigned qslots, const std::vector<Integer> &slots,
            const Integer &lo, const Integer &hi, const Integer &start, unsigned depth) {
    if (scopeDepth && depth == scopeDepth && scopeIndex++ != scopeOrdinal) return true;
    if (!splitDepth || depth != splitDepth) return searchBranch(qslots, slots, lo, hi, start, depth);
    uint64_t ordinal = splitIndex++;
    if (ordinal % splitCount != splitTask || certifiedOrdinals.count(ordinal)) return true;
    uint64_t before = nodes;
    uint64_t outerLimit = nodeLimit;
    if (ordinalNodeLimit && outerLimit-before > ordinalNodeLimit) nodeLimit = before+ordinalNodeLimit;
    size_t selectedCount = selected.size();
    unsigned reserve = optionalReserve;
    unsigned leaves = leafCount;
    unsigned nonpure = earlyNonpure;
    bool fifthAllowed = largeFifthAllowed;
    unsigned positiveCount = selectedPositiveVertices;
    unsigned shape = selectedChargeShape;
    Integer component = firstPositiveComponent;
    bool verdict;
    try {
        verdict = searchBranch(qslots, slots, lo, hi, start, depth);
    } catch (const std::runtime_error &error) {
        if (nodeLimit == outerLimit || std::string(error.what()) != "node limit") throw;
        nodeLimit = outerLimit;
        selected.resize(selectedCount);
        optionalReserve = reserve;
        leafCount = leaves;
        earlyNonpure = nonpure;
        largeFifthAllowed = fifthAllowed;
        selectedPositiveVertices = positiveCount;
        selectedChargeShape = shape;
        firstPositiveComponent = component;
        ++deferredOrdinals;
        std::cerr << "ordinal=" << ordinal << " deferred nodes=" << nodes-before << "\n";
        return true;
    }
    nodeLimit = outerLimit;
    if (verdict && logOrdinals) std::cerr << "ordinal=" << ordinal << " proved nodes=" << nodes-before << "\n";
    return verdict;
}

bool possibleRemovedNonleaf(const std::vector<Integer> &slots, std::size_t first,
                            const Integer &odd, const Integer &lower, const Integer &upper) {
    for (std::size_t i = first; i < slots.size(); ++i) {
        Integer product = odd * slots[i];
        if (2 * product - 1 > upper) break;
        Integer q = 2 * product - 1;
        while (q < lower) q = 2 * q + 1;
        for (; q <= upper; q = 2 * q + 1) {
            if (std::find(forbidden.begin(), forbidden.end(), q) == forbidden.end()
                && std::find(selected.begin(), selected.end(), q) == selected.end()
                && possiblePrime(q)) return true;
        }
        if (possibleRemovedNonleaf(slots, i + 1, product, lower, upper)) return true;
    }
    return false;
}

bool restoresRemovedPath(const std::vector<Integer> &slots, unsigned long taken,
                         const Integer &tip, const Ratio &loGain, const Ratio &hiGain,
                         const Ratio &tau, const Integer &cutoff, unsigned depth);

bool tryPathParents(const std::vector<Integer> &slots, unsigned long taken,
                    std::size_t first, const Integer &odd, const Ratio &loGain,
                    const Ratio &hiGain, const Ratio &tau, const Integer &lower,
                    const Integer &upper, const Integer &cutoff, unsigned depth) {
    Integer p = 2 * odd - 1;
    for (; p < lower; p = 2 * p + 1) {}
    for (; p <= upper; p = 2 * p + 1) {
        if (std::find(forbidden.begin(), forbidden.end(), p) != forbidden.end()
            || std::find(selected.begin(), selected.end(), p) != selected.end()
            || !possiblePrime(p)) continue;
        Ratio factor(p + 1, p);
        if (restoresRemovedPath(slots, taken, p, loGain * factor, hiGain * factor,
                                tau, cutoff, depth + 1)) return true;
    }
    for (std::size_t i = first; i < slots.size(); ++i) {
        if (taken & (1ul << i)) continue;
        Integer product = odd * slots[i];
        if (2 * product - 1 > upper) break;
        if (tryPathParents(slots, taken | (1ul << i), i + 1, product, loGain, hiGain,
                           tau, lower, upper, cutoff, depth)) return true;
    }
    return false;
}

bool restoresRemovedPath(const std::vector<Integer> &slots, unsigned long taken,
                         const Integer &tip, const Ratio &loGain, const Ratio &hiGain,
                         const Ratio &tau, const Integer &cutoff, unsigned depth) {
    if (loGain >= 2) return false;
    if (hiGain >= tau || depth > 12) return true;
    Ratio lo = loGain / (2 - loGain);
    Ratio hi = 1 + 2 * hiGain / (tau - hiGain);
    Integer lower = lo.get_num() / lo.get_den() + 1;
    Integer upper = hi.get_num() / hi.get_den();
    if (lower > upper) return false;
    if (cutoff && upper >= cutoff) return true;
    return tryPathParents(slots, taken, 0, tip, loGain, hiGain, tau, lower, upper, cutoff, depth);
}

bool tryRemovedNonleaf(const std::vector<Integer> &slots, unsigned long taken,
                       std::size_t first, const Integer &odd, const Ratio &loGain,
                       const Ratio &hiGain, const Ratio &tau, const Integer &lower,
                       const Integer &upper, const Integer &cutoff, const Integer &excludedChild, const std::vector<bool> &eligible) {
    for (std::size_t i = first; i < slots.size(); ++i) {
        if (slots[i] == excludedChild || !eligible[i]) continue;
        Integer product = odd * slots[i];
        if (2 * product - 1 > upper) break;
        unsigned long used = taken | (1ul << i);
        Integer q = 2 * product - 1;
        for (; q < lower; q = 2 * q + 1) {}
        for (; q <= upper; q = 2 * q + 1) {
            if (std::find(forbidden.begin(), forbidden.end(), q) != forbidden.end()
                || std::find(selected.begin(), selected.end(), q) != selected.end()
                || !possiblePrime(q)) continue;
            Ratio factor(q + 1, q);
            if (restoresRemovedPath(slots, used, q, loGain * factor, hiGain * factor,
                                    tau, cutoff, 0)) return true;
        }

    }
    return false;
}

bool compatibleRemovedNonleaf(const std::vector<Integer> &slots, const Ratio &lo,
                              const Ratio &hi, const Integer &cutoff = 0) {
    if (!removedNonleafMin) return true;
    if (lo >= 2) return false;
    const Integer denom = Integer(1) << 114;
    const Ratio originalLow(2 * denom - 1, denom);
    Ratio lowerQ = lo / (2 - lo);
    Integer lower = lowerQ.get_num() / lowerQ.get_den() + 1;
    lower = std::max(lower, removedNonleafMin);
    Integer upper = removedNonleafMax - 1;
    if (hi < originalLow) {
        Ratio upperQ = (1 + 3 * hi / (originalLow - hi)) / 2;
        Integer floor = upperQ.get_num() / upperQ.get_den();
        upper = std::min(upper, floor);
    }
    if (lower > upper) return false;
    if (cutoff && upper >= cutoff) return true;
    if (slots.size() < sizeof(unsigned long) * CHAR_BIT) {
        Integer excludedChild;
        if (excludedDescendant) {
            for (const auto &label : selected) {
                if (label == excludedDescendant) excludedChild = label;
                else if (excludedChild && (label + 1) % excludedChild == 0) excludedChild = label;
            }
        }
        std::vector<bool> eligible(slots.size(), true);
        if (requiredCarrierAtom) {
            std::vector<std::pair<Integer,Integer>> active{{11, 11}, {19, 19}};
            for (const auto &label : selected) {
                Integer least = label;
                Integer shift = label + 1;
                auto end = std::remove_if(active.begin(), active.end(), [&](const auto &entry) {
                    if (shift % entry.first != 0) return false;
                    least = std::min(least, entry.second);
                    return true;
                });
                active.erase(end, active.end());
                active.emplace_back(label, least);
            }
            for (std::size_t i = 0; i < slots.size(); ++i) {
                auto at = std::find_if(active.begin(), active.end(), [&](const auto &entry) {
                    return entry.first == slots[i];
                });
                eligible[i] = at == active.end() || at->second == requiredCarrierAtom;
            }
        }
        return tryRemovedNonleaf(slots, 0, 0, 3, lo, hi, originalLow, lower, upper, cutoff, excludedChild, eligible);
    }
    return possibleRemovedNonleaf(slots, 0, 3, lower, upper);
}

bool searchBranch(unsigned qslots, const std::vector<Integer> &slots,
                  const Integer &lo, const Integer &hi, const Integer &start, unsigned depth) {
    Integer cutoff = start;
    if (++nodes > nodeLimit) throw std::runtime_error("node limit");
    unsigned shapeDepth = scopeDepth ? scopeDepth : splitDepth;
    if (requiredChargeShape && depth >= shapeDepth && selectedChargeShape && selectedChargeShape != requiredChargeShape)
        return true;
    if (nodes % 1000000 == 0) {
        std::cerr << "nodes=" << nodes << " split=" << splitIndex << " deepest=" << deepest
                  << " max_bits=" << maxBits << "\n";
    }
    deepest = std::max(deepest, depth);
    maxBits = std::max(maxBits, (unsigned)mpz_sizeinbase(cutoff.get_mpz_t(), 2));
    if (lo > twiceScale) return true;
    if (hi > nodeThreshold) {
        Ratio r = exactRho();
        if (r > 2) return true;
        if (r > gapThreshold) {
            bool complete = !forcedFermat || (qslots == 0 && optionalReserve == 0 && leafCount >= 2 + prescribed.size() && leafCount >= 6);
            if (complete && compatibleRemovedNonleaf(slots, r, r)) {
                std::cout << "near gap rho=" << r << " selected=";
                for (auto &p : selected) std::cout << p << " ";
                std::cout << "\n";
                return false;
            }
            if (r == 2) return true;
        }
    }
    // If even the lower rounded abundance would exceed 2 after multiplication,
    // a candidate cannot be the least new member of an admissible configuration.
    Integer firstAdmissible = ceilDivision(lo, twiceScale - lo);
    bool owesFixedChargedLeaf = requiredChargedLeaf && optionalReserve;
    bool owesPrescribedLeaf = !prescribed.empty() && leafCount - 2 < prescribed.size();
    if (owesPrescribedLeaf || owesFixedChargedLeaf) {
        Integer withMandatory = lo;
        for (size_t i = leafCount - 2; i < prescribed.size(); ++i)
            withMandatory += withMandatory / prescribed[i];
        Integer earliest = owesPrescribedLeaf ? prescribed[leafCount - 2] : requiredChargedLeaf;
        if (owesFixedChargedLeaf) {
            withMandatory += withMandatory / requiredChargedLeaf;
            earliest = std::min(earliest, requiredChargedLeaf);
        }
        if (withMandatory >= twiceScale) return true;
        Integer nonMandatoryFirst = ceilDivision(withMandatory, twiceScale - withMandatory);
        firstAdmissible = std::max(firstAdmissible, std::min(earliest, nonMandatoryFirst));
    }
    if (firstAdmissible > cutoff) cutoff = firstAdmissible;
    if ((owesFixedChargedLeaf && cutoff > requiredChargedLeaf) || (optionalReserve && cutoff >= optionalChargeCeiling)) return true;
    if (forcedFermat) {
        if ((cutoff > 31 && leafCount < 3)
            || (cutoff > 71 && leafCount < 4)
            || (cutoff > 191 && leafCount == 4 && !largeFifthAllowed)
            || (cutoff > (Integer(1) << 43) && leafCount < 5)
            || (cutoff > (Integer(1) << 57) && leafCount < 6)) return true;
        if (cutoff >= fermatChargeCeiling && qslots) return true;
    }
    Integer leafCutoff = cutoff;
    unsigned leafBudget = qslots;
    if (!prescribed.empty() && leafCount-2 < prescribed.size()) {
        if (cutoff > prescribed[leafCount-2] || outstandingCharge() > qslots) return true;
        leafBudget -= outstandingCharge();
        leafCutoff = std::max(cutoff, Integer(prescribed.back()+1));
    }
    const size_t index = std::lower_bound(boundaries.begin(), boundaries.end(), leafCutoff) - boundaries.begin();
    if (index >= tailCaps.size()) throw std::runtime_error("tail cache boundary");
    if (fixedOptionalCharge && (optionalReserve > leafBudget || !(reachableOptionalCharge[index] & (1u << optionalReserve)))) return true;
    unsigned nonleafBudget = fixedOptionalCharge ? leafBudget-optionalReserve : leafBudget;
    if (fixedOptionalCharge && nonleafBudget && cutoff >= nonleafChargeCeiling) return true;
    unsigned optionalBudget = requiredChargedLeaf ? 0 : fixedOptionalCharge ? optionalReserve : leafBudget;
    Integer bound = ceilDivision(hi * tailCaps[index][optionalBudget], scale);
    if (owesFixedChargedLeaf) bound = multiplyUpper(bound, requiredChargedLeafCap);
    if (!prescribed.empty()) {
        for (unsigned i = leafCount-2; i < prescribed.size(); ++i)
            bound = multiplyUpper(bound, prescribedCaps[i]);
    }
    Integer leafBound = bound;
    unsigned screenDepth = scopeDepth ? scopeDepth : splitDepth;
    bool screen = chargeScreenedParents && (!screenDepth || depth >= screenDepth);
    for (const auto &r : slots) bound = capChain(bound, firstParentLowerBound(r, cutoff, nonleafBudget, screen));
    if (bound <= nodeThreshold) return true;
    if (removedNonleafMin && cutoff > removedNonleafMin) {
        Ratio lower(lo, scale), upper(bound, scale);
        lower.canonicalize();
        upper.canonicalize();
        if (!compatibleRemovedNonleaf(slots, lower, upper, cutoff)) return true;
    }
    if (forcedFermat && cutoff >= 128 && jointParentBound(leafBound, slots, cutoff, nonleafBudget, screen) <= nodeThreshold) return true;
    if (forcedFermat && cutoff >= 128 && slots.size() <= 13) {
        std::vector<Integer> leaves(nonleafBudget + 1, leafBound);
        for (unsigned cost = 0; !fixedOptionalCharge && cost < nonleafBudget; ++cost) {
            leaves[cost] = ceilDivision(hi * tailCaps[index][cost], scale);
            for (unsigned i = leafCount-2; i < prescribed.size(); ++i)
                leaves[cost] = multiplyUpper(leaves[cost], prescribedCaps[i]);
        }
        if (budgetMatchingBound(leaves, slots, cutoff, nonleafBudget, screen) <= nodeThreshold) return true;
    }
    if (cutoff > maxSearch) throw std::runtime_error("search value limit");
    Integer end = 2 * cutoff;
    bool reachesLastEvent = false;
    if (forcedFermat) {
        Integer last = maxSearch + 1;
        if (hi < nodeThreshold) {
            Integer reciprocal = 2 * (static_cast<unsigned long>(slots.size()) + qslots + 2) * nodeThreshold;
            Integer limit = 1 + reciprocal / (nodeThreshold-hi);
            last = std::min(last, limit);
        }
        if (!prescribed.empty() && leafCount-2 < prescribed.size())
            last = std::min(last, prescribed[leafCount-2]);
        if (owesFixedChargedLeaf) last = std::min(last, requiredChargedLeaf);
        if (optionalReserve && optionalChargeCeiling < fermatChargeCeiling)
            last = std::min(last, Integer(optionalChargeCeiling-1));
        if (fixedOptionalCharge && nonleafBudget && nonleafChargeCeiling < fermatChargeCeiling)
            last = std::min(last, Integer(nonleafChargeCeiling-1));
        if (last < cutoff) return true;
        if (last <= maxSearch && last + 1 <= 16*cutoff) {
            end = last + 1;
            reachesLastEvent = true;
        }
    }
    Integer odd = 1;
    std::vector<bool> consumed(slots.size());
    for (unsigned spend = 0; spend <= qslots; ++spend) {
        if (!possibleNext(qslots, slots, lo, hi, cutoff, end, depth, spend, 0, odd, consumed))
            return false;
        odd *= 3;
    }
    return reachesLastEvent || branch(qslots, slots, lo, hi, end, depth + 1);
}

int main(int argc, char **argv) {
    forcedFermat = argc > 1 && std::string(argv[1]) == "e11-fermat";
    if (const char *reserve = std::getenv("E11_OPTIONAL_LEAF_CHARGE")) {
        if (!forcedFermat || argc < 11) return 2;
        optionalReserve = std::stoul(reserve);
        if (optionalReserve > 5) return 2;
        fixedOptionalCharge = true;
    }
    if (const char *kind = std::getenv("E11_OPTIONAL_POSITIVE_KIND")) {
        optionalPositiveKind = std::stoul(kind);
        if (!fixedOptionalCharge || optionalPositiveKind < 1 || optionalPositiveKind > 2) return 2;
    }
    if (const char *kind = std::getenv("E11_NONLEAF_POSITIVE_KIND")) {
        nonleafPositiveKind = std::stoul(kind);
        if (!fixedOptionalCharge || nonleafPositiveKind < 1 || nonleafPositiveKind > 2) return 2;
    }
    if (const char *shape = std::getenv("E11_CHARGE_SHAPE")) {
        requiredChargeShape = std::stoul(shape);
        if (requiredChargeShape < 1 || requiredChargeShape > 2 || !fixedOptionalCharge || optionalReserve != 1 || nonleafPositiveKind != 1)
            return 2;
    }
    if (const char *label = std::getenv("E11_CHARGED_LEAF")) {
        if (!fixedOptionalCharge || optionalReserve != 1) return 2;
        requiredChargedLeaf = Integer(label);
        if (requiredChargedLeaf <= 19 || requiredChargedLeaf >= fermatChargeCeiling) return 2;
    }
    if (const char *bits = std::getenv("E11_LEAF_DEADLINE_BITS")) {
        unsigned b = std::stoul(bits);
        if (!fixedOptionalCharge || b < 6 || b > 92) return 2;
        optionalChargeCeiling = Integer(1) << b;
    }
    if (const char *bits = std::getenv("E11_NONLEAF_DEADLINE_BITS")) {
        unsigned b = std::stoul(bits);
        if (!fixedOptionalCharge || b < 6 || b > 92) return 2;
        nonleafChargeCeiling = Integer(1) << b;
    }
    if (const char *bits = std::getenv("E11_REMOVED_NONLEAF_MIN_BITS")) {
        unsigned b = std::stoul(bits);
        if (!forcedFermat || b < 6 || b >= 92) return 2;
        removedNonleafMin = Integer(1) << b;
    }
    if (const char *bits = std::getenv("E11_REMOVED_NONLEAF_MAX_BITS")) {
        unsigned b = std::stoul(bits);
        if (!removedNonleafMin || b < 6 || b > 92) return 2;
        removedNonleafMax = Integer(1) << b;
    }
    if (const char *label = std::getenv("E11_REMOVED_NONLEAF_EXCLUDED_DESCENDANT")) {
        if (!removedNonleafMin) return 2;
        excludedDescendant = Integer(label);
        if (excludedDescendant <= 19) return 2;
    }
    if (const char *atom = std::getenv("E11_REMOVED_NONLEAF_ANCHOR")) {
        if (!removedNonleafMin) return 2;
        requiredCarrierAtom = Integer(atom);
    }
    unsigned e = forcedFermat ? 11 : argc > 1 ? std::stoul(argv[1]) : 5;
    gapExponent = argc > 2 ? std::stoul(argv[2]) : 90;
    nodeLimit = argc > 3 ? std::stoull(argv[3]) : 10000000;
    splitDepth = argc > 4 ? std::stoul(argv[4]) : 0;
    splitCount = argc > 5 ? std::stoull(argv[5]) : 1;
    splitTask = argc > 6 ? std::stoull(argv[6]) : 0;
    if (gapExponent >= precision || splitCount == 0 || splitTask >= splitCount) return 2;
    if (const char *scope = std::getenv("E11_SCOPE_DEPTH")) {
        const char *ordinal = std::getenv("E11_SCOPE_ORDINAL");
        if (!ordinal) return 2;
        scopeDepth = std::stoul(scope);
        scopeOrdinal = std::stoull(ordinal);
        if (scopeDepth < 1 || splitDepth <= scopeDepth) return 2;
    }
    logOrdinals = std::getenv("E11_LOG_ORDINALS") != nullptr;
    chargeScreenedParents = std::getenv("E11_CHARGE_SCREEN_PARENTS") != nullptr;
    if (const char *limit = std::getenv("E11_ORDINAL_NODES")) {
        if (!splitDepth) return 2;
        ordinalNodeLimit = std::stoull(limit);
    }
    if (const char *path = std::getenv("E11_SKIP_PROVED_ORDINALS")) {
        if (!splitDepth) return 2;
        std::ifstream input(path);
        if (!input) return 2;
        uint64_t ordinal;
        while (input >> ordinal) {
            if (!certifiedOrdinals.insert(ordinal).second) return 2;
        }
        if (!input.eof()) return 2;
    }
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
    if (forcedFermat && (argc >= 11 && argc <= 32)) {
        for (int i = 7; i < argc; ++i) {
            Integer p(argv[i]);
            if (p <= 19 || (!prescribed.empty() && p <= prescribed.back())) return 2;
            prescribed.push_back(p);
            Integer shift = p+1;
            unsigned charge = 0;
            while (mpz_divisible_ui_p(shift.get_mpz_t(), 3)) {
                shift /= 3;
                ++charge;
            }
            prescribedCharges.push_back(charge);
        }
    }
    if (!forcedFermat && argc > 7) {
        if (e != 11 || argc < 10) return 2;
        cap3 = std::stoul(argv[7]);
        initialRatio = Ratio(2 * Integer(argv[9]), Integer(argv[8]));
        initialRatio.canonicalize();
        for (int i = 10; i < argc; ++i) forbidden.emplace_back(argv[i]);
    }
    std::vector<Integer> initialSlots;
    Integer initialCutoff = 3;
    if (forcedFermat) {
        if (argc > 7 && prescribed.empty()) return 2;
        initialRatio *= Ratio(6,5) * Ratio(12,11) * Ratio(20,19);
        initialRatio.canonicalize();
        forbidden.insert(forbidden.end(), {5, 11, 19});
        initialSlots = {11, 19};
        initialCutoff = 20;
        leafCount = 2;
        cap3 = 4;
    }
    if (std::getenv("E11_EXCLUDE_M17")) forbidden.emplace_back(131071);
    if (std::getenv("E11_EXCLUDE_M19")) forbidden.emplace_back(524287);
    const Integer denom = Integer(1) << gapExponent;
    gapThreshold = Ratio(2 * denom - 1, denom);
    nodeThreshold = twiceScale - (Integer(1) << (precision - gapExponent));
    setupCandidates();
    for (const auto &p : prescribed) prescribedCaps.push_back(terminalChainBound(p, 4));
    if (requiredChargedLeaf) {
        if (requiredChargedLeaf <= prescribed.back() || requiredChargedLeaf >= optionalChargeCeiling) return 2;
        requiredChargedLeafCap = terminalChainBound(requiredChargedLeaf, 4);
    }
    try {
        bool verdict = branch(cap3, initialSlots, initialRatio.get_num() * scale / initialRatio.get_den(),
                              ceilDivision(initialRatio.get_num() * scale, initialRatio.get_den()), initialCutoff, 0);
        const char *status = verdict ? (certifiedOrdinals.empty() && !deferredOrdinals ? "proved " : "conditional proved ") : "witness ";
        std::cout << status << "nodes=" << nodes << " splits=" << splitIndex << " max_bits=" << maxBits;
        if (deferredOrdinals) std::cout << " deferred=" << deferredOrdinals;
        if (scopeDepth) std::cout << " scope_calls=" << scopeIndex;
        std::cout << "\n";
        return verdict ? 0 : 1;
    } catch (const std::exception &ex) {
        std::cout << "incomplete: " << ex.what() << " nodes=" << nodes
                  << " splits=" << splitIndex << " max_bits=" << maxBits << "\n";
        return 2;
    }
}
