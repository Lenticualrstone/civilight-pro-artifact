"""(규칙 예외) 액체 은 모핑 · 밀랍 봉인 — WebGL 조각 셰이더 두 개를 컨텍스트 하나로 그린다.

- 컨텍스트 하나(화면 밖 캔버스)에서 그린 뒤 각 무대의 2D 캔버스로 옮겨 찍는다(안드로이드 크롬의 WebGL 컨텍스트 한도 8개 대비).
- 보이는 무대만 그린다(IntersectionObserver), 탭이 숨으면 멈춘다(visibilitychange).
- 동작 줄이기(페이지 단추 · prefers-reduced-motion)면 끝 프레임 정지 그림, 재생 단추는 150ms 교차 페이드.
- WebGL이 없거나 컨텍스트를 잃으면 대체 설명이 보인다.
- 이 파일이 내는 CSS · HTML · JS는 모두 /*rx:begin*/ … /*rx:end*/ 또는 <!--rx:begin--> … <!--rx:end--> 안에 있다.
  check_colors.py는 이 블록만 색 검사에서 뺀다(셰이더의 float 색 · 진홍 밀랍).
- 기법 출처(research/detective-blur-chrome-seal.md): smin · 사면체 법선 · 코사인 팔레트 = Inigo Quilez(기술 코드 조각 MIT),
  프레넬 = Schlick 근사, 박막 간섭 = 광로차 원리(Belcour & Barla 2017 · Zucconi)를 코사인 팔레트로 근사. Shadertoy 코드는 옮기지 않았다.
"""
from base import L, D, ic

RXB, RXE = "/*rx:begin*/", "/*rx:end*/"
HXB, HXE = "<!--rx:begin-->", "<!--rx:end-->"

# 토큰에서 가져오는 색(빌드 때 hex 그대로 — 모두 탐정 토큰 값)
TOK = {"glow": L["glow"], "markL": L["markL"], "accB": L["accB"], "ink": L["ink"], "acc": L["acc"], "mark": L["mark"],
       "hud": D["ink"], "hud2": D["acc"], "night": D["bg"]}

VS = "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}"

HEAD = """#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
"""

