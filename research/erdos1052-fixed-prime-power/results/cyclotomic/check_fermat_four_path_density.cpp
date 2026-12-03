#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>

namespace {

constexpr std::array<int, 7> moduli{5, 7, 11, 13, 17, 19, 23};
constexpr int largest_gap = 61;
constexpr int contraction_steps = 76;
constexpr std::uint64_t scale = 1'000'000'000;
using Wide = unsigned __int128;

struct Edge {
    std::uint32_t target;
    std::uint32_t weight;
};

std::array<std::uint64_t, largest_gap + 3> upper_gap_weights() {
    std::array<std::uint64_t, largest_gap + 3> weights{};
    weights[0] = scale;
    for (int gap = 1; gap <= largest_gap + 2; ++gap) {
        weights[gap] = (16 * weights[gap - 1] + 18) / 19;
    }
    return weights;
}

}  // namespace

int main() {
    const auto weights = upper_gap_weights();
    const auto tail_weight = (361 * weights[largest_gap + 2] + 104) / 105;

    std::array<int, moduli.size()> place{};
    int state_count = 1;
    for (std::size_t j = 0; j < moduli.size(); ++j) {
        place[j] = state_count;
        state_count *= moduli[j] - 2;
    }

    // Encode each residue tuple by a mixed-radix state number. For each
    // gap and coordinate, store the new coordinate's contribution to it.
    std::array<std::array<std::array<int, 23>, moduli.size()>, largest_gap + 1>
        coordinate_transition{};
    for (std::size_t j = 0; j < moduli.size(); ++j) {
        const int prime = moduli[j];
        const int inverse_two = (prime + 1) / 2;
        const int inverse_four = inverse_two * inverse_two % prime;
        int inverse_power = inverse_two;
        for (int gap = 1; gap <= largest_gap; gap += 2) {
            for (int residue = 1; residue <= prime - 2; ++residue) {
                const int next = (residue + 1) * inverse_power % prime;
                coordinate_transition[gap][j][residue] =
                    (next == 0 || next == prime - 1) ? -1 : (next - 1) * place[j];
            }
            inverse_power = inverse_power * inverse_four % prime;
        }
    }

    std::vector<std::uint32_t> offsets(state_count + 1);
    std::vector<Edge> edges;
    edges.reserve(static_cast<std::size_t>(state_count) * 12);
    for (int state = 0; state < state_count; ++state) {
        std::array<int, moduli.size()> residues{};
        for (std::size_t j = 0; j < moduli.size(); ++j) {
            residues[j] = (state / place[j]) % (moduli[j] - 2) + 1;
        }
        offsets[state] = static_cast<std::uint32_t>(edges.size());
        for (int gap = 1; gap <= largest_gap; gap += 2) {
            int target = 0;
            for (std::size_t j = 0; j < moduli.size(); ++j) {
                const int part = coordinate_transition[gap][j][residues[j]];
                if (part < 0) {
                    target = -1;
                    break;
                }
                target += part;
            }
            if (target >= 0) {
                edges.push_back({static_cast<std::uint32_t>(target),
                                 static_cast<std::uint32_t>(weights[gap])});
            }
        }
    }
    offsets.back() = static_cast<std::uint32_t>(edges.size());

    // Dominate B^k(1) from above, scaled by scale. The contributions of
    // omitted gaps are at most tail_weight times the old vector maximum.
    std::vector<std::uint64_t> values(state_count, scale);
    std::vector<std::uint64_t> next(state_count);
    std::uint64_t maximum = scale;
    std::uint64_t block_sum = scale;
    for (int step = 1; step <= contraction_steps; ++step) {
        const Wide tail = static_cast<Wide>(tail_weight) * maximum;
        std::uint64_t next_maximum = 0;
        for (int state = 0; state < state_count; ++state) {
            Wide weighted_sum = tail;
            for (auto i = offsets[state]; i < offsets[state + 1]; ++i) {
                weighted_sum += static_cast<Wide>(edges[i].weight) * values[edges[i].target];
            }
            next[state] = static_cast<std::uint64_t>((weighted_sum + scale - 1) / scale);
            next_maximum = std::max(next_maximum, next[state]);
        }

        if (next_maximum < scale) {
            std::cout << "states=" << state_count << " edges=" << edges.size()
                      << " steps=" << step << " contraction_numerator=" << next_maximum
                      << " block_sum_numerator=" << block_sum << " scale=" << scale
                      << '\n';
            return 0;
        }
        block_sum += next_maximum;
        maximum = next_maximum;
        values.swap(next);
    }

    std::cerr << "No strict contraction through the selected number of steps\n";
    return 1;
}
