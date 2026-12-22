// cheapest path through a block volume: cost per cell (0 = closed, 1..250), from any source cell to the nearest target cell (Dial's buckets)
#include <cstdint>
#include <cstring>
#include <vector>
extern "C" int route(const uint8_t* cost,int ny,int nz,int nx,const uint32_t* src,int ns,const uint8_t* target,uint32_t* out,int cap,int64_t* total){
  const size_t N=(size_t)ny*nz*nx; std::vector<uint32_t> dist(N,0xffffffffu); std::vector<uint8_t> prev(N,255); std::vector<std::vector<uint32_t>> bucket(256);
  const int64_t step[6]={1,-1,(int64_t)nx,-(int64_t)nx,(int64_t)nx*nz,-(int64_t)nx*nz};
  for(int i=0;i<ns;i++){ dist[src[i]]=0; bucket[0].push_back(src[i]); }
  size_t open=ns; uint32_t d=0;
  while(open){ auto& b=bucket[d&255];
    for(size_t k=0;k<b.size();k++){ uint32_t c=b[k]; open--; if(dist[c]!=d) continue;
      if(target[c]){ int n=0; uint32_t q=c; *total=d; while(n<cap){ out[n++]=q; if(prev[q]==255) return n; q=(uint32_t)((int64_t)q-step[prev[q]]); } return -2; }
      int x=c%nx,z=(c/nx)%nz,y=c/((size_t)nx*nz);
      for(int s=0;s<6;s++){ if((s==0&&x==nx-1)||(s==1&&x==0)||(s==2&&z==nz-1)||(s==3&&z==0)||(s==4&&y==ny-1)||(s==5&&y==0)) continue;
        uint32_t t=(uint32_t)((int64_t)c+step[s]); int w=cost[t]; if(!w && !target[t]) continue; if(!w) w=1; if(d+w<dist[t]){ dist[t]=d+w; prev[t]=s; bucket[(d+w)&255].push_back(t); open++; } } }
    b.clear(); d++; }
  return -1; }
