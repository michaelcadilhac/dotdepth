// Emit small positive Pol(AT) derivations for requested Sigma_2 pairs.
// The shared file supplies only the multiplication table / bitset primitives.
#define main unused_full_expansion_main
#include "full_expansion_fast.cpp"
#undef main
#include <functional>

struct CertifiedSigma2 {
    struct Point { int s,b,r,rule,left,right; bool active; };
    int n, alphabet, contents;
    vector<int> const& table;
    vector<int> const& generators;
    Pool& p;
    vector<Point> points;
    vector<vector<int>> rows;
    vector<int> active, positions;
    CertifiedSigma2(int nn, vector<int> const& t, vector<int> const& g, Pool& pp):
        n(nn), alphabet(g.size()), contents(1<<alphabet), table(t), generators(g),
        p(pp), rows(n*contents) {}
    void add(int s,int b,int r,int rule=0,int left=-1,int right=-1) {
        auto& row=rows[s*contents+b];
        for(int id:row) if(p.subset(r,points[id].r)) return;
        vector<int> kept;
        for(int id:row) {
            if(p.subset(points[id].r,r)) {
                points[id].active=false;
                int pos=positions[id], last=active.back();
                active[pos]=last; positions[last]=pos;
                active.pop_back(); positions[id]=-1;
            } else kept.push_back(id);
        }
        int id=points.size();
        points.push_back({s,b,r,rule,left,right,true});
        kept.push_back(id); row.swap(kept);
        positions.push_back(active.size()); active.push_back(id);
        if(points.size()>1500000) throw runtime_error("certificate point cap");
    }
    void run() {
        vector<char> seen(n*contents,false);
        vector<pair<int,int>> states{{0,0}}; seen[0]=true;
        vector<Bits> masks(contents,Bits(p.words));
        for(size_t i=0;i<states.size();i++) {
            auto [s,b]=states[i]; masks[b][s/64]|=1ULL<<(s%64);
            for(int a=0;a<alphabet;a++) {
                int z=table[s*n+generators[a]], c=b|(1<<a), code=z*contents+c;
                if(!seen[code]) { seen[code]=true; states.emplace_back(z,c); }
            }
        }
        vector<int> images(contents);
        for(int b=0;b<contents;b++) images[b]=p.intern(masks[b]);
        sort(states.begin(),states.end());
        for(auto [s,b]:states) add(s,b,p.singleton[s]);
        for(size_t todo=0;todo<points.size();todo++) {
            Point x=points[todo]; if(!x.active) continue;
            if(table[x.s*n+x.s]==x.s) {
                int power=p.omega(x.r);
                add(x.s,x.b,p.mul(p.mul(power,images[x.b]),power),2,todo);
            }
            if(x.r==p.singleton[x.s]) continue;
            auto current=active;
            for(int id:current) {
                Point y=points[id]; if(!y.active) continue;
                add(table[x.s*n+y.s],x.b|y.b,p.mul(x.r,y.r),1,todo,id);
                add(table[y.s*n+x.s],x.b|y.b,p.mul(y.r,x.r),1,id,todo);
            }
        }
    }
    void emit(vector<pair<int,int>> const& claims) {
        vector<int> roots;
        for(auto [s,t]:claims) {
            int witness=-1;
            for(int i=0;i<int(points.size());i++)
                if(points[i].s==s && p.subset(p.singleton[t],points[i].r)) { witness=i; break; }
            if(witness<0) throw runtime_error("requested pair not derived");
            roots.push_back(witness);
        }
        vector<char> used(points.size(),false);
        function<void(int)> visit=[&](int id) {
            if(used[id]) return;
            used[id]=true; auto x=points[id];
            if(x.left>=0) visit(x.left);
            if(x.right>=0) visit(x.right);
        };
        for(int id:roots) visit(id);
        vector<int> renumber(points.size(),-1), order;
        for(int i=0;i<int(points.size());i++) if(used[i]) { renumber[i]=order.size(); order.push_back(i); }
        cout<<"{\"monoid_size\":"<<n<<",\"generators\":[";
        for(size_t i=0;i<generators.size();i++) { if(i) cout<<','; cout<<generators[i]; }
        cout<<"],\"proofs\":[";
        bool comma=false;
        for(int id:order) {
            if(comma) cout<<','; comma=true;
            auto x=points[id]; cout<<'['<<x.s<<','<<x.b<<",[";
            bool inner=false;
            for(int t:p.members[x.r]) { if(inner) cout<<','; inner=true; cout<<t; }
            cout<<"],"<<x.rule<<','<<(x.left<0?-1:renumber[x.left])<<','<<(x.right<0?-1:renumber[x.right])<<']';
        }
        cout<<"],\"claims\":[";
        for(size_t i=0;i<claims.size();i++) {
            if(i) cout<<',';
            cout<<'['<<claims[i].first<<','<<claims[i].second<<','<<renumber[roots[i]]<<']';
        }
        cout<<"]}"<<endl;
    }
};

int main(int argc,char** argv) {
    try {
        if(argc<4 || argc%2!=0) throw runtime_error("usage: certificate TABLE s t [s t ...]");
        ifstream in(argv[1]); int n,k; in>>n>>k;
        if(!in || n<=0 || k<0 || k>12) throw runtime_error("invalid table header");
        vector<int> gens(k),table(size_t(n)*n);
        for(int& g:gens) in>>g;
        for(int& v:table) in>>v;
        if(!in) throw runtime_error("incomplete table");
        vector<pair<int,int>> claims;
        for(int i=2;i<argc;i+=2) claims.emplace_back(stoi(argv[i]),stoi(argv[i+1]));
        Pool pool(n,table); CertifiedSigma2 oracle(n,table,gens,pool);
        oracle.run(); oracle.emit(claims);
        return 0;
    } catch(exception const& e) { cerr<<e.what()<<endl; return 1; }
}
