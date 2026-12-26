// Independent lift in a different prime order using iterative Kosaraju.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

using State = array<int,2>;  // next vertices after steps 1 and 5, or -1
int main() {
    vector<State> graph{{1,0},{2,0},{-1,0}};
    for (int p : {7,11,13,17,19,31,23}) {
        int n = int(graph.size())*(p-1);
        vector<State> next(n,{-1,-1});
        vector<int> first(n,-1), prev(2*n,-1);
        for (int v=0; v<n; ++v) {
            int residue = v%(p-1)+1;
            for (int label=0; label<2; ++label) {
                int w = graph[v/(p-1)][label];
                int y = ((label==0 ? 2 : 32)*residue-1)%p;
                if (w<0 || !y) continue;
                int dest = w*(p-1)+y-1;
                next[v][label] = dest;
                prev[2*v+label] = first[dest];
                first[dest] = 2*v+label;
            }
        }
        vector<int> order, stack, comp(n,-1);
        vector<unsigned char> seen(n);
        for(int v=0;v<n;++v) if(!seen[v]) {
            stack.push_back(v);
            while (!stack.empty()) {
                int x=stack.back(); stack.pop_back();
                if (x<0) {order.push_back(~x);continue;}
                if (seen[x]) continue;
                seen[x]=1;
                stack.push_back(~x);
                for (int y : next[x]) if(y>=0 && !seen[y]) stack.push_back(y);
            }
        }
        assert(int(order.size())==n);
        for(auto it=order.rbegin();it!=order.rend();++it) if(comp[*it]<0) {
            stack.push_back(*it);
            comp[*it]=*it;
            while(!stack.empty()){
                int v=stack.back(); stack.pop_back();
                for(int e=first[v];e>=0;e=prev[e]) if(comp[e/2]<0) {
                    comp[e/2]=*it;
                    stack.push_back(e/2);
                }
            }
        }
        vector<int> index(n,-1);
        int kept=0, edges=0;
        for(int v=0;v<n;++v) for(int& w:next[v]) if(w>=0) {
            if(comp[v]!=comp[w]) {w=-1;continue;}
            if(index[v]<0) index[v]=kept++;
            ++edges;
        }
        graph.assign(kept,{-1,-1});
        for(int v=0;v<n;++v) if(index[v]>=0) for(int j=0;j<2;++j) {
            int w=next[v][j];
            if(w>=0) {
                assert(index[w]>=0);
                graph[index[v]][j]=index[w];
            }
        }
        cout<<p<<" states "<<n<<" cyclic states "<<kept<<" cyclic edges "<<edges<<'\n';
    }
    assert(graph.empty());
}
