// greedy box cover with overpainting.  in: sx sy sz n | T[int32] (>=0 state, -1 leave the world, -2 hidden rock to fill, -3 hidden rock that may be repainted) | rank[n] | rock[n]
// out: count | (state x0 y0 z0 x1 y1 z1)*  in painting order
#include <cstdio>
#include <vector>
#include <cstdint>
#include <algorithm>
#include <numeric>
using namespace std; typedef int32_t I;
int sx,sy,sz,n; vector<I> T,rk,rock; vector<uint8_t> done; vector<I> out; const int LIM=32768;
inline size_t at(int x,int y,int z){return ((size_t)y*sz+z)*sx+x;}
struct Bx{int a[3],b[3];};
int S,R; bool RK;
inline bool okc(size_t c){ I t=T[c]; if(t==S) return true; if(t>=0) return rk[t]>R; if(t==-1) return false; return RK; }
inline bool want(size_t c){ return !done[c] && (T[c]==S || (S==n && T[c]==-2)); }
bool face(const Bx&q,int ax,int pos,int&g){ // all cells of the layer at pos along ax allowed?
  Bx r=q; r.a[ax]=r.b[ax]=pos; for(int y=r.a[1];y<=r.b[1];y++)for(int z=r.a[2];z<=r.b[2];z++){ size_t c=at(r.a[0],y,z); for(int x=r.a[0];x<=r.b[0];x++,c++){ if(!okc(c)) return false; if(want(c)) g++; } } return true; }
int dim(int ax){return ax==0?sx:ax==1?sy:sz;}
int main(int c,char**v){ FILE*f=fopen(v[1],"rb"); I h[4]; fread(h,4,4,f); sx=h[0];sy=h[1];sz=h[2];n=h[3]; size_t N=(size_t)sx*sy*sz; T.resize(N); fread(T.data(),4,N,f); rk.resize(n+1); rock.resize(n+1); fread(rk.data(),4,n,f); fread(rock.data(),4,n,f); fclose(f);
  done.assign(N,0); vector<vector<uint32_t>> cells(n+1); for(size_t i=0;i<N;i++){ if(T[i]>=0) cells[T[i]].push_back(i); else if(T[i]==-2) cells[n].push_back(i); }
  vector<int> ord(n); iota(ord.begin(),ord.end(),0); sort(ord.begin(),ord.end(),[](int a,int b){return rk[a]<rk[b];}); 
  static const int P[6][3]={{0,2,1},{0,1,2},{2,0,1},{2,1,0},{1,0,2},{1,2,0}}; long tot=0;
  auto run=[&](int s){ S=s; R=s==n?-1:rk[s]; RK=s==n||rock[s]; for(uint32_t i0:cells[s]){ if(done[i0]) continue; int x=i0%sx,z=(i0/sx)%sz,y=i0/sx/sz; Bx best; int bg=-1; long bv=0;
      for(int p=0;p<6;p++){ Bx q; q.a[0]=q.b[0]=x;q.a[1]=q.b[1]=y;q.a[2]=q.b[2]=z; int g=1; for(int k=0;k<3;k++){ int ax=P[p][k]; long area=1; for(int j=0;j<3;j++) if(j!=ax) area*=q.b[j]-q.a[j]+1; int miss=0;
          // forward, then backward; stop when a run of layers brings nothing new
          for(int dir=1;dir>=-1;dir-=2){ Bx keep=q; int kg=g; miss=0; for(;;){ int pos=dir>0?q.b[ax]+1:q.a[ax]-1; if(pos<0||pos>=dim(ax)||area*(q.b[ax]-q.a[ax]+2)>LIM) break; int gg=0; if(!face(q,ax,pos,gg)) break; if(dir>0) q.b[ax]=pos; else q.a[ax]=pos; g+=gg; if(gg){keep=q;kg=g;miss=0;} else if(++miss>12) break; } q=keep; g=kg; } }
        long vol=(long)(q.b[0]-q.a[0]+1)*(q.b[1]-q.a[1]+1)*(q.b[2]-q.a[2]+1); if(g>bg||(g==bg&&vol<bv)){bg=g;bv=vol;best=q;} }
      for(int yy=best.a[1];yy<=best.b[1];yy++)for(int zz=best.a[2];zz<=best.b[2];zz++){ size_t c=at(best.a[0],yy,zz); for(int xx=best.a[0];xx<=best.b[0];xx++,c++){ if(T[c]==s||(RK&&T[c]==-2)) done[c]=1; } }
      out.push_back(s); for(int j:{0,1,2}) out.push_back(best.a[j]); for(int j:{0,1,2}) out.push_back(best.b[j]); tot++; } };
  // a cell painted over by a rarer state later must not count as done before its own turn: done is only set for the state itself
  run(n); long t0=tot; for(int s:ord) if(cells[s].size()) run(s);
  // hidden rock that later boxes of rock did not repaint is fine; count the rest
  size_t left=0; for(size_t i=0;i<N;i++) if((T[i]>=0||T[i]==-2)&&!done[i]) left++; fprintf(stderr,"boxes %ld (rock %ld), cells left %zu\n",tot,t0,left);
  f=fopen(v[2],"wb"); I k=out.size()/7; fwrite(&k,4,1,f); fwrite(out.data(),4,out.size(),f); fclose(f); }
