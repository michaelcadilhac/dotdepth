// Experimental PBPol(AT) saturation.  This engine is NOT its own certificate
// checker: independently check the output before using either bound.
#define main unused_expansion_main
#include "full_expansion_fast.cpp"
#undef main
#include <chrono>
#include <tuple>

using Inner = vector<pair<int,int>>;
struct InnerHash {
    size_t operator()(Inner const& a) const {
        size_t h=1469598103934665603ULL;
        for(auto [s,f]:a) {h^=key(s,f);h*=1099511628211ULL;}
        return h;
    }
};
struct InnerPool {
    Pool& p;
    vector<Inner> sets;
    unordered_map<Inner,int,InnerHash> index;
    PairCache products, inclusions;
    explicit InnerPool(Pool& p_):p(p_) {intern({});}
    int intern(Inner values) {
        sort(values.begin(),values.end());
        Inner canonical;
        for(size_t begin=0;begin<values.size();) {
            size_t end=begin;int s=values[begin].first;
            while(end<values.size() && values[end].first==s) end++;
            vector<int> group;
            for(size_t i=begin;i<end;i++) {
                int f=values[i].second;if(!f) continue;
                bool covered=false;
                for(int g:group) if(p.subset(f,g)) {covered=true;break;}
                if(covered) continue;
                group.erase(remove_if(group.begin(),group.end(),
                    [&](int g){return p.subset(g,f);}),group.end());
                group.push_back(f);
            }
            for(int f:group) canonical.emplace_back(s,f);
            begin=end;
        }
        sort(canonical.begin(),canonical.end());
        auto it=index.find(canonical);
        if(it!=index.end()) return it->second;
        if(sets.size()>1000000) throw runtime_error("inner rating cap");
        int id=sets.size();sets.push_back(canonical);index.emplace(canonical,id);return id;
    }
    bool subset(int a,int b) {
        if(a==b || !a) return true;
        if(!b) return false;
        int cached;uint64_t k=key(a,b);
        if(inclusions.get(k,cached)) return cached;
        for(auto [s,f]:sets[a]) {
            bool covered=false;
            auto first=lower_bound(sets[b].begin(),sets[b].end(),pair<int,int>{s,-1});
            for(auto it=first;it!=sets[b].end() && it->first==s;it++)
                if(p.subset(f,it->second)) {covered=true;break;}
            if(!covered) {inclusions.put(k,0);return false;}
        }
        inclusions.put(k,1);return true;
    }
    int mul(int a,int b) {
        if(!a || !b) return 0;
        int cached;uint64_t k=key(a,b);
        if(products.get(k,cached)) return cached;
        Inner out;
        for(auto [s,f]:sets[a]) for(auto [t,g]:sets[b])
            out.emplace_back(p.table[size_t(s)*p.n+t],p.mul(f,g));
        int id=intern(std::move(out));products.put(k,id);return id;
    }
};

struct NodeKey {
    int s,b,r;
    bool operator==(NodeKey const& x) const {return s==x.s && b==x.b && r==x.r;}
};
struct NodeHash {
    size_t operator()(NodeKey const& x) const {
        return (uint64_t(x.s)*0x9e3779b97f4a7c15ULL) ^ key(x.b,x.r);
    }
};
struct ProofPoint {
    int s,b,r,rule,left,right,e,subset;
    bool active=false;
    vector<int> middle;
    bool products_done=false,pbpol_done=false;
    size_t primitive_done=0;
};
struct StopFound {};
struct TimeLimit {};

