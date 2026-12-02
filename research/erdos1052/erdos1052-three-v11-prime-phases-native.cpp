// Optional exact backend for erdos1052-low-transfer-exact.py.
// Input: product exponent budget phase first_exponent omitted_count [omitted rows...].
#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

namespace {

using Wide = __uint128_t;
using Word = std::uint64_t;
using Integer = mpz_class;

constexpr int precision = 32;
constexpr int horizon_bits = 86;
constexpr std::uint64_t default_state_limit = 20'000;
constexpr std::array<unsigned, 7> prime_bases{2, 3, 5, 7, 11, 13, 17};

int bit_length(Wide value) {
    const Word high = static_cast<Word>(value >> 64);
    if (high != 0) return 128 - std::countl_zero(high);
    return value == 0 ? 0 : 64 - std::countl_zero(static_cast<Word>(value));
}

Integer to_integer(Wide value) {
    const Word words[]{static_cast<Word>(value), static_cast<Word>(value >> 64)};
    Integer result;
    mpz_import(result.get_mpz_t(), 2, -1, sizeof(Word), 0, 0, words);
    return result;
}

Wide to_wide(const Integer& value) {
    if (value < 0 || mpz_sizeinbase(value.get_mpz_t(), 2) > 128) {
        throw std::runtime_error("integer outside 128-bit row range");
    }
    Word words[2]{};
    std::size_t written = 0;
    mpz_export(words, &written, -1, sizeof(Word), 0, 0, value.get_mpz_t());
    return (Wide(words[1]) << 64) | words[0];
}

Wide parse_wide(const std::string& text) {
    Integer value(text);
    return to_wide(value);
}

Word modular_power(Word base, Word exponent, Word modulus) {
    Word result = 1;
    while (exponent != 0) {
        if (exponent & 1) result = static_cast<Word>((Wide(result) * base) % modulus);
        exponent >>= 1;
        if (exponent != 0) base = static_cast<Word>((Wide(base) * base) % modulus);
    }
    return result;
}

bool passes_prime_filter(Wide value) {
    if (value < 2) return false;
    for (unsigned base : prime_bases) {
        if (value % base == 0) return value == base;
    }
    Wide odd = value - 1;
    int squarings = 0;
    while (!(odd & 1)) {
        odd >>= 1;
        ++squarings;
    }
    if (value <= std::numeric_limits<Word>::max()) {
        for (unsigned base : prime_bases) {
            Word residue = modular_power(base, static_cast<Word>(odd), static_cast<Word>(value));
            if (residue == 1 || residue == value - 1) continue;
            for (int step = 1; step < squarings && residue != value - 1; ++step) {
                residue = static_cast<Word>((Wide(residue) * residue) % value);
            }
            if (residue != value - 1) return false;
        }
        return true;
    }
    const Integer modulus = to_integer(value);
    const Integer exponent = to_integer(odd);
    for (unsigned base : prime_bases) {
        Integer residue, start = base;
        mpz_powm(residue.get_mpz_t(), start.get_mpz_t(), exponent.get_mpz_t(), modulus.get_mpz_t());
        if (residue == 1 || residue == modulus - 1) continue;
        for (int step = 1; step < squarings && residue != modulus - 1; ++step) {
            residue = (residue * residue) % modulus;
        }
        if (residue != modulus - 1) return false;
    }
    return true;
}

struct WideHash {
    std::size_t operator()(Wide value) const {
        const Word high = static_cast<Word>(value >> 64);
        return std::hash<Word>{}(static_cast<Word>(value)) ^
               std::hash<Word>{}(high + 0x9e3779b97f4a7c15ULL);
    }
};

std::unordered_map<Wide, bool, WideHash> prime_cache;

bool could_be_prime(Wide value) {
    const auto found = prime_cache.find(value);
    if (found != prime_cache.end()) return found->second;
    const bool answer = passes_prime_filter(value);
    if (prime_cache.size() < 2'000'000) prime_cache.emplace(value, answer);
    return answer;
}

std::vector<std::uint32_t> divisors(std::uint32_t value) {
    std::vector<std::pair<std::uint32_t, int>> factors;
    std::uint32_t remaining = value;
    for (std::uint32_t p = 2; std::uint64_t(p) * p <= remaining; p = p == 2 ? 3 : p + 2) {
        int exponent = 0;
        while (remaining % p == 0) {
            remaining /= p;
            ++exponent;
        }
        if (exponent != 0) factors.emplace_back(p, exponent);
    }
    if (remaining > 1) factors.emplace_back(remaining, 1);
    std::vector<std::uint32_t> result{1};
    for (auto [prime, exponent] : factors) {
        const std::size_t old_size = result.size();
        std::uint64_t power = 1;
        for (int e = 1; e <= exponent; ++e) {
            power *= prime;
            for (std::size_t i = 0; i < old_size; ++i) {
                result.push_back(static_cast<std::uint32_t>(result[i] * power));
            }
        }
    }
    std::sort(result.begin(), result.end());
    return result;
}

int omega(std::uint32_t value) {
    int total = 0;
    for (std::uint32_t p = 2; std::uint64_t(p) * p <= value; p = p == 2 ? 3 : p + 2) {
        while (value % p == 0) {
            value /= p;
            ++total;
        }
    }
    if (value > 1) ++total;
    return total;
}

struct State {
    Integer product;
    std::uint64_t exponent;
    std::uint32_t budget;
    std::vector<Wide> roots;
    bool saw_required;
};

class Search {
public:
    Search(Integer product, std::uint64_t exponent, std::uint32_t budget,
           std::int64_t phase, std::uint64_t least,
           std::unordered_set<Wide, WideHash> excluded, std::uint64_t state_limit, std::vector<Wide> start_roots)
        : initial_product_(std::move(product)), initial_exponent_(exponent),
          initial_budget_(budget), phase_(phase), least_(least),
          excluded_(std::move(excluded)), start_roots_(std::move(start_roots)), state_limit_(state_limit) {}

