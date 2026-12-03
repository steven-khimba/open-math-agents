#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

// For integer slope a, a state is I = a*n + c, with n reduced modulo
// the prime screen modulus and c = floor(a * fractional_part).
// Doubling maps I to 2*I or 2*I+1 modulo the number of states.
class RatioGraph {
public:
    RatioGraph(std::uint32_t slope, std::uint32_t screen_modulus)
        : a(slope), modulus(screen_modulus), size(slope * modulus), state(size, 0) {}

    void add(std::uint32_t index) {
        const auto n = index / a;
        const auto scaled = index;
        if (allowed(n) && allowed(scaled)) state[index] = 1;
    }

    std::vector<std::uint32_t> branching_states() {
        std::vector<std::uint32_t> postorder;
        std::vector<std::pair<std::uint32_t, std::uint8_t>> stack;
        for (std::uint32_t root = 0; root < size; ++root) {
            if (state[root] != 1) continue;
            state[root] = 2;
            stack.emplace_back(root, 0);
            while (!stack.empty()) {
                auto &entry = stack.back();
                const auto vertex = entry.first;
                if (entry.second == 2) {
                    postorder.push_back(vertex);
                    stack.pop_back();
                    continue;
                }
                const auto next = successor(vertex, entry.second++);
                if (state[next] == 1) {
                    state[next] = 2;
                    stack.emplace_back(next, 0);
                }
            }
        }

        std::vector<std::uint32_t> branches;
        std::vector<std::uint32_t> component;
        std::vector<std::uint32_t> pending;
        for (auto it = postorder.rbegin(); it != postorder.rend(); ++it) {
            if (state[*it] != 2) continue;
            state[*it] = 3;
            pending.push_back(*it);
            component.clear();
            while (!pending.empty()) {
                const auto vertex = pending.back();
                pending.pop_back();
                component.push_back(vertex);
                const auto preimage = vertex / 2;
                for (auto previous : {preimage, preimage + size / 2}) {
                    if (state[previous] == 2) {
                        state[previous] = 3;
                        pending.push_back(previous);
                    }
                }
            }
            // Only the current component has flag 3. Other completed
            // components are changed to flag 4 before the next iteration.
            const bool branches_here = std::any_of(component.begin(), component.end(),
                [&](std::uint32_t vertex) {
                    return state[successor(vertex, 0)] == 3 &&
                           state[successor(vertex, 1)] == 3;
                });
            if (branches_here) {
                branches.insert(branches.end(), component.begin(), component.end());
            }
            for (auto vertex : component) state[vertex] = 4;
        }
        return branches;
    }

private:
    bool allowed(std::uint32_t prefix) const {
        if (prefix % 2 != 0) return true;
        if (prefix % 3 != 0) return false;
        if (modulus % 5 == 0 && (prefix + 1) % 5 == 0) return false;
        return modulus % 7 != 0 || (prefix + 1) % 7 != 0;
    }

    std::uint32_t successor(std::uint32_t vertex, std::uint32_t digit) const {
        const auto next = 2 * vertex + digit;
        return next < size ? next : next - size;
    }

    const std::uint32_t a;
    const std::uint32_t modulus;
    const std::uint32_t size;
    std::vector<std::uint8_t> state;
};

int main(int argc, char **argv) {
    unsigned cap = argc > 1 ? std::stoul(argv[1]) : 13;
    if (cap > 14 || cap == 0) throw std::invalid_argument("exponents must be within 1..14");
    std::uint32_t a = 1;
    bool all_closed = true;
    std::cout << "j slope mod3_branch_states mod3_5_branch_states mod3_5_7_branch_states\n";
    for (unsigned j = 1; j <= cap; ++j) {
        a *= 3;
        std::vector<std::uint32_t> base_branches;
        {
            RatioGraph base(a, 6);
            for (std::uint32_t index = 0; index < 6 * a; ++index) base.add(index);
            base_branches = base.branching_states();
        }
        std::vector<std::uint32_t> refined_branches;
        if (!base_branches.empty()) {
            RatioGraph refined(a, 30);
            for (auto index : base_branches) {
                for (unsigned residue = 0; residue < 5; ++residue) {
                    refined.add(index + residue * 6 * a);
                }
            }
            refined_branches = refined.branching_states();
        }
        std::size_t final_size = 0;
        if (!refined_branches.empty()) {
            RatioGraph refined(a, 210);
            for (auto index : refined_branches) {
                for (unsigned residue = 0; residue < 7; ++residue) {
                    refined.add(index + residue * 30 * a);
                }
            }
            final_size = refined.branching_states().size();
        }
        if (final_size != 0) all_closed = false;
        std::cout << j << ' ' << a << ' ' << base_branches.size() << ' '
                  << refined_branches.size() << ' ' << final_size << std::endl;
    }
    return all_closed ? 0 : 1;
}
