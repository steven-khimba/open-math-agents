#include <cstdlib>
#include <gmpxx.h>
#include <algorithm>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using Z = mpz_class;
using Q = mpq_class;

constexpr unsigned exponent = 556;
Z root_cutoff = Z(1) << 20;
const Z tail_scale = Z(1) << 224;
const Z leaf_limit = Z(1) << 104;
std::vector<Z> five;
Z primitive;
std::vector<Z> leaf_labels, leaf_caps;
uint64_t nodes = 0, completions = 0;

Z power(const Z &base, unsigned n) {
    Z answer;
    mpz_pow_ui(answer.get_mpz_t(), base.get_mpz_t(), n);
    return answer;
}

Z ceiling(const Z &n, const Z &d) {
    Z result;
    mpz_cdiv_q(result.get_mpz_t(), n.get_mpz_t(), d.get_mpz_t());
    return result;
}

bool could_be_prime(const Z &p) {
    for (unsigned r: {3,5,7,11,13,17,19,23,29,31}) {
        if (mpz_divisible_ui_p(p.get_mpz_t(), r)) return false;
    }
    const Z a = 2, k = p-1;
    Z rem;
    mpz_powm(rem.get_mpz_t(), a.get_mpz_t(), k.get_mpz_t(), p.get_mpz_t());
    return rem == 1;
}

bool reciprocal_screen(const Z &lower, const std::vector<Z> &roots, const Z &delta, const Z &n) {
    if (lower >= leaf_limit || std::find(roots.begin(), roots.end(), Z(3)) != roots.end()) return true;
    const auto index = std::upper_bound(leaf_labels.begin(), leaf_labels.end(), lower)-leaf_labels.begin();
    Z total = leaf_caps[index];
    for (const Z &p: roots) {
        Z multiplier = ceiling(lower+2, p);
        const unsigned residue = mpz_fdiv_ui(p.get_mpz_t(),3) == 2 ? 4 : 2;
        multiplier += (residue+6-mpz_fdiv_ui(multiplier.get_mpz_t(),6)) % 6;
        for (int attempt=0; attempt<8; ++attempt) {
            if (could_be_prime(multiplier*p-1)) break;
            multiplier += 6;
        }
        total += ceiling(2*tail_scale, multiplier*p-2);
    }
    return delta*tail_scale <= n*total;
}

struct ChildSet {
    Z product;
    uint64_t indices;
};

void visit(const Z &last, const std::vector<Z> &roots, int span, int charge,
           const Q &target, int terminal_count) {
    ++nodes;
    if (span == 0) {
        if (charge == 0 && target == 1 && roots.empty() && terminal_count >= 2) ++completions;
        return;
    }
    if (charge < 0 || terminal_count+span < 2 || target <= 1) return;
    const Z n = target.get_num(), d = target.get_den(), difference = n-d;
    const Z lower_raw = (d-1)/difference;
    const Z lower = std::max(last, lower_raw);
    const Z upper = span*n/difference;
    if (upper <= lower) return;
    const int terminal_debt = std::max(0, 2-terminal_count);
    const auto ordinary_span = span-terminal_debt;
    if (n*power(root_cutoff,terminal_debt)*power(lower+1,ordinary_span) >
        d*power(root_cutoff+1,terminal_debt)*power(lower+2,ordinary_span)) return;
    if (!reciprocal_screen(lower, roots, difference, n)) return;
    if (span <= 5) {
        unsigned highest = exponent-charge;
        for (int count=span; count>=1; --count) highest = 2*highest+(count>=5);
        if (highest < exponent) return;
    }
    if (roots.size() >= 64) std::exit(5);
    std::vector<ChildSet> subsets{{Z(1),0}};
    for (unsigned index=0; index<roots.size(); ++index) {
        auto count = subsets.size();
        for (unsigned i=0; i<count; ++i) {
            const Z product = subsets[i].product * roots[index];
            if (2*product-1 <= upper) subsets.push_back({product, subsets[i].indices | (uint64_t(1)<<index)});
        }
    }
    for (const auto &children: subsets) {
        std::vector<Z> retained;
        for (unsigned i=0; i<roots.size(); ++i)
            if (!(children.indices & (uint64_t(1)<<i))) retained.push_back(roots[i]);
        for (int cost=1; cost<=span; ++cost) {
            const Z shift = children.product << cost;
            if (shift-1 > upper) break;
            unsigned begin = 0, step = 1;
            if (std::find(roots.begin(), roots.end(), Z(3)) == roots.end()) {
                const auto residue = mpz_fdiv_ui(children.product.get_mpz_t(),3);
                begin = (cost+(residue==1)) % 2;
                step = 2;
            }
            for (int local=begin; local<=charge; local+=step) {
                const Z label = five[local]*shift-1;
                if (label > upper) break;
                if (label <= lower || !could_be_prime(label)) continue;
                const bool terminal = mpz_divisible_p(primitive.get_mpz_t(), label.get_mpz_t()) != 0;
                Q next(n*label,d*(label+1));
                next.canonicalize();
                if (!terminal) retained.push_back(label);
                visit(label, retained, span-cost, charge-local, next, terminal_count+terminal);
                if (!terminal) retained.pop_back();
            }
        }
    }
}

int main(int argc, char **argv){
    if(argc != 3 && argc != 4) return 2;
    if(argc == 4) {
        if(std::string(argv[3]) != "36") return 2;
        root_cutoff = Z(1) << 36;
    }
    std::ifstream table(argv[1]);
    std::ifstream cuts(argv[2]);
    unsigned entries;
    if(!(table>>entries)) return 3;
    leaf_labels.resize(entries);
    leaf_caps.resize(entries+1);
    for(unsigned i=0;i<entries;++i)
        if(!(table>>leaf_labels[i]>>leaf_caps[i])) return 3;
    if(!(table>>leaf_caps.back())) return 3;
    five.resize(exponent+1);
    for(unsigned j=0;j<=exponent;++j) five[j]=power(Z(5),j);
    primitive=(five[exponent]+1)/626;
    unsigned cases = 0;
    for(unsigned cutoff,count,span,charge; cuts>>cutoff>>count>>span>>charge;) {
        std::vector<Z> roots(count);
        Z num,den;
        if(!(cuts>>num>>den)) return 4;
        for (auto &p: roots) if(!(cuts>>p)) return 4;
        Q target(num,den);
        target.canonicalize();
        visit(Z(cutoff),roots,span,charge,target,0);
        ++cases;
        if(cases%250==0) std::cout << cases << ' ' << nodes << ' ' << completions << std::endl;
    }
    std::cout << "total " << cases << ' ' << nodes << ' ' << completions << std::endl;
    return completions != 0;
}
