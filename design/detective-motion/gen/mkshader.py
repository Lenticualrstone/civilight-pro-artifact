"""(규칙 예외) 재질 키트 셰이더 — 재질 16가지 × 컴포넌트 모양.

모양 = 액체 은 2D 부품과 같은 거리장 부품(liquid.LIQ의 part · scene)을 부풀린 높이장.
재질 = 높이 세부(det) + 빛 계산(shade). 재질마다 `#define MAT n`으로 따로 컴파일(처음 보일 때만).

출처(credits.py 표 T · 모두 직접 씀):
- 벨벳 = 「Charlie」 sheen 분포(Estevez & Kulla 2017) + 부드러운 가림 항(Neubelt & Pettineo 2013) — Google Filament 문서의 천 모델 설명을 따름(수식)
- 섬유 · 실 하이라이트 = Kajiya–Kay(1989) 머리카락 모델 근사(수식)
- 에나멜 = 투명 코팅 2층(Filament 문서 clear coat 모델 개념, 수식) · 프레넬 Schlick
- 나비 날개 · 진주층 = 박막 · 다층 간섭 근사(광로차 → 코사인 팔레트, IQ palettes MIT)
- 대리석 · 산화 얼룩 = 값 잡음 fbm + 영역 비틀기(IQ warp 글, 기법)
- 톤 매핑 = Narkowicz ACES 근사
"""
import liquid

HEAD = liquid.LIQ[: liquid.LIQ.index("float rip(")]

