// Restrict the next ordinary parent in a nine-leaf row with pending ninth leaf.
#define main standard_continuation_main
#include "check_q3_e19_t2_seven_continue.cpp"
#undef main

int main(int argc, char** argv) {
    if (argc != 5) return 2;
    max_nodes = std::stoull(argv[1]);
    const Z lower(argv[3]), upper(argv[4]);
    if (lower >= upper) return 2;
    if (std::string(argv[2]) == "-") {
        slice_first_moves = true;
        first_move_lower = lower;
        first_move_upper = upper;
    } else {
        std::istringstream labels(argv[2]);
        std::string label;
        while (std::getline(labels, label, ',')) fixed_prefix_moves.emplace_back(label);
        if (fixed_prefix_moves.empty() || fixed_prefix_moves.front() <= 1
            || std::adjacent_find(fixed_prefix_moves.begin(), fixed_prefix_moves.end(),
                                  std::greater_equal<Z>()) != fixed_prefix_moves.end())
            return 2;
        slice_prefix_moves = true;
        second_move_lower = lower;
        second_move_upper = upper;
    }

    unsigned size;
    if (!(std::cin >> size) || size != 8) return 2;
    std::vector<Z> active(size);
    forbidden = core;
    R gain = 1;
    unsigned spent = 0;
    for (auto& p : active) {
        if (!(std::cin >> p)) return 2;
        forbidden.insert(p);
        gain *= ratio(p+1, p);
        spent += charge(p+1);
    }
    unsigned count;
    if (!(std::cin >> count) || !count || spent > 12) return 2;
    options.resize(count);
    for (auto& option : options) {
        if (!(std::cin >> option.p >> option.charge >> option.cap)) return 2;
        option.cap.canonicalize();
    }
    try {
        visit(active, Z(1), 12-spent, gain, Z(0));
        std::cout << "closed leaves " << count << " nodes " << nodes << '\n';
    } catch (const std::runtime_error& error) {
        std::cout << "open leaves " << count << " nodes " << nodes << ' ' << error.what() << '\n';
    }
}
