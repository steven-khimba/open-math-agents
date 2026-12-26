#include <array>
#include <iostream>
#include <vector>

using namespace std;

vector<int> groups[8];
int membership[1 << 18];
int all_groups;
long long visits;
long long solutions;

// Every covering space must contain a vector from the first unmet group.
// Branching on that choice increases dimension by one each time.
template <int R>
void search(array<int, R> span, int first, int hit) {
    ++visits;
    if (hit == all_groups) {
        ++solutions;
        return;
    }
    if constexpr (R == 16) {
        return;
    } else {
        while (hit & (1 << first)) {
            ++first;
        }
        for (int vector : groups[first]) {
            array<int, 2 * R> expanded;
            int expanded_hit = hit;
            for (int i = 0; i < R; ++i) {
                expanded[i] = span[i];
                expanded[i + R] = span[i] ^ vector;
                expanded_hit |= membership[expanded[i + R]];
            }
            search<2 * R>(expanded, first + 1, expanded_hit);
        }
    }
}

int main() {
    for (int i = 0; i < 8; ++i) {
        int count;
        if (!(cin >> count) || count <= 0) return 1;
        all_groups |= 1 << i;
        while (count--) {
            int value;
            if (!(cin >> value) || value < 0 || value >= (1 << 18)) return 1;
            groups[i].push_back(value);
            membership[value] |= 1 << i;
        }
    }
    search<1>({0}, 0, membership[0]);
    cout << visits << " " << solutions << endl;
}
