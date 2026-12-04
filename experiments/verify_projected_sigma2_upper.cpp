// Independent upper-certificate checker for Pol(AT) = Sigma_2.
// No saturation is performed. The certificate is accepted only if its
// downward closure contains all trivial states and is closed under every
// product and every alphabetic idempotent-power operation.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

using Bits = std::vector<std::uint64_t>;
struct BitsHash {
  std::size_t operator()(Bits const &v) const {
    std::size_t h = 1469598103934665603ULL;
    for (auto x : v) { h ^= x; h *= 1099511628211ULL; }
    return h;
  }
};

struct Sets {
  int n, words;
  std::vector<int> const &table;
  std::vector<Bits> masks;
  std::vector<std::vector<int>> elements;
  std::unordered_map<Bits, int, BitsHash> indices;
  std::unordered_map<std::uint64_t, int> products;
  Sets(int n_, std::vector<int> const &t) : n(n_), words((n+63)/64), table(t) {}
  int intern(Bits const &mask) {
    auto old = indices.find(mask);
    if (old != indices.end()) return old->second;
    int id = masks.size();
    std::vector<int> row;
    for (int j=0; j<words; ++j) {
      auto b = mask[j];
      while (b) { int k=__builtin_ctzll(b); row.push_back(64*j+k); b &= b-1; }
    }
    masks.push_back(mask); elements.push_back(std::move(row));
    indices.emplace(mask,id);
    return id;
  }
  int single(int x) {
    Bits mask(words); mask[x/64] |= 1ULL << (x%64); return intern(mask);
  }
  bool subset(int a, int b) const {
    for (int j=0; j<words; ++j) if (masks[a][j] & ~masks[b][j]) return false;
    return true;
  }
  int multiply(int a, int b) {
    std::uint64_t key=(std::uint64_t(std::uint32_t(a))<<32)|std::uint32_t(b);
    auto old=products.find(key);
    if (old!=products.end()) return old->second;
    Bits mask(words);
    // No pool insertion occurs while references to its member vectors are used.
    for (int x : elements[a]) for (int y : elements[b]) {
      int z=table[x*n+y]; mask[z/64] |= 1ULL << (z%64);
    }
    int out=intern(mask); products.emplace(key,out); return out;
  }
  int omega(int a) {
    int p=a; std::unordered_set<int> seen;
    while (multiply(p,p)!=p) {
      if (!seen.insert(p).second) throw std::runtime_error("power did not reach an idempotent");
      p=multiply(p,a);
    }
    return p;
  }
};

