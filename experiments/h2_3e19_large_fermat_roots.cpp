// Native replay of the negative Fermat factor screen for cutoffs below 2^63.
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>

int main(int argc, char **argv) {
    if (argc != 3) {
        std::cerr << "Usage: " << argv[0] << " MIN_HEIGHT CUTOFF_POWER\n";
        return 2;
    }
    char *height_end;
    char *power_end;
    const long min_height = std::strtol(argv[1], &height_end, 10);
    const long power = std::strtol(argv[2], &power_end, 10);
    if (height_end == argv[1] || power_end == argv[2] || *height_end || *power_end ||
        min_height < 3 || power < 6 || power > 62 || min_height > power - 3) {
        std::cerr << "Require 3 <= MIN_HEIGHT <= CUTOFF_POWER - 3 and CUTOFF_POWER <= 62\n";
        return 2;
    }

    constexpr std::uint64_t wheel = 5 * 7 * 11 * 13 * 17;
    const std::uint64_t cutoff = std::uint64_t{1} << power;
    for (long height = min_height; height <= power - 3; ++height) {
        const std::uint64_t stride = std::uint64_t{1} << (height + 2);
        // The inverse of the stride modulo 3 is the stride's own residue.
        const std::uint64_t first = stride % 3;
        const std::uint64_t last = (cutoff - 1) / stride;
        std::array<bool, wheel> admissible;
        for (std::uint64_t index = 0; index < wheel; ++index) {
            std::uint64_t residue = (stride % wheel) * (first + 3 * index) + 1;
            admissible[index] = residue % 5 && residue % 7 && residue % 11 &&
                                residue % 13 && residue % 17;
        }
        std::uint64_t index = 0;
        for (std::uint64_t multiplier = first; multiplier <= last; multiplier += 3) {
            const bool keep = admissible[index];
            if (++index == wheel) index = 0;
            if (!keep) continue;
            const std::uint64_t candidate = stride * multiplier + 1;
            if (candidate % 19 == 0 || candidate % 23 == 0 ||
                candidate % 29 == 0 || candidate % 31 == 0) continue;
            std::uint64_t residue = 2;
            for (long step = 0; step < height; ++step) {
                residue = static_cast<unsigned __int128>(residue) * residue % candidate;
            }
            if (residue == candidate - 1) std::cout << height << ' ' << candidate << '\n';
        }
        std::cerr << "Checked height " << height << '\n';
    }
}
