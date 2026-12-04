// Exact finite search engine for the Pi_1 -> Sigma_2 full expansions.
// Input: n, alphabet size, generator indices, then the n*n multiplication table.
// No assumptions about maximal ratings being idempotent are made.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <deque>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>
using namespace std;
using Bits = vector<uint64_t>;
using Element = pair<int,int>;

struct BitsHash {
    size_t operator()(Bits const& a) const {
        size_t h = 1469598103934665603ULL;
        for (uint64_t v : a) { h ^= v + 0x9e3779b97f4a7c15ULL; h *= 1099511628211ULL; }
        return h;
    }
};
uint64_t key(int a, int b) { return (uint64_t(uint32_t(a)) << 32) | uint32_t(b); }

// Bounded memoization: a collision evicts the old entry. The key is checked
// before every hit, so eviction affects runtime but never the result.
struct PairCache {
    static constexpr size_t capacity=1u<<20;
    vector<uint64_t> keys=vector<uint64_t>(capacity,0);
    vector<int> values=vector<int>(capacity,0);
    static size_t slot(uint64_t k) {
        k ^= k>>30; k *= 0xbf58476d1ce4e5b9ULL;
        k ^= k>>27; k *= 0x94d049bb133111ebULL;
        return (k^(k>>31))&(capacity-1);
    }
    bool get(uint64_t k,int& value) const {
        size_t i=slot(k);
        if(keys[i]!=k) return false;
        value=values[i];return true;
    }
    void put(uint64_t k,int value) {
        if(!k) throw runtime_error("zero pair-cache key");
        size_t i=slot(k);keys[i]=k;values[i]=value;
    }
};

struct Pool {
    int n, words;
    vector<int> const& table;
    vector<Bits> masks;
    vector<vector<int>> members;
    unordered_map<Bits,int,BitsHash> index;
    PairCache products, unions;
    unordered_map<int,int> powers;
    vector<int> singleton;
    Pool(int n_, vector<int> const& t): n(n_), words((n+63)/64), table(t) {
        intern(Bits(words));
        for (int i=0;i<n;i++) { Bits b(words); b[i/64] |= 1ULL<<(i%64); singleton.push_back(intern(b)); }
    }
    int intern(Bits const& b) {
        auto it=index.find(b); if (it!=index.end()) return it->second;
        if (masks.size()>1000000) throw runtime_error("rating pool cap");
        int id=masks.size(); masks.push_back(b); index.emplace(b,id);
        vector<int> es;
        for (int w=0;w<words;w++) { uint64_t v=b[w]; while(v) { int j=countr_zero(v); es.push_back(w*64+j); v&=v-1; } }
        members.push_back(move(es)); return id;
    }
    bool subset(int a,int b) const {
        for(int i=0;i<words;i++) if(masks[a][i]&~masks[b][i]) return false;
        return true;
    }
    int unite(int a,int b) {
        if(a==b || !b) return a; if(!a) return b;
        if(a>b) swap(a,b); uint64_t k=key(a,b);
        int cached; if(unions.get(k,cached)) return cached;
        Bits v(words); for(int i=0;i<words;i++) v[i]=masks[a][i]|masks[b][i];
        int id=intern(v); unions.put(k,id); return id;
    }
    int mul(int a,int b) {
        if(!a || !b) return 0;
        uint64_t k=key(a,b); int cached; if(products.get(k,cached)) return cached;
        Bits v(words);
        for(int x:members[a]) for(int y:members[b]) { int z=table[x*n+y]; v[z/64]|=1ULL<<(z%64); }
        int id=intern(v); products.put(k,id); return id;
    }
    int omega(int a) {
        auto it=powers.find(a); if(it!=powers.end()) return it->second;
        int x=a; while(mul(x,x)!=x) x=mul(x,a);
        powers[a]=x; return x;
    }
    bool numeric_less(int a,int b) const {
        for(int i=words-1;i>=0;i--) if(masks[a][i]!=masks[b][i]) return masks[a][i]<masks[b][i];
        return false;
    }
};