# ───────── 액체 은(크롬 · 수은) ─────────
CHROME = HEAD + r"""
uniform vec2 uRes; uniform float uT; uniform float uS; uniform vec3 uK1; uniform vec3 uK2;
#define TAU 6.2831853
// smooth minimum — Inigo Quilez, MIT (iquilezles.org/articles/smin)
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
// 열린 원환(capped torus, IQ distfunctions) — 「C」 · 돋보기 테
float sdCT(vec3 p,vec2 sc,float ra,float rb){p.x=abs(p.x);float k=(sc.y*p.x>sc.x*p.y)?dot(p.xy,sc):length(p.xy);return sqrt(max(dot(p,p)+ra*ra-2.*ra*k,0.))-rb;}
float sdCap(vec3 p,vec3 a,vec3 b,float ra,float rb){vec3 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h)-mix(ra,rb,h);}
vec3 OBJ(vec3 p){p.xz*=rot(.42*sin(uT*.31)+.18);p.yz*=rot(.16*sin(uT*.23)-.08);return p;}
const vec3 C0=vec3(-.15,.16,0.);
float mapO(vec3 p){
  p=OBJ(p);
  float sA=clamp(uS,0.,1.),sB=clamp(uS-1.,0.,1.);
  float w=.07*sin(2.6*p.x+1.4*uT)*sin(2.2*p.y+1.8*uT+1.)*sin(2.8*p.z+1.2*uT+2.);
  float blob=length(p*vec3(1.,1.06,1.18))-.72+w;
  vec3 q=p-C0;
  float an=mix(2.38,3.1416,smoothstep(0.,1.,sB));
  float ring=sdCT(vec3(q.y,-q.x,q.z),vec2(sin(an),cos(an)),.55,mix(.135,.118,sB));
  vec3 dir=vec3(.7071,-.7071,0.);
  float hd=sdCap(p,C0+dir*.62,C0+dir*mix(.66,1.22,sB),.085,.125)+(1.-sB)*.25;
  float mg=smin(ring,hd,.09);
  mg+=.016*sin(11.*length(q.xy)-7.*uT)*(4.*sA*(1.-sA)+4.*sB*(1.-sB));
  float d=mix(blob,mg,smoothstep(0.,1.,sA));
  for(int i=0;i<5;i++){
    float fi=float(i);
    float a=uT*(.55+.12*fi)+fi*1.2566;
    vec3 o=vec3(cos(a)*(1.08+.12*sin(fi*2.1+uT)),sin(a*1.3+fi)*.52,sin(a)*.45);
    float ta=fi*1.2566+.9;
    vec3 tg=C0+vec3(cos(ta),sin(ta),0.)*.55;
    vec3 ps=mix(o,tg,smoothstep(0.,.9,sA));
    float r=mix(.07+.035*sin(fi*3.7),-.4,smoothstep(.55,1.,sA));
    d=smin(d,length(p-ps)-r,.26);
  }
  return d;
}
// 사면체 법선 — Inigo Quilez, MIT (iquilezles.org/articles/normalsSDF)
vec3 nrm(vec3 p){const vec2 k=vec2(1.,-1.);float h=.0012;
  return normalize(k.xyy*mapO(p+k.xyy*h)+k.yyx*mapO(p+k.yyx*h)+k.yxy*mapO(p+k.yxy*h)+k.xxx*mapO(p+k.xxx*h));}
float hitS(vec3 ro,vec3 rd,float R){float b=dot(ro,rd),c=dot(ro,ro)-R*R,h=b*b-c;return h<0.?-1.:-b-sqrt(h);}
float march(vec3 ro,vec3 rd,float tmax){
  float t0=hitS(ro,rd,1.75);if(t0<0.&&dot(ro,ro)>3.1)return -1.;if(t0>tmax)return -1.;
  float t=max(t0,0.);
  for(int i=0;i<110;i++){float h=mapO(ro+rd*t);if(h<.0007+.0012*t)return t;t+=h*.72;if(t>tmax)break;}
  return -1.;
}
// 스튜디오 조명(절차적 환경 맵): 위 큰 소프트박스 · 왼쪽 띠 · 오른쪽 테두리 띠(보라) · 작은 점광 · 바닥 금빛 되비침
float sbox(vec3 r,vec3 dir,vec2 sz,float sf){float d=dot(r,dir);if(d<=0.)return 0.;vec3 rp=r/d;
  vec3 rt=normalize(cross(dir,vec3(0.,0.,1.)+vec3(.001,0.,0.)));vec3 up=cross(rt,dir);vec2 q=vec2(dot(rp,rt),dot(rp,up));
  vec2 e=abs(q)-sz;return 1.-smoothstep(-sf,sf,max(e.x,e.y));}
vec3 env(vec3 r){
  vec3 c=vec3(.002,.0022,.003)+vec3(.01,.011,.016)*exp(-abs(r.y)*6.);
  float kb=sbox(r,normalize(vec3(.25,1.,.3)),vec2(.85,.38),.2);
  c+=vec3(1.,.985,.96)*3.4*kb*(.55+.45*smoothstep(-.6,.9,r.x+r.z));
  c+=vec3(1.)*1.6*sbox(r,normalize(vec3(-.6,.7,-.5)),vec2(.22,.16),.05);
  c+=vec3(.62,.82,1.)*2.4*sbox(r,normalize(vec3(-1.,.12,.32)),vec2(.07,1.3),.04);
  c+=uK1*3.6*sbox(r,normalize(vec3(1.,.05,-.35)),vec2(.05,1.1),.035);
  c+=vec3(.95,.97,1.)*.9*exp(-abs(r.y-.03)*70.)*smoothstep(-.2,.6,-r.z);
  c+=vec3(1.)*16.*smoothstep(.9965,.9995,dot(r,normalize(vec3(-.45,.62,.75))));
  c+=uK2*.22*smoothstep(-.1,-.7,r.y);
  return c;
}
vec3 chrome(vec3 p,vec3 rd,vec3 n){
  vec3 r=reflect(rd,n);float ct=clamp(dot(n,-rd),0.,1.);
  vec3 F0=vec3(.74,.76,.8);vec3 F=F0+(1.-F0)*pow(1.-ct,5.);
  vec3 po=OBJ(p);
  float th=.5+.5*sin(po.x*2.3+po.y*3.1-uT*.6)*sin(po.z*2.7+po.y*1.3+uT*.4);
  // 박막 간섭 근사 — 광로차(두께 × cosθ)를 코사인 팔레트(IQ palettes, MIT)로
  vec3 film=.5+.5*cos(TAU*(vec3(0.,.33,.67)+th*.85+(1.-ct)*1.15));
  float fa=.14+.46*pow(1.-ct,1.6);
  vec3 c=env(r)*F*mix(vec3(1.),film*1.3,fa);
  float ao=clamp(mapO(p+n*.16)/.16,0.,1.);
  return c*(.35+.65*ao);
}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
float h21(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){
  vec2 uv=(gl_FragCoord.xy-.5*uRes)/min(uRes.x*.62,uRes.y);
  vec3 ro=vec3(0.,.25,6.2);vec3 ta=vec3(0.,-.12,0.);
  vec3 ww=normalize(ta-ro),uu=normalize(cross(ww,vec3(0.,1.,0.))),vv=cross(uu,ww);
  vec3 rd=normalize(uv.x*uu+uv.y*vv+2.05*ww);
  vec3 bg=vec3(.0006,.0007,.001)+vec3(.0016,.0018,.0028)*max(1.-length(uv),0.);vec3 col=bg;
  float t=march(ro,rd,10.);
  float fy=-1.06;float tp=rd.y<0.?(fy-ro.y)/rd.y:-1.;
  if(t>0.&&(tp<0.||t<tp)){vec3 p=ro+rd*t;col=chrome(p,rd,nrm(p));}
  else if(tp>0.){
    vec3 pf=ro+rd*tp;vec2 q=pf.xz;
    vec3 fc=bg;
    vec3 r2=reflect(rd,vec3(0.,1.,0.));
    float t2=march(pf+r2*.01,r2,4.);
    if(t2>0.){vec3 p2=pf+r2*t2;fc+=chrome(p2,r2,nrm(p2))*.3*exp(-t2*.9);}
    else fc+=env(r2)*.035;
    vec2 qq=q*vec2(1.,1.4)-vec2(.12,-.05);
    float m=exp(-dot(qq,qq)*1.35);
    float c1=abs(sin(q.x*6.5+sin(q.y*4.8+uT*.9)*1.4+uT*.55));
    float c2=abs(sin(q.y*7.2+sin(q.x*4.1-uT*.7)*1.6-uT*.35));
    float ca=pow(1.-min(c1,c2),9.)+.35*pow(1.-max(c1,c2),14.);
    vec3 ctint=.68+.32*cos(TAU*(vec3(0.,.33,.67)+q.x*.35+q.y*.2+uT*.05));
    fc+=ctint*ca*m*.42*(.55+.45*smoothstep(.3,1.5,uS));
    fc*=1.-.75*exp(-dot(qq,qq)*4.5);
    col=mix(bg,fc,exp(-max(tp-5.6,0.)*.9));
  }
  col*=1.-.42*dot(uv,uv);
  col=aces(col*1.05);
  col=pow(col,vec3(1./2.2));
  col+=(h21(gl_FragCoord.xy+fract(uT))-.5)/255.;
  gl_FragColor=vec4(col,1.);
}
"""

