// Voxel ray tracer for previews: boxes with textures, sun + shadows, ambient occlusion, block light, water, connected textures.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <omp.h>
using namespace std;
struct V{float x,y,z;}; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static inline V operator*(V a,float s){return{a.x*s,a.y*s,a.z*s};} static inline V operator/(V a,float s){return{a.x/s,a.y/s,a.z/s};} static inline V mul(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};} static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline V norm(V a){float l=sqrtf(dot(a,a));return a*(1/l);} static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline float&at(V&v,int i){return (&v.x)[i];} static inline float at(const V&v,int i){return (&v.x)[i];}
struct Face{int tex;float uv[4];int rot;float t[3];int ctm;};
struct Elem{float f[3],t[3];int ax;float ang;float o[3];int resc;int m[3];int uvlock;int kind;Face fc[6];
  float M[9];bool hasM;float R[9];bool hasR;float sc[3];float c2[3];};
struct State{int off,n,solid,light,group;};
struct Tex{int w,h;vector<uint8_t>d;bool alpha;};
int SX,SY,SZ,X0,Y0,Z0;vector<State>st;vector<Elem>el;vector<Tex>tx;vector<vector<int>>ctm;vector<uint16_t>vol;vector<uint8_t>brick;vector<uint8_t>lightmap;
int BX,BY,BZ;static inline size_t I(int x,int y,int z){return((size_t)y*SZ+z)*SX+x;}
int clipA[3]={-1<<20,-1<<20,-1<<20},clipB[3]={1<<20,1<<20,1<<20};
static inline int get(int x,int y,int z){if(x<0||y<0||z<0||x>=SX||y>=SY||z>=SZ)return 0;return vol[I(x,y,z)];}
static inline V appl(const float*M,V v){return{M[0]*v.x+M[1]*v.y+M[2]*v.z,M[3]*v.x+M[4]*v.y+M[5]*v.z,M[6]*v.x+M[7]*v.y+M[8]*v.z};}
static inline V applT(const float*M,V v){return{M[0]*v.x+M[3]*v.y+M[6]*v.z,M[1]*v.x+M[4]*v.y+M[7]*v.z,M[2]*v.x+M[5]*v.y+M[8]*v.z};}
struct Hit{float t;V n;float c[4];int kind;int light;int x,y,z;};
static void matmul(const float*a,const float*b,float*r){float q[9];for(int i=0;i<3;i++)for(int j=0;j<3;j++){q[i*3+j]=0;for(int k=0;k<3;k++)q[i*3+j]+=a[i*3+k]*b[k*3+j];}memcpy(r,q,36);}
// face order: down,up,north,south,west,east
static const int FAX[6]={1,1,2,2,0,0};static const int FSG[6]={-1,1,-1,1,-1,1};
static inline void sample(int ti,float u,float v,float*c){Tex&T=tx[ti];int a=(int)floorf(u*T.w),b=(int)floorf(v*T.h);a=min(max(a,0),T.w-1);b=min(max(b,0),T.h-1);uint8_t*p=&T.d[(b*T.w+a)*4];for(int k=0;k<4;k++)c[k]=p[k]/255.f;}
static inline void faceuv(int d,V p,float&u,float&v){switch(d){case 0:u=p.x;v=1-p.z;break;case 1:u=p.x;v=p.z;break;case 2:u=1-p.x;v=1-p.y;break;case 3:u=p.x;v=1-p.y;break;case 4:u=p.z;v=1-p.y;break;default:u=1-p.z;v=1-p.y;}}
// intersect block state s at cell; o,d in cell-local coordinates
static bool hitState(int id,int cx,int cy,int cz,V o,V d,float tmin,float tmax,Hit&h,bool shadow){
  State&S=st[id];bool any=false;float best=tmax;
  for(int e=S.off;e<S.off+S.n;e++){Elem&E=el[e];if(shadow&&E.kind==1)continue;V lo=o,ld=d;
    if(E.hasM){V c={.5f,.5f,.5f};lo=applT(E.M,o-c)+c;ld=applT(E.M,d);}
    if(E.hasR){V c={E.o[0],E.o[1],E.o[2]},c2={E.c2[0],E.c2[1],E.c2[2]};lo=applT(E.R,lo-c2);ld=applT(E.R,ld);lo.x/=E.sc[0];lo.y/=E.sc[1];lo.z/=E.sc[2];ld.x/=E.sc[0];ld.y/=E.sc[1];ld.z/=E.sc[2];lo=lo+c;}
    float t0=-1e9f,t1=1e9f;int a0=-1;bool miss=false;
    for(int a=0;a<3;a++){float p=at(lo,a),q=at(ld,a);if(fabsf(q)<1e-9f){if(p<E.f[a]-1e-6f||p>E.t[a]+1e-6f){miss=true;break;}continue;}
      float x=(E.f[a]-p)/q,y=(E.t[a]-p)/q;if(x>y)swap(x,y);if(x>t0){t0=x;a0=a;}if(y<t1)t1=y;}
    if(miss||a0<0||t0>t1+1e-5f||t0<tmin||t0>=best)continue;
    int s=at(ld,a0)>0?-1:1;int fd=a0==1?(s<0?0:1):a0==2?(s<0?2:3):(s<0?4:5);Face&F=E.fc[fd];if(F.tex<0)continue;
    V p=lo+ld*t0;float c[4];float u,v;V n={0,0,0};at(n,a0)=s;
    if(E.hasR){n.x/=E.sc[0];n.y/=E.sc[1];n.z/=E.sc[2];n=appl(E.R,n);}if(E.hasM)n=appl(E.M,n);
    int wd=fd;if(E.hasM){wd=fabsf(n.y)>.7?(n.y<0?0:1):fabsf(n.z)>.7?(n.z<0?2:3):(n.x<0?4:5);}
    if(F.ctm>=0){V wp=o+d*t0;faceuv(wd,wp,u,v);u=min(max(u,0.f),.9999f);v=min(max(v,0.f),.9999f);vector<int>&C=ctm[F.ctm];
      static const int UX[6][3]={{1,0,0},{1,0,0},{-1,0,0},{1,0,0},{0,0,1},{0,0,-1}},VX[6][3]={{0,0,-1},{0,0,1},{0,-1,0},{0,-1,0},{0,-1,0},{0,-1,0}};
      const int*U=UX[wd],*W=VX[wd];
      if(C[0]<0){int w=-C[0],hh=-C[1];int a=cx*U[0]+cy*U[1]+cz*U[2],b=cx*W[0]+cy*W[1]+cz*W[2];a=((a%w)+w)%w;b=((b%hh)+hh)%hh;sample(C[2+min((int)C.size()-3,b*w+a)],u,v,c);}
      else{int g=S.group;int su=u<.5f?-1:1,sv=v<.5f?-1:1;auto con=[&](int i,int j){return st[get(cx+U[0]*i+W[0]*j,cy+U[1]*i+W[1]*j,cz+U[2]*i+W[2]*j)].group==g;};
        bool a=con(su,0),b=con(0,sv);int k=a&&b?(con(su,sv)?1:4):a?3:b?2:0;sample(C[k],u,v,c);}
    }else{
      if(E.uvlock&&E.hasM){V wp=o+d*t0;faceuv(wd,wp,u,v);}
      else{faceuv(fd,p,u,v);float du,dv,eu,ev;V A={E.f[0],E.f[1],E.f[2]},B={E.t[0],E.t[1],E.t[2]};faceuv(fd,A,du,dv);faceuv(fd,B,eu,ev);if(du>eu)swap(du,eu);if(dv>ev)swap(dv,ev);
        float fu=eu-du>1e-6?(u-du)/(eu-du):0,fv=ev-dv>1e-6?(v-dv)/(ev-dv):0;float a=fu,b=fv;
        if(F.rot==1){a=fv;b=1-fu;}else if(F.rot==2){a=1-fu;b=1-fv;}else if(F.rot==3){a=1-fv;b=fu;}
        u=F.uv[0]+(F.uv[2]-F.uv[0])*a;v=F.uv[1]+(F.uv[3]-F.uv[1])*b;}
      sample(F.tex,u,v,c);}
    if(c[3]<.1f)continue; if(shadow&&c[3]<.6f)continue;
    h.t=t0;h.n=norm(n);for(int k=0;k<3;k++)h.c[k]=c[k]*F.t[k];h.c[3]=E.kind==1?.55f:c[3];h.kind=E.kind;h.light=S.light;h.x=cx;h.y=cy;h.z=cz;best=t0;any=true;}
  return any;}