int main(int argc, char **argv) {
  try {
    if (argc!=4) throw std::runtime_error("usage: checker E-table root-table-and-projection certificate");
    std::ifstream efile(argv[1]); int n,k; efile>>n>>k;
    if (n<=0 || k<0 || k>20) throw std::runtime_error("invalid E header");
    std::vector<int> generators(k), etable(n*n);
    for (auto &x:generators) { efile>>x; if(x<0||x>=n) throw std::runtime_error("invalid generator"); }
    for (auto &x:etable) { efile>>x; if(x<0||x>=n) throw std::runtime_error("invalid E product"); }
    if (!efile) throw std::runtime_error("truncated E table");
    std::ifstream rfile(argv[2]); int m; rfile>>m;
    if (m<=0) throw std::runtime_error("invalid root size");
    std::vector<int> rtable(m*m), projection(n);
    for (auto &x:projection) { rfile>>x; if(x<0||x>=m) throw std::runtime_error("invalid projection"); }
    for (auto &x:rtable) { rfile>>x; if(x<0||x>=m) throw std::runtime_error("invalid root product"); }
    if (!rfile) throw std::runtime_error("truncated root data");
    for (int x=0; x<n; ++x) for(int y=0; y<n; ++y)
      if(projection[etable[x*n+y]]!=rtable[projection[x]*m+projection[y]])
        throw std::runtime_error("projection is not multiplicative");
    if(projection[0]!=0) throw std::runtime_error("projection does not preserve identity");
    for(int x=0;x<n;++x) if(etable[x]!=x||etable[x*n]!=x) throw std::runtime_error("E zero-index is not identity");
    for(int x=0;x<m;++x) if(rtable[x]!=x||rtable[x*m]!=x) throw std::runtime_error("root zero-index is not identity");

    Sets sets(n,etable); int nc=1<<k;
    struct Point { int root,content,rating; };
    std::vector<Point> points;
    std::vector<std::vector<int>> rows(m*nc);
    std::ifstream cfile(argv[3]); int count; cfile>>count;
    if(count<0) throw std::runtime_error("invalid certificate count");
    for(int j=0;j<count;++j) {
      int s,b,l; cfile>>s>>b>>l;
      if(s<0||s>=m||b<0||b>=nc||l<0||l>n) throw std::runtime_error("invalid certificate point");
      Bits mask(sets.words);
      for(int z=0;z<l;++z) { int x;cfile>>x; if(x<0||x>=n) throw std::runtime_error("invalid rating member"); mask[x/64]|=1ULL<<(x%64); }
      if(!cfile) throw std::runtime_error("truncated certificate");
      int f=sets.intern(mask); points.push_back({s,b,f}); rows[s*nc+b].push_back(f);
    }
    auto covers=[&](int s,int b,int f) {
      for(int g:rows[s*nc+b]) if(sets.subset(f,g)) return true;
      return false;
    };
    auto failure=[&](std::string rule,int s,int b,int f) {
      std::cerr<<rule<<" failure at root="<<s<<" content="<<b<<" rating=";
      for(int x:sets.elements[f]) std::cerr<<x<<',';
      std::cerr<<'\n'; throw std::runtime_error("certificate is not an upper bound");
    };

    std::vector<char> seen(n*nc); seen[0]=true;
    std::vector<std::pair<int,int>> states{{0,0}};
    std::vector<Bits> contentMasks(nc,Bits(sets.words));
    for(std::size_t j=0;j<states.size();++j) {
      auto [s,b]=states[j]; contentMasks[b][s/64]|=1ULL<<(s%64);
      int f=sets.single(s);
      if(!covers(projection[s],b,f)) failure("trivial",projection[s],b,f);
      for(int a=0;a<k;++a) {
        int t=etable[s*n+generators[a]], c=b|(1<<a), id=t*nc+c;
        if(!seen[id]) { seen[id]=true; states.emplace_back(t,c); }
      }
    }
    std::vector<int> contentRatings; for(auto const &mask:contentMasks) contentRatings.push_back(sets.intern(mask));
    std::uint64_t products=0,omegas=0;
    for(std::size_t i=0;i<points.size();++i) {
      auto x=points[i];
      if(rtable[x.root*m+x.root]==x.root) {
        int w=sets.omega(x.rating);
        int f=sets.multiply(sets.multiply(w,contentRatings[x.content]),w);
        if(!covers(x.root,x.content,f)) failure("omega",x.root,x.content,f);
        ++omegas;
      }
      for(auto y:points) {
        int s=rtable[x.root*m+y.root], b=x.content|y.content;
        int f=sets.multiply(x.rating,y.rating);
        if(!covers(s,b,f)) failure("product",s,b,f);
        ++products;
      }
      if(i%1000==999) std::cerr<<"checked "<<(i+1)<<'/'<<points.size()<<" points\n";
    }
    std::cout<<"{\"verified_upper\":true,\"root_size\":"<<m
      <<",\"rating_size\":"<<n<<",\"points\":"<<points.size()
      <<",\"trivial_states\":"<<states.size()<<",\"products\":"<<products
      <<",\"omega_rules\":"<<omegas<<",\"projection_products\":"<<std::uint64_t(n)*n<<"}\n";
  } catch(std::exception const &e) { std::cerr<<e.what()<<'\n'; return 2; }
}