# ───────── 밀랍 봉인(위에서 본 높이장 + 조명) ─────────
SEAL = HEAD + r"""
uniform vec2 uRes; uniform float uT; uniform float uB; uniform vec3 uAlb; uniform vec3 uSpec; uniform float uMet; uniform vec3 uPaper; uniform sampler2D uEmb; uniform float uZoom; uniform float uQs;   // uQs = 그림자 표본 수(0이면 4)
float h21(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1.,0.)),f.x),mix(h21(i+vec2(0.,1.)),h21(i+vec2(1.,1.)),f.x),f.y);}
float eo(float x){return 1.-pow(1.-clamp(x,0.,1.),3.);}
// 붓기 · 누르기 · 떼기 · 굳기
float pour(){return eo(uT/.36);}
float press(){return smoothstep(.40,.50,uT);}
float wet(){return 1.-smoothstep(.6,1.,uT);}
float edgeR(float th){
  float w=(1.-pour())*.05*sin(6.*th+uT*40.);
  float r=1.+.05*sin(3.*th+1.3)+.03*sin(5.*th+.4)+.02*sin(8.*th+2.1)+.012*sin(13.*th+.7)+.006*sin(29.*th+1.9)+w;
  float dt=atan(sin(th+.62),cos(th+.62));
  return r+.15*exp(-dt*dt/.028);
}
const float RS=.64;
float Hs(vec2 p){
  float r=length(p),th=atan(p.y,p.x);
  float R=edgeR(th)*(.16+.84*pour())*(1.+.05*press());
  float e=R-r;
  if(e<0.)return 0.;
  float pd=.2*(1.-exp(-e/.085))+.05*smoothstep(R*.92,R*.55,r)+.12*(1.-press())*clamp(1.-r*r/(R*R),0.,1.);
  float pr=press();
  if(pr<=0.)return pd;
  float inside=1.-smoothstep(RS-.012,RS+.006,r);
  float emb=texture2D(uEmb,p/(RS*2.)+.5).r;
  float hin=.19+.085*emb;
  float hout=pd+.115*exp(-pow((r-RS-.065)/.07,2.))*(1.-exp(-e/.05));
  return mix(pd,mix(hout,hin,inside),pr);
}
// 풀기: 금(5줄) → 조각이 바깥으로 밀려남
const vec2 CO=vec2(.07,-.05);
float ca(int i){if(i==0)return .38;if(i==1)return 1.62;if(i==2)return 2.71;if(i==3)return 3.98;return 5.13;}
float jag(float rr,float fi){return .022*sin(rr*21.+fi*4.1)+.011*sin(rr*47.+fi*7.3)+.006*sin(rr*93.+fi);}
float sd(vec2 v,int i){float a=ca(i);float rr=length(v);return v.y*cos(a)-v.x*sin(a)-jag(rr,float(i));}
float crackT(){return smoothstep(0.,.34,uB);}
float sep(){return eo((uB-.34)/.66);}
float groove(vec2 p){
  if(uB<=0.)return 0.;
  vec2 v=p-CO;float rr=length(v);float g=0.;
  for(int i=0;i<5;i++){float a=ca(i);float al=dot(v,vec2(cos(a),sin(a)));
    float L=crackT()*(1.5+.25*h21(vec2(float(i),3.)));
    g=max(g,(1.-smoothstep(.0,.011+.004*crackT(),abs(sd(v,i))))*step(0.,al)*(1.-smoothstep(L-.08,L,rr)));}
  return g;
}
vec2 pieceQ(vec2 p,int i){
  float fi=float(i);float a0=ca(i),a1=(i==4)?ca(0)+6.2832:ca(i+1);float am=.5*(a0+a1);
  float s=sep();vec2 off=vec2(cos(am),sin(am))*s*(.2+.12*h21(vec2(fi,1.)))+vec2(.02,-.06)*s;
  float rt=(h21(vec2(fi,2.))-.5)*.5*s;
  vec2 v=p-off-CO;float c=cos(-rt),sn=sin(-rt);v=vec2(c*v.x-sn*v.y,sn*v.x+c*v.y);
  return v+CO;
}
float pieceM(vec2 q,int i){vec2 v=q-CO;int j=(i==4)?0:i+1;return smoothstep(0.,.006,sd(v,i))*smoothstep(0.,.006,-sd(v,j));}
float Hp(vec2 p,int i){vec2 q=pieceQ(p,i);float m=pieceM(q,i);if(m<=0.)return 0.;float hs=Hs(q);return (hs+.05*sep()*smoothstep(0.,.03,hs))*m;}
float Hall(vec2 p){
  if(sep()<=0.)return max(Hs(p)-.13*groove(p),0.);
  float h=0.;for(int i=0;i<5;i++)h=max(h,Hp(p,i));return h;
}
int pick(vec2 p){int k=-1;float h=0.;for(int i=0;i<5;i++){float v=Hp(p,i);if(v>h){h=v;k=i;}}return k;}
float Hid(vec2 p,int k){if(k<0)return max(Hs(p)-.13*groove(p),0.);
  if(k==0)return Hp(p,0);if(k==1)return Hp(p,1);if(k==2)return Hp(p,2);if(k==3)return Hp(p,3);return Hp(p,4);}
void main(){
  vec2 p=(gl_FragCoord.xy-.5*uRes)/(.5*min(uRes.x,uRes.y))*uZoom;
  int k=-1;float h=0.;
  if(length(p)<1.95){if(sep()>0.)k=pick(p);h=Hid(p,k);}
  float e=.0045;
  // 종이
  float rr=length(p);
  float fib=(vn(p*vec2(38.,46.))-.5)*.008+(vn(p*150.)-.5)*.01;
  vec3 paper=uPaper*(1.+fib*(1.-smoothstep(1.25,1.6,rr)*.7));
  vec2 ld=normalize(vec2(-.62,.78));
  // 종이 그림자 — 밀랍 밖 픽셀 · 봉인 가까이만(빠르게)
  if(h<=.0005&&rr<1.95){
    float occ=0.;
    for(int s=1;s<=4;s++){if(uQs>.5&&float(s)>uQs)break;float fs=float(s)*.038*(uQs>.5?4./uQs:1.);occ=max(occ,smoothstep(0.,.05,Hall(p+ld*fs)-fs*1.75));}
    float near=Hall(p+vec2(.03,-.03));
    paper*=1.-.62*occ-.2*smoothstep(0.,.25,near)*(1.-occ);
  }
  vec3 col=paper;
  if(h>0.0005){
    float hx=Hid(p+vec2(e,0.),k)-Hid(p-vec2(e,0.),k),hy=Hid(p+vec2(0.,e),k)-Hid(p-vec2(0.,e),k);
    vec3 n=normalize(vec3(-hx/(2.*e),-hy/(2.*e),1.));
    vec3 P=vec3(p,h);
    vec3 Lp=vec3(-1.5,1.75,2.6);vec3 Lv=normalize(Lp-P);vec3 V=normalize(vec3(.15,-.2,3.6)-P);vec3 H=normalize(Lv+V);
    float ha=.25*(Hid(p+vec2(.05,0.),k)+Hid(p-vec2(.05,0.),k)+Hid(p+vec2(0.,.05),k)+Hid(p-vec2(0.,.05),k));
    float ao=1.-clamp((ha-h)*5.5,0.,.55);
    float w=wet();
    float thin=1.-smoothstep(0.,.07,h);
    vec3 alb=uAlb*mix(1.,.82,1.-w);
    alb=mix(alb,uMet>.5?uSpec*.6:alb*1.7+.02,thin*(.25+.45*w));
    float nl=max(dot(n,Lv),0.);
    float wrap=(dot(n,Lv)+.4)/1.4;
    vec3 dif=alb*(.18+.82*max(wrap,0.))*ao;
    vec3 sc=mix(vec3(1.),uSpec,uMet);
    float ex=mix(70.,420.,w);
    float F=.04+.96*pow(1.-max(dot(H,V),0.),5.);
    float sp=pow(max(dot(n,H),0.),ex)*(ex+2.)/48.*(.22+.6*w+F);
    float br=pow(max(dot(n,H),0.),7.)*(.10+.08*uMet);
    vec3 L2=normalize(vec3(1.3,-1.,1.4));float rim=pow(max(dot(n,normalize(L2+V)),0.),30.)*.12;
    vec2 fc2=floor(p*240.);float fl=step(.975,h21(fc2))*pow(max(dot(normalize(n+vec3(h21(fc2+3.)-.5,h21(fc2+7.)-.5,0.)*.9),H),0.),28.)*uMet*2.4;
    float edgeM=1.;if(k>=0)edgeM=smoothstep(.0,.03,pieceM(pieceQ(p,k),k));
    col=dif*mix(1.,.55,uMet)+sc*(sp*edgeM+br)+uSpec*fl*1.4+vec3(.75,.8,1.)*rim*edgeM;
    col=mix(col,dif*.9,(1.-edgeM)*.6);
    if(k<0)col*=1.-.75*groove(p);
    // 인장이 내려오는 그림자 · 맞닿음
    float st=smoothstep(.30,.41,uT)*(1.-smoothstep(.52,.6,uT));
    float sh=1.-smoothstep(RS*1.05,RS*1.3+.2*(1.-smoothstep(.3,.42,uT)),length(p-vec2(.05,-.06)));
    col*=1.-.55*st*sh;
    float cover=smoothstep(0.,.012,h);
    col=mix(paper,col,cover);
  } else {
    float st=smoothstep(.30,.41,uT)*(1.-smoothstep(.52,.6,uT));
    float sh=1.-smoothstep(RS*1.05,RS*1.3+.2*(1.-smoothstep(.3,.42,uT)),length(p-vec2(.05,-.06)));
    col*=1.-.4*st*sh;
  }
  col=col/(1.+col*.18)*1.18;
  col=pow(max(col,0.),vec3(1./2.2));
  col+=(h21(gl_FragCoord.xy)-.5)/255.;
  gl_FragColor=vec4(col,1.);
}
"""