static inline bool inclip(int x,int y,int z){return x>=clipA[0]&&y>=clipA[1]&&z>=clipA[2]&&x<=clipB[0]&&y<=clipB[1]&&z<=clipB[2];}
static bool trace(V o,V d,float tmax,Hit&h,bool shadow,float tstart=0){
  // enter volume
  float t0=tstart,t1=tmax;int S[3]={SX,SY,SZ};for(int a=0;a<3;a++){float p=at(o,a),q=at(d,a);if(fabsf(q)<1e-9f){if(p<0||p>=S[a])return false;continue;}float x=-p/q,y=(S[a]-p)/q;if(x>y)swap(x,y);t0=max(t0,x);t1=min(t1,y);}
  if(t0>=t1)return false;float t=t0+1e-4f;V p=o+d*t;int c[3];for(int a=0;a<3;a++)c[a]=min(max((int)floorf(at(p,a)),0),S[a]-1);
  int stp[3];float tm[3],td[3];for(int a=0;a<3;a++){float q=at(d,a);stp[a]=q>0?1:-1;td[a]=fabsf(q)<1e-9f?1e9f:fabsf(1/q);tm[a]=fabsf(q)<1e-9f?1e9f:((q>0?c[a]+1:c[a])-at(o,a))/q;}
  while(true){
    int b=(((c[1]>>3)*BZ)+(c[2]>>3))*BX+(c[0]>>3);
    if(!brick[b]){ // skip the brick
      float te=1e9f;int ax=0;int ec=0;for(int a=0;a<3;a++){float q=at(d,a);if(fabsf(q)<1e-9f)continue;int e=q>0?((c[a]>>3)+1)<<3:(c[a]>>3)<<3;float x=(e-at(o,a))/q;if(x<te){te=x;ax=a;ec=q>0?e:e-1;}}
      t=max(t,te);if(t>=t1)return false;p=o+d*t;
      for(int a=0;a<3;a++){if(a==ax)c[a]=ec;else{int lo=(c[a]>>3)<<3;c[a]=min(max((int)floorf(at(p,a)),lo),lo+7);}
        if(c[a]<0||c[a]>=S[a])return false;float q=at(d,a);tm[a]=fabsf(q)<1e-9f?1e9f:((q>0?c[a]+1:c[a])-at(o,a))/q;}
      continue;}
    int id=vol[I(c[0],c[1],c[2])];
    if(id&&st[id].n&&inclip(c[0],c[1],c[2])){V l=o-V{(float)c[0],(float)c[1],(float)c[2]};if(hitState(id,c[0],c[1],c[2],l,d,tstart,tmax,h,shadow))return true;}
    int a=tm[0]<tm[1]?(tm[0]<tm[2]?0:2):(tm[1]<tm[2]?1:2);t=tm[a];if(t>=t1)return false;c[a]+=stp[a];if(c[a]<0||c[a]>=S[a])return false;tm[a]+=td[a];}
}
struct Rng{uint32_t s;float f(){s^=s<<13;s^=s>>17;s^=s<<5;return (s>>8)*(1.f/16777216);}};
int night=0;V sun;V sunC,skyA,skyH,skyZ;float fogd=900;
static V sky(V d){float k=max(0.f,d.y);V c=skyH*(1-powf(k,.45f))+skyZ*powf(k,.45f);if(d.y<0)c=skyH*(1+d.y*.35f);float s=max(0.f,dot(d,sun));c=c+sunC*(powf(s,night?900:350)*(night?.8f:1.5f)+powf(s,12)*.10f);return c;}
static V shade(V o,V d,Rng&r,int ao,int depth);
static float bl(int x,int y,int z){if(x<0||y<0||z<0||x>=SX||y>=SY||z>=SZ)return 0;return lightmap[I(x,y,z)]/15.f;}
static V surf(const Hit&h,V p,V d,Rng&r,int ao,int depth){V n=h.n;if(dot(n,d)>0)n=n*-1;V alb={h.c[0],h.c[1],h.c[2]};alb={powf(alb.x,2.2f),powf(alb.y,2.2f),powf(alb.z,2.2f)};
  V q=p+n*2e-3f;V L={0,0,0};float nl=dot(n,sun);if(nl>0){Hit s;V sd=norm(sun+V{r.f()-.5f,r.f()-.5f,r.f()-.5f}*.02f);if(!trace(q,sd,600,s,true))L=L+sunC*nl;}
  V amb={0,0,0};for(int i=0;i<ao;i++){float a=6.2831853f*r.f(),b=r.f();float rr=sqrtf(b);V t=fabsf(n.y)>.9?V{1,0,0}:V{0,1,0};V u=norm(cross(t,n)),w=cross(n,u);V dd=norm(u*(rr*cosf(a))+w*(rr*sinf(a))+n*sqrtf(1-b));Hit s;
    if(trace(q,dd,48,s,true)){float k=.16f;amb=amb+mul(V{powf(s.c[0],2.2f),powf(s.c[1],2.2f),powf(s.c[2],2.2f)},skyA)*k*(s.t/(s.t+4))*2.f;if(s.light>7)amb=amb+V{1.f,.78f,.5f}*(s.light/15.f)*.6f/(1+s.t*.35f);}else amb=amb+mul(skyA,dd.y>0?V{1,1,1}:V{.55f,.55f,.5f});}
  amb=amb*(1.f/max(1,ao));L=L+amb;int lx=(int)floorf(q.x+n.x*.3f),ly=(int)floorf(q.y+n.y*.3f),lz=(int)floorf(q.z+n.z*.3f);
  float b=bl(lx,ly,lz);b=max(b,bl(h.x,h.y,h.z)*.95f);float bb=b*b*(night?1.0f:.8f);L=L+V{1.f,.74f,.42f}*bb*1.25f;L=L+V{.02f,.02f,.025f};
  if(h.light>0)L=L+V{1.f,.9f,.72f}*(h.light/15.f)*1.3f;return mul(alb,L);}