    std::pair<std::string, std::uint64_t> run() {
        if (initial_product_ <= (Integer(1) << initial_exponent_)) return {"GAP", 0};
        stack_.push_back({initial_product_, initial_exponent_, initial_budget_, start_roots_, false});
        while (!stack_.empty()) {
            State state = std::move(stack_.back());
            stack_.pop_back();
            if (++visited_ > state_limit_) return {"LIMIT", visited_};
            if (!(visited_ % 1000000)) std::cerr << "visited " << visited_ << " stack " << stack_.size() << " cost " << state.exponent << "\n";
            const Integer dyadic = Integer(1) << state.exponent;
            const Integer gap = state.product - dyadic;
            if (gap <= 0) throw std::logic_error("nonpositive prefix gap");
            if (gap == 1 && state.budget == 1 && state.exponent == phase_exponent(std::max(least_, state.exponent))
                && std::all_of(state.roots.begin(),state.roots.end(),[&](Wide q){
                    return q>Wide(2)*state.exponent && q%(Wide(phase_==-2?4:2)*state.exponent)==1;
                }) && (phase_==-2||could_be_prime(state.exponent))) {
                return {"HIT", visited_};
            }

            const std::uint64_t first = phase_exponent(std::max(least_, state.exponent + 1));
            const unsigned distance = static_cast<unsigned>(std::min<std::uint64_t>(32, first - state.exponent));
            const Integer required_num = (gap << distance) - 1;
            const Integer required_den = state.product << distance;

            const Integer quotient = dyadic / gap;
            if (mpz_sizeinbase(quotient.get_mpz_t(), 2) > horizon_bits) return {"LIMIT", visited_};
            Wide cutoff = to_wide(quotient);
            if (!state.roots.empty()) cutoff = std::max(cutoff, state.roots.back());
            else cutoff = std::max(cutoff, Wide(3));
            if (cutoff>=31 && !state.saw_required) continue;
            if (cutoff>=79 && std::binary_search(state.roots.begin(),state.roots.end(),Wide(5))) continue;
            if (state.budget==1 && (phase_==-2 || phase_==-4) &&
                std::none_of(state.roots.begin(),state.roots.end(),[&](Wide q) {
                    if(q%3!=2) return false;
                    if(phase_==-2) return q>(1u<<22)&&q%(1u<<22)==1;
                    if(q<2519 || (q%8!=1 && q%8!=3)) return false;
                    if(q>=100000000) return true;
                    auto p=static_cast<Word>(q);
                    auto d=(p-1)/2;
                    auto matches=[&](Word l){return l>=1259 && l%6==5 && modular_power(2,l,p)==p-1;};
                    for (Word l=2;l*l<=d;l+=(l==2?1:2)) {
                        if(d%l) continue;
                        if(matches(l)) return true;
                        while(d%l==0) d/=l;
                    }
                    return matches(d);
                })) continue;
            int power = bit_length(cutoff + 1);
            if (power > horizon_bits) return {"LIMIT", visited_};

            if (tail_below_required(state, cutoff, power - 1, required_num, required_den, true)) {
                continue;
            }
            if (smart_below_required(state, cutoff, required_num, required_den)) continue;
            while (!tail_below_required(state, cutoff, power, required_num, required_den, false)) {
                if (++power > horizon_bits) return {"LIMIT", visited_};
            }
            Wide horizon = (Wide(1) << power) - 2;
            if (horizon > cutoff + 16) {
                Wide lo=cutoff;
                for (int i=0;i<2;++i) {
                    Wide mid=(lo+horizon)/2;
                    if (smart_below_required(state,mid,required_num,required_den)) horizon=mid;
                    else lo=mid;
                }
            }
            std::vector<Wide> children;
            children.reserve(state.roots.size());
            visit_children(state, gap, cutoff, horizon, 0, 1, children);
        }
        return {"GAP", visited_};
    }

private:
    std::uint64_t phase_exponent(std::uint64_t lower) const {
        if (phase_ == -2) return std::bit_ceil(lower);
        if (phase_ == -4) return lower+(5+6-lower%6)%6;
        if (phase_ == -5) return lower+(1+6-lower%6)%6;
        if (phase_ == -3) return lower | 1;
        if (phase_ < 0) return lower;
        if (phase_ == 0) return lower + (lower & 1);
        const auto phase = static_cast<std::uint64_t>(phase_);
        const std::uint64_t multiplier = (lower + phase - 1) / phase;
        return phase * (multiplier | 1ULL);
    }