JS = r"""
// 6판 — 큰 연출 품질 셋(높음 = 기본 · 보통 · 낮음 = 발열 · 배터리 절약). res = 픽셀 예산 배율, ql = [레이마칭 걸음, 유리 안 굴절, 바닥 반사, 먼지 · 반짝임], sres · ss = 봉인 해상도 · 그림자 표본
const CVQ = { tiers: { hi: { res: 1, ql: [100, 1, 1, 1], sres: 1, ss: 4 }, mid: { res: .7, ql: [80, 1, 0, 1], sres: .85, ss: 3 }, lo: { res: .45, ql: [56, 0, 0, .5], sres: .65, ss: 2 } },
  get key() { return document.body.dataset.q || 'hi'; }, get cur() { return this.tiers[this.key] || this.tiers.hi; } };
const GLX = (() => {
  const CV = document.createElement('canvas');
  CV.width = 8; CV.height = 8;
  let gl = null;
  try { gl = CV.getContext('webgl', { preserveDrawingBuffer: true, antialias: false, premultipliedAlpha: false }); } catch (e) { gl = null; }
  const fail = () => { document.documentElement.classList.add('nogl'); };
  if (!gl) { fail(); return null; }
  // 셰이더는 처음 쓸 때 컴파일하고(KHR_parallel_shader_compile이 있으면 기다리지 않음), 준비 전에는 대체 그림이 보인다
  const PX = gl.getExtension('KHR_parallel_shader_compile');
  const SRC = Object.assign({ chrome: __CHROME__, seal: __SEAL__, liq: __LIQ__, lq3: __LQ3__ }, __MK__);   // mk_* = 재질 키트(material.py)
  const P = {}, pend = {}, stat = {};
  const sh = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; };
  const start = (kind) => {
    if (P[kind] || pend[kind]) return;
    const v = sh(gl.VERTEX_SHADER, __VS__), f = sh(gl.FRAGMENT_SHADER, SRC[kind]);
    const p = gl.createProgram(); gl.attachShader(p, v); gl.attachShader(p, f); gl.bindAttribLocation(p, 0, 'a'); gl.linkProgram(p);
    pend[kind] = { p, f, t0: performance.now(), n: 0 };
  };
  const finish = (kind) => {
    const o = pend[kind]; if (!o) return;
    // 확장이 없으면 한 프레임 뒤에 확인(대체 그림이 먼저 그려지도록)
    if (PX ? !gl.getProgramParameter(o.p, PX.COMPLETION_STATUS_KHR) : o.n++ < 1) return;
    delete pend[kind];
    if (!gl.getProgramParameter(o.p, gl.LINK_STATUS)) { console.warn(kind, gl.getShaderInfoLog(o.f) || gl.getProgramInfoLog(o.p)); P[kind] = 'bad'; if (!kind.startsWith('mk_') && !kind.startsWith('card')) fail(); return; }   // 홈 유리 카드도 실패하면 그 칸만 대체 그림   // 재질 키트는 그 재질만 정지 음영으로
    const u = {}; const n = gl.getProgramParameter(o.p, gl.ACTIVE_UNIFORMS);
    for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(o.p, i); u[a.name.replace(/\[0\]$/, '')] = gl.getUniformLocation(o.p, a.name); }
    P[kind] = { p: o.p, u }; stat[kind] = Math.round(performance.now() - o.t0);
  };
  const ready = (kind) => { if (!P[kind]) { start(kind); finish(kind); } return P[kind] === 'bad' ? null : !!P[kind]; };
  const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  let lost = false;
  CV.addEventListener('webglcontextlost', (e) => { e.preventDefault(); lost = true; fail(); });
  // 인장 문양(높이) — 2D 캔버스로 그려 텍스처로
  const emb = gl.createTexture();
  const buildEmb = () => {
    const S = 512, c = document.createElement('canvas'); c.width = c.height = S; const x = c.getContext('2d');
    const draw = (ctx) => {
      ctx.fillStyle = '#000000'; ctx.fillRect(0, 0, S, S);
      ctx.fillStyle = ctx.strokeStyle = '#ffffff'; ctx.translate(S / 2, S / 2);
      for (let i = 0; i < 40; i++) { const a = i / 40 * Math.PI * 2; ctx.beginPath(); ctx.arc(Math.cos(a) * 236, Math.sin(a) * 236, 6.5, 0, 7); ctx.fill(); }
      ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(0, 0, 218, 0, 7); ctx.stroke();
      ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(0, 0, 158, 0, 7); ctx.stroke();
      const txt = 'CIVILIGHT · 기밀 서고 · CIVILIGHT · 기밀 서고 · ';
      ctx.font = "600 27px 'Noto Serif KR', serif"; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      const chars = [...txt]; const step = Math.PI * 2 / chars.length;
      chars.forEach((ch, i) => { ctx.save(); ctx.rotate(i * step - Math.PI / 2 + step / 2); ctx.translate(0, -188); ctx.fillText(ch, 0, 0); ctx.restore(); });
      ctx.beginPath();
      const R = 132, w = 20;
      ctx.moveTo(0, -R); ctx.lineTo(w, -w); ctx.lineTo(R, 0); ctx.lineTo(w, w); ctx.lineTo(0, R); ctx.lineTo(-w, w); ctx.lineTo(-R, 0); ctx.lineTo(-w, -w); ctx.closePath(); ctx.fill();
      ctx.fillStyle = '#000000';
      ctx.beginPath(); ctx.arc(0, -14, 19, 0, 7); ctx.fill();
      ctx.beginPath(); ctx.moveTo(-9, -6); ctx.lineTo(9, -6); ctx.lineTo(14, 40); ctx.lineTo(-14, 40); ctx.closePath(); ctx.fill();
      ctx.setTransform(1, 0, 0, 1, 0, 0);
    };
    draw(x);
    if ('filter' in x) {
      const b = document.createElement('canvas'); b.width = b.height = S; const y = b.getContext('2d');
      y.filter = 'blur(3px)'; y.drawImage(c, 0, 0); y.filter = 'none';
      x.globalAlpha = .55; x.drawImage(b, 0, 0); x.globalAlpha = 1;
      const z = document.createElement('canvas'); z.width = z.height = S; const q = z.getContext('2d');
      q.filter = 'blur(1.2px)'; q.drawImage(c, 0, 0); x.clearRect(0, 0, S, S); x.drawImage(z, 0, 0);
    }
    gl.bindTexture(gl.TEXTURE_2D, emb);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  };
  buildEmb();
  const lin = (h) => [1, 3, 5].map((i) => Math.pow(parseInt(h.slice(i, i + 2), 16) / 255, 2.2));
  // 거리장 아틀라스(액체 은 모양) — 반정밀 부동소수 텍스처, 없으면 8비트로 눌러 담음
  const atl = gl.createTexture(); let atlEnc = 0, atlW = 1, atlH = 1;
  const f32 = new Float32Array(1), u32 = new Uint32Array(f32.buffer);
  const half = (x) => { f32[0] = x; const b = u32[0], s = (b >> 16) & 0x8000, e = ((b >> 23) & 0xff) - 112, m = b & 0x7fffff; if (e <= 0) return s; if (e >= 31) return s | 0x7c00; return s | (e << 10) | (m >> 13); };
  const setAtlas = (w, h, d) => {
    const HF = gl.getExtension('OES_texture_half_float'), HFL = HF && gl.getExtension('OES_texture_half_float_linear');
    gl.bindTexture(gl.TEXTURE_2D, atl);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
    if (HF && HFL) {
      const a = new Uint16Array(w * h); for (let i = 0; i < a.length; i++) a[i] = half(d[i]);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.LUMINANCE, w, h, 0, gl.LUMINANCE, HF.HALF_FLOAT_OES, a); atlEnc = 0;
    } else {
      const S = 24, a = new Uint8Array(w * h); for (let i = 0; i < a.length; i++) a[i] = Math.max(0, Math.min(255, Math.round((.5 + d[i] / (2 * S)) * 255)));
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.LUMINANCE, w, h, 0, gl.LUMINANCE, gl.UNSIGNED_BYTE, a); atlEnc = S;
    }
    gl.pixelStorei(gl.UNPACK_ALIGNMENT, 4);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    atlW = w; atlH = h;
  };
  // 홈 유리 카드 — 표지 그림 텍스처(키별), 장치 2 · 3번에 묶음. 문맥을 잃으면 다시 올림
  const TX = {}, TXS = {};
  const tex = (key, c) => { TXS[key] = c; const t = TX[key] || (TX[key] = gl.createTexture()); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, t);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, c); gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); };
  const addKind = (k, src) => { if (!SRC[k]) SRC[k] = src; };
  const draw = (kind, w, h, U) => {
    if (lost) return null;
    const rd = ready(kind); if (!rd) return null;
    if (CV.width < w || CV.height < h) { CV.width = Math.max(CV.width, w); CV.height = Math.max(CV.height, h); }
    const pr = P[kind]; gl.useProgram(pr.p); gl.viewport(0, 0, w, h);
    gl.uniform2f(pr.u.uRes, w, h);
    if (pr.u.uAtl) { gl.uniform2f(pr.u.uAtl, atlW, atlH); gl.uniform1f(pr.u.uEnc, atlEnc); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, atl); gl.uniform1i(pr.u.uAtlas, 1); }
    for (const k in U) {
      const v = U[k], l = pr.u[k]; if (l == null) continue;
      if (v instanceof Float32Array) gl.uniform4fv(l, v);
      else if (Array.isArray(v)) (v.length === 2 ? gl.uniform2fv : gl.uniform3fv).call(gl, l, v);
      else if (v && v.tex != null) { if (!TX[v.tex]) continue; gl.activeTexture(v.unit === 3 ? gl.TEXTURE3 : gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, TX[v.tex]); gl.uniform1i(l, v.unit === 3 ? 3 : 2); }
      else if (k === 'uEmb') { gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, emb); gl.uniform1i(l, 0); }
      else gl.uniform1f(l, v);
    }
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    return CV;
  };
  const px1 = new Uint8Array(4); const sync = () => { if (!lost) gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px1); };   // 비용 잴 때만: GPU가 끝날 때까지 기다림
  return { draw, lin, buildEmb, setAtlas, ready, stat, sync, tex, addKind, retex: () => { for (const k in TXS) { delete TX[k]; tex(k, TXS[k]); } }, get lost() { return lost; } };

})();

{
  const rmOn2 = () => document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const T = __TOK__;
  // CvMotion 곡선(강조 감속)을 JS로 — 모핑 진행값에 씀
  const bez = (x1, y1, x2, y2) => (x) => {
    let t = x; for (let i = 0; i < 8; i++) { const cx = 3 * x1 * t * (1 - t) ** 2 + 3 * x2 * t * t * (1 - t) + t ** 3 - x; const d = 3 * x1 * (1 - t) ** 2 + 6 * (x2 - x1) * t * (1 - t) + 3 * (1 - x2) * t * t; if (Math.abs(d) < 1e-6) break; t -= cx / d; t = Math.min(1, Math.max(0, t)); }
    return 3 * y1 * t * (1 - t) ** 2 + 3 * y2 * t * t * (1 - t) + t ** 3;
  };
  const EMD = bez(.05, .7, .1, 1), STD = bez(.2, 0, 0, 1);
  // 액체 은 타임라인(반복 10초): 덩어리 → 「C」 → 돋보기 → 녹아 돌아감
  const morphS = (t) => {
    if (t < 1.2) return 0; if (t < 3.0) return EMD((t - 1.2) / 1.8); if (t < 4.4) return 1;
    if (t < 5.6) return 1 + EMD((t - 4.4) / 1.2); if (t < 8.2) return 2; if (t < 9.4) return 2 - 2 * STD((t - 8.2) / 1.2); return 0;
  };
  const WAX = { ink: [T.ink, T.markL, .55], gold: [T.markL, T.mark, .92], acc: [T.acc, T.accB, .12], crim: [__CRIM__, T.markL, .06] };
  let wax = 'ink';
  const paperOf = (el) => { const v = getComputedStyle(el).getPropertyValue(el.dataset.paper || '--surf').trim(); return /^#[0-9a-f]{6}$/i.test(v) ? v : T.ink; };
  const views = [];
  const io = new IntersectionObserver((es) => { es.forEach((e) => { const v = views.find((x) => x.el === e.target); if (v) { v.vis = e.isIntersecting; if (v.vis) kick(); } }); }, { rootMargin: '120px' });
  const dpr = () => Math.min(window.devicePixelRatio || 1, 1.5);
  let q = 1; // 적응 해상도(크롬 무대)
  const render = (v) => {
    if (!GLX || GLX.lost) return;
    const r = v.el.getBoundingClientRect(); if (r.width < 2) return;
    const sc = v.kind === 'chrome' && !v.still ? .72 * q : (anim && anim.v === v ? .7 : 1) * (v.kind === 'seal' && !v.fixed ? CVQ.cur.sres : 1);
    const w = Math.max(2, Math.round(r.width * dpr() * sc)), h = Math.max(2, Math.round(r.height * dpr() * sc));
    if (v.el.width !== w || v.el.height !== h) { v.el.width = w; v.el.height = h; }
    let U;
    if (v.kind === 'chrome') U = { uT: v.t, uS: v.s, uK1: GLX.lin(T.glow), uK2: GLX.lin(T.markL) };
    else { const wx = WAX[v.wax || wax]; U = { uT: v.t, uB: v.b, uAlb: GLX.lin(wx[0]), uSpec: GLX.lin(wx[1]), uMet: wx[2], uPaper: GLX.lin(paperOf(v.el)), uEmb: 1, uZoom: v.zoom || 1.45, uQs: v.fixed ? 4 : CVQ.cur.ss }; }
    const cv = GLX.draw(v.kind, w, h, U); if (!cv) return false;
    const ctx = v.ctx || (v.ctx = v.el.getContext('2d'));
    ctx.drawImage(cv, 0, cv.height - h, w, h, 0, 0, w, h);
    v.drawn = true; v.el.classList.add('on');
    return true;
  };
  const add = (el, o) => { const v = Object.assign({ el, vis: false, drawn: false, t: 0, s: 0, b: 0 }, o); views.push(v); io.observe(el); return v; };
  // 액체 은
  const lqEl = document.querySelector('#lq canvas');
  const lqRead = document.getElementById('lqS');
  const lq = lqEl ? add(lqEl, { kind: 'chrome', still: false, mode: 'loop', t0: performance.now(), t: 6.5, s: 2 }) : null;
  document.querySelectorAll('canvas[data-lqs]').forEach((el) => { const [t, s] = el.dataset.lqs.split(',').map(Number); add(el, { kind: 'chrome', still: true, t, s }); });
  // 밀랍 봉인
  const seEl = document.querySelector('#se canvas');
  const se = seEl ? add(seEl, { kind: 'seal', still: true, t: 1, b: 0, zoom: 1.42 }) : null;
  document.querySelectorAll('canvas[data-ses]').forEach((el) => { const [t, b] = el.dataset.ses.split(',').map(Number); add(el, { kind: 'seal', still: true, t, b, zoom: 1.42, fixed: el.dataset.wax }); });
  let anim = null; // {v, key, from, to, dur, t0}
  let raf = 0, lastF = 0, slow = 0;
  const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };
  const frame = (now) => {
    raf = 0;
    if (document.hidden) return;
    let more = false;
    for (const v of views) {
      if (!v.vis) continue;
      if (v.kind === 'seal' && v.fixed) v.wax = v.fixed;
      if (v === lq && !v.still) {
        if (rmOn2()) { v.t = 6.5; v.s = 2; v.still = true; render(v); if (lqRead) lqRead.textContent = 'S 2.000 · 정지 · 동작 줄이기'; continue; }
        const el = (now - v.t0) / 1000;
        if (v.mode === 'once' && el >= 5.6) { v.t = 5.6; v.s = 2; v.still = true; v.mode = 'loop'; render(v); continue; }
        v.t = v.mode === 'once' ? el : el % 10; v.s = morphS(v.t);
        const a = performance.now(); if (render(v) === false) { more = true; continue; } const dt = performance.now() - a;
        if (lastF) { slow = slow * .9 + (dt > 22 ? 1 : 0) * .1; if (slow > .5 && q > .55) { q -= .1; slow = 0; } }
        lastF = now;
        if (lqRead) lqRead.textContent = 'S ' + v.s.toFixed(3) + ' · T ' + v.t.toFixed(2).padStart(5, '0') + ' · ' + (v.s < .5 ? 'BLOB' : v.s < 1.5 ? 'GLYPH C' : 'LENS');
        more = true; continue;
      }
      if (anim && anim.v === v) {
        const k = Math.min(1, (now - anim.t0) / anim.dur);
        v[anim.key] = anim.from + (anim.to - anim.from) * k;
        if (k >= 1) { anim = null; render(v); } else { render(v); more = true; }
        continue;
      }
      if (!v.drawn && render(v) === false) more = true;
    }
    if (more) kick();
  };
  const redrawAll = () => { views.forEach((v) => { v.drawn = false; }); kick(); };
  document.getElementById('tgDark')?.addEventListener('click', () => setTimeout(redrawAll, 30));
  document.getElementById('tgRm')?.addEventListener('click', () => { if (lq && !rmOn2()) { lq.still = false; lq.t0 = performance.now() - 6500; } redrawAll(); });
  matchMedia('(prefers-color-scheme: dark)').addEventListener?.('change', () => setTimeout(redrawAll, 30));
  new MutationObserver(() => setTimeout(redrawAll, 30)).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  document.addEventListener('visibilitychange', () => { if (!document.hidden) kick(); });
  const fade = (el, fn) => { el.style.transition = 'opacity 150ms linear'; el.style.opacity = '0'; setTimeout(() => { fn(); el.style.opacity = '1'; }, 150); };
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-gl]'); if (!b) return;
    const act = b.dataset.gl;
    if (act === 'lq-loop' || act === 'lq-once') {
      if (!lq) return;
      if (rmOn2()) { fade(lq.el, () => { lq.t = 6.5; lq.s = 2; render(lq); }); return; }
      lq.still = false; lq.mode = act === 'lq-once' ? 'once' : 'loop'; lq.t0 = performance.now(); kick();
    }
    if (act === 'lq-stop' && lq) { lq.still = true; }
    if (act === 'se-lock' || act === 'se-unlock') {
      if (!se) return;
      const slowM = document.getElementById('seSlow')?.getAttribute('aria-pressed') === 'true' ? 3 : 1;
      const lock = act === 'se-lock';
      if (rmOn2()) { fade(se.el, () => { se.t = 1; se.b = lock ? 0 : 1; render(se); }); return; }
      if (lock) { se.b = 0; anim = { v: se, key: 't', from: 0, to: 1, dur: 1500 * slowM, t0: performance.now() }; }
      else { se.t = 1; anim = { v: se, key: 'b', from: 0, to: 1, dur: 1100 * slowM, t0: performance.now() }; }
      kick();
    }
    if (act === 'se-slow') { const on = b.getAttribute('aria-pressed') !== 'true'; b.setAttribute('aria-pressed', on ? 'true' : 'false'); }
    if (act.startsWith('wax-')) {
      wax = act.slice(4);
      document.querySelectorAll('[data-gl^="wax-"]').forEach((x) => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
      views.forEach((v) => { if (v.kind === 'seal' && !v.fixed) v.drawn = false; }); kick();
      const n = document.getElementById('waxNote'); if (n) n.textContent = b.dataset.note || '';
    }
  });
  // 6판 비용 재기: 봉인 무대를 품질마다 n번 그려 GPU 동기화까지 평균(ms)
  window.SEALQ = { cost(tier, n = 6) { if (!se || !GLX) return null; const k = document.body.dataset.q; document.body.dataset.q = tier; const keep = [se.t, se.b];
      se.t = .62; se.b = 0; render(se); GLX.sync(); const t0 = performance.now(); for (let i = 0; i < n; i++) { se.t = .62 + i * .01; render(se); GLX.sync(); } const ms = (performance.now() - t0) / n;
      [se.t, se.b] = keep; if (k) document.body.dataset.q = k; else delete document.body.dataset.q; render(se); return { ms, w: se.el.width, h: se.el.height }; },
    redraw() { views.forEach((v) => { if (v.kind === 'seal') v.drawn = false; }); kick(); } };
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (GLX) { GLX.buildEmb(); views.forEach((v) => { if (v.kind === 'seal') v.drawn = false; }); kick(); } });
  kick();
}
"""