uint64_t relation_digest(vector<int> const& relation,Pool const& p) {
    uint64_t h=1469598103934665603ULL;
    for(int s=0;s<p.n;s++) for(int t:p.members[relation[s]]) {
        h^=uint64_t(s)*p.n+t+1;h*=1099511628211ULL;
    }
    return h;
}

struct Oracle {
    int n, alphabet, contents;
    vector<int> const& table;
    vector<int> const& generators;
    Pool& p;
    size_t point_cap;
    struct Point { int s,b,r; bool active; };
    vector<Point> points;
    vector<vector<int>> rows;
    vector<int> active_ids, active_positions;
    Oracle(int n_,vector<int> const& t,vector<int> const& g,Pool& pool,size_t point_cap_=200000):
        n(n_),alphabet(g.size()),contents(1<<alphabet),table(t),generators(g),p(pool),point_cap(point_cap_),rows(n*contents) {}
    void add(int s,int b,int r) {
        auto &row=rows[s*contents+b];
        for(int id:row) if(p.subset(r,points[id].r)) return;
        vector<int> kept;
        for(int id:row) {
            if(p.subset(points[id].r,r)) {
                points[id].active=false;
                int pos=active_positions[id],last=active_ids.back();
                active_ids[pos]=last;active_positions[last]=pos;
                active_ids.pop_back();active_positions[id]=-1;
            }
            else kept.push_back(id);
        }
        int id=points.size(); points.push_back({s,b,r,true}); kept.push_back(id); row.swap(kept);
        active_positions.push_back(active_ids.size());active_ids.push_back(id);
        if(points.size()>point_cap) throw runtime_error("oracle point cap");
    }
    vector<int> run() {
        vector<char> seen(n*contents,false); vector<pair<int,int>> states{{0,0}}; seen[0]=true;
        vector<Bits> content_masks(contents,Bits(p.words));
        for(size_t i=0;i<states.size();i++) {
            auto [s,b]=states[i]; content_masks[b][s/64]|=1ULL<<(s%64);
            for(int a=0;a<alphabet;a++) {
                int z=table[s*n+generators[a]], c=b|(1<<a), code=z*contents+c;
                if(!seen[code]) {seen[code]=true;states.emplace_back(z,c);}
            }
        }
        vector<int> content_images(contents);
        for(int b=0;b<contents;b++) content_images[b]=p.intern(content_masks[b]);
        sort(states.begin(),states.end());
        for(auto [s,b]:states) add(s,b,p.singleton[s]);
        for(size_t todo=0;todo<points.size();todo++) {
            Point x=points[todo]; if(!x.active) continue;
            if(table[x.s*n+x.s]==x.s) {
                int pow=p.omega(x.r);
                add(x.s,x.b,p.mul(p.mul(pow,content_images[x.b]),pow));
            }
            auto current=active_ids;
            for(int id:current) {
                Point y=points[id]; if(!y.active) continue;
                add(table[x.s*n+y.s],x.b|y.b,p.mul(x.r,y.r));
                add(table[y.s*n+x.s],x.b|y.b,p.mul(y.r,x.r));
            }
        }
        vector<int> relation(n,0);
        for(auto x:points) if(x.active) relation[x.s]=p.unite(relation[x.s],x.r);
        size_t count=0,active=0; for(int r:relation) count+=p.members[r].size();
        for(auto x:points) active+=x.active;
        cout<<"{\"oracle_pairs\":"<<count<<",\"oracle_ratings\":"<<active
            <<",\"oracle_additions\":"<<points.size()<<",\"content_states\":"<<states.size()
            <<",\"oracle_digest\":\""<<relation_digest(relation,p)<<"\"}"<<endl;
        return relation;
    }
};

