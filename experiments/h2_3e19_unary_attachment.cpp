// Exact residue relaxation of uncharged unary continuations, with small children.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>

using Wide = unsigned __int128;
using Mask = std::uint32_t;

struct Row {
    unsigned dyadic_cost;
    Mask small_children;
    bool leaf;
};

struct State {
    Wide denominator;
    Wide numerator;
    Wide free_product;

    bool operator==(const State& other) const {
        return denominator == other.denominator && numerator == other.numerator &&
               free_product == other.free_product;
    }
};

struct StateHash {
    std::size_t operator()(const State& key) const {
        std::uint64_t hash = 0xcbf29ce484222325ULL;
        for (auto value : {key.denominator, key.numerator, key.free_product}) {
            hash = (hash ^ static_cast<std::uint64_t>(value)) * 0x100000001b3ULL;
            hash = (hash ^ static_cast<std::uint64_t>(value >> 64)) * 0x100000001b3ULL;
        }
        return hash;
    }
};

using FailedStates = std::unordered_map<State, unsigned, StateHash>;

static unsigned valuation(Wide positive) {
    assert(positive != 0);
    const auto low = static_cast<std::uint64_t>(positive);
    return low ? __builtin_ctzll(low)
               : 64 + __builtin_ctzll(static_cast<std::uint64_t>(positive >> 64));
}

class Forest {
    const std::vector<Wide>& products;
    Mask negative_endpoints;
    std::vector<Row>& witness;
    std::uint64_t& visits;
    FailedStates& failed;

public:
    Forest(const std::vector<Wide>& products, Mask negative_endpoints,
           std::vector<Row>& witness,
           std::uint64_t& visits, FailedStates& failed)
        : products(products), negative_endpoints(negative_endpoints),
          witness(witness), visits(visits), failed(failed) {}

    // A positive return gives sufficient precision for an exclusion.
    // Zero retains the branch at the available precision.
    unsigned required_bits(Wide denominator, Wide numerator, Mask free, unsigned bits) {
        ++visits;
        assert(numerator < denominator);
        const Wide sum = numerator + denominator;
        const auto cost = valuation(sum);
        if (cost >= bits) {
            return 0;
        }
        const bool needs_negative = cost % 2 == 0;
        const Mask free_negative = free & negative_endpoints;
        if (needs_negative && free_negative == 0) {
            return cost + 1;
        }
        const State state{denominator, numerator, products[free]};
        const auto previous = failed.find(state);
        if (previous != failed.end() && previous->second <= bits) {
            return previous->second;
        }
        const Wide next_numerator = sum >> cost;
        const unsigned next_bits = bits - cost;
        unsigned required = cost + 1;
        // Every continued large vertex is 1 mod 3. Thus its successor
        // has residue 2, and the sole large child also has residue 1.
        for (Mask chosen = free;; chosen = (chosen - 1) & free) {
            if (static_cast<bool>(__builtin_parity(chosen & free_negative)) == needs_negative) {
                const Wide attached = products[chosen];
                const Wide next_denominator = denominator * attached;
                assert(next_denominator < (Wide(1) << 90));
                const unsigned leaf_bits = valuation(next_denominator - next_numerator) + 1;
                if (leaf_bits > next_bits) {
                    witness.push_back({cost, chosen, true});
                    return 0;
                }
                const unsigned child_bits = required_bits(
                    next_denominator, next_numerator, free ^ chosen, next_bits);
                if (child_bits == 0) {
                    witness.push_back({cost, chosen, false});
                    return 0;
                }
                required = std::max(required, cost + std::max(leaf_bits, child_bits));
            }
            if (chosen == 0) {
                break;
            }
        }
        // Extra known bits only narrow the possible terminal residues
        // and give at least as much precision to each continued row.
        if (failed.size() < 500000) {
            const auto [entry, inserted] = failed.try_emplace(state, required);
            if (!inserted) {
                entry->second = std::min(entry->second, required);
            }
        }
        return required;
    }
};

static void print_subset(const std::vector<unsigned>& endpoints, Mask mask) {
    for (unsigned i = 0; i < endpoints.size(); ++i) {
        if (mask & (Mask(1) << i)) {
            std::cout << ' ' << endpoints[i];
        }
    }
}

int main() {
    unsigned height;
    std::size_t state_count;
    if (!(std::cin >> height >> state_count)) {
        return 2;
    }
    std::uint64_t visits = 0;
    std::uint64_t roots = 0;
    unsigned max_required = 0;
    FailedStates failed;
    for (std::size_t state = 0; state < state_count; ++state) {
        unsigned charge, count;
        if (!(std::cin >> charge >> count) || count > 20) {
            return 2;
        }
        std::vector<unsigned> endpoints(count);
        for (auto& prime : endpoints) {
            if (!(std::cin >> prime) || prime < 5 || prime > 4095) {
                return 2;
            }
        }
        std::vector<Wide> products{1};
        for (auto prime : endpoints) {
            const auto before = products.size();
            for (std::size_t i = 0; i < before; ++i) {
                assert(products[i] < (Wide(1) << 110));
                products.push_back(products[i] * prime);
            }
        }
        const Mask all = (Mask(1) << count) - 1;
        Mask negative_endpoints = 0;
        for (unsigned index = 0; index < count; ++index) {
            if (endpoints[index] % 3 == 2) {
                negative_endpoints |= Mask(1) << index;
            }
        }
        std::vector<Row> witness;
        Forest search(products, negative_endpoints, witness, visits, failed);
        for (Mask root = 0; root <= all; ++root) {
            unsigned three_power = 3;
            for (unsigned payment = 1; payment <= std::min(charge, 3U);
                 ++payment, three_power *= 3) {
                ++roots;
                const Wide denominator = three_power * products[root];
                assert(denominator < (Wide(1) << 90));
                const unsigned required = search.required_bits(
                    denominator, 1, all ^ root, height + 1);
                if (required == 0) {
                    std::cout << "Unresolved state " << state << ", root payment "
                              << payment << ", initial small children:";
                    print_subset(endpoints, root);
                    std::cout << '\n';
                    for (auto it = witness.rbegin(); it != witness.rend(); ++it) {
                        std::cout << "dyadic cost " << it->dyadic_cost
                                  << (it->leaf ? ", leaf inputs:" : ", attachments:");
                        print_subset(endpoints, it->small_children);
                        std::cout << '\n';
                    }
                    std::cout << roots << " root inputs and " << visits << " visits.\n";
                    return 0;
                }
                max_required = std::max(max_required, required);
            }
        }
        if ((state + 1) % 10000 == 0) {
            std::cerr << state + 1 << '/' << state_count << " support states, "
                      << visits << " visits.\n";
        }
    }
    std::cout << roots << " root inputs and " << visits
              << " visits, zero unresolved.\n";
    std::cout << "At most " << max_required << " bits needed for these exclusions.\n";
}