NOGL_TR = r"""
if (typeof LQ2 === 'undefined' || !LQ2) document.addEventListener('click', (e) => {
  const b = e.target.closest('[data-lq2]'); if (!b) return; const [k, a] = b.dataset.lq2.split(':');
  if (k === 'tr' || k === 'trb') document.querySelectorAll(`.lqt[data-tr="${a}"]`).forEach((h) => h.classList.toggle('bshow', k === 'tr'));
});
"""


def js():
    import json
    import liquid
    import liquid3d
    import material
    return (RXB + "\n" + JS.replace("__VS__", json.dumps(VS)).replace("__CHROME__", json.dumps(CHROME)).replace("__SEAL__", json.dumps(SEAL))
            .replace("__LIQ__", json.dumps(liquid.LIQ)).replace("__LQ3__", json.dumps(liquid3d.LQ3)).replace("__TOK__", json.dumps(TOK)).replace("__CRIM__", '"#8b1e2b"')
            .replace("__MK__", material.shader_js())
            + liquid.js(TOK) + NOGL_TR + "\n" + RXE)


CSS = RXB + """
/* ─── (규칙 예외) 액체 은 · 밀랍 봉인 ─── */
.rxh{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap}
.rxh .rx{font-size:14px}
.rxwhy{font-size:13px;color:var(--ink2);margin:0 0 14px;max-width:80ch}
.lq{position:relative;width:100%;aspect-ratio:16/7;min-height:300px;border-radius:18px;overflow:hidden;background:__NIGHT__;color:__HUD__;isolation:isolate}
.lq canvas,.lqs canvas,.se canvas,.ses canvas,.sep canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.hud{position:absolute;inset:0;pointer-events:none;font:300 10.5px/1.5 ui-monospace,'SF Mono',Menlo,Consolas,monospace;letter-spacing:.06em;color:color-mix(in srgb,__HUD__ 62%,transparent)}
.hud .c{position:absolute;width:14px;height:14px;border-color:color-mix(in srgb,__HUD__ 45%,transparent);border-style:solid;border-width:0}
.hud .c1{left:14px;top:14px;border-left-width:1px;border-top-width:1px}.hud .c2{right:14px;top:14px;border-right-width:1px;border-top-width:1px}
.hud .c3{left:14px;bottom:14px;border-left-width:1px;border-bottom-width:1px}.hud .c4{right:14px;bottom:14px;border-right-width:1px;border-bottom-width:1px}
.hud .t{position:absolute;white-space:nowrap}
.hud .tl{left:24px;top:22px}.hud .tr{right:24px;top:22px;text-align:right}.hud .bl{left:24px;bottom:20px}.hud .br{right:24px;bottom:20px;text-align:right}
.hud .tl b{font-weight:400;color:__HUD__;letter-spacing:.14em}
.hud svg{position:absolute;left:50%;top:47%;width:min(46%,330px);aspect-ratio:1;transform:translate(-50%,-50%);overflow:visible}
.hud svg circle,.hud svg path{fill:none;stroke:color-mix(in srgb,__HUD__ 22%,transparent);stroke-width:.6}
.hud svg .ac{stroke:color-mix(in srgb,__HUD2__ 55%,transparent)}
.hud .scale{position:absolute;left:50%;bottom:20px;transform:translateX(-50%);display:flex;gap:6px;align-items:center}
.hud .scale i{display:block;width:90px;height:5px;border:1px solid color-mix(in srgb,__HUD__ 35%,transparent);border-top:0}
.glfb{display:none;position:absolute;inset:0;align-items:center;justify-content:center;padding:24px;text-align:center;font-size:13px}
.nogl .glfb{display:flex}
.nogl .lq canvas,.nogl .se canvas{visibility:hidden}
.lqrow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-top:10px}
.lqs{position:relative;aspect-ratio:16/10;border-radius:10px;overflow:hidden;background:__NIGHT__}
.lqs+small,.ses+small{display:block;font-size:12px;color:var(--ink2);margin-top:4px}
.serow{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:22px;align-items:start}
.se{position:relative;aspect-ratio:1;max-width:520px;border-radius:18px;overflow:hidden;background:var(--surf);box-shadow:0 0 0 1px var(--line)}
.sesw{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:10px;margin-top:12px}
.ses{position:relative;aspect-ratio:1;border-radius:10px;overflow:hidden;background:var(--surf);box-shadow:0 0 0 1px var(--line)}
.sep{position:relative;width:206px;height:206px;margin:0 auto}
.chipg{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0 4px}
.chipg .play[aria-pressed=true]{background:var(--prim);color:var(--onPrim);border-color:var(--prim)}
.wdot.crim{background:#8b1e2b}
.wdot{width:12px;height:12px;border-radius:50%;display:inline-block;box-shadow:0 0 0 1px var(--line2)}
@media(max-width:820px){.serow{grid-template-columns:minmax(0,1fr)}.lq{aspect-ratio:4/3}.lqrow{grid-template-columns:repeat(2,minmax(0,1fr))}.hud .bl,.hud .br{display:none}}
@media(max-width:600px){.hud .tr{top:auto;bottom:20px;left:24px;right:auto;text-align:left}.hud .scale{display:none}}
""" + RXE


