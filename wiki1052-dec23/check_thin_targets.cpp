// Adapted from ../erdos1052-research/ten/frontier-new/language71.cpp.
// Exact tile prefix counts. Round every entrywise ratio upwards to 1/scale.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <numeric>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using Wide = __uint128_t;
constexpr U scale = 1000000;

template<int c, int m>
U certificate(int steps) {
    std::array<std::vector<U>, 4> v;
    for (auto &row : v) {
        row.assign(m+1, 1);
        row[m] = 0;
    }
    std::vector<int> mark(m);
    for (int x=0; x<m; ++x) {
        int y = ((1<<c)*x + m - 1) % m;
        mark[x] = std::gcd(y,m)==1 ? y : m;
    }
    std::vector<U> next(m+1);
    std::array<U,4> ratios{};
    U best = std::numeric_limits<U>::max();
    int last = 0;
    std::array<U,4> saved{};
    for (int n=1; n<=steps; ++n) {
        const auto &previous = v[(n+3)%4], &shorter = v[(n+4-c)%4];
        auto &older = v[n%4];
        U mx = 0, cap = 0;
        for (int x=0; x<m; ++x) {
            // Previous maxima were checked below, so this sum fits in U.
            const U z = older[(16*x)%m] + shorter[mark[x]];
            next[x] = z;
            mx = std::max(mx,z);
            if (Wide(z)*scale > Wide(previous[x])*cap) {
                if (previous[x]==0) throw std::logic_error("zero denominator");
                const Wide bound = (Wide(z)*scale + previous[x]-1)/previous[x];
                if (bound > std::numeric_limits<U>::max())
                    throw std::overflow_error("ratio");
                cap = static_cast<U>(bound);
            }
        }
        if (mx > std::numeric_limits<U>::max()/2)
            throw std::overflow_error("next addition");
        next.swap(older);
        ratios[n%4] = cap;
        const U worst = *std::max_element(ratios.begin(),ratios.end());
        if (n>=4 && worst<best) {
            last=n;
            best=worst;
            for (int k=0;k<4;++k) saved[k]=ratios[(n-3+k)%4];
        }
        if (n%50==0 || n==steps)
            std::cout << "class=" << c << " modulus=" << m << " n=" << n
                      << " max=" << mx << " best=" << best << std::endl;
    }
    std::cout << "class=" << c << " window=" << last-3 << ".." << last << " caps";
    for (U a:saved) std::cout << " " << a;
    std::cout << " denominator=" << scale << std::endl;
    return best;
}

int main() {
    U first=certificate<1,7*11*13*17*19*23>(240);
    U third=certificate<3,7*11*13*17>(240);
    U top=std::max(first,third);
    if (top*60>=71*scale || Wide(top)*top*top*top>=2*Wide(scale)*scale*scale*scale)
        throw std::logic_error("insufficient bound");
    std::cout << "joint=" << top << "/" << scale << " < 71/60, fourth power < 2\n";
}