struct Saturation {
    int n,k,contents,subset_cap;
    vector<int> table,generators;
    Pool p;
    InnerPool ip;
    vector<ProofPoint> S,U;
    unordered_map<NodeKey,int,NodeHash> si,ui;
    vector<vector<int>> sr,ur;
    vector<int> sa,ua,sp,up;
    vector<int> s_primitives,u_primitives;
    vector<int> trivial_u,allowed;
    vector<pair<int,int>> states;
    size_t sver=0,uver=0,point_cap=500000;
    bool complete=false,exhaustive=true;
    int found_s=-1,found_t=-1,found_root=-1,rounds=0,nested_steps=0;
    double seconds;
    chrono::steady_clock::time_point started=chrono::steady_clock::now();
    Saturation(int n_,vector<int> t,vector<int> g,int subset_cap_,double seconds_):
        n(n_),k(g.size()),contents(1<<k),subset_cap(subset_cap_),table(std::move(t)),
        generators(std::move(g)),p(n,table),ip(p),sr(size_t(n)*contents),ur(size_t(n)*contents),
        seconds(seconds_) {
        for(int s=0;s<n;s++) trivial_u.push_back(ip.intern({{s,p.singleton[s]}}));
        allowed.assign(n,0);
    }
    void deadline() {
        if(seconds>0 && chrono::duration<double>(chrono::steady_clock::now()-started).count()>seconds)
            throw TimeLimit{};
    }
    int node(bool inner,int s,int b,int r,int rule,int left=-1,int right=-1,
             int e=-1,int subset=-1,vector<int> middle={}) {
        auto& index=inner?ui:si;
        auto& points=inner?U:S;
        auto& positions=inner?up:sp;
        NodeKey key{s,b,r};auto it=index.find(key);
        if(it!=index.end()) return it->second;
        int id=points.size();
        points.push_back({s,b,r,rule,left,right,e,subset,false,std::move(middle)});
        index.emplace(key,id);positions.push_back(-1);
        if(S.size()+U.size()>point_cap) throw runtime_error("point cap");
        return id;
    }
    int add(bool inner,int s,int b,int r,int rule,int left=-1,int right=-1,
            int e=-1,int subset=-1,vector<int> middle={}) {
        auto& points=inner?U:S;auto& rows=inner?ur:sr;
        auto& active=inner?ua:sa;auto& positions=inner?up:sp;
        auto& row=rows[size_t(s)*contents+b];
        auto included=[&](int a,int z){return inner?ip.subset(a,z):p.subset(a,z);};
        for(int id:row) if(included(r,points[id].r)) return -1;
        int id=node(inner,s,b,r,rule,left,right,e,subset,std::move(middle));
        if(!inner) for(int t:p.members[r]) if(!p.subset(p.singleton[t],allowed[s])) {
            found_s=s;found_t=t;found_root=id;throw StopFound{};
        }
        vector<int> kept;
        for(int old:row) {
            if(included(points[old].r,r)) {
                points[old].active=false;
                int pos=positions[old],last=active.back();
                active[pos]=last;positions[last]=pos;active.pop_back();positions[old]=-1;
            } else kept.push_back(old);
        }
        kept.push_back(id);row.swap(kept);points[id].active=true;
        positions[id]=active.size();active.push_back(id);
        if(inner) uver++;else sver++;
        bool letter=rule==0 && b>0 && (b&(b-1))==0 &&
            generators[countr_zero(unsigned(b))]==s &&
            r==(inner?trivial_u[s]:p.singleton[s]);
        if(letter || rule==1 || rule==3)
            (inner?u_primitives:s_primitives).push_back(id);
        return id;
    }
    void initialize(vector<tuple<int,int,int>> const& seeds,
                    vector<tuple<int,int,int>> const& inner_seeds) {
        vector<char> seen(size_t(n)*contents,false);
        states={{0,0}};seen[0]=true;
        for(size_t i=0;i<states.size();i++) {
            auto [s,b]=states[i];
            for(int a=0;a<k;a++) {
                int t=table[size_t(s)*n+generators[a]],c=b|(1<<a);
                size_t code=size_t(t)*contents+c;
                if(!seen[code]) {seen[code]=true;states.emplace_back(t,c);}
            }
        }
        sort(states.begin(),states.end());
        for(auto [s,b]:states) {
            add(false,s,b,p.singleton[s],0);
            add(true,s,b,trivial_u[s],0);
        }
        for(auto [s,b,f]:seeds) add(false,s,b,f,1);
        for(auto [s,b,f]:inner_seeds) add(true,s,b,f,1);
    }
    void products(bool inner,int id) {
        auto const point=(inner?U:S)[id];
        auto& primitives=inner?u_primitives:s_primitives;
        // Every point lies below a word in original letters and primitive
        // PBPol/nested conclusions. Right closure under these generators
        // therefore implies full product closure. New primitives make old
        // active points eligible again, without repeating earlier products.
        for(size_t next=point.primitive_done;next<primitives.size();next++) {
            if((next&127)==0) deadline();
            int other=primitives[next];auto q=(inner?U:S)[other];
            int f=inner?ip.mul(point.r,q.r):p.mul(point.r,q.r);
            add(inner,table[size_t(point.s)*n+q.s],point.b|q.b,f,2,id,other);
        }
        (inner?U:S)[id].primitive_done=primitives.size();
    }
    int power_node(int id) {
        auto original=U[id];int current=id;
        while(ip.mul(U[current].r,U[current].r)!=U[current].r) {
            int r=ip.mul(U[current].r,original.r);
            int next=node(true,original.s,original.b,r,2,current,id);
            if(next==current) throw runtime_error("nonterminating inner power");
            current=next;nested_steps++;
        }
        return current;
    }
    void inner_rules(int id) {
        auto point=U[id];
        auto values=ip.sets[point.r];
        if(!point.pbpol_done) for(auto [e,rating]:values) if(table[size_t(e)*n+e]==e) {
            auto members=p.members[rating];
            auto apply=[&](int f) {
                if(p.mul(f,f)!=f) return;
                int middle=p.unite(p.singleton[point.s],p.singleton[0]);
                add(false,e,point.b,p.mul(p.mul(f,middle),f),3,id,-1,e,f);
            };
            if(int(members.size())>subset_cap || members.size()>=63) {
                exhaustive=false;apply(rating);
            } else {
                for(uint64_t mask=(1ULL<<members.size())-1;mask;mask--) {
                    if((mask&511)==0) deadline();
                    Bits bits(p.words),square(p.words);
                    vector<int> selected;
                    for(size_t j=0;j<members.size();j++) if(mask&(1ULL<<j)) {
                        int value=members[j];selected.push_back(value);
                        bits[value/64]|=1ULL<<(value%64);
                    }
                    bool closed=true;
                    for(int x:selected) {
                        for(int y:selected) {
                            int z=table[size_t(x)*n+y];
                            if(!(bits[z/64]&(1ULL<<(z%64)))) {closed=false;break;}
                            square[z/64]|=1ULL<<(z%64);
                        }
                        if(!closed) break;
                    }
                    // Nonidempotent subsets have no rule conclusion. Avoid
                    // interning their masks and all their unused squares.
                    if(closed && square==bits) apply(p.intern(bits));
                }
            }
        }
        U[id].pbpol_done=true;
        if(table[size_t(point.s)*n+point.s]!=point.s) return;
        int power=power_node(id);
        Inner middle;vector<int> premises;
        for(int sid:sa) if(S[sid].b==point.b) {
            middle.emplace_back(S[sid].s,S[sid].r);premises.push_back(sid);
        }
        int middle_id=ip.intern(std::move(middle));
        int out=ip.mul(ip.mul(U[power].r,middle_id),U[power].r);
        add(true,point.s,point.b,out,3,power,-1,-1,-1,std::move(premises));
    }
    void run() {
        for(rounds=1;rounds<=20;rounds++) {
            auto old_s=sver,old_u=uver;
            for(size_t id=0;id<S.size();id++) if(S[id].active) {deadline();products(false,id);}
            cerr<<"round "<<rounds<<" afterS S="<<sa.size()<<" U="<<ua.size()<<" nodes="<<S.size()+U.size()<<endl;
            for(size_t id=0;id<U.size();id++) if(U[id].active) {
                deadline();inner_rules(id);products(true,id);
                if(id%500==0) cerr<<"U progress "<<id<<'/'<<U.size()<<" active="<<ua.size()<<endl;
            }
            cerr<<"round "<<rounds<<" afterU S="<<sa.size()<<" U="<<ua.size()<<endl;
            if(sver==old_s && uver==old_u) {complete=true;return;}
        }
    }
    void write(string const& path,string const& error) {
        ofstream out(path);
        auto rating=[&](int f) {
            out<<'[';bool comma=false;
            for(int t:p.members[f]) {if(comma) out<<',';comma=true;out<<t;}out<<']';
        };
        out<<"{\"complete\":"<<(complete?"true":"false")
           <<",\"subset_exhaustive\":"<<(exhaustive?"true":"false")
           <<",\"rounds\":"<<rounds<<",\"nested_power_steps\":"<<nested_steps
           <<",\"n\":"<<n<<",\"content_states\":"<<states.size()
           <<",\"error\":\""<<error<<"\",\"found\": ["<<found_s<<','<<found_t
           <<"],\"found_root\":"<<found_root<<",\"S_proofs\":[";
        bool comma=false;
        for(auto x:S) {
            if(comma) out<<',';comma=true;
            out<<'['<<x.s<<','<<x.b<<',';rating(x.r);
            out<<','<<x.rule<<','<<x.left<<','<<x.right<<','<<x.e<<',';
            if(x.subset>=0) rating(x.subset);else out<<"[]";
            out<<']';
        }
        out<<"],\"U_proofs\":[";comma=false;
        for(auto x:U) {
            if(comma) out<<',';comma=true;
            out<<'['<<x.s<<','<<x.b<<",[";bool inside=false;
            for(auto [s,f]:ip.sets[x.r]) {
                if(inside) out<<',';inside=true;out<<'['<<s<<',';rating(f);out<<']';
            }
            out<<"],"<<x.rule<<','<<x.left<<','<<x.right<<",[";inside=false;
            for(int premise:x.middle) {if(inside) out<<',';inside=true;out<<premise;}
            out<<"]]";
        }
        out<<"],\"S_active\":[";comma=false;
        for(int id:sa) {if(comma) out<<',';comma=true;out<<id;}
        out<<"],\"U_active\":[";comma=false;
        for(int id:ua) {if(comma) out<<',';comma=true;out<<id;}
        out<<"]}\n";
        if(!out) throw runtime_error("output write failure");
    }
};