static V shade(V o,V d,Rng&r,int ao,int depth){V acc={0,0,0};float w=1;float ts=0;float first=-1;for(int i=0;i<6;i++){Hit h;if(!trace(o,d,3000,h,false,ts)){acc=acc+sky(d)*w;break;}
    V p=o+d*h.t;if(first<0)first=h.t;V c;
    if(h.kind==1){float f=powf(1-fabsf(dot(d,h.n)),4)*.6f+.05f;V rd=d-h.n*(2*dot(d,h.n));V wc={.03f,.16f,.30f};wc=mul(wc,skyA+sunC*.35f)*1.3f;c=wc*(1-f)+sky(rd)*f*.8f;float a=.72f;acc=acc+c*(w*a);w*=1-a;
      // skip the rest of the water body
      float t=h.t+1e-3f;for(int k=0;k<40;k++){V q=o+d*(t+.5f);int id=get((int)floorf(q.x),(int)floorf(q.y),(int)floorf(q.z));bool wat=false;if(id&&st[id].n&&el[st[id].off].kind==1)wat=true;if(!wat)break;t+=.5f;w*=.93f;}ts=t;
      if(w<.03f)break;continue;}
    c=surf(h,p,d,r,ao,depth);float fg=1-expf(-h.t/fogd*.9f);fg*=.7f;c=c*(1-fg)+skyH*fg;float a=h.c[3]>.95f?1:h.c[3];acc=acc+c*(w*a);w*=1-a;if(w<.03f)break;ts=h.t+2e-3f;}
  return acc;}
