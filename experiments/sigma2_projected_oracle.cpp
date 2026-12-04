// Exact projected Sigma_2 pairs for a morphism pi:N -> M.
// Compute Pol(AT) pointed imprints with root monoid M and rating monoid N.
// (r,x) is returned iff some y with pi(y)=r satisfies (y,x) in Sigma_2(N).
#define main unused_full_expansion_main
#include "full_expansion_fast.cpp"
#undef main
#include <chrono>

int main(int argc,char** argv) {
    try {
        if(argc<3) throw runtime_error("usage: projected N_TABLE PROJECTION [POINT_CAP [POSITIVE_CERTIFICATE [SECONDS]]]");
        ifstream input(argv[1]); int n,k; input>>n>>k;
        if(!input || n<=0 || k<0 || k>12) throw runtime_error("invalid N header");
        vector<int> generators(k),table(size_t(n)*n);
        for(int& g:generators) input>>g;
        for(int& v:table) input>>v;
        if(!input) throw runtime_error("incomplete N table");
        for(int g:generators) if(g<0 || g>=n) throw runtime_error("invalid generator index");
        for(int v:table) if(v<0 || v>=n) throw runtime_error("invalid N product index");
        ifstream projection_file(argv[2]); int m; projection_file>>m;
        if(!projection_file || m<=0) throw runtime_error("invalid projection header");
        vector<int> projection(n),root_table(size_t(m)*m);
        for(int& s:projection) projection_file>>s;
        for(int& v:root_table) projection_file>>v;
        if(!projection_file || m<=0) throw runtime_error("invalid projection");
        for(int s:projection) if(s<0 || s>=m) throw runtime_error("invalid projection index");
        for(int s:root_table) if(s<0 || s>=m) throw runtime_error("invalid root product index");
        for(int i=0;i<n;i++) for(int j=0;j<n;j++)
            if(projection[table[size_t(i)*n+j]] != root_table[size_t(projection[i])*m+projection[j]])
                throw runtime_error("projection is not a homomorphism");
        size_t cap=argc>3?stoull(argv[3]):1500000;
        double seconds=argc>5?stod(argv[5]):0;
        auto started=chrono::steady_clock::now();
        auto expired=[&]() {
            return seconds>0 && chrono::duration<double>(chrono::steady_clock::now()-started).count()>=seconds;
        };
        bool complete=true;
        int contents=1<<k;
        Pool p(n,table);
        struct Point { int s,b,r,rule,left,right; bool active; };
        vector<Point> points;
        vector<vector<int>> rows(size_t(m)*contents);
        vector<int> active,positions;
        auto add=[&](int s,int b,int r,int rule=0,int left=-1,int right=-1) {
            auto& row=rows[size_t(s)*contents+b];
            for(int id:row) if(p.subset(r,points[id].r)) return;
            vector<int> kept;
            for(int id:row) {
                if(p.subset(points[id].r,r)) {
                    points[id].active=false;
                    int pos=positions[id],last=active.back();
                    active[pos]=last;positions[last]=pos;
                    active.pop_back();positions[id]=-1;
                } else kept.push_back(id);
            }
            int id=points.size();points.push_back({s,b,r,rule,left,right,true});
            kept.push_back(id);row.swap(kept);
            positions.push_back(active.size());active.push_back(id);
            if(points.size()>cap) throw runtime_error("projected oracle point cap");
        };
        vector<char> seen(size_t(n)*contents,false);
        vector<pair<int,int>> states{{0,0}};seen[0]=true;
        vector<Bits> masks(contents,Bits(p.words));
        for(size_t i=0;i<states.size();i++) {
            auto [s,b]=states[i];masks[b][s/64]|=1ULL<<(s%64);
            for(int a=0;a<k;a++) {
                int z=table[size_t(s)*n+generators[a]],c=b|(1<<a);
                size_t code=size_t(z)*contents+c;
                if(!seen[code]) {seen[code]=true;states.emplace_back(z,c);}
            }
        }
        vector<int> images(contents);
        for(int b=0;b<contents;b++) images[b]=p.intern(masks[b]);
        sort(states.begin(),states.end());
        for(auto [s,b]:states) add(projection[s],b,p.singleton[s]);
        for(size_t todo=0;todo<points.size();todo++) {
            if(expired()) {complete=false;break;}
            if(todo%5000==0) cerr<<"projected progress "<<todo<<'/'<<points.size()<<" active="<<active.size()<<endl;
            Point x=points[todo];if(!x.active) continue;
            if(root_table[size_t(x.s)*m+x.s]==x.s) {
                int power=p.omega(x.r);
                add(x.s,x.b,p.mul(p.mul(power,images[x.b]),power),2,todo);
            }
            // All compatible singleton points are initially present.
            if(p.members[x.r].size()==1 && projection[p.members[x.r][0]]==x.s) continue;
            auto current=active;
            size_t processed=0;
            for(int id:current) {
                if((processed++%512)==0 && expired()) {complete=false;break;}
                Point y=points[id];if(!y.active) continue;
                add(root_table[size_t(x.s)*m+y.s],x.b|y.b,p.mul(x.r,y.r),1,todo,id);
                add(root_table[size_t(y.s)*m+x.s],x.b|y.b,p.mul(y.r,x.r),1,id,todo);
            }
            if(!complete) break;
        }
        vector<int> relation(m,0);
        for(auto x:points) if(x.active) relation[x.s]=p.unite(relation[x.s],x.r);
        size_t pair_count=0;for(int f:relation) pair_count+=p.members[f].size();
        cout<<"{\"complete\":"<<(complete?"true":"false")<<",\"root_size\":"<<m<<",\"rating_size\":"<<n
            <<",\"projected_pairs\":"<<pair_count<<",\"maximal_ratings\":"<<active.size()
            <<",\"additions\":"<<points.size()<<",\"content_states\":"<<states.size()<<"}"<<endl;
        cout<<"{\"projected_sigma2_pairs\":[";bool comma=false;
        for(int r=0;r<m;r++) for(int x:p.members[relation[r]]) {
            if(comma) cout<<',';comma=true;cout<<'['<<r<<','<<x<<']';
        }
        cout<<"],\"maximal_pointed_ratings\":[";comma=false;
        for(int id:active) {
            if(comma) cout<<',';comma=true;auto x=points[id];
            cout<<'['<<x.s<<','<<x.b<<",[";bool inner=false;
            for(int t:p.members[x.r]) {if(inner) cout<<',';inner=true;cout<<t;}
            cout<<"]]";
        }
        cout<<"]}"<<endl;
        if(argc>4 && string(argv[4])!="-") {
            // Every final maximal rating receives a positive derivation.
            // Parents precede children, including inactive historical points.
            vector<char> used(points.size(),false);
            vector<int> pending=active;
            while(!pending.empty()) {
                int id=pending.back();pending.pop_back();
                if(used[id]) continue;
                used[id]=true;
                if(points[id].left>=0) pending.push_back(points[id].left);
                if(points[id].right>=0) pending.push_back(points[id].right);
            }
            vector<int> numbers(points.size(),-1),order;
            for(int id=0;id<int(points.size());id++) if(used[id]) {
                numbers[id]=order.size();order.push_back(id);
            }
            ofstream out(argv[4]);
            out<<"{\"root_size\":"<<m<<",\"rating_size\":"<<n<<",\"generators\":[";
            bool comma=false;
            for(int g:generators) {if(comma) out<<',';comma=true;out<<g;}
            out<<"],\"proofs\":[";comma=false;
            for(int id:order) {
                if(comma) out<<',';comma=true;auto x=points[id];
                out<<'['<<x.s<<','<<x.b<<",[";bool inner=false;
                for(int t:p.members[x.r]) {if(inner) out<<',';inner=true;out<<t;}
                out<<"],"<<x.rule<<','<<(x.left<0?-1:numbers[x.left])
                   <<','<<(x.right<0?-1:numbers[x.right])<<']';
            }
            out<<"],\"maximal_roots\":[";comma=false;
            for(int id:active) {if(comma) out<<',';comma=true;out<<numbers[id];}
            out<<"]}"<<endl;
            if(!out) throw runtime_error("positive certificate write failed");
        }
        // Exit 3 deliberately prevents exact-oracle callers from accepting
        // an unfinished result. Its positive certificate remains valid.
        return complete?0:3;
    } catch(exception const& e) {cerr<<e.what()<<endl;return 2;}
}