    bool allowed(Wide value) const {
        if (excluded_.find(value)!=excluded_.end()) return false;
        if ((value+1)%5==0) {
            if ((value+1)%11==0) return false;
            if (value!=19 && value!=29 && value!=59 && value!=79) return false;
        }
        return true;
    }

    Word terminal_bound(int power, std::uint32_t budget) {
        const std::uint64_t key = (std::uint64_t(power) << 32) | budget;
        const auto found = terminal_cache_.find(key);
        if (found != terminal_cache_.end()) return found->second;
        const int end = std::max(power + 16, 31);
        if (power < 0 || end - power > precision) throw std::logic_error("terminal precision range");
        const Wide first = Wide(1) << power;
        const Wide stop = Wide(1) << end;
        const Wide numerator = Wide(1) << (power + precision + 1);
        Word result = Word(4 + 2 * omega(budget)) << (precision - (end - power));
        for (std::uint32_t odd32 : divisors(budget)) {
            const Wide odd = odd32;
            const Wide boundary = first - 1;
            const int cost = std::max(1, bit_length(boundary / odd));
            for (Wide successor = odd << cost; successor < stop; successor <<= 1) {
                const Wide value = successor - 1;
                if (allowed(value) && could_be_prime(value)) {
                    result += static_cast<Word>((numerator + successor - 1) / successor);
                }
            }
        }
        terminal_cache_.emplace(key, result);
        return result;
    }