int main(int argc,char** argv) {
    try {
        if(argc!=7 && argc!=8) throw runtime_error("usage: fast INPUT SEEDS ALLOWED SECONDS SUBSET_CAP OUTPUT_JSON [U_SEEDS]");
        ifstream input(argv[1]);int n,k;input>>n>>k;
        if(!input || n<=0 || k<0 || k>12) throw runtime_error("invalid input header");
        vector<int> generators(k),table(size_t(n)*n);
        for(int& g:generators) input>>g;
        for(int& x:table) input>>x;
        if(!input) throw runtime_error("incomplete table");
        for(int g:generators) if(g<0 || g>=n) throw runtime_error("generator index");
        for(int x:table) if(x<0 || x>=n) throw runtime_error("product index");
        Saturation search(n,std::move(table),std::move(generators),stoi(argv[5]),stod(argv[4]));
        ifstream allowed(argv[3]);size_t count;allowed>>count;
        for(size_t i=0;i<count;i++) {
            int s,t;allowed>>s>>t;
            if(!allowed || s<0 || s>=n || t<0 || t>=n) throw runtime_error("allowed pair");
            search.allowed[s]=search.p.unite(search.allowed[s],search.p.singleton[t]);
        }
        ifstream seedfile(argv[2]);seedfile>>count;
        vector<tuple<int,int,int>> seeds;
        for(size_t i=0;i<count;i++) {
            int s,b,length;seedfile>>s>>b>>length;
            if(!seedfile || s<0 || s>=n || b<0 || b>=search.contents || length<0)
                throw runtime_error("seed header");
            Bits bits(search.p.words);
            for(int j=0;j<length;j++) {
                int t;seedfile>>t;
                if(!seedfile || t<0 || t>=n) throw runtime_error("seed member");
                bits[t/64]|=1ULL<<(t%64);
            }
            seeds.emplace_back(s,b,search.p.intern(bits));
        }
        vector<tuple<int,int,int>> inner_seeds;
        if(argc==8) {
            ifstream file(argv[7]);file>>count;
            for(size_t i=0;i<count;i++) {
                int s,b,length;file>>s>>b>>length;
                if(!file || s<0 || s>=n || b<0 || b>=search.contents || length<0)
                    throw runtime_error("inner seed header");
                Inner inner;
                for(int j=0;j<length;j++) {
                    int t,size;file>>t>>size;
                    if(!file || t<0 || t>=n || size<0) throw runtime_error("inner seed point");
                    Bits bits(search.p.words);
                    for(int z=0;z<size;z++) {
                        int u;file>>u;
                        if(!file || u<0 || u>=n) throw runtime_error("inner seed member");
                        bits[u/64]|=1ULL<<(u%64);
                    }
                    inner.emplace_back(t,search.p.intern(bits));
                }
                inner_seeds.emplace_back(s,b,search.ip.intern(std::move(inner)));
            }
        }
        string error;
        try {search.initialize(seeds,inner_seeds);search.run();}
        catch(StopFound const&) {error="outside allowed relation";}
        catch(TimeLimit const&) {error="time limit";}
        catch(exception const& e) {error=e.what();}
        search.write(argv[6],error);
        cerr<<"finished complete="<<search.complete<<" exhaustive="<<search.exhaustive
            <<" S="<<search.sa.size()<<" U="<<search.ua.size()<<" error="<<error<<endl;
        return search.found_root>=0?4:(search.complete && search.exhaustive?0:3);
    } catch(exception const& e) {cerr<<e.what()<<endl;return 2;}
}