def css():
    return (CSS.replace("__NIGHT__", TOK["night"]).replace("__HUD2__", TOK["hud2"]).replace("__HUD__", TOK["hud"]))


def lq_html():
    import math
    ticks = "".join(f'<path d="M{50 + 49 * math.cos(math.radians(a)):.2f} {50 + 49 * math.sin(math.radians(a)):.2f}L{50 + (45.5 if a % 30 == 0 else 47.5) * math.cos(math.radians(a)):.2f} {50 + (45.5 if a % 30 == 0 else 47.5) * math.sin(math.radians(a)):.2f}"/>' for a in range(0, 360, 10))
    hud = ('<div class="hud" aria-hidden="true"><span class="c c1"></span><span class="c c2"></span><span class="c c3"></span><span class="c c4"></span>'
           '<span class="t tl"><b>CIVILIGHT</b> / LS-07<br>LIQUID SILVER · MORPH</span><span class="t tr" id="lqS">S 2.000 · T 06.50 · LENS</span>'
           '<span class="t bl">F0 0.74–0.80 · FILM 0.31–0.92 µm<br>ENV 3 SOFTBOX · 1 SPOT</span><span class="t br">스플래시 · 사건 해결<br>한 번 · 소리 없음</span>'
           f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="49"/><circle cx="50" cy="50" r="38" stroke-dasharray="1 2.2"/>{ticks}'
           '<path class="ac" d="M50 0v4M50 96v4M0 50h4M96 50h4"/><path d="M44 50h12M50 44v12"/></svg>'
           '<span class="t scale"><i></i>0.25</span></div>')
    stills = [(0.6, 0.0, "덩어리 · 은 방울이 돈다"), (3.0, 1.0, "「C」로 맺힘 — Civilight의 첫 글자"), (5.6, 2.0, "C가 닫히며 돋보기"), (7.0, 2.0, "정지 — 스플래시 끝 프레임")]
    st = "".join(f'<figure style="margin:0"><div class="lqs"><canvas data-lqs="{t},{s}" aria-hidden="true"></canvas></div><small>{lab}</small></figure>' for t, s, lab in stills)
    btn = (f'<div class="btns" style="margin:10px 0 0"><button type="button" class="play main" data-gl="lq-once">{ic("motion", 14)}앱처럼 한 번</button>'
           '<button type="button" class="play" data-gl="lq-loop">처음부터 반복</button><button type="button" class="play" data-gl="lq-stop">멈춤</button></div>')
    return (HXB + '<div class="lq" id="lq"><canvas role="img" aria-label="검은 바탕 위 수은 같은 액체 은 덩어리가 Civilight의 C로 맺힌 뒤 닫히며 돋보기가 되는 모핑"></canvas>' + hud
            + '<div class="glfb">이 브라우저는 WebGL을 그리지 못해요. 위 「쓰는 순간」 표와 아래 정지 칸 설명을 봐 주세요.</div></div>'
            + btn + f'<div class="lqrow">{st}</div>' + HXE)


