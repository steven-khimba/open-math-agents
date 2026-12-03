#include <gmpxx.h>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <set>
#include <sstream>
#include <stdexcept>
#include <vector>

using Integer = mpz_class;

struct Search {
    unsigned long q;
    std::uint64_t cap;
    std::uint64_t nodes = 0;
    std::set<unsigned long> exponents;
    bool use_paths = true;
    std::map<unsigned long, Integer> packet_hits;
    Integer all_packets = 1;
    Integer blocked_packets = 0;

    void read_packet_prefixes(const char* path) {
        std::ifstream input(path);
        if (!input) throw std::runtime_error("cannot read packet prefixes");
        Integer bit = 1;
        std::string line;
        while (std::getline(input, line)) {
            std::istringstream row(line);
            unsigned long prime;
            while (row >> prime) packet_hits[prime] |= bit;
            if (!row.eof()) throw std::runtime_error("invalid packet prefix");
            bit <<= 1;
        }
        all_packets = bit - 1;
    }

    Integer with_prime(const Integer& prime) const {
        if (packet_hits.empty() || !prime.fits_ulong_p()) return blocked_packets;
        const auto found = packet_hits.find(prime.get_ui());
        if (found == packet_hits.end()) return blocked_packets;
        return blocked_packets | found->second;
    }

    static unsigned long charge_sum(unsigned long a, unsigned long b) {
        if (a > std::numeric_limits<unsigned long>::max() - b)
            throw std::runtime_error("exponent overflow");
        return a + b;
    }

    bool eligible(const Integer& prime, const Integer& last) const {
        return prime > last && prime != q && mpz_fdiv_ui(prime.get_mpz_t(), 3) == 1 &&
               mpz_fdiv_ui(prime.get_mpz_t(), 5) != 4 &&
               mpz_probab_prime_p(prime.get_mpz_t(), 10) != 0;
    }

    bool as_prime_power(Integer value, unsigned long& j) const {
        if (value <= 0) return false;
        j = 0;
        while (mpz_divisible_ui_p(value.get_mpz_t(), q)) {
            value /= q;
            ++j;
        }
        return value == 1;
    }

    void evaluate_two(const Integer& last, const Integer& difference,
                      unsigned long exponent, const Integer& d1,
                      const Integer& d2, const Integer& retained) {
        auto check = [&](const Integer& x, const Integer& y, bool uses_first) {
            unsigned long i, j;
            if (!as_prime_power(x, i) || !as_prime_power(y, j) ||
                charge_sum(charge_sum(exponent, i), j) % 2 != 0) return;
            const Integer first = 2*d1*x-1;
            if (!eligible(first, last)) return;
            const Integer before = blocked_packets;
            blocked_packets = with_prime(first);
            Integer second = 2*d2*y;
            if (uses_first) second *= first;
            --second;
            if (blocked_packets != all_packets && eligible(second, first) &&
                with_prime(second) != all_packets)
                exponents.insert(charge_sum(charge_sum(exponent, i), j));
            blocked_packets = before;
        };

        // If the second vertex uses the first, q^j divides 2R+1.
        const Integer constant = 2 * retained + 1;
        const Integer after_second = 4 * retained * d2;
        for (Integer y = 1; mpz_divisible_p(constant.get_mpz_t(), y.get_mpz_t()); y *= q) {
            const Integer target = after_second + constant/y;
            if (mpz_divisible_p(target.get_mpz_t(), difference.get_mpz_t()))
                check(target/difference, y, true);
        }

        // If neither new vertex has a supplier, min(i,j) is bounded
        // by the q-valuation of 2R-1.
        const Integer offset = 2*retained-1;
        const Integer c1 = 4*retained*d1;
        const Integer c2 = 4*retained*d2;
        for (Integer small = 1; mpz_divisible_p(offset.get_mpz_t(), small.get_mpz_t()); small *= q) {
            const Integer den1 = difference*small-c2;
            const Integer num1 = c1*small-offset;
            if (den1 != 0 && mpz_divisible_p(num1.get_mpz_t(), den1.get_mpz_t()))
                check(small, num1/den1, false);
            const Integer den2 = difference*small-c1;
            const Integer num2 = c2*small-offset;
            if (den2 != 0 && mpz_divisible_p(num2.get_mpz_t(), den2.get_mpz_t()))
                check(num2/den2, small, false);
        }
    }

    void split_two(const Integer& last, const std::vector<Integer>& open,
                   const Integer& difference, unsigned long exponent,
                   size_t index, const Integer& d1, const Integer& d2,
                   const Integer& retained) {
        if (index == open.size()) {
            evaluate_two(last, difference, exponent, d1, d2, retained);
            return;
        }
        const Integer& p = open[index];
        split_two(last, open, difference, exponent, index+1, d1*p, d2, retained);
        split_two(last, open, difference, exponent, index+1, d1, d2*p, retained);
        split_two(last, open, difference, exponent, index+1, d1, d2, retained*p);
    }