    bool tail_below_required(const State& state, Wide cutoff, int power,
                             const Integer& required_num, const Integer& required_den,
                             bool exact_cutoff) {
        const Word tail = terminal_bound(power, state.budget);
        const Integer scale = Integer(1) << (power + precision);
        if (exact_cutoff) {
            const Integer boundary = to_integer(cutoff + 1);
            const Integer upper_num = 2 * state.roots.size() * scale + to_integer(tail) * boundary;
            return upper_num * required_den < required_num * scale * boundary;
        }
        const Word roots = static_cast<Word>(2 * state.roots.size()) << precision;
        return to_integer(Wide(roots) + tail) * required_den < required_num * scale;
    }

    bool smart_below_required(const State& state, Wide cutoff,
                             const Integer& required_num, const Integer& required_den) {
        const int power=bit_length(cutoff+1)-1;
        const Wide scale=Wide(1) << (power+precision);
        const Wide top=cutoff*4;
        const Wide numerator=2*scale;
        const auto ceil_divide=[](Wide a,Wide b) {return (a+b-1)/b;};
        const Word floor=static_cast<Word>(ceil_divide(numerator,top+1));
        std::vector<Word> prices(state.roots.size(),floor);
        std::vector<std::size_t> children;
        Word repeat_price=floor;
        auto assess = [&](Wide child_product) {
            for (std::uint32_t charge32 : divisors(state.budget)) {
                if (charge32==1 && children.empty()) continue;
                const int charge_count=omega(charge32);
                const Word units=children.size()+charge_count;
                if (child_product>(top+1)/(2*charge32)) break;
                const Wide odd=child_product*charge32;
                const int cost=std::max(1,bit_length((cutoff+1)/odd));
                for (Wide successor=odd << cost; successor<=top+1; successor<<=1) {
                    if (ceil_divide(numerator,successor*units)<=floor) break;
                    const Wide p=successor-1;
                    if (!allowed(p) || !could_be_prime(p)) continue;
                    const Wide parent=2*p-1;
                    const Word payment=static_cast<Word>(
                        allowed(parent)&&could_be_prime(parent)
                        ? ceil_divide(numerator,successor*units)
                        : ceil_divide(3*scale,2*successor*units));
                    for(auto i:children) prices[i]=std::max(prices[i],payment);
                    if (charge_count) repeat_price=std::max(repeat_price,payment);
                }
            }
        };
        auto visit = [&](auto&& recurse,std::size_t index,Wide product)->void {
            assess(product);
            for (std::size_t i=index;i<state.roots.size();++i) {
                const Wide r=state.roots[i];
                if (product>(top+1)/(2*r)) break;
                children.push_back(i);
                recurse(recurse,i+1,product*r);
                children.pop_back();
            }
        };
        visit(visit,0,1);
        Word total=terminal_bound(power,1)+omega(state.budget)*repeat_price;
        for(Word payment:prices) total+=payment;
        return to_integer(total)*required_den < required_num*to_integer(scale);
    }

    void visit_children(const State& state, const Integer& gap, Wide cutoff, Wide horizon,
                        std::size_t index, Wide child_product, std::vector<Wide>& children) {
        extend(state, gap, cutoff, horizon, child_product, children);
        const Wide maximum = (horizon + 1) / 2;
        for (std::size_t i = index; i < state.roots.size(); ++i) {
            const Wide root = state.roots[i];
            if (child_product > maximum / root) break;
            children.push_back(root);
            visit_children(state, gap, cutoff, horizon, i + 1, child_product * root, children);
            children.pop_back();
        }
    }