BODY = r"""
uniform vec4 uSt;   /* 눌림 · 선택 · 비활성 · 포커스 (0..1) */
uniform vec4 uMo;   /* x 채움(진행), y 번쩍임, z 빛 샘, w 빛 훑기 위치(-1 없음) */
uniform vec4 uEv;   /* x 환경 돌림, y 무대 바탕(0 남보라 어둠 · 1 회색 스튜디오), z 무대 그림자 y(px), w 변형(진주 0 · 대리석 1) */
uniform vec4 uAx;   /* 축: 중심 xy(px) · 각도 · 반길이(>0 = 선 축) */
uniform vec4 uSz;   /* 윤곽 중심선: 반너비 · 반높이 · 모서리 반지름 · 두께 */
uniform vec4 uXf;   /* 큰 무대: 원점 xy · 배율 · 0 */
mat2 r2(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
  return mix(mix(h21(i),h21(i+vec2(1.,0.)),f.x),mix(h21(i+vec2(0.,1.)),h21(i+vec2(1.,1.)),f.x),f.y);}
float fbm(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*vn(p);p=r2(.6)*p*2.03+vec2(1.7,9.2);a*=.5;}return s;}
float PRS(){return 1.-.42*uSt.x;}
vec2 AXC(vec2 p){vec2 q=p-uAx.xy;float c=cos(uAx.z),s=sin(uAx.z);return vec2(c*q.x+s*q.y,-s*q.x+c*q.y);}
/* 윤곽을 따라 잰 길이(둥근 상자 · 알약 · 원): 곧은 변은 x, 둥근 끝은 호 길이 */
float CT(vec2 p){vec2 q=p-uAx.xy;float rr=min(uSz.z,min(uSz.x,uSz.y));float sx=max(uSz.x-rr,0.),sy=max(uSz.y-rr,0.);
  if(abs(q.x)<=sx&&abs(q.y)>sy)return q.x*sign(q.y);
  if(abs(q.y)<=sy&&abs(q.x)>sx)return q.y*sign(-q.x)+sx*3.;
  vec2 c=vec2(sign(q.x)*sx,sign(q.y)*sy);vec2 o=q-c;return atan(o.y,o.x)*rr+sx*5.;}
/* 상자 안쪽 거리를 둥글게(대각선 이음매 없이) — 등고선 무늬용 */
float dRn(vec2 p,float d){if(d>=0.||uSz.z>min(uSz.x,uSz.y)*.8)return d;vec2 q=abs(p-uAx.xy);float a=max(uSz.x-q.x,0.),b=max(uSz.y-q.y,0.),k=9.;return k*log(exp(-a/k)+exp(-b/k));}
/* 윤곽 중심선까지 부호 거리 */
float CB(vec2 p){return sdBox(p-uAx.xy,uSz.xy,uSz.z);}

/* ───── 환경: 밝은 방(라이트) · 어두운 방(다크) · 큰 무대(남보라 어둠 · 회색 스튜디오) ───── */
float sb(vec3 r,vec3 dir,vec2 sz,float sf){float d=dot(r,dir);if(d<=0.)return 0.;vec3 rp=r/d;
  vec3 rt=normalize(cross(dir,vec3(.001,0.,1.)));vec3 up=cross(rt,dir);vec2 q=vec2(dot(rp,rt),dot(rp,up));vec2 e=abs(q)-sz;return 1.-smoothstep(-sf,sf,max(e.x,e.y));}
vec3 ENV(vec3 r){
  r.xz=r2(uEv.x)*r.xz;
  float y=r.y;vec3 c;
  bool lt=uMode>.5?uEv.y>.5:uDark<.5;
  if(lt){
    c=mix(vec3(.5,.51,.55),vec3(1.),smoothstep(-.04,.62,y));
    c=mix(c,vec3(.05,.045,.08),smoothstep(.02,-.1,y)*smoothstep(-.66,-.26,y));
    c=mix(c,vec3(.34,.34,.37),smoothstep(-.42,-.9,y));
    c+=vec3(1.)*2.4*sb(r,normalize(vec3(.3,1.,.62)),vec2(.8,.3),.22);
    c+=vec3(1.)*1.3*sb(r,normalize(vec3(-1.,.3,.55)),vec2(.06,.8),.05);
    c+=uK1*1.2*sb(r,normalize(vec3(1.,.1,.4)),vec2(.05,.85),.04);
  }else{
    c=vec3(.006,.006,.012)+vec3(.03,.03,.05)*smoothstep(-.1,.8,y);
    c+=vec3(.85,.88,1.)*.4*exp(-abs(y+.05)*22.);
    c+=vec3(.2,.2,.24)*smoothstep(-.1,.95,r.z)*smoothstep(-.7,.8,y);
    c+=vec3(1.,.985,.96)*3.*sb(r,normalize(vec3(.3,1.,.6)),vec2(.85,.32),.22);
    c+=vec3(.62,.75,1.)*1.6*sb(r,normalize(vec3(-1.,.22,.45)),vec2(.06,1.),.08);
    c+=uK1*2.6*sb(r,normalize(vec3(1.,.08,.32)),vec2(.05,.9),.035);
    c+=vec3(1.)*9.*smoothstep(.9962,.9995,dot(r,normalize(vec3(-.45,.62,.75))));
  }
  if(uMo.w>-.5){float a=mix(-1.3,1.3,uMo.w);c+=vec3(1.,.98,.96)*4.*sb(r,normalize(vec3(sin(a),.15,cos(a)*.9+.2)),vec2(.07,1.2),.05);}   /* 빛 훑기 */
  return c;
}
vec3 ENVB(vec3 r){return (ENV(r)+ENV(normalize(r+vec3(.25,.1,0.)))+ENV(normalize(r+vec3(-.2,-.15,.1))))/3.;}   /* 거친 면용 흐린 환경 */
/* 빛: 위 왼쪽 주광 · 뒤 오른쪽 역광 · 아래 보조 */
vec3 LD(int i){if(i==0)return normalize(vec3(-.35,.75,.55));if(i==1)return normalize(vec3(.55,.25,-.8));return normalize(vec3(.6,-.35,.5));}
vec3 LC(int i){bool lt=uMode>.5?uEv.y>.5:uDark<.5;if(i==0)return vec3(1.,.98,.95)*(lt?2.2:1.7);if(i==1)return mix(vec3(.75,.7,1.),uK1*3.,.35)*(lt?1.4:2.);return vec3(.55,.58,.7)*.6;}
vec3 FR(vec3 F0,float ct){return F0+(1.-F0)*pow(1.-ct,5.);}
vec3 film(float t){return .5+.5*cos(TAU*(vec3(0.,.33,.67)+t));}
/* Charlie sheen 분포(Estevez & Kulla 2017) · 부드러운 가림(Neubelt & Pettineo 2013) */
float DCh(float a,float NoH){float ia=1./a;float s2=max(1.-NoH*NoH,.0078125);return (2.+ia)*pow(s2,ia*.5)/TAU;}
float VNe(float NoL,float NoV){return 1./(4.*(NoL+NoV-NoL*NoV)+1e-3);}

/* 높이 세부 */
float det(vec2 p,vec3 s){
  float d=s.x,W=s.y,F=s.z,inr=smoothstep(-W*1.1,-W*2.4,d);
#if MAT==3
  /* 벨벳 터프팅: 45° 격자 꼭짓점에 단추 — 단추 둘레가 깊게 꺼지고 칸마다 부풂, 단추끼리 잇는 솔기 주름 */
  float S=28.,ok=inr*smoothstep(30.,44.,min(uSz.x,uSz.y)*2.);
  vec2 q=r2(.785398)*(p-uAx.xy)/S+.5;vec2 f=fract(q)-.5;vec2 af=abs(f);
  float rb=length(.5-af)*S;                          /* 가까운 단추까지 px */
  float pf=1.-exp(-rb*rb/52.);                       /* 칸 부풂(단추에서 0) */
  float se=exp(-pow((.5-max(af.x,af.y))*S,2.)/3.);   /* 칸 테두리 = 솔기 */
  float bt=sqrt(max(1.-rb*rb/5.3,0.))*2.2;           /* 천 싼 단추 */
  float h=(9.-5.*uSt.x)*pf-2.8*se*pf+bt-8.;
  return h*ok+.1*(vn(p*1.3)-.5);
#elif MAT==4
  /* 크롬 껍데기의 갈라진 틈 — 틈 안은 꺼지고 섬유가 결을 이룸 */
  vec2 a=AXC(p);float L=max(uAx.w,1.);float fill=uMo.x<0.?1.:uMo.x;
  float wob=(sin(a.x*.11)*2.+(vn(vec2(a.x*.09,3.))-.5)*5.)*min(uSz.y/14.,1.);
  float cw=clamp(min(uSz.y,uSz.x)*.42,1.6,9.)*(.45+.55*vn(vec2(a.x*.05,7.)))*smoothstep(L,L*.6,abs(a.x));
  float on=smoothstep(-L,-L+1.,a.x)*step(a.x,-L+2.*L*fill+.01);
  inr=smoothstep(-.3,-min(W*1.2,4.),d);
  float cr=smoothstep(1.2,-1.2,abs(a.y-wob)-cw)*inr*on;
  float fib=.5+.5*cos((a.y-wob)*1.9+vn(vec2(a.x*.04,a.y*.6))*4.);
  return -cr*(W*1.1-fib*1.3);
#elif MAT==5
  /* 녹은 리본: 윤곽을 따라 흐르는 물결 결 */
  float w=fbm(p*.035+vec2(uT*.03,0.));
  float dr=dRn(p,d);
  return inr*(1.1*sin(-dr*.42+w*6.)+.5*sin(-dr*.9+w*9.))*(1.-.6*F);
#elif MAT==6
  float m=smoothstep(.48,.66,fbm(p*.03+2.*vec2(fbm(p*.02),fbm(p*.02+5.))));
  m*=mix(1.,.3,smoothstep(.35,.95,clamp(-d/W,0.,1.)));   /* 얼룩은 가장자리 · 틈에 몰림(글 자리는 비움) */
  return -m*.3+.02*(vn(p*.8)-.5);
#elif MAT==7
  return inr*min(-d-W*2.4,W*5.)*.35;
#elif MAT==8
  return .04*(vn(p*.5)-.5);
#elif MAT==9
  /* 에나멜: 아주 옅은 오렌지 껍질 + 가장자리 안쪽 바느질 홈 · 실 땀 */
  float S0=min(W*1.25,5.5);
  float g=exp(-pow(d+S0,2.)/1.1);
  float st=smoothstep(.15,.6,sin(CT(p)*TAU/6.));
  return .02*(vn(p*.22)-.5)-g*.9*(1.-st)+g*.35*st;
#elif MAT==10
  /* 나비 날개 비늘: 엇갈린 줄의 작은 비늘이 위로 기움 */
  vec2 q=r2(.35)*p/5.5;float row=floor(q.y);q.x+=row*.5;vec2 f=fract(q)-vec2(.5,.0);
  float sc=1.-clamp(length(vec2(f.x*1.3,(f.y-.55)*1.1)),0.,1.);
  return inr*(sc*.5+f.y*.35)*(1.-.5*F);
#elif MAT==11
  return 0.;
#elif MAT==12
  float w=fbm(p*.03);
  float dr=dRn(p,d);
  return inr*(.16*sin(-dr*.5+w*5.)+.08*sin(-dr*1.7+w*3.))*(1.-.5*F);
#elif MAT==13
  /* 땋은 실: 세 가닥이 번갈아 위 · 아래로 */
  float th=max(uSz.w,1.5);vec2 a=uAx.w>0.?AXC(p):vec2(CT(p),CB(p));
  float A=th*.5,rs=th*.62,k=TAU/(th*3.4),hb=-1e3;
  for(int i=0;i<3;i++){float ph=a.x*k+float(i)*TAU/3.;float c=A*sin(ph),z=cos(ph);float e=abs(a.y-c);
    if(e<rs){hb=max(hb,z*rs*.55+sqrt(rs*rs-e*e));}}
  return hb>-1e2?hb-W:-W*1.2;
#elif MAT==14
  /* 회중시계 무브먼트: 제네바 줄무늬 + 안쪽 둘레 원형 그레인 */
  vec2 q=r2(-.5)*p;float bd=fract(q.x/11.);
  float cg=.45*(1.-pow(2.*bd-1.,2.));
  return inr*cg*(1.-.4*F);
#else
  return 0.;
#endif
}
float HF(vec2 p,out vec3 s){
  s=scene(p);float a=clamp(-s.x/s.y,0.,1.);
  float h=s.y*sqrt(a*(2.-a))*PRS();
#if MAT==3
  h+=smoothstep(0.,-s.y*4.,s.x)*s.y*.9*PRS();
#endif
#if MAT==13
  if(s.x<0.)h=max(det(p,s)+s.y,0.)*PRS();
  return h;
#endif
  if(s.x<0.)h+=det(p,s);
  return h;
}

/* ───── 재질 빛 ───── */
vec3 shade(vec2 p,vec3 n,vec3 s,vec3 v,float h){
  float d=s.x,W=s.y,F=s.z;
  vec3 V=-v;float NoV=max(dot(n,V),1e-3);vec3 r=reflect(v,n);float ct=NoV;
  bool lt=uMode>.5?uEv.y>.5:uDark<.5;
  float a=clamp(-d/W,0.,1.);
  float face=smoothstep(.35,.75,a)*F;          /* 글자 면 */
  vec3 c=vec3(0.);
#if MAT==0 || MAT==1 || MAT==4 || MAT==5 || MAT==6
  /* 거울 금속(은 · 금 · 크롬): 환경 반사 + 박막 */
  vec3 F0=vec3(.78,.79,.83);
#if MAT==1
  F0=vec3(1.,.77,.33);
#endif
#if MAT==5
  F0=vec3(.8,.8,.86);
#endif
  float th=.5+.5*sin(p.x*.031+p.y*.023-uT*.4)*sin(p.y*.027-p.x*.012+uT*.3);
  vec3 e=ENV(r);
#if MAT==6
  /* 산화: 얼룩 부분은 거칠고 어둡고 옅은 산화막 색 · 가장자리에 먹 번짐 */
  float m=smoothstep(.48,.66,fbm(p*.03+2.*vec2(fbm(p*.02),fbm(p*.02+5.))));
  m*=mix(1.,.3,smoothstep(.35,.95,a));
  e=mix(e,ENVB(normalize(r+vec3(vn(p*.5)-.5,vn(p*.5+3.)-.5,0.)*.6))*.35,m);
  F0=mix(F0,vec3(.42,.4,.5),m);
#endif
  float fw=(.05+.35*pow(1.-ct,1.6))*(MAT==1?.35:1.);
#if MAT==6
  fw*=1.-m;
#endif
  c=e*FR(F0,ct)*mix(vec3(1.),film(th*.85+(1.-ct)*1.15)*1.25,fw);
#if MAT==6
  c=mix(c,vec3(.025,.02,.045)+c*.3,m*.8);                    /* 먹 같은 산화 얼룩 */
  c*=1.-.5*exp(-pow((m-.35)*9.,2.));                         /* 얼룩 둘레 번짐 */
#endif
#if MAT==5
  float cv=clamp(-h+W,0.,3.)/3.;c=mix(c,c*vec3(.55,.45,1.)*1.3,cv*.5);   /* 오목한 곳에 안쪽 보라 */
#endif
#if MAT==4
  /* 틈 안의 발광 섬유: 반투명 청보라 + 섬유 방향 줄 하이라이트, 틈 둘레로 빛이 샘 */
  vec2 aa=AXC(p);float L=max(uAx.w,1.);float fill=uMo.x<0.?1.:uMo.x;
  float wob=(sin(aa.x*.11)*2.+(vn(vec2(aa.x*.09,3.))-.5)*5.)*min(uSz.y/14.,1.);
  float cw=clamp(min(uSz.y,uSz.x)*.42,1.6,9.)*(.45+.55*vn(vec2(aa.x*.05,7.)))*smoothstep(L,L*.6,abs(aa.x));
  float on=smoothstep(-L,-L+1.,aa.x)*step(aa.x,-L+2.*L*fill+.01);
  float inr=smoothstep(-.3,-min(W*1.2,4.),d);
  float ed=abs(aa.y-wob)-cw;float cr=smoothstep(1.,-1.,ed)*inr*on;
  float fib=.5+.5*cos((aa.y-wob)*1.9+vn(vec2(aa.x*.04,aa.y*.6))*4.);
  vec3 T=normalize(vec3(cos(uAx.z),-sin(uAx.z),.15));vec3 Hh=normalize(LD(0)+V);float tdh=dot(T,Hh);
  float kk=pow(sqrt(max(1.-tdh*tdh,0.)),70.);
  float gl=.7+.9*uMo.z+.35*sin(aa.x*.08-uT*2.);
  vec3 fc=vec3(.16,.18,.95)*(.3+.9*fib)*gl+vec3(.55,.6,1.)*kk*.8*fib+vec3(.3,.25,.8)*pow(1.-ct,2.)*.3;
  c=mix(c,fc,cr);
  float ex=-L+2.*L*fill,onS=smoothstep(L,L*.55,abs(aa.x))*smoothstep(ex+8.,ex-4.,aa.x);   /* 빛 번짐은 끝을 부드럽게 */
  c+=vec3(.3,.34,1.)*(.3+.9*uMo.z)*exp(-max(ed,0.)/5.)*inr*onS*(1.-cr);   /* 틈 둘레로 새는 빛 */
#endif
  float pm=face;
  if(pm>0.){float fs=.04+.96*pow(1.-ct,5.);c=mix(c,vec3(.006,.006,.012)*(1.-fs)+ENV(r)*fs*.8,smoothstep(.35,.75,clamp(-s.x/s.y,0.,1.))*F);}   /* 검은 옻칠 면 */
#elif MAT==2
  /* 빛나는 유리: 겉 반사 + 속에서 올라오는 청백 빛 */
  float Fr=.04+.96*pow(1.-ct,5.);
  float cd=length(p-uAx.xy)/max(min(uSz.x,uSz.y),1.);
  float em=(.08+.75*exp(-cd*cd*3.2))*(1.+uMo.y*1.8+.3*uSt.y);
  float rim=exp(-max(-d,0.)/3.)*.9;                       /* 가장자리 테 빛 */
  c=ENV(r)*Fr+vec3(.42,.6,1.)*em*smoothstep(0.,1.,a)*(1.-Fr)+vec3(.55,.72,1.)*(pow(1.-ct,3.)*.5+rim*.35)+vec3(.02,.03,.08);
#elif MAT==3
  /* 벨벳: 정면은 어둡고 비스듬한 면 · 역광 가장자리가 밝음(Charlie sheen) + 결 방향 · 눌린 결 */
  vec3 base=vec3(.008,.009,.03);
  vec3 shc=mix(vec3(.5,.48,.95),vec3(.66,.6,1.),uSt.y);
  float nap=.6+.8*smoothstep(.25,.75,fbm(p*.03))+.3*dot(n.xy,normalize(vec2(.6,-.8)));   /* 결이 누운 방향이 바뀐 자리 */
  float fz=.8+.4*vn(p*2.7);
  float tf=det(p,s),ao=.22+.78*smoothstep(-8.5,-.5,tf);   /* 단추 둘레 깊은 그늘 */
  for(int i=0;i<3;i++){vec3 L=LD(i);float NoL=max(dot(n,L),0.);vec3 Hh=normalize(L+V);float NoH=max(dot(n,Hh),0.);
    float wr=clamp((dot(n,L)+.5)/2.25,0.,1.);
    c+=LC(i)*(base*wr+shc*DCh(.22,NoH)*VNe(NoL,NoV)*NoL*2.2*nap*fz);}
  c+=shc*ENVB(r)*.3*pow(1.-ct,2.)*nap*fz+base*.4;
  c*=ao;
#elif MAT==7
  /* 렌즈 유리: 깊은 남보라 몸체, 겉 반사 + 안쪽 반사 고리 + 속 빛 */
  float Fr=.05+.95*pow(1.-ct,5.);
  float dd=-d,R=max(min(uSz.x,uSz.y),4.);
  float rings=0.;for(int i=1;i<5;i++){float rr=R*(.18+.17*float(i));rings+=exp(-pow(dd-rr,2.)/(1.+.4*float(i)))*(1.-.15*float(i));}
  vec3 body=vec3(.006,.006,.03)+vec3(.05,.06,.35)*exp(-pow(length(p-uAx.xy)/(R*.45),2.))*(.5+1.5*uMo.y);
  c=ENV(r)*Fr+body*(1.-Fr)+vec3(.4,.42,1.)*rings*.08*smoothstep(.2,1.,a)*(1.+uMo.y)+vec3(.6,.65,1.)*pow(1.-ct,3.)*.3;
#elif MAT==8
  /* 진주(uEv.w=0): 분홍기 흰 몸체 + 속에서 번지는 빛 + 진주층 무지개 · 대리석(uEv.w=1): 비틀린 결의 회보라 맥 + 광택 코팅 */
  float mb=uEv.w;
  vec2 q=p*.018+1.4*vec2(fbm(p*.012),fbm(p*.012+4.));
  float vv=abs(sin((q.x+q.y*.6)*5.));float vein=((1.-smoothstep(0.,.07,vv))*.8+(1.-smoothstep(0.,.25,vv))*.2)*mb;
  float cl2=fbm(p*.05)*mb;
  vec3 base=mix(mix(vec3(.88,.84,.88),vec3(.9,.9,.93),mb),vec3(.34,.31,.46),vein*.75);
  base*=1.-.08*cl2;
  vec3 ir=mix(vec3(1.),film(.9*(1.-ct)+.3*fbm(p*.02)+.2)*1.3,.45);
  for(int i=0;i<3;i++){vec3 L=LD(i);float wr=clamp((dot(n,L)+.6)/2.56,0.,1.);c+=LC(i)*base*wr*.42;}
  c=mix(c,c*ir,mix(.6,.08,mb))+ENV(r)*FR(vec3(.04),ct)*mix(.7,1.,mb);
  c+=vec3(1.,.95,.98)*pow(max(dot(n,normalize(LD(0)+V)),0.),mix(18.,90.,mb))*mix(.35,.8,mb);
#elif MAT==9
  /* 에나멜 가죽: 거의 검은 남보라 + 투명 코팅의 날카로운 반사 */
  vec3 base=vec3(.016,.012,.04);
  float S0=min(W*1.25,5.5);float g=exp(-pow(d+S0,2.)/1.1);float st=smoothstep(.15,.6,sin(CT(p)*TAU/6.));
  for(int i=0;i<3;i++){vec3 L=LD(i);c+=LC(i)*base*max(dot(n,L),0.)*.6;}
  c=mix(c,vec3(.42,.38,.7)*.35,g*st);
  c+=ENV(r)*FR(vec3(.06),ct)*(1.5+uSt.y*.4);
#elif MAT==10
  /* 나비 날개: 구조색 — 보는 각도 · 비늘 기울기에 따라 파랑 → 보라 → 청록으로 */
  vec2 q=r2(.35)*p/5.5;float row=floor(q.y);q.x+=row*.5;vec2 cell=floor(q);
  float hs=h21(cell);
  /* 모르포 나비처럼 파랑 · 보라 · 청록 사이만 움직임(무지개 전체가 아님) */
  float ph=clamp(.15+1.1*(1.-ct)+.3*(fbm(p*.02)-.5)+(hs-.5)*.14+uMo.y*.55+uSt.y*.2,0.,1.3);
  vec3 sc=mix(vec3(.02,.3,.75),vec3(.02,.07,.62),smoothstep(.0,.35,ph));      /* 정면: 청록빛 파랑 → 파랑 */
  sc=mix(sc,vec3(.28,.06,.62),smoothstep(.45,1.,ph));                       /* 비스듬히: 보라 */
  float vein=1.-smoothstep(.0,.05,abs(sin(dot(p,vec2(.05,.03))+fbm(p*.02)*2.)));
  c=sc*(.15+1.1*pow(ct,2.))*(1.-.8*vein)+ENV(r)*FR(vec3(.03),ct)*.45;
  c*=1.-.35*face;
#elif MAT==11
  /* 보석: 면 법선(테이블 · 크라운 · 거들), 겉 반사 + 세 파장 굴절 「불」 + 반짝임 */
  vec2 q=p-uAx.xy;float R=max(min(uSz.x,uSz.y),3.);float rd=1.-clamp(-d/R,0.,1.);
  float ang=atan(-q.y,q.x);float sec=TAU/16.;
  float tilt=rd<.38?0.:rd<.72?.42:.9;float off=rd>.72?sec*.5:0.;
  float k=floor((ang-off)/sec+.5);float tk=k*sec+off;
  vec3 nf=normalize(vec3(cos(tk)*tilt,sin(tk)*tilt,1.));
  nf=normalize(mix(n,nf,smoothstep(.0,.5,a)));
  vec3 rr=reflect(v,nf);float c2=max(dot(nf,V),0.);
  vec3 iR=refract(v,nf,1./2.40),iG=refract(v,nf,1./2.42),iB=refract(v,nf,1./2.45);
  vec3 bt=vec3(.66,.48,1.);
  vec3 fire=vec3(ENV(reflect(iR,vec3(0.,0.,1.))*vec3(-1.,1.,-1.)).r,ENV(reflect(iG,vec3(0.,0.,1.))*vec3(-1.,1.,-1.)).g,ENV(reflect(iB,vec3(0.,0.,1.))*vec3(-1.,1.,-1.)).b);
  float fl=1.+uMo.y*3.+uSt.y*.5;
  c=ENV(rr)*FR(vec3(.17),c2)+fire*bt*.85*fl+vec3(.04,.02,.1);
  float edg=1.-smoothstep(.0,.035,abs(fract((ang-off)/sec+.5)-.5)*rd)*(1.-exp(-pow((rd-.38)*30.,2.)))*(1.-exp(-pow((rd-.72)*30.,2.)));
  c+=vec3(.9,.9,1.)*edg*.12*(1.-rd*.3);
  c*=1.-.25*face;
#elif MAT==12
  /* 조개 진주층: 자라난 결의 옅은 색띠 + 강한 무지개 + 새틴 광 */
  vec3 base=lt?vec3(.82,.8,.86):vec3(.58,.56,.66);
  vec3 ir=mix(vec3(1.),film(1.2*(1.-ct)+.12*sin(-dRn(p,d)*.12)+.4*fbm(p*.015)+.1)*1.25,.6);
  for(int i=0;i<3;i++){vec3 L=LD(i);float wr=clamp((dot(n,L)+.5)/2.25,0.,1.);c+=LC(i)*base*wr*.4;}
  c=mix(c,c*ir,.6)+ENV(r)*FR(vec3(.05),ct)*.7+vec3(1.)*pow(max(dot(n,normalize(LD(0)+V)),0.),30.)*.25;
#elif MAT==13
  /* 땋은 실: 꼬인 섬유 · 가는 하이라이트 */
  vec3 base=vec3(.05,.06,.38);
  float th=max(uSz.w,1.5);vec2 aa=uAx.w>0.?AXC(p):vec2(CT(p),CB(p));
  float fs=.5+.5*sin((aa.x*.9+aa.y*2.1)*TAU/2.6);
  vec3 T=normalize(vec3(.75,.65,.1));
  for(int i=0;i<3;i++){vec3 L=LD(i);vec3 Hh=normalize(L+V);float tdh=dot(T,Hh);
    float kk=pow(sqrt(max(1.-tdh*tdh,0.)),40.);float wr=clamp((dot(n,L)+.4)/1.96,0.,1.);
    c+=LC(i)*(base*wr*.7+vec3(.6,.62,1.)*kk*.3*(.2+.8*fs));}
  c*=.2+.8*smoothstep(.3,W*1.1,h);   /* 가닥 사이 그늘 */
#elif MAT==14
  /* 금 무브먼트: 줄무늬 방향으로 늘어진 반사(이방) + 모서리 거울 광택 */
  vec3 F0=vec3(1.,.76,.36);vec3 tg=normalize(vec3(r2(-.5)*vec2(1.,0.),0.));
  vec3 e=(ENV(r)+ENV(normalize(r+tg*.22))+ENV(normalize(r-tg*.22))+ENV(normalize(r+tg*.45))+ENV(normalize(r-tg*.45)))/5.;
  c=mix(e,ENV(r),smoothstep(.8,.3,a))*FR(F0,ct);
  float pm=face;if(pm>0.){c=mix(c,c*.55+vec3(.02,.015,.01),pm*.35);}
#elif MAT==15
  /* 스케치 종이: 회색 모눈 종이 면 + 먹 윤곽 두 줄 + 가장자리 빗금 */
  vec3 pa=lt?vec3(.56,.56,.6):vec3(.05,.05,.07);vec3 ink=lt?vec3(.03,.025,.05):vec3(.62,.6,.72);
  vec2 g=abs(fract(p/12.)-.5)*12.;float gr=1.-smoothstep(.0,.6,min(g.x,g.y));
  vec2 g2=abs(fract(p/60.)-.5)*60.;float gr2=1.-smoothstep(.0,.8,min(g2.x,g2.y));
  c=pa*(1.+.06*(vn(p*.7)-.5)+.04*(vn(p*3.1)-.5))-(lt?vec3(.1):vec3(-.03))*gr-(lt?vec3(.15):vec3(-.05))*gr2;
  float ol=1.-smoothstep(.7,1.6,abs(d+1.));float ol2=(1.-smoothstep(.35,1.,abs(d+3.8+sin(p.x*.3+p.y*.2)*.4)))*.7;
  float ht=(1.-smoothstep(.2,.6,abs(fract((p.x+p.y)/4.)-.5)*4.))*smoothstep(-9.,-3.,d)*.35*(1.-F);
  c=mix(c,ink,max(max(ol,ol2),ht));
  c+=uK1*.25*uSt.y*smoothstep(-6.,-1.,d);
#endif
  return c;
}
vec3 tone(vec3 c){c*=1.05;c=clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.);return pow(c,vec3(1./2.2));}   /* ACES 근사 — Narkowicz */
void main(){
  vec2 p=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y)/uScale;
  float zs=max(uXf.z,.01);p=(p-uXf.xy)/zs;float AA=uScale*zs;
  vec3 s;float h=HF(p,s);
  float cov=clamp(.5-s.x*AA,0.,1.);
  vec3 base;float ba;
  if(uMode>.5){
    vec2 cc=uRes/uScale*.5;vec2 uv=(gl_FragCoord.xy/uScale-cc)/cc.y;
    if(uEv.y>.5){base=mix(vec3(.3,.3,.33),vec3(.62,.62,.65),smoothstep(-1.,.6,uv.y));base*=1.-.18*dot(uv,uv);}
    else{base=vec3(.012,.01,.035)*(1.2-.5*dot(uv,uv));
      for(int i=0;i<7;i++){float fi=float(i);vec2 bp=vec2(h21(vec2(fi,2.))*3.6-1.8,h21(vec2(fi,5.))*1.6-.8);
        base+=vec3(.25,.12,.6)*.05*smoothstep(.22,.0,length(uv-bp))*(.5+.5*h21(vec2(fi,9.)));}}
    vec3 ss=scene(p-vec2(0.,uEv.z));
    base*=1.-(uEv.y>.5?.35:.6)*(1.-smoothstep(-4.,18.,ss.x));
    base=pow(max(base,0.),vec3(1./2.2));ba=1.;
  }else{
    vec3 ss=scene(p-vec2(0.,2.5));
    ba=(1.-smoothstep(-3.,8.,ss.x))*(uDark>.5?.45:.16)+(1.-smoothstep(0.,2.,s.x))*(uDark>.5?.25:.1);
    base=pow(uShc,vec3(1./2.2));
#if MAT==15
    ba*=.4;
#endif
  }
  vec3 col=base;float al=ba;
  /* 포커스 테 */
  if(uSt.w>0.){float fr=(1.-smoothstep(1.,1.8,abs(s.x-4.)))*uSt.w;if(fr>0.){vec3 fc=pow(uK1*1.4+.05,vec3(1./2.2));col=(fc*fr+col*al*(1.-fr))/max(fr+al*(1.-fr),1e-4);al=fr+al*(1.-fr);}}
  if(cov>0.){
    vec3 s1,s2;float e=.7;
    float hx=HF(p+vec2(e,0.),s1),hy=HF(p+vec2(0.,e),s2);
    vec3 n=normalize(vec3(-(hx-h)/e,(hy-h)/e,1.));
    vec2 cc=uRes/uScale*.5;
    vec3 v=normalize(vec3((gl_FragCoord.x/uScale-cc.x)/(max(cc.x,cc.y)*7.),(gl_FragCoord.y/uScale-cc.y)/(max(cc.x,cc.y)*7.),-1.));
    vec3 c=tone(shade(p,n,s,v,h));
    float ma=1.;
#if MAT==2
    ma=.55+.45*clamp(length(c)*.7,0.,1.);
#elif MAT==7
    ma=.94;
#endif
#if MAT==13
    cov*=smoothstep(.05,.7,h);
#endif
    if(uSt.z>.5){float l=dot(c,vec3(.3,.59,.11));c=mix(c,vec3(l),.75);ma*=.45;}
    float ca=cov*ma;
    col=(c*ca+col*al*(1.-ca))/max(ca+al*(1.-ca),1e-4);al=ca+al*(1.-ca);
  }
  col+=(h21(gl_FragCoord.xy+fract(uT))-.5)/255.;
  gl_FragColor=vec4(col,uMode>.5?1.:al);
}
"""

MATS = ["ag", "au", "gls", "vel", "fib", "mol", "oxi", "lns", "prl", "pat", "wng", "gem", "nac", "brd", "mov", "skt"]


def src():
    return {f"mk_{m}": "#define MAT " + str(i) + "\n" + HEAD + BODY for i, m in enumerate(MATS)}


def js_expr():
    """본문은 한 번만 싣고 재질 번호만 앞에 붙인다(페이지 크기)."""
    import json
    return ("((B) => { const o = {}; " + json.dumps(MATS) + ".forEach((m, i) => { o['mk_' + m] = '#define MAT ' + i + '\\n' + B; }); return o; })("
            + json.dumps(HEAD + BODY) + ")")