    void visit(const Integer& last, const std::vector<Integer>& open,
               const Integer& product_open, const Integer& power_q,
               unsigned long remaining, unsigned long exponent) {
        ++nodes;
        if (nodes > cap) throw std::runtime_error("node cap");
        if (nodes % 1000000 == 0) std::cerr << "nodes=" << nodes << '\n';
        const Integer scaled = product_open << (remaining + 1);
        const Integer difference = scaled - power_q;
        if (difference <= 0) return;
        Integer largest = ((remaining + 1) * scaled) / difference;
        if (largest <= last) return;
        if (use_paths) {
            unsigned long leaf_types = 0;
            for (Integer power = 1; power <= largest; power *= q) ++leaf_types;
            const unsigned long coefficient = 6 * open.size() + 8 * leaf_types + 9;
            const Integer path_cap = 1 + coefficient * scaled / (3 * difference);
            if (path_cap < largest) largest = path_cap;
            if (largest <= last) return;
        }
        if (remaining == 2 && open.size() <= 7)
            split_two(last, open, difference, exponent, 0, 1, 1, 1);
        std::vector<Integer> unconsumed;
        enumerate(last, open, product_open, power_q, remaining, exponent,
                  difference, largest, 0, 1, unconsumed);
    }

    void enumerate(const Integer& last, const std::vector<Integer>& open,
                   const Integer& product_open, const Integer& power_q,
                   unsigned long remaining, unsigned long exponent,
                   const Integer& difference, const Integer& largest,
                   size_t index, const Integer& divisor, std::vector<Integer>& unconsumed) {
        if (index < open.size()) {
            const Integer with_child = divisor * open[index];
            if (2 * with_child - 1 <= largest)
                enumerate(last, open, product_open, power_q, remaining, exponent,
                          difference, largest, index + 1, with_child, unconsumed);
            unconsumed.push_back(open[index]);
            enumerate(last, open, product_open, power_q, remaining, exponent,
                      difference, largest, index + 1, divisor, unconsumed);
            unconsumed.pop_back();
            return;
        }
        const Integer retained = product_open / divisor;
        const Integer terminal = 2 * retained + 1;
        if (mpz_divisible_p(terminal.get_mpz_t(), difference.get_mpz_t())) {
            const Integer paid = terminal / difference;
            Integer remainder = paid;
            unsigned long j = 0;
            while (mpz_divisible_ui_p(remainder.get_mpz_t(), q)) {
                remainder /= q;
                ++j;
            }
            if (remainder == 1 && charge_sum(exponent, j) % 2 == 0) {
                const Integer prime = ((paid * divisor) << remaining) - 1;
                if (eligible(prime, last) && with_prime(prime) != all_packets)
                    exponents.insert(charge_sum(exponent, j));
            }
        }
        if (remaining <= 1 || (remaining == 2 && open.size() <= 7)) return;
        Integer odd = divisor;
        Integer paid = 1;
        for (unsigned long j = 0; 2 * odd - 1 <= largest; ++j, odd *= q, paid *= q) {
            const unsigned long new_exponent = charge_sum(exponent, j);
            Integer plus_one = 2 * odd;
            for (unsigned long b = 1; b < remaining && plus_one - 1 <= largest;
                 ++b, plus_one <<= 1) {
                const Integer prime = plus_one - 1;
                if (!eligible(prime, last)) continue;
                const Integer before = blocked_packets;
                blocked_packets = with_prime(prime);
                if (blocked_packets == all_packets) {
                    blocked_packets = before;
                    continue;
                }
                unconsumed.push_back(prime);
                visit(prime, unconsumed, retained * prime, power_q * paid,
                      remaining - b, new_exponent);
                unconsumed.pop_back();
                blocked_packets = before;
            }
        }
    }

    bool run(unsigned long w) {
        if (blocked_packets == all_packets) return true;
        Integer q_to_w;
        mpz_ui_pow_ui(q_to_w.get_mpz_t(), q, w);
        const unsigned long budget = mpz_sizeinbase(q_to_w.get_mpz_t(), 2) - 1;
        if ((Integer(1) << (budget + 3)) >= 5 * q_to_w)
            return false;
        visit(2, {}, 1, q_to_w, budget, w);
        return true;
    }
};

int main(int argc, char** argv) {
    if (argc < 3) return 2;
    const unsigned long q = std::strtoul(argv[1], nullptr, 10);
    const unsigned long w = std::strtoul(argv[2], nullptr, 10);
    const std::uint64_t cap = argc > 3 ? std::strtoull(argv[3], nullptr, 10) : 50000000;
    const bool paths = argc <= 4 || std::strtoul(argv[4], nullptr, 10);
    if (q < 7 || q > 257 || w == 0 || w > 10000) return 2;
    Search search{q, cap, 0, {}, paths};
    try {
        if (argc > 5) search.read_packet_prefixes(argv[5]);
        if (!search.run(w)) {
            std::cout << "outside gain interval\n";
            return 0;
        }
    } catch (const std::runtime_error& error) {
        std::cout << "incomplete: " << error.what() << ", nodes=" << search.nodes << '\n';
        return 2;
    }
    std::cout << "q=" << q << " w=" << w << " nodes=" << search.nodes << " e=";
    for (unsigned long e : search.exponents) std::cout << e << ',';
    std::cout << '\n';
    return search.exponents.empty() ? 0 : 1;
}