def se_html(phone_fn):
    waxes = [("ink", "먹 · 금 펄", TOK["ink"], "먹(글자색 토큰) 밀랍에 금(markLine) 운모 — 탐정 테마 색만. 기본 안."),
             ("gold", "금", TOK["markL"], "금(markLine) 금속 밀랍 — 새틴 반광."),
             ("acc", "보라", TOK["acc"], "보라(accent) 밀랍 — 「지금 · 나의 동작」 색이라 기밀 서고에는 의미가 어긋남."),
             ("crim", "진홍 (팔레트 밖)", None, "진홍 밀랍 — 전통 봉인 색. 탐정 팔레트 밖이라 이 안만 색도 규칙 예외.")]
    chips = "".join(f'<button type="button" class="play" data-gl="wax-{k}" aria-pressed="{"true" if k == "ink" else "false"}" data-note="{n}">'
                    + (f'<span class="wdot" style="background:{c}"></span>' if c else '<span class="wdot crim"></span>') + f'{t}</button>' for k, t, c, n in waxes)
    stage = ('<div class="se" id="se"><canvas role="img" aria-label="종이 위 밀랍 봉인. 녹은 밀랍이 고이고 인장이 찍히며 가장자리가 굳는다"></canvas>'
             '<div class="glfb">이 브라우저는 WebGL을 그리지 못해요. 아래 단계 표를 봐 주세요.</div></div>')
    btn = (f'<div class="btns" style="margin-top:10px"><button type="button" class="play main" data-gl="se-lock">{ic("lock", 14)}봉인하기</button>'
           f'<button type="button" class="play main" data-gl="se-unlock">{ic("unlock", 14)}봉인 풀기</button>'
           '<button type="button" class="play" id="seSlow" data-gl="se-slow" aria-pressed="false">3배 천천히</button></div>')
    frames = [(0.18, 0, "붓기 — 녹은 밀랍이 고임"), (0.45, 0, "누르기 — 인장 그림자 · 퍼짐"), (0.62, 0, "막 뗌 — 젖은 광택"),
              (1.0, 0, "굳음 — 새틴 반광"), (1.0, 0.28, "풀기 — 금이 감"), (1.0, 0.62, "갈라짐"), (1.0, 1.0, "조각이 밀려남")]
    st = "".join(f'<figure style="margin:0"><div class="ses"><canvas data-ses="{t},{b}" aria-hidden="true"></canvas></div><small>{lab}</small></figure>' for t, b, lab in frames)
    return HXB + (f'<div class="serow"><div>{stage}{btn}<div class="chipg">{chips}</div><p class="note" id="waxNote" style="margin:4px 0 0">{waxes[0][3]}</p></div>'
                  f'<div>{phone_fn()}</div></div><div class="sesw">{st}</div>') + HXE


def seal_phone():
    """기밀 서고 잠금 화면에 밀랍 봉인(정지 그림)을 둔 모습."""
    from base import phone, top
    inner = (top("기밀 서고", left="back") + '<div class="lockc"><div class="sep"><canvas data-ses="1,0" data-paper="--bg" data-wax="ink" aria-hidden="true"></canvas></div>'
             '<b class="serif" style="font-size:19px">기밀 서고가 잠겨 있어요</b><p>지문 · 얼굴 인증이나 기기 PIN · 패턴으로 봉인을 풀어요.</p>'
             f'<span class="btn ink">{ic("finger", 17)}봉인 풀기</span></div>')
    return phone(inner, "lt") + '<p class="note" style="margin:8px 0 0;max-width:300px">기밀 서고 잠금 화면(배치 「가」)의 금 선 봉인 자리에 먹 · 금 펄 밀랍을 둔 모습.</p>'