struct Expansion {
    int n,cap;
    vector<int> const& table;
    Pool& p;
    vector<Element> elements, generators;
    vector<vector<int>> transitions;
    Expansion(int n_,int cap_,vector<int> const& t,Pool& pool):n(n_),cap(cap_),table(t),p(pool){}
    Element mul(Element x,Element y) { return {table[x.first*n+y.first],p.mul(x.second,y.second)}; }
    bool less_element(Element x,Element y) {
        return x.first!=y.first?x.first<y.first:p.numeric_less(x.second,y.second);
    }
    void generate(vector<Element> gs) {
        sort(gs.begin(),gs.end(),[&](auto x,auto y){return less_element(x,y);});
        gs.erase(unique(gs.begin(),gs.end()),gs.end());
        vector<Element> known, chosen;
        unordered_set<uint64_t> seen;
        for(Element g:gs) {
            if(seen.count(key(g.first,g.second))) continue;
            chosen.push_back(g); deque<Element> pending;
            auto add=[&](Element x) {
                if(seen.insert(key(x.first,x.second)).second) {known.push_back(x);pending.push_back(x);}
                if(int(known.size())>cap) throw runtime_error("expansion cap");
            };
            add(g); auto old=known;
            for(Element x:old) {add(mul(x,g));add(mul(g,x));}
            while(!pending.empty()) {
                Element x=pending.front();pending.pop_front();
                for(Element h:chosen) {add(mul(x,h));add(mul(h,x));}
            }
        }
        Element identity={0,p.singleton[0]};
        if(!seen.count(key(identity.first,identity.second))) throw runtime_error("ambient identity absent");
        elements=move(known);
        sort(elements.begin(),elements.end(),[&](auto x,auto y){return less_element(x,y);});
        if(elements[0]!=identity) throw runtime_error("identity is not index zero");
        generators.clear();for(Element g:chosen) if(g!=identity) generators.push_back(g);
        unordered_map<uint64_t,int> positions;
        for(int i=0;i<int(elements.size());i++) positions[key(elements[i].first,elements[i].second)]=i;
        transitions.assign(elements.size(),vector<int>(generators.size()));
        for(int i=0;i<int(elements.size());i++) for(int j=0;j<int(generators.size());j++) {
            auto y=mul(elements[i],generators[j]);
            transitions[i][j]=positions.at(key(y.first,y.second));
        }
    }
    vector<Element> maximal() {
        vector<vector<int>> rs(n);
        for(auto [s,f]:elements) {
            auto &r=rs[s]; bool covered=false;
            for(int g:r) if(p.subset(f,g)) {covered=true;break;}
            if(covered) continue;
            r.erase(remove_if(r.begin(),r.end(),[&](int g){return p.subset(g,f);}),r.end());r.push_back(f);
        }
        vector<Element> answer;
        for(int s=0;s<n;s++) for(int f:rs[s]) answer.emplace_back(s,f);
        sort(answer.begin(),answer.end());return answer;
    }
    vector<int> graph() {
        vector<int> result(n,0);
        for(auto [s,f]:elements) result[s]=p.unite(result[s],f);
        return result;
    }
    vector<int> pi1() {
        vector<int> rows(elements.size(),0); vector<char> queued(elements.size(),false);
        deque<int> todo{0}; rows[0]=p.singleton[0];queued[0]=true;
        while(!todo.empty()) {
            int x=todo.front();todo.pop_front();queued[x]=false;int value=rows[x];
            for(int j=0;j<int(generators.size());j++) {
                int y=transitions[x][j];
                int added=p.unite(value,p.mul(value,p.singleton[generators[j].first]));
                int updated=p.unite(rows[y],added);
                if(updated!=rows[y]) {rows[y]=updated;if(!queued[y]){queued[y]=true;todo.push_back(y);}}
            }
        }
        return rows;
    }
    vector<pair<int,int>> differences(vector<int> const& a,vector<int> const& b) {
        vector<pair<int,int>> result;
        for(int s=0;s<n;s++) for(int t:p.members[a[s]]) if(!(p.masks[b[s]][t/64]>>(t%64)&1)) result.emplace_back(s,t);
        return result;
    }
    vector<int> run(bool formal,vector<int> const& oracle) {
        vector<Element> initial;for(int s=0;s<n;s++) initial.emplace_back(s,p.singleton[s]);generate(initial);
        vector<Element> old_max;
        for(int stage=0;stage<30;stage++) {
            auto maximum=maximal(); auto relation=graph(); bool halt=stage && maximum==old_max;
            size_t count=0;for(int f:relation)count+=p.members[f].size();
            auto missing=differences(oracle,relation),extra=differences(relation,oracle);
            cout<<"{\"variant\":\""<<(formal?"definition":"algorithm")<<"\",\"stage\":"<<stage
                <<",\"expansion_size\":"<<elements.size()<<",\"generators\":"<<generators.size()
                <<",\"maximal_size\":"<<maximum.size()<<",\"graph_size\":"<<count
                <<",\"missing_pairs\":"<<missing.size()<<",\"extra_pairs\":"<<extra.size()
                <<",\"graph_digest\":\""<<relation_digest(relation,p)<<"\""
                <<",\"halts\":"<<(halt?"true":"false")<<"}"<<endl;
            if(halt) {
                cout<<"{\"variant\":\""<<(formal?"definition":"algorithm")<<"\",\"missing\":[";
                for(size_t i=0;i<missing.size();i++){if(i)cout<<',';cout<<'['<<missing[i].first<<','<<missing[i].second<<']';}
                cout<<"],\"extra\":[";
                for(size_t i=0;i<extra.size();i++){if(i)cout<<',';cout<<'['<<extra[i].first<<','<<extra[i].second<<']';}
                cout<<"]}"<<endl;return relation;
            }
            old_max=maximum; auto base=pi1(); vector<Element> next;
            for(int i=0;i<int(elements.size());i++) {
                auto [s,f]=elements[i];
                if(formal && !binary_search(maximum.begin(),maximum.end(),elements[i])) continue;
                if(table[s*n+s]==s && (!formal || p.mul(f,f)==f))
                    f=p.unite(f,p.mul(p.mul(f,base[i]),f));
                next.emplace_back(s,f);
            }
            generate(next);
        }
        throw runtime_error("round cap");
    }
};