int main(int argc,char**argv){
  string in=argv[1],out=argv[2];float cam[5]={0,0,0,0,0};float fov=70;int W=1280,H=720,spp=2,ao=3,th=3;float az=135,elv=48;int ortho=0;float osz=100;
  for(int i=3;i<argc;i++){string a=argv[i];auto nx=[&](){return atof(argv[++i]);};
    if(a=="--cam")for(int k=0;k<5;k++)cam[k]=nx();else if(a=="--fov")fov=nx();else if(a=="--size"){W=nx();H=nx();}else if(a=="--spp")spp=nx();else if(a=="--ao")ao=nx();else if(a=="--threads")th=nx();else if(a=="--sun"){az=nx();elv=nx();}
    else if(a=="--night")night=1;else if(a=="--fog")fogd=nx();else if(a=="--ortho"){ortho=1;osz=nx();}else if(a=="--clip"){for(int k=0;k<3;k++)clipA[k]=nx();for(int k=0;k<3;k++)clipB[k]=nx();}}
  FILE*f=fopen(in.c_str(),"rb");char mg[4];int hd[10];if(!f||fread(mg,1,4,f)!=4||fread(hd,4,10,f)!=10)return 1;SX=hd[0];SY=hd[1];SZ=hd[2];X0=hd[3];Y0=hd[4];Z0=hd[5];st.resize(hd[6]);el.resize(hd[7]);tx.resize(hd[8]);ctm.resize(hd[9]);
  auto R=[&](void*p,size_t n){if(fread(p,1,n,f)!=n){fprintf(stderr,"short file\n");exit(1);}};
  for(auto&s:st)R(&s,20);
  for(auto&e:el){R(e.f,12);R(e.t,12);R(&e.ax,4);R(&e.ang,4);R(e.o,12);R(&e.resc,4);R(e.m,12);R(&e.uvlock,4);R(&e.kind,4);for(int q=0;q<3;q++)e.c2[q]=e.o[q];if(e.ax==9){R(e.R,36);R(e.c2,12);}for(auto&q:e.fc){R(&q.tex,4);R(q.uv,16);R(&q.rot,4);R(q.t,12);R(&q.ctm,4);}
    e.hasM=e.m[0]||e.m[1]||e.m[2];float a=-e.m[0]*M_PI/180,b=-e.m[1]*M_PI/180,g=-e.m[2]*M_PI/180;float RX[9]={1,0,0,0,cosf(a),-sinf(a),0,sinf(a),cosf(a)},RY[9]={cosf(b),0,sinf(b),0,1,0,-sinf(b),0,cosf(b)},RZ[9]={cosf(g),-sinf(g),0,sinf(g),cosf(g),0,0,0,1};matmul(RX,RZ,e.M);matmul(RY,e.M,e.M);
    e.hasR=e.ax>=0;if(e.ax==9){for(int q=0;q<3;q++)e.sc[q]=1;}else if(e.hasR){float c=cosf(e.ang),s=sinf(e.ang);float A[3][9]={{1,0,0,0,c,-s,0,s,c},{c,0,s,0,1,0,-s,0,c},{c,-s,0,s,c,0,0,0,1}};memcpy(e.R,A[e.ax],36);float k=e.resc?1/fabsf(cosf(e.ang)):1;for(int q=0;q<3;q++)e.sc[q]=q==e.ax?1:k;}}
  for(auto&c:ctm){int n;R(&n,4);c.resize(n);R(c.data(),4*n);}
  for(auto&t:tx){R(&t.w,4);R(&t.h,4);t.d.resize(t.w*t.h*4);R(t.d.data(),t.d.size());}
  vol.resize((size_t)SX*SY*SZ);R(vol.data(),vol.size()*2);fclose(f);omp_set_num_threads(th);
  BX=(SX+7)/8;BY=(SY+7)/8;BZ=(SZ+7)/8;brick.assign((size_t)BX*BY*BZ,0);for(int y=0;y<SY;y++)for(int z=0;z<SZ;z++)for(int x=0;x<SX;x++){int id=vol[I(x,y,z)];if(id&&st[id].n)brick[((y>>3)*BZ+(z>>3))*BX+(x>>3)]=1;}
  // block light flood fill
  lightmap.assign(vol.size(),0);vector<vector<uint32_t>>q(16);for(size_t i=0;i<vol.size();i++){int l=st[vol[i]].light;if(l>0){lightmap[i]=l;q[l].push_back(i);}}
  for(int l=15;l>1;l--)for(size_t k=0;k<q[l].size();k++){uint32_t i=q[l][k];if(lightmap[i]!=l)continue;int x=i%SX,z=(i/SX)%SZ,y=i/((size_t)SX*SZ);const int D[6][3]={{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1}};for(auto&d:D){int a=x+d[0],b=y+d[1],c=z+d[2];if(a<0||b<0||c<0||a>=SX||b>=SY||c>=SZ)continue;size_t j=I(a,b,c);if(st[vol[j]].solid)continue;if(lightmap[j]<l-1){lightmap[j]=l-1;q[l-1].push_back(j);}}}
  float A=az*M_PI/180,B=elv*M_PI/180;sun=norm(V{sinf(A)*cosf(B),sinf(B),-cosf(A)*cosf(B)});
  if(night){sunC={.10f,.13f,.22f};skyA={.035f,.045f,.085f};skyH={.05f,.07f,.14f};skyZ={.008f,.012f,.035f};}else{sunC={2.5f,2.25f,1.85f};skyA={.62f,.74f,.98f};skyH={.62f,.78f,.98f};skyZ={.13f,.30f,.72f};if(elv<20){sunC={2.6f,1.7f,.95f};skyA={.55f,.55f,.72f};skyH={.98f,.70f,.50f};skyZ={.20f,.28f,.58f};}}
  float yaw=cam[3]*M_PI/180,pit=cam[4]*M_PI/180;V fw={-sinf(yaw)*cosf(pit),-sinf(pit),cosf(yaw)*cosf(pit)};V rt=norm(cross(fw,V{0,1,0}));if(fabsf(fw.y)>.999f)rt={-cosf(yaw),0,-sinf(yaw)};V up=cross(rt,fw);V o={cam[0]-X0,cam[1]-Y0,cam[2]-Z0};float k=tanf(fov*M_PI/360);
  vector<uint8_t>img(W*H*3);
  #pragma omp parallel for schedule(dynamic,4)
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){V c={0,0,0};Rng r{(uint32_t)(y*7919+x*104729+1)*2654435761u|1};for(int s=0;s<spp;s++){float jx=spp>1?r.f():.5f,jy=spp>1?r.f():.5f;float u=(2*(x+jx)/W-1)*W/H,v=1-2*(y+jy)/H;V oo=o,d;if(ortho){oo=o+rt*(u*osz/2)+up*(v*osz/2);d=fw;}else d=norm(fw+rt*(u*k)+up*(v*k));V q=shade(oo,d,r,ao,0);
      c=c+V{min(q.x,8.f),min(q.y,8.f),min(q.z,8.f)};}
    c=c*(1.f/spp);float ex=night?1.9f:.62f;float v[3]={c.x*ex,c.y*ex,c.z*ex};for(int i=0;i<3;i++){float a=v[i];a=(a*(2.51f*a+.03f))/(a*(2.43f*a+.59f)+.14f);a=powf(min(max(a,0.f),1.f),1/2.2f);img[(y*W+x)*3+i]=(uint8_t)(a*255+.5f);}}
  f=fopen(out.c_str(),"wb");fprintf(f,"P6\n%d %d\n255\n",W,H);fwrite(img.data(),1,img.size(),f);fclose(f);return 0;}
