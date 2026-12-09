"""(규칙 예외) 액체 은 · 금 · 유리 — 3D 레이마칭 무대 셰이더 (lq3)

2D 부품 거리장(liquid.LIQ와 같은 part · 아틀라스)을 둥근 두께로 부풀려 실제 입체로 만들고,
3D 띠 조각(금 리본) · 3D 구슬 · 각진 유리 모래시계(굴절 · 분산 · 내부 반사 · 흡수) · 빛 고리 · 금 먼지를 더한다.
환경 · 재질 · 바닥 · 톤 매핑은 위 「액체 은 모핑」(gl.CHROME)과 같은 식이다 — 같은 품질 기준.

출처(credits.py 표 T1–T7 · 모두 직접 씀, Shadertoy 등 라이선스가 분명하지 않은 코드는 옮기지 않음):
- smin · 둥근 상자 · 사면체 법선 · 코사인 팔레트 = Inigo Quilez 글의 기술 코드 조각(MIT)
- 프레넬 = Schlick 근사(수식), 박막 = 광로차 원리(Zucconi · Belcour & Barla)를 팔레트로 근사
- 톤 매핑 = Krzysztof Narkowicz 「ACES Filmic Tone Mapping Curve」(공개 글의 수식)
- 유리 굴절 · 전반사 = GLSL 내장 refract/reflect, 세 파장 분산 · 두께 흡수(Beer–Lambert)는 직접 씀
- 띠 틀 = 평행 이동 틀(parallel transport, 일반 기하 기법)
- 영감: 금 리본 = 사용자 제공 이미지 A, 유리 모래시계 · 빛 고리 · 금 먼지 = 사용자 제공 이미지 B (《실버 팰리스》 · © Elementa)
"""
import liquid

COMMON = liquid.LIQ[: liquid.LIQ.index("vec3 scene(vec2 p)")]