    void extend(const State& state, const Integer& gap, Wide cutoff, Wide horizon,
                Wide child_product, const std::vector<Wide>& children) {
        std::vector<Wide> other;
        other.reserve(state.roots.size() + 1);
        std::set_difference(state.roots.begin(), state.roots.end(), children.begin(), children.end(),
                            std::back_inserter(other));
        for (std::uint32_t charge32 : divisors(state.budget)) {
            const Wide odd = child_product * charge32;
            if (odd > (horizon + 1) / 2) break;
            int cost = std::max(1, bit_length((cutoff + 1) / odd));
            Wide successor = odd << cost;
            if (successor > horizon + 1) continue;
            const Integer divisor = to_integer(odd);
            Integer factor, remainder;
            mpz_tdiv_qr(factor.get_mpz_t(), remainder.get_mpz_t(), state.product.get_mpz_t(), divisor.get_mpz_t());
            if (remainder != 0) throw std::logic_error("state invariant lost divisibility");
            for (; successor <= horizon + 1; successor <<= 1, ++cost) {
                const Wide value = successor - 1;
                if (!allowed(value) || !could_be_prime(value)) continue;
                if ((gap << cost) <= factor) throw std::logic_error("cutoff admitted nonpositive gap");
                State next{(state.product << cost) - factor, state.exponent + cost,
                           static_cast<std::uint32_t>(state.budget / charge32), other,
                           state.saw_required || value==19 || value==23 || value==31};
                next.roots.push_back(value);
                stack_.push_back(std::move(next));
            }
        }
    }

    Integer initial_product_;
    std::uint64_t initial_exponent_;
    std::uint32_t initial_budget_;
    std::int64_t phase_;
    std::uint64_t least_;
    std::unordered_set<Wide, WideHash> excluded_;
    std::unordered_map<std::uint64_t, Word> terminal_cache_;
    std::vector<Wide> start_roots_;
    std::vector<State> stack_;
    std::uint64_t visited_ = 0;
    std::uint64_t state_limit_;
};

} // namespace

int main(int argc, char** argv) {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::string product_text;
    std::uint64_t exponent, least, omitted_count;
    std::int64_t phase;
    std::uint32_t budget;
    try {
        if (argc > 2) throw std::runtime_error("expected at most a state limit");
        const std::uint64_t state_limit = argc == 2 ? std::stoull(argv[1]) : default_state_limit;
        if (state_limit == 0) throw std::runtime_error("state limit must be positive");
        while (std::cin >> product_text >> exponent >> budget >> phase >> least >> omitted_count) {
            if (budget % 2 != 1 || (phase > 0 && !std::has_single_bit(static_cast<Word>(phase))) ||
                exponent > UINT32_MAX || phase > UINT32_MAX || phase < -5 || least > UINT32_MAX) {
                throw std::runtime_error("invalid budget, exponent or phase");
            }
            std::unordered_set<Wide, WideHash> excluded;
            for (std::uint64_t i = 0; i < omitted_count; ++i) {
                std::string value;
                if (!(std::cin >> value)) throw std::runtime_error("truncated omitted-prime list");
                excluded.insert(parse_wide(value));
            }
            std::uint64_t start_count;
            if (!(std::cin >> start_count)) throw std::runtime_error("missing start count");
            std::vector<Wide> start;
            for (std::uint64_t i=0;i<start_count;++i) {
                std::string value;
                if (!(std::cin >> value)) throw std::runtime_error("missing start prime");
                start.push_back(parse_wide(value));
            }
            Search search(Integer(product_text), exponent, budget, phase, least, std::move(excluded),
                          state_limit, std::move(start));
            const auto [status, visits] = search.run();
            // Flush each response so a long-lived Python driver can use this
            // as a request/response backend rather than only as a batch pipe.
            std::cout << status << ' ' << visits << std::endl;
        }
    } catch (const std::exception& failure) {
        std::cerr << "Input failed: " << failure.what() << '\n';
        return 2;
    }
}
