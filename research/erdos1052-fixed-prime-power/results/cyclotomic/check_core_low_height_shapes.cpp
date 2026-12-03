#include <gmpxx.h>

#include <algorithm>
#include <array>
#include <iostream>
#include <string>
#include <vector>

using Integer = mpz_class;
using Index = unsigned long;

static bool ordinary_candidate(const Integer& prime, Index core) {
    constexpr std::array<Index, 22> wheel{
        7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
        53, 59, 61, 67, 71, 73, 79, 83, 89, 97
    };
    if (prime <= 5 || prime == core || mpz_fdiv_ui(prime.get_mpz_t(), 3) != 1
        || mpz_fdiv_ui(prime.get_mpz_t(), 5) == 4) {
        return false;
    }
    for (Index divisor : wheel) {
        if (prime != divisor && mpz_divisible_ui_p(prime.get_mpz_t(), divisor)) {
            return false;
        }
    }
    return true;
}

static bool prime_exponent(Index exponent) {
    if (exponent < 2) {
        return false;
    }
    for (Index divisor = 2; divisor * divisor <= exponent; ++divisor) {
        if (exponent % divisor == 0) {
            return false;
        }
    }
    return true;
}

struct Arm {
    Integer root;
    Index charge;
};

struct Search {
    Index core;
    Index height;
    Index marker;
    Index latest_event_depth;
    Index charge_budget;
    Integer seed;
    std::vector<Integer> powers;
    std::vector<Arm> arms;
    Index examined = 0;
    Index divisors = 0;
    Index surviving = 0;
    Index deepest_arm = 0;

    void check_event(const Integer& odd_shift_part, const char* shape) {
        if (odd_shift_part <= 1) {
            return;
        }
        const Integer difference = odd_shift_part - 1;
        const Index valuation = mpz_scan1(difference.get_mpz_t(), 0);
        const Index first_depth = height > valuation ? height - valuation : 0;
        for (Index depth = first_depth; depth <= latest_event_depth; ++depth) {
            const Integer root = (difference << (depth + 1)) + 1;
            if (root > seed) {
                break;
            }
            if (mpz_fdiv_ui(root.get_mpz_t(), marker) == 1) {
                continue;
            }
            ++examined;
            if (!mpz_divisible_p(seed.get_mpz_t(), root.get_mpz_t())) {
                continue;
            }
            ++divisors;
            Integer vertex = 2 * odd_shift_part - 1;
            bool possible = true;
            for (Index step = 0; step <= depth; ++step) {
                if (!ordinary_candidate(vertex, core)) {
                    possible = false;
                    break;
                }
                vertex = 2 * vertex - 1;
            }
            if (possible) {
                ++surviving;
                std::cout << "candidate divisor " << shape << ' ' << depth << ' ' << root << '\n';
            }
        }
    }

    void build_arms() {
        mpz_ui_pow_ui(seed.get_mpz_t(), core, 1UL << height);
        seed = (seed + 1) / 2;
        const Index width = mpz_sizeinbase(seed.get_mpz_t(), 2);
        powers.push_back(1);
        for (Index charge = 1; charge <= charge_budget; ++charge) {
            powers.push_back(powers.back() * core);
        }
        for (Index charge = 0; charge <= charge_budget; ++charge) {
            for (Index exponent = 1; exponent <= width; ++exponent) {
                if ((exponent + charge) % 2 == 0 || (charge == 0 && !prime_exponent(exponent))) {
                    continue;
                }
                Integer vertex = (powers[charge] << exponent) - 1;
                if (vertex > seed) {
                    break;
                }
                for (Index depth = 0; vertex <= seed && ordinary_candidate(vertex, core); ++depth) {
                    arms.push_back({vertex, charge});
                    deepest_arm = std::max(deepest_arm, depth);
                    vertex = 2 * vertex - 1;
                }
            }
        }
    }

    void check_forks() {
        for (Index i = 0; i < arms.size(); ++i) {
            for (Index j = i + 1; j < arms.size(); ++j) {
                const auto& left = arms[i];
                const auto& right = arms[j];
                if (left.charge + right.charge <= charge_budget && left.root != right.root) {
                    check_event(left.root * right.root, "neutral binary fork");
                }
            }
        }
    }

    void check_charged() {
        for (Index charge = 2; charge <= charge_budget; charge += 2) {
            check_event(powers[charge], "charged terminal");
            for (const auto& arm : arms) {
                if (charge + arm.charge <= charge_budget) {
                    check_event(powers[charge] * arm.root, "charged unary shift");
                }
            }
        }
    }
};

int main(int argc, char** argv) {
    if (argc != 7) {
        return 2;
    }
    Search search{std::stoul(argv[1]), std::stoul(argv[2]), std::stoul(argv[3]),
                  std::stoul(argv[4]), std::stoul(argv[5])};
    const std::string mode = argv[6];
    search.build_arms();
    if (mode == "fork") {
        search.check_forks();
    } else if (mode == "charged") {
        search.check_charged();
    } else {
        return 2;
    }
    std::cout << search.core << ' ' << search.height << ' ' << mode
              << " deepest arm " << search.deepest_arm << " budget " << search.charge_budget
              << " arm pool " << search.arms.size() << " checked " << search.examined
              << " divisors " << search.divisors << " surviving " << search.surviving << '\n';
    return search.surviving != 0;
}
