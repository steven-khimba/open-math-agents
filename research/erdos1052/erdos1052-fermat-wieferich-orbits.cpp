#include <algorithm>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    for (std::uint32_t core : {3511, 1093 * 3511}) {
        for (std::uint32_t d = core; d <= 27 * core; d *= 3) {
            std::vector<bool> seen((d + 1) / 2);
            int cycle_count = 0;
            int all_odd = 0;
            int max_period = 0;
            for (std::uint32_t start = 1; start < d; start += 2) {
                if (seen[start / 2] || std::gcd(start, d) != 1) {
                    continue;
                }
                auto numerator = start;
                bool even_cost = false;
                int period = 0;
                do {
                    if (seen[numerator / 2]) {
                        return 2;
                    }
                    seen[numerator / 2] = true;
                    const unsigned cost = std::countr_zero(numerator + d);
                    even_cost |= cost % 2 == 0;
                    ++period;
                    numerator = (numerator + d) >> cost;
                } while (numerator != start);
                ++cycle_count;
                all_odd += !even_cost;
                max_period = std::max(max_period, period);
            }
            std::cout << d << ": cycles=" << cycle_count << ", all-odd=" << all_odd
                      << ", max-period=" << max_period << '\n';
            if (all_odd) {
                return 1;
            }
        }
    }
}
