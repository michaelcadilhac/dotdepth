// Independent product-closure checker. No saturation/search code is shared.
// It tests containment directly, without canonicalizing inner products.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Bits = vector<uint64_t>;
struct Rating { Bits bits; vector<int> members; };
struct Point { int root, content, rating; };
struct InnerPoint { int root, content; vector<pair<int,int>> entries; };
struct Checker {
    int n, k, width, contents;
    vector<int> table, generators, singletons;
    vector<Rating> ratings;
    vector<Point> S;
    vector<InnerPoint> U;
    vector<vector<int>> srows, urows;
    unordered_map<uint64_t,Bits> products;
    uint64_t sp=0, up=0, sl=0, ul=0, inner_checks=0;
    int multiply(int s,int t) const { return table[size_t(s)*n+t]; }
    Bits const& product(int f,int g) {
        uint64_t key=(uint64_t(uint32_t(f))<<32)|uint32_t(g);
        auto found=products.find(key);
        if(found!=products.end()) return found->second;
        Bits bits(width);
        for(int s:ratings[f].members) for(int t:ratings[g].members) {
            int u=multiply(s,t);bits[u/64]|=uint64_t(1)<<(u%64);
        }
        if(products.size()>=200000) products.clear();
        return products.emplace(key,std::move(bits)).first->second;
    }
    bool subset(Bits const& a,int b) const {
        for(int i=0;i<width;i++) if(a[i]&~ratings[b].bits[i]) return false;
        return true;
    }
    bool covered_s(Point const& a,Point const& b) {
        int r=multiply(a.root,b.root),c=a.content|b.content;
        Bits const& f=product(a.rating,b.rating);
        for(int i:srows[size_t(r)*contents+c]) if(subset(f,S[i].rating)) return true;
        return false;
    }
    bool inner_product_below(InnerPoint const& a,InnerPoint const& b,InnerPoint const& upper) {
        for(auto [s,f]:a.entries) for(auto [t,g]:b.entries) {
            int r=multiply(s,t);
            auto first=lower_bound(upper.entries.begin(),upper.entries.end(),pair<int,int>{r,-1});
            bool okay=false;
            Bits const& value=product(f,g);
            for(auto it=first;it!=upper.entries.end() && it->first==r;++it)
                if(subset(value,it->second)) {okay=true;break;}
            if(!okay) return false;
        }
        return true;
    }
    bool covered_u(InnerPoint const& a,InnerPoint const& b) {
        int r=multiply(a.root,b.root),c=a.content|b.content;
        for(int i:urows[size_t(r)*contents+c]) if(inner_product_below(a,b,U[i])) return true;
        return false;
    }
    size_t check_grouped_inner_products(vector<int> const& nontrivial) {
        // The large inner domination test depends only on the three inner
        // families. Still check the correct outer root/content row for each
        // product, reusing domination only for identical inner families.
        map<vector<pair<int,int>>,int> classes;
        vector<int> representatives, class_of(U.size());
        for(size_t i=0;i<U.size();i++) {
            auto [entry, fresh]=classes.emplace(U[i].entries,representatives.size());
            if(fresh) representatives.push_back(i);
            class_of[i]=entry->second;
        }
        vector<vector<int>> groups(representatives.size());
        for(int i:nontrivial) groups[class_of[i]].push_back(i);
        vector<uint64_t> last_comparison(groups.size());
        vector<bool> below(groups.size());
        uint64_t comparison=0;
        for(size_t a=0;a<groups.size();a++) {
            if(groups[a].empty()) continue;
            if(a%64==0) cerr<<"U inner groups "<<a<<'/'<<groups.size()<<endl;
            for(size_t b=0;b<groups.size();b++) {
                if(groups[b].empty()) continue;
                comparison++;
                for(int i:groups[a]) for(int j:groups[b]) {
                    int r=multiply(U[i].root,U[j].root),c=U[i].content|U[j].content;
                    bool found=false;
                    for(int candidate:urows[size_t(r)*contents+c]) {
                        int h=class_of[candidate];
                        if(last_comparison[h]!=comparison) {
                            last_comparison[h]=comparison;
                            below[h]=inner_product_below(U[representatives[a]],U[representatives[b]],U[candidate]);
                            inner_checks++;
                        }
                        if(below[h]) {found=true;break;}
                    }
                    if(!found) throw runtime_error("U product");
                    up++;
                }
            }
        }
        return groups.size();
    }
    explicit Checker(istream& in) {
        int nr,ns,nu;in>>n>>k>>nr>>ns>>nu;
        if(!in || n<=0 || k<0 || k>12 || nr<0 || ns<0 || nu<0)
            throw runtime_error("invalid header");
        width=(n+63)/64;contents=1<<k;
        generators.resize(k);table.resize(size_t(n)*n);
        for(int& g:generators) {in>>g;if(g<0 || g>=n) throw runtime_error("generator range");}
        for(int& t:table) {in>>t;if(t<0 || t>=n) throw runtime_error("table range");}
        singletons.assign(n,-1);
        for(int i=0;i<nr;i++) {
            int count;in>>count;if(count<0 || count>n) throw runtime_error("rating count");
            Rating f;f.bits.resize(width);
            for(int j=0;j<count;j++) {
                int t;in>>t;if(t<0 || t>=n) throw runtime_error("rating member");
                f.members.push_back(t);f.bits[t/64]|=uint64_t(1)<<(t%64);
            }
            sort(f.members.begin(),f.members.end());
            if(adjacent_find(f.members.begin(),f.members.end())!=f.members.end())
                throw runtime_error("duplicate rating member");
            if(count==1) singletons[f.members[0]]=i;
            ratings.push_back(std::move(f));
        }
        srows.resize(size_t(n)*contents);urows.resize(size_t(n)*contents);
        for(int i=0;i<ns;i++) {
            Point p;in>>p.root>>p.content>>p.rating;
            if(p.root<0 || p.root>=n || p.content<0 || p.content>=contents || p.rating<0 || p.rating>=nr)
                throw runtime_error("S point range");
            S.push_back(p);srows[size_t(p.root)*contents+p.content].push_back(i);
        }
        for(int i=0;i<nu;i++) {
            InnerPoint p;int count;in>>p.root>>p.content>>count;
            if(p.root<0 || p.root>=n || p.content<0 || p.content>=contents || count<0)
                throw runtime_error("U point range");
            for(int j=0;j<count;j++) {
                int s,f;in>>s>>f;
                if(s<0 || s>=n || f<0 || f>=nr) throw runtime_error("inner point range");
                p.entries.emplace_back(s,f);
            }
            sort(p.entries.begin(),p.entries.end());U.push_back(std::move(p));
            urows[size_t(U.back().root)*contents+U.back().content].push_back(i);
        }
        if(!in) throw runtime_error("truncated certificate");
        string extra;if(in>>extra) throw runtime_error("trailing certificate data");
        for(int g:generators) if(singletons[g]<0) throw runtime_error("missing letter singleton");
    }
    void run(bool group_inner_products) {
        vector<int> nontrivial_s,nontrivial_u;
        for(size_t i=0;i<S.size();i++) {
            auto const& p=S[i];
            if(p.rating!=singletons[p.root]) nontrivial_s.push_back(i);
            for(int a=0;a<k;a++) {
                Point letter{generators[a],1<<a,singletons[generators[a]]};
                if(!covered_s(p,letter) || !covered_s(letter,p)) throw runtime_error("S letter product");
                sl+=2;
            }
        }
        for(size_t i=0;i<U.size();i++) {
            auto const& p=U[i];
            if(p.entries!=vector<pair<int,int>>{{p.root,singletons[p.root]}}) nontrivial_u.push_back(i);
            for(int a=0;a<k;a++) {
                InnerPoint letter{generators[a],1<<a,{{generators[a],singletons[generators[a]]}}};
                if(!covered_u(p,letter) || !covered_u(letter,p)) throw runtime_error("U letter product");
                ul+=2;
            }
        }
        for(int i:nontrivial_s) for(int j:nontrivial_s) {
            if(!covered_s(S[i],S[j])) throw runtime_error("S product");sp++;
        }
        size_t families=0;
        if(group_inner_products) {
            families=check_grouped_inner_products(nontrivial_u);
        } else {
            for(int i:nontrivial_u) for(int j:nontrivial_u) {
                if(!covered_u(U[i],U[j])) throw runtime_error("U product");up++;
            }
        }
        cout<<"{\"verified_products\":true,\"monoid_size\":"<<n
            <<",\"S_ratings\":"<<S.size()<<",\"U_ratings\":"<<U.size()
            <<",\"S_products\":"<<sp<<",\"U_products\":"<<up
            <<",\"S_letter_products\":"<<sl<<",\"U_letter_products\":"<<ul;
        if(group_inner_products) cout<<",\"U_distinct_inner_families\":"<<families
                                     <<",\"U_inner_domination_checks\":"<<inner_checks;
        cout<<"}\n";
    }
};
int main(int argc,char** argv) {
    try {
        bool group_inner_products=argc==3 && string(argv[2])=="--group-inner-products";
        if(argc!=2 && !group_inner_products)
            throw runtime_error("usage: checker INPUT [--group-inner-products]");
        ifstream in(argv[1]);Checker checker(in);checker.run(group_inner_products);return 0;
    } catch(exception const& e) {cerr<<e.what()<<'\n';return 1;}
}