int main(int argc,char** argv) {
    try {
        if(argc<2) throw runtime_error("usage: engine INPUT [CAP] [both|definition]");
        ifstream in(argv[1]);int n,k;in>>n>>k;
        if(!in || k>12) throw runtime_error("invalid input");
        vector<int> gs(k),table(n*n);for(int& x:gs)in>>x;for(int& x:table)in>>x;
        if(!in) throw runtime_error("incomplete input");
        int cap=argc>2?stoi(argv[2]):50000;string mode=argc>3?argv[3]:"algorithm";
        size_t point_cap=argc>4?stoull(argv[4]):200000;
        Pool p(n,table);Oracle oracle(n,table,gs,p,point_cap);auto truth=oracle.run();
        if(mode=="oracle") {
            cout<<"{\"sigma2_pairs\":[";
            bool first=true;
            for(int s=0;s<n;s++) for(int t:p.members[truth[s]]) {
                if(!first) cout<<',';
                first=false; cout<<'['<<s<<','<<t<<']';
            }
            cout<<"]}"<<endl; return 0;
        }
        Expansion ex(n,cap,table,p);
        if(mode=="definition") ex.run(true,truth);
        else {
            auto result=ex.run(false,truth);
            if(mode=="both" || !ex.differences(truth,result).empty()) ex.run(true,truth);
        }
    } catch(exception const& e) {cerr<<e.what()<<endl;return 2;}
}