LQ3 = COMMON + r"""
uniform vec4 uCam; uniform vec4 uGl; uniform vec4 uOrb; uniform float uZb;
uniform vec4 uMl; uniform vec4 uMs; uniform vec4 uOp; uniform vec4 uOq;   // 9판 보충 「열기」 녹음: uOp x 녹음 · y 퍼짐 · z 카메라 내려봄 · w 1이면 씀 / uOq x 밀려 올라가는 가장자리(무대 css y, 1e4 넘으면 없음) · y 진폭 · z 위상 · w 너울
 float RND=0.,SOL=0.;   // 녹는 동안: 육각 → 둥근 단면 · 속 빈 껍질 → 꽉 찬 덩이   // 홈 「녹아 다시 굳음」: uMl x 녹음 · y 퍼짐 · z 굳음 · w 1이면 씀 / uMs x · y 판 반폭 · 반높이(px) · z 가장자리 출렁임(px) · w 출렁임 위상
uniform vec4 uQl; vec4 Q4;   // 6판 품질: 걸음 수 · 유리 안 굴절 · 바닥 반사 · 먼지 · 반짝임(0이면 높음)
uniform vec4 uLt; uniform vec4 uLA; uniform vec4 uLB; uniform vec4 uB0; uniform vec4 uB1; uniform vec4 uHue; uniform vec4 uMt; uniform vec4 uGt; uniform vec4 uLq; uniform vec4 uFoc; uniform float uOff; float NM=0.;   // 홈: uMt = 금속 색(rgb 곱, w>0이면 중립 은 모드 NM) · uOff = 렌즈 이동(css px, 펼친 화면에서 모래시계를 옆으로)   // 홈(시안 7판+): uHue.rgb = 프로젝트 빛 색(밝기 1로 맞춘 값), w = 섞는 양(0이면 원래 청백)
vec3 TN(vec3 c){if(uHue.w<=0.)return c;float l=dot(c,vec3(.299,.587,.114));return mix(c,uHue.rgb*l,uHue.w);}   // 빛 색만 바꾸고 밝기는 그대로   // uB0 · uB1 = 물체를 감싸는 상자(px, w>0이면 씀)
vec3 TL(vec3 c){if(uLq.w<=0.)return TN(c);float l=dot(c,vec3(.299,.587,.114));return mix(c,uLq.rgb*l,uLq.w);}   // 액체 색(홈 네 칸) — 없으면 빛 색
   // 속 광원: x 세기 · y 빛줄기 세기 · z 렌즈 줄기 / 위 · 아래 수은 덩어리 px(x,y) · 무게   // uGold · uDust는 공통 부분에
vec2 CC; float KK;
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
vec3 OBJ(vec3 p){p.xz*=rot(uCam.x);p.yz*=rot(uCam.y);return p;}
vec3 PX(vec3 p){return vec3(CC.x+p.x*KK,CC.y-p.y*KK,p.z*KK);}
// 2차 smooth min — Inigo Quilez, MIT (iquilezles.org/articles/smin)
float smin3(float a,float b,float k){if(k<=0.)return min(a,b);float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
// 3D 띠 조각: a → b 축, 너비 방향이 축 둘레로 φa → φb 비틀림(금 리본)
// 둥근 상자 거리(IQ distfunctions, MIT)를 띠 조각 틀에 맞춰 씀 · 끝은 평평하게 잘라 이음
float sdRib(vec3 q,vec4 r,vec4 k,vec4 s){
  vec3 a=r.xyz,b=k.yzw,ba=b-a;float L=max(length(ba),1e-3);vec3 e=ba/L;
  float u=dot(q-a,e),h=clamp(u,0.,L);vec3 c=q-a-e*h;
  vec3 n1=normalize(cross(e,vec3(0.,0.,1.))+vec3(0.,0.,1e-4));vec3 n2=cross(e,n1);
  float ph=mix(r.w,s.w,h/L);vec3 wd=cos(ph)*n1+sin(ph)*n2,td=cross(e,wd);
  // 끝은 축에 수직으로 자름(이웃 조각과 너비 방향이 이음매에서 같아 틈이 1px 안팎) — 겹치지 않아 비늘 자국이 없음
  float rr=s.z*.85;
  vec3 bb=vec3(abs(u-h),abs(dot(c,wd))-(s.x-rr),abs(dot(c,td))-(s.z-rr));
  return length(max(bb,0.))+min(max(bb.y,bb.z),0.)-rr;
}
float hexr0(vec2 p){p=abs(p);return max(p.x*.8660254+p.y*.5,p.y);}
float hexr(vec2 p){return RND>0.?mix(hexr0(p),length(p)*.94,RND):hexr0(p);}
float sdS(vec2 p,vec2 a,vec2 b){vec2 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/dot(ba,ba),0.,1.);return length(pa-ba*h);}
// 각진 수정 모래시계(육각 단면 회전체, 속 빈 껍질 + 위 · 아래 육각 판), 단위 px, y 위
float sdGlass(vec3 p){
  float H=uGl.z;vec2 q=vec2(hexr(p.xz),abs(p.y));
  float nk=H*.1,B=H*.5,y1=H*.62,tp=H*.9;
  vec2 a0=vec2(nk,0.),a1=vec2(B,y1),a2=vec2(B*.9,tp),a3=vec2(0.,tp);
  float d=min(min(sdS(q,a0,a1),sdS(q,a1,a2)),sdS(q,a2,a3));
  float R=q.y<y1?mix(nk,B,q.y/y1):mix(B,B*.9,(q.y-y1)/(tp-y1));
  d*=(q.x<R&&q.y<tp)?-1.:1.;
  float sh=SOL>0.?mix(abs(d),d,SOL)-H*.024:abs(d)-H*.024;
  float pt=H*.045,Pr=B*1.1,rr=1.4;
  vec2 e=vec2(hexr(p.xz)-Pr+rr,abs(abs(p.y)-tp-pt)-pt+rr);
  float pl=length(max(e,0.))+min(max(e.x,e.y),0.)-rr;
  return min(sh,pl);
}
vec3 GLQ(vec3 p){vec3 q=p-vec3(CC.x,CC.y+uGl.w,0.);q.y=-q.y;float c=cos(uGl.y),s=sin(uGl.y);q.xy=vec2(c*q.x+s*q.y,-s*q.x+c*q.y);return q;}
// 녹아 다시 굳음(홈 8판): 모래시계 몸 → 한 덩이(타원체, 아래로 처짐) → 카드 크기의 평평한 판(가장자리 출렁임). 거리장을 섞어 모양을 잇는다
float sdEll(vec3 p,vec3 r){float k0=length(p/r),k1=length(p/(r*r));return k0*(k0-1.)/max(k1,1e-5);}   // Inigo Quilez, MIT
// ── 9판 보충: 점성 녹음 — 한 덩이 액체(거리장 하나로 잇기) ──
// 녹아 처짐: 위에서부터 녹는 앞선(front)이 내려오며 그 위는 아래의 덩이로 흘러들고(거리장을 자리마다 다르게 섞음), 몸 전체는 바닥 쪽으로 조금 주저앉고 넓어짐.
// 덩이(바닥에 고인 둥근 품)는 녹은 만큼 자람 — 같은 거리장 안에서 몸 → 덩이로 옮겨 감(공간 변형 + 부드러운 합집합: IQ distance functions · smooth minimum, MIT)
float FRONT=0.;
float sdSlump(vec3 q0,float m,float yF){
  float H=uGl.z,U0=H-yF,u=q0.y-yF,fh=U0*(1.-m),C=1.+5.*m;
  float an=atan(q0.z,q0.x),lb=1.+.5*sin(an*5.+.4)+.3*sin(an*3.-1.1);                     // 둘레가 고르지 않게(혀처럼 늘어지는 자리)
  bool OP=uOp.w>0.;   // 열기에만: 고르지 않은 둘레 · 좁아지는 윗덩이 · 겉을 덮는 반죽(보기 바꾸기 「녹아 다시 굳음」은 그대로)
  u+=(OP?H*.42*sin(3.1416*min(m*1.3,1.))*pow(clamp(length(q0.xz)/(H*.66),0.,1.3),3.)*lb:H*.32*sin(3.1416*min(m*1.4,1.))*pow(length(q0.xz)/(H*.62),2.))*step(fh,u);   // 열기: 가장자리만 둥글게 말려 내려감 — 가운데는 둥근 등(지붕처럼 뾰족하지 않게)
  bool ab=u>fh;float u0=ab?fh+(u-fh)*C:u;                                 // 녹는 앞선(fh) 위는 그 자리로 무너져 내려앉음(위가 먼저)
  float sx=ab&&OP?1.-.3*smoothstep(.1,.6,m):1.+.28*m*(ab?1.:1.-u/max(fh,1.));   // 무너진 윗덩이는 옆으로 흘러 나가 좁아짐(넓은 판으로 남지 않게)
  vec3 sp=vec3(q0.x/sx,yF+u0,q0.z/sx);float c=cos(uGl.y),sn=sin(uGl.y);sp.xy=vec2(c*sp.x+sn*sp.y,-sn*sp.x+c*sp.y);
  RND=m;SOL=smoothstep(0.,.45,m);float g=sdGlass(sp)/(sx*(ab?C:1.));RND=0.;SOL=0.;
  g-=H*(.03*m+(ab?.07*smoothstep(0.,.5,m):0.));                          // 모서리가 둥글어지고, 무너진 층 사이가 메워져 한 덩이로
  g+=H*.012*m*(1.-m)*sin(q0.y*.09+uT*2.4+atan(q0.z,q0.x)*3.);             // 무른 표면의 느린 일렁임
  FRONT=yF+fh;
  if(OP){ float w=smoothstep(.1,.45,m);                                                          // 흘러내린 반죽이 아래 몸을 덮음 — 넓은 바닥 · 둥근 등(지붕 · 기둥 없이 한 덩이)
    vec3 dq=q0-vec3(0.,yF,0.);dq.xz*=1.+.06*sin(an*5.+.4+q0.y*.02);
    float dl=sdEll(dq,vec3(H*(.62+.1*m),fh+H*(.12+.22*smoothstep(.1,.5,m)),H*(.62+.1*m)));   // 무너진 윗덩이까지 삼킴(위에 얹힌 판 · 처마 없이)
    g=mix(g,smin3(g,dl,H*.14),w); }
  float mo=sdEll(q0-vec3(0.,yF,0.),vec3(H*(.42+.5*m),H*(.08+.4*m),H*(.42+.5*m)));   // 바닥에 고이는 둥근 품 — 녹은 만큼 자람
  return mix(smin3(g,mo,H*(.04+.2*m)),mo,.7*smoothstep(.5,.95,m));
}
// 흘러내리는 줄기 다섯: 녹는 앞선의 바깥 둘레에서 아래 덩이로 — 끝에 방울, 다 흐르면 꼬리가 끊겨 덩이에 떨어짐
float sdDrips(vec3 q0,float m,float yF){
  float H=uGl.z,d=1e5;
  float fh=FRONT-yF,Rx=H*(.62+.1*m),Ry=fh+H*(.12+.22*smoothstep(.1,.5,m));
  for(int i=0;i<5;i++){float fi=float(i),hs=fract(sin(fi*91.7)*437.5),a=fi*1.2566+.234+.15*(hs-.5);
    float st=.16+.3*hs,g=clamp((m-st)/(.38+.16*hs),0.,1.);if(g<=0.)continue;                  // 줄기마다 시작 · 속도가 어긋남 — 길이가 제각각
    float gt=clamp((m-st-.42)/.3,0.,1.);gt=gt*gt*(3.-2.*gt);g=g*(2.-g);
    float yT=yF+Ry*.8,L=(yT-yF)*g*mix(.5+.5*hs,1.,smoothstep(.6,.9,m)),yB=yT-L,yA=max(yT-(yT-yF)*gt*.97,yB);
    float hy=clamp((yT-q0.y)/max(L,1.),0.,1.);                                                 // 위 0 → 끝 1
    float aw=a+(.12*sin(hy*2.6+fi*2.1)+.06*hy*sin(uT*2.2+fi*1.9))*hy;                           // 옆으로 휘고 끝이 흔들림
    float yc=clamp(q0.y,yB,yA),ey=(yc-yF)/Ry,rc=Rx*sqrt(max(1.-ey*ey,0.))*(1.+.06*sin(aw*5.+.4)); // 덩이 겉면을 타고 흐름
    float rr=H*mix(.06,.014,pow(hy,.55))*(1.-.15*g);                                          // 위가 굵고 아래로 가늘어짐
    vec2 dir=vec2(cos(aw),sin(aw));
    float c=length(vec3(q0.x-dir.x*rc,q0.y-yc,q0.z-dir.y*rc))-rr;
    float eb=(yB-yF)/Ry,rb=Rx*sqrt(max(1.-eb*eb,0.))+H*.02;
    float bl=length((q0-vec3(dir.x*rb,yB-H*.015,dir.y*rb))*vec3(1.,.8,1.))-H*.05*(1.-.55*smoothstep(.85,1.,g));  // 끝에 맺힌 방울(아래로 불룩)
    d=min(d,smin3(c,bl,H*.04));}
  return d;}
// 고인 웅덩이 → 화면을 덮는 얇은 막: 둥근 가장자리(표면 장력 — 가장자리 반지름 = 두께), 부피 = 녹은 양
float sdPool(vec3 q0,float m,float s,float yF){
  float H=uGl.z,V=.6*H*H*H*smoothstep(.12,.95,m),hp0=H*.07;
  float R0=sqrt(V/(6.2832*hp0)),R=mix(R0,5.6*KK,s*s*(3.-2.*s));
  float hp=max(mix(hp0,V/(6.2832*R*R),s),6.);   // 덮는 막이 너무 얇으면 물결 사이로 구멍이 뚫려 보임
  if(R<1.)return 1e5;
  float an=atan(q0.z,q0.x),ph=uT*2.2;R*=1.+(.05*sin(an*5.+ph)+.03*sin(an*9.-ph*1.3))*(.4+s);   // 가장자리가 출렁이며 밀려감
  float ry=(2.2*s+1.4*uOq.w)*(sin(q0.x*.052+q0.z*.031+uT*1.7)+.7*sin(q0.z*.067-q0.x*.029-uT*1.3)+.5*sin(q0.x*.09+q0.z*.083+uT*2.1));   // 퍼지며 출렁이는 막 — 짧은 물결 여럿이 엇갈려 반사가 흐름(화면 전체가 한꺼번에 밝아졌다 어두워지지 않게)
  vec2 e=vec2(length(q0.xz)-R+hp,abs(q0.y-yF-hp-ry));
  return length(max(e,0.))+min(max(e.x,e.y),0.)-hp;}
vec2 opLG(vec3 p){vec3 q0=p-vec3(CC.x,CC.y+uGl.w,0.);q0.y=-q0.y;float yF=-uGl.z*.99,m=uOp.x,s=uOp.y;
  float g=sdSlump(q0,min(m+.1*s,1.),yF)+uGl.z*.9*s*s;                                                 // 퍼지는 동안 남은 몸도 막으로 내려앉아 사라짐
  float l=smin3(sdDrips(q0,m,yF)+uGl.z*.3*s,sdPool(q0,m,s,yF),uGl.z*.05);
  return vec2(g,l);}
float sdObj(vec3 p){
  if(uOp.w>0.){vec2 d=opLG(p);return smin3(d.x,d.y,uGl.z*.07*(.3+uOp.x));}
  vec3 q=GLQ(p);float g=sdGlass(q);
  if(uMl.w<=0.)return g;
  float H=uGl.z,m=uMl.x,s=uMl.y;
  vec3 q0=p-vec3(CC.x,CC.y+uGl.w,0.);q0.y=-q0.y;
  float b=sdEll(q0-vec3(0.,-H*.22*m*(1.-s),0.),mix(vec3(H*.52,H*.95,H*.52),vec3(H*.78,H*.66,H*.62),m));   // 물방울처럼 둥글게 모이며 조금 처짐
  float bs=sdEll(q0-vec3(0.,-H*.24,0.),vec3(H*.78,H*.66,H*.62)*mix(.25,1.,smoothstep(.1,.85,m)));   // 9판 보충: 녹은 만큼 자라는 덩이
  float gs=sdSlump(q0,m,-H*.5)+H*.5*smoothstep(.55,1.,m);   // 위에서부터 처지며 덩이로 흘러듦(끝에는 덩이만)
  b=smin3(gs,bs,H*.12);
  float an=atan(q0.y,q0.x);
  vec3 sr=vec3(uMs.x,uMs.y,H*.035);vec3 bq=abs(q0)-sr+H*.03;
  float sl=length(max(bq,0.))+min(max(bq.x,max(bq.y,bq.z)),0.)-H*.03+uMs.z*sin(an*5.+uMs.w)*.5+uMs.z*sin(an*9.-uMs.w*1.3)*.3;
  return mix(m>0.?b:g,sl,smoothstep(0.,1.,s));}
float gl3(vec3 pw){return sdObj(PX(OBJ(pw)))/KK;}
vec2 map3(vec3 pw){
  vec3 p=PX(OBJ(pw));
  float d=1e5,W=1.,F=0.,d3=1e5;
  for(int i=0;i<48;i++){
    if(float(i)>=uN)break;
    vec4 R=uR[i],P=uP[i],Q=uQ[i];
    if(P.x>10.5){d3=smin3(d3,length(p-R.xyz)-R.w,Q.y);continue;}
    if(P.x>9.5){                                        // 띠 조각: 둘레 구 밖이면 건너뜀(비용)
      vec3 m=(R.xyz+P.yzw)*.5;float bnd=length(p-m)-length(P.yzw-R.xyz)*.5-Q.x;
      d3=bnd>d3+Q.y?min(d3,bnd):smin3(d3,sdRib(p,R,P,Q),Q.y);continue;}
    float h;float di=part(p.xy,R,P);
    d=smw(di,d,Q.y,h);W=mix(W,Q.x,h);F=mix(F,Q.z,h);
  }
  float e=d+W;
  float dm=min(length(vec2(max(e,0.),p.z))-W,d3);   // 2D 거리장을 둥근 두께 W로 부풀림(가운데 두께 2W)
  float id=d3<=dm+1e-3?2.:0.;
  if(uGl.x>.5){float g=sdObj(p)*(uMl.w>0.||uOp.w>0.?.75:1.);if(g<dm){dm=g;id=1.;}}
  return vec2(dm/KK,id);
}
// 사면체 법선 — Inigo Quilez, MIT (iquilezles.org/articles/normalsSDF)
vec3 nrm(vec3 p){const vec2 k=vec2(1.,-1.);float h=(1.4+2.2*uGold)/KK;   // 아틀라스 이중선형 보간의 꺾임이 보이지 않게 넓게
  return normalize(k.xyy*map3(p+k.xyy*h).x+k.yyx*map3(p+k.yyx*h).x+k.yxy*map3(p+k.yxy*h).x+k.xxx*map3(p+k.xxx*h).x);}
vec3 nrmG(vec3 p){const vec2 k=vec2(1.,-1.);float h=.5/KK;
  return normalize(k.xyy*gl3(p+k.xyy*h)+k.yyx*gl3(p+k.yyx*h)+k.yxy*gl3(p+k.yxy*h)+k.xxx*gl3(p+k.xxx*h));}
vec2 slab(vec3 ro,vec3 rd,float zb,float tm){
  if(abs(rd.z)<1e-4)return abs(ro.z)<=zb?vec2(0.,tm):vec2(1.,0.);
  float a=(-zb-ro.z)/rd.z,b=(zb-ro.z)/rd.z;return vec2(max(min(a,b),0.),min(max(a,b),tm));
}
vec2 march(vec3 ro,vec3 rd,float tm){
  vec2 r=slab(ro,rd,uZb/KK,tm);
  if(uB0.w>0.){vec3 q0=PX(OBJ(ro)),dq=OBJ(rd)*vec3(KK,-KK,KK);dq+=vec3(equal(dq,vec3(0.)))*1e-6;   // 상자 밖 광선은 걷지 않음(비용)
    vec3 a=(uB0.xyz-q0)/dq,b=(uB1.xyz-q0)/dq,lo=min(a,b),hi=max(a,b);
    r.x=max(r.x,max(max(lo.x,lo.y),lo.z));r.y=min(r.y,min(min(hi.x,hi.y),hi.z));}
  if(r.x>=r.y)return vec2(-1.,0.);
  float t=r.x;
  for(int i=0;i<100;i++){if(float(i)>=Q4.x)break;vec2 h=map3(ro+rd*t);if(h.x<.0007+.0009*t)return vec2(t,h.y);t+=h.x*.72;if(t>r.y)break;}
  return vec2(-1.,0.);
}
// 스튜디오 환경 — 「액체 은 모핑」(gl.CHROME env)과 같은 구성. 금일 때 위 소프트박스 · 테두리 띠 · 바닥 되비침을 따뜻하게
float sbox(vec3 r,vec3 dir,vec2 sz,float sf){float d=dot(r,dir);if(d<=0.)return 0.;vec3 rp=r/d;
  vec3 rt=normalize(cross(dir,vec3(0.,0.,1.)+vec3(.001,0.,0.)));vec3 up=cross(rt,dir);vec2 q=vec2(dot(rp,rt),dot(rp,up));
  vec2 e=abs(q)-sz;return 1.-smoothstep(-sf,sf,max(e.x,e.y));}
vec3 env(vec3 r){
  vec3 c=mix(vec3(.002,.0022,.003)+vec3(.01,.011,.016)*exp(-abs(r.y)*6.),vec3(.0024)+vec3(.012)*exp(-abs(r.y)*6.),NM);   // NM = 홈: 푸른 기운 없는 중립 은
  float kb=sbox(r,normalize(vec3(.25,1.,.3)),vec2(.85,.38),.2);
  c+=mix(vec3(1.,.985,.96),vec3(1.,.88,.7),uGold)*3.4*kb*(.55+.45*smoothstep(-.6,.9,r.x+r.z));
  c+=vec3(1.)*1.6*sbox(r,normalize(vec3(-.6,.7,-.5)),vec2(.22,.16),.05);
  c+=mix(mix(vec3(.62,.82,1.),vec3(.8),NM),vec3(1.,.84,.6),uGold)*2.4*sbox(r,normalize(vec3(-1.,.12,.32)),vec2(.07,1.3),.04);
  c+=mix(mix(uK1,vec3(dot(uK1,vec3(.299,.587,.114))),NM),vec3(1.,.5,.2),uGold)*3.6*sbox(r,normalize(vec3(1.,.05,-.35)),vec2(.05,1.1),.035);
  c+=vec3(.95,.97,1.)*.9*exp(-abs(r.y-.03)*70.)*smoothstep(-.2,.6,-r.z);
  c+=vec3(1.)*16.*smoothstep(.9965,.9995,dot(r,normalize(vec3(-.45,.62,.75))));
  c+=mix(mix(uK2,vec3(dot(uK2,vec3(.299,.587,.114))),NM)*.22,vec3(.42,.24,.08),uGold)*smoothstep(-.1,-.7,r.y);
  c+=vec3(.1,.102,.11)*smoothstep(-.1,.95,r.z)*smoothstep(-.7,.8,r.y);   // 카메라 쪽 반사판(정면 면이 비지 않게)
  return c;
}
// 유리 너머로 보이는 것: 환경 + 뒤쪽 푸른 흰빛(뒤에서 비추는 빛, 참고 B)
vec3 envT(vec3 r){vec3 bd=normalize(vec3(.05,.1,-1.));float g=max(dot(r,bd),0.);
  return env(r)*.5+mix(vec3(.5,.68,1.),vec3(.7),NM)*uCam.w*(.025+.3*pow(g,6.)+pow(g,60.)*2.2);}
vec3 LC;   // 속 광원(좁은 목) 월드 위치
vec3 chrome(vec3 p,vec3 rd,vec3 n){
  vec3 r=reflect(rd,n);float ct=clamp(dot(n,-rd),0.,1.);
  vec3 F0=mix(mix(vec3(.74,.76,.8),vec3(.76),NM),vec3(1.,.77,.33),uGold);vec3 F=F0+(1.-F0)*pow(1.-ct,5.);
  vec3 po=PX(OBJ(p))/KK;
  float th=.5+.5*sin(po.x*2.3+po.y*3.1-uT*.6)*sin(po.z*2.7+po.y*1.3+uT*.4);
  // 박막 간섭 근사 — 광로차(두께 × cosθ)를 코사인 팔레트(IQ palettes, MIT)로. 금은 옅게
  vec3 film=.5+.5*cos(TAU*(vec3(0.,.33,.67)+th*.85+(1.-ct)*1.15));
  float fa=(.14+.46*pow(1.-ct,1.6))*uIr*(1.-.65*uGold);
  vec3 c=env(r)*F*mix(vec3(1.),film*1.3,fa);
  if(uOp.w>0.)c+=F*vec3(.3,.31,.34)*(.35+.65*smoothstep(-.3,.9,r.y))*smoothstep(0.,.35,uOp.x)*(1.-.85*uOp.y);   // 덮을 때는 낮춤(섬광 없이 짙은 음영)   // 열기: 녹은 은이 먹 무대에 묻히지 않게 넓은 위 빛(스튜디오 천장)
  float ao=clamp(map3(p+n*.16).x/.16,0.,1.);
  c*=(.35+.65*ao);
  if(uLt.x>0.){vec3 l=LC-p;float dl=length(l);l/=dl;            // 속 광원이 실 · 조각 · 고리를 비춤
    c+=TN(vec3(.7,.84,1.))*uLt.x*(pow(max(dot(r,l),0.),70.)*9.+max(dot(n,l),0.)*.12)/(1.+dl*dl*.8);}
  return c;
}
// 빛나는 속 액체(참고 B): 자체 발광 HDR 청백, 좁은 목 가까이 가장 밝음 + 겉 반사 조금
vec3 liqE(vec3 p,vec3 rd,vec3 n){
  if(uLt.x<=0.)return chrome(p,rd,n);
  float ct=clamp(dot(n,-rd),0.,1.);
  float dn=length(p-LC)*KK/max(uGl.z,1.);
  vec3 e=TL(vec3(.66,.83,1.))*uLt.x*(.7+4.*exp(-dn*5.))*(.55+.45*ct)*(1.+.45*uFoc.z);
  vec3 o=e+env(reflect(rd,n))*.25*(.04+.96*pow(1.-ct,5.));
  if(uLt.x<.25)o=mix(chrome(p,rd,n),o,uLt.x*4.);   // 홈: 빛이 꺼질 때 발광 → 굳은 수은(은회색)으로 끊김 없이
  return o;
}
// 유리: 겉 반사(프레넬 F0 .04) + 벽 안 굴절(1.5) → 벽 두께만큼 흡수 → 나가며 세 파장 분산 → 안의 수은 · 뒷벽 · 뒤 빛
vec3 glass(vec3 p,vec3 rd,vec3 n){
  float ct=clamp(dot(n,-rd),0.,1.);float Fr=.04+.96*pow(1.-ct,5.);
  vec3 col=env(reflect(rd,n))*Fr;
  vec3 ri=refract(rd,n,1./1.5);
  vec3 pi=p-n*(1.2/KK);float ti=0.;                     // 맞은 점은 겉면 살짝 밖일 수 있어 안으로 들인 뒤 벽 안을 걷는다
  vec3 pe,ne;
  if(Q4.y>.5){for(int i=0;i<40;i++){float g=-gl3(pi+ri*ti);if(g<.0004&&ti>.3/KK)break;ti+=max(g*.9,.3/KK);}
    pe=pi+ri*ti;ne=nrmG(pe);}
  else{ti=(uGl.z*.048/KK)/max(dot(ri,-n),.35);pe=pi+ri*ti;ne=-n;}   // 보통 · 낮음: 벽 두께를 식으로(벽 안 걷기 · 법선 생략)
  vec3 ab=exp(-vec3(1.6,.95,.5)*ti*KK*.03);
  vec3 o=refract(ri,-ne,1.5);float tir=dot(o,o)<.5?1.:0.;if(tir>.5)o=reflect(ri,-ne);
  vec3 oR=refract(ri,-ne,1.47),oB=refract(ri,-ne,1.535);
  if(dot(oR,oR)<.5)oR=o;if(dot(oB,oB)<.5)oB=o;
  vec3 tr;float hitL=0.;
  vec3 p2=pe+o*(1./KK);vec2 h=march(p2,o,9.);if(h.x>0.&&h.y<.5)hitL=1.;   // hitL = 속 액체(빛)를 봄 — 금속 색을 입히지 않음
  if(h.x>0.){vec3 q=p2+o*h.x;vec3 n2=nrm(q);
    if(h.y<.5)tr=liqE(q,o,n2);else if(h.y>1.5)tr=chrome(q,o,n2);
    else{float c2=clamp(dot(n2,-o),0.,1.);float F2=.04+.96*pow(1.-c2,5.);vec3 r3=refract(o,n2,1./1.5);
      if(dot(r3,r3)<.5)r3=o;
      tr=env(reflect(o,n2))*F2+(1.-F2)*vec3(envT(r3+(oR-o)*1.6).r,envT(r3).g,envT(r3+(oB-o)*1.6).b)*mix(vec3(.82,.9,1.),vec3(.9),NM);}
  }else tr=vec3(envT(oR).r,envT(o).g,envT(oB).b);
  float ci=clamp(dot(ne,ri),0.,1.);float Fi=.04+.96*pow(1.-ci,5.);
  tr=mix(tr,envT(reflect(ri,-ne))*mix(vec3(.85,.92,1.),vec3(.9),NM),max(tir,Fi*.7));      // 안쪽 반사(전반사면 뒤 빛을 되비춤 → 모서리가 밝게)
  // 모서리 · 비스듬한 면에 뒤 빛이 번져 보이는 산란(참고 B의 빛나는 수정 테)
  col+=mix(vec3(.55,.74,1.),vec3(.74),NM)*uCam.w*pow(1.-ct,4.)*.3;
  if(NM>.5){vec3 gq=GLQ(PX(OBJ(p)));float pl=smoothstep(uGl.z*.86,uGl.z*.9,abs(gq.y));   // 홈: 시계(금속) · 유리 색. 비쳐 보이는 속(액체 빛)은 그대로
    vec3 mt=mix(uGt.w>0.?uGt.rgb*(1.+.5*uFoc.y):vec3(1.),uMt.rgb*(1.+.7*uFoc.x),pl);return col*mt+(1.-Fr)*tr*ab*mix(mt,mix(vec3(1.),mt,.6),hitL*(1.-pl));}   // 속 액체를 볼 때도 유리 색을 60% 머금음(색유리)   // 판 = 시계 색, 유리 몸 = 유리 색
  return col+(1.-Fr)*tr*ab;
}
// ACES 근사 — Krzysztof Narkowicz (knarkowicz.wordpress.com/2016/01/06/aces-filmic-tone-mapping-curve)
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
// ── 속 광원의 빛(참고 B): 화면 공간 해석식 — 한 패스로 그림(후처리 버퍼 없음) ──
vec3 RO,UU,VV,WW,RD0;
vec3 W2(vec2 px){vec3 p=vec3((px.x-CC.x)/KK,(CC.y-px.y)/KK,0.);p.yz*=rot(-uCam.y);p.xz*=rot(-uCam.x);return p;}   // px → 월드(OBJ 역)
vec2 S2(vec3 w){vec3 d=w-RO;return 2.05*vec2(dot(d,UU),dot(d,VV))/max(dot(d,WW),1e-3);}                         // 월드 → 화면 uv
// 점광 둘레 매질 산란(블룸 근사): ∫ 1/(d²+e²) dt 를 닫힌 식으로
float glw(vec3 c,float t1,float e){vec3 oc=c-RO;float tc=dot(oc,RD0);float h=sqrt(max(dot(oc,oc)-tc*tc,0.)+e*e);
  return (atan((t1-tc)/h)-atan(-tc/h))/h;}
// 각도 잡음: 방사형 빛줄기의 줄무늬 · 길이(천천히 흔들림)
float angN(float a,float n,float sp){float x=a/TAU*n;float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);
  float h0=h21(vec2(i,3.1)),h1=h21(vec2(mod(i+1.,n),3.1));
  return mix(.5+.5*sin(h0*TAU+uT*sp*(.6+h0)),.5+.5*sin(h1*TAU+uT*sp*(.6+h1)),f);}
float rays(vec2 d){float r=length(d);if(r<1e-4)return 1.;float a=atan(d.y,d.x);
  float gb=1.+.45*dot(d/r,vec2(sin(uLt.w),-cos(uLt.w)));   // 6판: 빛줄기가 중력 쪽으로 길어짐
  float s1=pow(angN(a,72.,.9),10.),s2=pow(angN(a+.37,27.,.5),7.),ln=.16+.6*pow(angN(a+1.3,13.,.35),2.);
  return (s1*.9+s2*.8)*exp(-r/(ln*gb))*smoothstep(0.,.03,r)+.05*exp(-r*3.);}
// 렌즈 줄기(아나모픽 가로 줄) + 네 갈래 · 여덟 갈래 별 글린트
float strk(vec2 d,float s){d/=s;return exp(-abs(d.y)*140.)*exp(-abs(d.x)*1.6)+.35*exp(-abs(d.y)*40.)*exp(-abs(d.x)*4.);}
float star(vec2 d,float s){d/=s;float a=exp(-abs(d.x)*160.)*exp(-abs(d.y)*14.)+exp(-abs(d.y)*160.)*exp(-abs(d.x)*14.);
  vec2 e=vec2(d.x+d.y,d.x-d.y)*.7071;return a+.35*(exp(-abs(e.x)*200.)*exp(-abs(e.y)*26.)+exp(-abs(e.y)*200.)*exp(-abs(e.x)*26.))+exp(-dot(d,d)*900.)*2.;}
// 빛 고리: 기운 평면과 광선의 교점 → 반지름까지 거리로 빛. 물체보다 뒤면 가림
vec3 orbit(vec3 ro,vec3 rd,float th){
  if(uOrb.x<=0.)return vec3(0.);
  vec3 c0=vec3(0.,-uGl.w/KK,0.);vec3 N=normalize(vec3(.16,1.,uOrb.y));   // 거의 수평, 카메라 쪽으로 살짝 기움 → 납작한 타원
  float dn=dot(rd,N);if(abs(dn)<1e-4)return vec3(0.);
  float t=dot(c0-ro,N)/dn;if(t<0.||(th>0.&&th<t))return vec3(0.);
  vec3 q=ro+rd*t-c0;float dp=abs(length(q)-uOrb.z/KK)*KK;
  vec3 ax=normalize(cross(N,vec3(0.,0.,1.)));vec3 ay=cross(N,ax);
  float an=atan(dot(q,ay),dot(q,ax));
  float hd=pow(.5+.5*cos(an-uOrb.w),16.),hd2=pow(.5+.5*cos(an-uOrb.w+2.6),30.);
  float lit=1.+uLt.x*.5*(.6+.4*sin(an*3.+uT*.8));
  return TN(vec3(.55,.74,1.))*(exp(-dp*dp/1.4)*(.45+2.6*hd+1.2*hd2)+exp(-dp/10.)*.2*(.5+hd))*uOrb.x*lit;
}
// 금 먼지: 28개 작은 금 구슬, 도는 면이 위 소프트박스 · 점광을 받아 반짝임(빛을 받는 입자)
vec3 dust(vec3 col,vec3 ro,vec3 rd,float th){
  if(uDust.x<=0.||Q4.w<=0.)return col;
  float sp=uDust.z/KK;vec3 c0=vec3(0.,-uGl.w/KK,0.);
  float nD=uDust.y>0.?min(uDust.y,28.*Q4.w):28.*Q4.w,cm=uDust.y>0.?.35:1.;   // 9판: y>0 = 현상 액자의 은은한 먼지(몇 점 · 천천히 · 깜빡임 약하게). 모래시계 보기는 먼지 없음(사용자, 2026-12-09)
  for(int i=0;i<28;i++){
    float fi=float(i);if(fi>=nD)break;vec3 h=vec3(h21(vec2(fi,1.3)),h21(vec2(fi,7.1)),h21(vec2(fi,3.7)));
    vec3 P=c0+vec3((h.x-.5)*2.4,(fract(h.y+uT*.018*cm*(.6+h.z))-.5)*1.5,(h.z-.5)*1.4)*sp;
    vec3 op=P-ro;float tp=dot(op,rd);if(tp<0.||(th>0.&&th<tp))continue;
    float dd=length(op-rd*tp)*KK;float sz=.8+1.6*h.x;
    float a=smoothstep(sz+.9,sz-.3,dd);if(a<=0.)continue;
    float uw=uT*cm;vec3 nn=normalize(vec3(sin(uw*1.3+fi*2.3),cos(uw*1.1+fi*1.7),.5+.5*sin(uw*.7+fi)));
    vec3 c=env(reflect(rd,nn))*vec3(1.,.74,.3)*.9+vec3(.06,.035,.01);
    if(uLt.x>0.){vec2 dl=S2(P)-S2(LC);float rv=rays(dl)*uLt.y;vec3 l=normalize(LC-P);
      c+=TN(vec3(1.,.8,.5))*uLt.x*(.25+3.5*rv)*(.3+.7*max(dot(nn,l),0.))+vec3(0.);
      c*=1.+2.5*rv*cm;}
    col=mix(col,c,a*uDust.x);
  }
  return col;
}
float h31(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}
void main(){
  NM=uMt.w>0.?1.:0.;
  CC=uRes/uScale*.5;CC.x+=uOff;
  Q4=uQl.x<1.?vec4(100.,1.,1.,1.):uQl;
  float nr=min(uRes.x*.62,uRes.y);
  KK=CC.y/(6.2*.5*uRes.y/nr/2.05);
  vec2 uv=(gl_FragCoord.xy-.5*uRes-vec2(uOff*uScale,0.))/nr;
  vec3 ro=vec3(0.,.25,6.2);vec3 ta=vec3(0.,-.12,0.);
  if(uOp.w>0.&&uOp.z>0.){vec3 pc=W2(vec2(CC.x,CC.y+uGl.w+uGl.z*.99));float dv=uOp.z;   // 퍼지는 동안 카메라가 웅덩이를 내려다봄 → 막이 화면을 덮음(한 장면 안에서)
    ro=mix(ro,pc+vec3(0.,2.2,.5),dv);ta=mix(ta,pc+vec3(0.,0.,-.25),dv);}
  vec3 ww=normalize(ta-ro),uu=normalize(cross(ww,vec3(0.,1.,0.))),vv=cross(uu,ww);
  vec3 rd=normalize(uv.x*uu+uv.y*vv+2.05*ww);
  RO=ro;UU=uu;VV=vv;WW=ww;RD0=rd;LC=W2(vec2(CC.x,CC.y+uGl.w));
  float BR=step(.5,dot(uBg,vec3(.3,.6,.1)));   // 밝은 무대(홈 종이빛) — 모서리 비네트를 거의 없앰(위 글자 · 아이콘이 먹색)
  vec3 bg=uBg*mix(1.1-.5*dot(uv,uv),1.02-.06*dot(uv,uv),BR)+vec3(.5,.68,1.)*uCam.w*.035*exp(-dot(uv,uv)*6.);
  vec3 col=bg;
  vec2 hm=march(ro,rd,12.);
  float fy=uCam.z>0.?(CC.y-uCam.z)/KK:-1e3;float tp=rd.y<0.?(fy-ro.y)/rd.y:-1.;
  float th=-1.;
  if(hm.x>0.&&(tp<0.||hm.x<tp)){vec3 p=ro+rd*hm.x;vec3 n=nrm(p);col=hm.y<.5?liqE(p,rd,n):hm.y>1.5?chrome(p,rd,n):glass(p,rd,n);th=hm.y<.5||hm.y>1.5?hm.x:-1.;
    float cw=uMl.w>0.&&hm.y>.5&&hm.y<1.5?smoothstep(.06,.6,uMl.x)*(1.-smoothstep(.0,.7,uMl.z)):0.;
    if(uOp.w>0.&&hm.y>.5&&hm.y<1.5){vec2 lg=opLG(PX(OBJ(p)));cw=lg.y<lg.x+2.?1.:smoothstep(.1,.7,uOp.x);}   // 열기: 줄기 · 웅덩이 · 막은 늘 액체 은, 몸은 천천히 유리 → 은(굴절은 그동안 살아 있음)   // 녹는 동안: 유리 → 액체 은(시계 색으로 물듦) → 굳으며 다시 맑은 판
    if(cw>0.){vec3 lc=chrome(p,rd,n)*mix(1.7,.4,uOp.w>0.?uOp.y:0.)*(uMt.w>0.?mix(vec3(1.),uMt.rgb*1.25,.65*(1.-uOp.y)):vec3(1.));if(uOp.w>0.)lc=mix(lc,.95*lc/(1.+.95*lc),uOp.y);col=mix(col,lc,cw);if(cw>.5)th=hm.x;   // 덮는 막: 밝은 반사는 눌러 담음(하얗게 날지 않게)   // 시계 색 → 퍼지며 은으로 모임
      if(uOp.w>0.&&uOq.x<1e4){float xs=gl_FragCoord.x/uScale,ys=(uRes.y-gl_FragCoord.y)/uScale;   // 밀려 올라가는 막의 끝: 둥글게 말린 가장자리(아래 화면은 DOM이 같은 물결선으로 드러냄)
        float yL=uOq.x+uOq.y*(sin(xs*.022+uOq.z)+.45*sin(xs*.022*2.3-uOq.z*1.7)),e=(yL-ys)/16.;
        if(e>0.&&e<1.){vec3 nb=normalize(n-VV*2.6*pow(1.-e,1.5));col=chrome(p,rd,nb)*1.7*mix(.45,1.,smoothstep(0.,.18,e));}}}
    if(uMl.w>0.&&hm.y>.5&&hm.y<1.5){float fo=smoothstep(.2,.8,uMl.z);col=mix(col,bg,fo);if(fo>.5)th=-1.;}}   // 굳으며 판은 맑아져 카드 캔버스로 넘어감
  else if(tp>0.){
    vec3 pf=ro+rd*tp;vec2 q=pf.xz;vec3 fc=bg;
    vec3 r2=reflect(rd,vec3(0.,1.,0.));
    vec2 h2=Q4.z>.5?march(pf+r2*.01,r2,5.):vec2(-1.,0.);   // 보통 · 낮음: 바닥 되비침 생략
    if(h2.x>0.){vec3 p2=pf+r2*.01+r2*h2.x;vec3 n2=nrm(p2);fc+=(h2.y<.5?liqE(p2,r2,n2):h2.y>1.5?chrome(p2,r2,n2):glass(p2,r2,n2))*.3*exp(-h2.x*.9);}
    else fc+=env(r2)*.035;
    vec2 qq=q*vec2(1.,1.4)-vec2(.12,-.05);
    float m=exp(-dot(qq,qq)*1.35);
    float c1=abs(sin(q.x*6.5+sin(q.y*4.8+uT*.9)*1.4+uT*.55));
    float c2=abs(sin(q.y*7.2+sin(q.x*4.1-uT*.7)*1.6-uT*.35));
    float ca=pow(1.-min(c1,c2),9.)+.35*pow(1.-max(c1,c2),14.);
    vec3 ctint=mix(.68+.32*cos(TAU*(vec3(0.,.33,.67)+q.x*.35+q.y*.2+uT*.05)),vec3(1.,.72,.34),uGold);
    if(uOp.w<=0.)fc+=ctint*ca*m*.42;
    else{float rq=length(q*vec2(1.,1.2));fc+=vec3(.15,.155,.165)*exp(-rq*rq*.13);}   // 열기: 덩이를 받치는 옅은 바닥 빛(그림자 · 되비침과 함께 「바닥이 있다」로 읽힘)   // 열기: 덩이를 받치는 옅은 바닥 빛 웅덩이(그림자 · 되비침과 함께 「바닥이 있다」로 읽힘)   // 열기의 받침 면은 되비침만(무지개 물결무늬 없음)
    fc*=1.-.75*exp(-dot(qq,qq)*4.5);
    col=mix(bg,fc,exp(-max(tp-5.6,0.)*.9)*(uOp.w>0.?smoothstep(.05,.4,uOp.x):1.));   // 열기: 받침 면이 녹기와 함께 옅게 나타남
  }
  col+=orbit(ro,rd,th);
  col=dust(col,ro,rd,th);
  if(uLt.x>0.){
    // 속 광원: 매질 산란 블룸(목 + 위 · 아래 덩어리) → 방사형 빛줄기 → 렌즈 줄기 · 별 글린트
    float t1=th>0.?th:20.,sc=uGl.z/KK;
    vec3 la=W2(uLA.xy),lb=W2(uLB.xy);
    float g=glw(LC,t1,sc*.05)*(1.-.2*(uMl.w>0.?uMl.z:0.)),gb=glw(la,t1,sc*.12)*uLA.z*.35+glw(lb,t1,sc*.12)*uLB.z*.35;
    col+=(TN(vec3(.5,.7,1.))*g+TL(vec3(.5,.7,1.))*gb*(1.+.45*uFoc.z))*uLt.x*sc*.009;
    if(uMl.w>0.&&uMl.z>0.)col+=TN(vec3(.5,.7,1.))*glw(LC,t1,sc*.45)*uMl.z*1.3*uLt.x*sc*.009;   // 카드 면: 빛줄기를 뺀 대신 카드 뒤 넓고 옅은 번짐 — 가장자리로 새어 나와 카드가 허공에 뜨지 않게   // 목 빛 = 광원 색, 위 · 아래 액체 덩어리 번짐 = 액체 색
    vec2 lc=S2(LC),d=uv-lc;float su=sc*.33;/* 화면 uv에서 유리 반높이 */float fl=.85+.15*sin(uT*2.3)*sin(uT*1.37);
    float rv=rays(d/(su*1.7))*uLt.y*fl;
    col+=TN(vec3(.42,.6,1.))*rv*.3+TN(vec3(.85,.92,1.))*rv*rv*.4;
    col+=TN(vec3(.6,.78,1.))*uLt.z*exp(-dot(d/(su*1.4),d/(su*1.4))*900.)*1.*fl;   // 9판: 네 갈래 별 · 가로 렌즈 줄기 뺌(카메라 조리개 · 렌즈가 만드는 모양 — 사용자, 2026-12-09). 광원 한가운데 작고 둥근 밝은 점만
    // 9판: 판 꼭짓점 네 갈래 별 글린트 · 번갈아 반짝임 뺌(사용자, 2026-12-09) — 꼭짓점의 밝은 점은 금속 셰이딩(chrome)의 반사가 그대로 만듦
  }
  col*=1.-mix(.42,.05,BR)*dot(uv,uv)*(1.-uOp.z);   // 열기: 막이 화면을 덮으면 모서리 비네트 없음
  if(uHue.w>0.){float lm=dot(col,vec3(.299,.587,.114));col=mix(col,vec3(lm)*vec3(.97,.98,1.),(1.-uLt.x)*.85);}   // 홈: 빛이 꺼지면 유리까지 은회색으로
  col=aces(col*1.05);
  col=pow(col,vec3(1./2.2));
  col+=(h21(gl_FragCoord.xy+fract(uT))-.5)/255.;
  gl_FragColor=vec4(col,1.);
}
"""
