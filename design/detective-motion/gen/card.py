"""홈 — 모래시계를 누르면 「유리판 두 장 사이의 표지 그림」(시안, 2026-12-09).

조사: research/home-glass-card.md. 붕괴: 스타레일 「광추」(©HoYoverse)는 기법 참고만 — 카드 틀 모양 · 장식 · 로고 · 화면 구성은 쓰지 않음.
8판 다시(사용자 제공 스크린숏 3장 확인 뒤): 맑은 아크릴 판 두 장(그림을 품은 앞판 + 어긋난 빈 뒤판)을 실제 3D 깊이에 놓아
기울기에 따라 어긋남이 저절로 바뀌게 하고(Apple tvOS 겹친 이미지의 생각), 두께 · 1–2px 모서리 빛 · 서리 반사 · 모서리 분산 한 점만.
지난 안(어두운 판 · 은 광택 띠 · 줄무늬)은 SRC0 = kind 'card0'으로 비교 칸 하나에만 남김.
공용 WebGL 문맥(GLX)의 한 종류 'card'. 그림은 GLX.tex 로 올린 2D 캔버스(데모: 직접 그린 그림 둘 · 아이콘 각인 둘).
"""

SRC = r"""
precision highp float;
// 8판 다시 — 사용자 제공 스크린숏 3장으로 확인한 재질: 맑은 아크릴 판 두 장(앞판 = 그림을 품은 판, 뒤판 = 어긋나 놓인 빈 판).
// 판은 거의 투명하고 두께가 있는 가장자리만 가늘게 빛남(빛 받는 변은 밝고 반대 변은 어둡게, 기울이면 빛이 변을 따라 흐름).
// 한쪽 위 모서리에서 번지는 옅은 서리 반사 · 모서리 분산 한 점 · 앞판의 은은한 무지개 띠(우리가 더한 것 — 빛 받는 각도에서만, 세기 uShp.w).
// 모서리: 네 꼭지점 모두 45°로 깎은 직사각형(사용자 확정). 원본의 「대각 두 모서리만」과는 다름.
// 무대는 그리지 않음 — 바탕은 투명(알파)이라 뒤의 모래시계 무대(실 · 빛 고리 · 빛줄기 · 먼지)가 그대로 비침. 모래시계 몸만 이 카드로 바뀜.
uniform vec2 uRes; uniform float uScale; uniform float uT; uniform float uOff;
uniform vec4 uRot;    // x 세로축(yaw) · y 가로축(pitch) · z 쉬는 자세로 가는 정도 0–1 · w 쓰지 않음
uniform vec4 uHue;    // 광원 색(밝기 1로 맞춘 RGB), w 쓰는 양 — 모서리 빛 · 무지개 띠가 아주 옅게 받음
uniform vec4 uGt;     // 유리 색(곱하는 색, w>0이면 씀) — 모서리 빛이 아주 옅게 받음
uniform vec4 uMt;     // (이 카드에서는 쓰지 않음 — 아크릴은 무색에 가깝게)
uniform vec3 uBg;     // (쓰지 않음 — 바탕은 투명)
uniform sampler2D uImgA; uniform sampler2D uImgB; uniform float uMix;
uniform vec4 uKnd;    // x/y = A/B가 아이콘 각인(1)인지 · z = 모래시계 영역 폭 비율 · w = 카드 크기
uniform vec4 uShp;    // x 안 씀(모서리는 네 꼭지점 45° 하나로 확정) · y 그림 안쪽 테(0 없음 · 1 흰 선 + 아래 금선) · z 동작 줄이기 · w 무지개 세기(0 없음 · 1 아주 약하게 · 2 약하게 · 3 보통)
uniform vec4 uFx;     // 녹아 다시 굳음: x 굳음 0–1 · y 무지개 한 번 지나감 0–1 · w 1이면 씀(0이면 다 굳은 카드)
mat3 rY(float a){float c=cos(a),s=sin(a);return mat3(c,0.,-s,0.,1.,0.,s,0.,c);}
mat3 rX(float a){float c=cos(a),s=sin(a);return mat3(1.,0.,0.,0.,c,s,0.,-s,c);}
mat3 rZ(float a){float c=cos(a),s=sin(a);return mat3(c,s,0.,-s,c,0.,0.,0.,1.);}
mat2 r2(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float CF=1.;   // 깎인 모서리가 서는 정도(굳는 동안 0 → 1)
// 판 모양 — 둥근 네모에서 모서리를 깎음. 나(추천)는 위 변에서 30° 기운 선으로 넓고 얕게 깎아 옆 변과 120°(정육각형 내각, 모래시계 판과 같음)로 만남
// 판 · 그림 모양(사용자 확정, 2026-12-09 「네 꼭지점이 직각이등변삼각형 형태로 잘려있는 직사각형」): 네 꼭지점을 45°로 똑같이 깎은 직사각형(팔각형).
// c = 깎는 다리 길이. 판은 짧은 변의 8%(CP), 그림은 여백과 평행하게 CP − 여백·(2−√2). 굳는 동안 CF로 둥근 판에서 깎인 판으로 섬.
const float CP=.105,PM=.08;
float sdPlate(vec2 p,vec2 b,float c){
  float r=mix(.12,.02,CF);vec2 q=abs(p)-b+r;float d=length(max(q,0.))+min(max(q.x,q.y),0.)-r;
  return max(d,(abs(p.x)+abs(p.y)-(b.x+b.y-c*CF))*.70711);}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec3 L(vec3 c){return pow(c,vec3(2.2));}
float lum(vec3 c){return dot(c,vec3(.3,.6,.1));}
// 그림: 사진은 그대로, 아이콘만인 표지는 맑은 아크릴에 새긴 서리 선(밝기를 새김 깊이로 — 칠한 바탕은 쓰지 않음)
vec4 picOne(sampler2D s,float icon,vec2 u,vec2 ld){
  vec3 c=L(texture2D(s,u).rgb);
  if(icon<.5)return vec4(c,1.);
  float e=1./360.,m=smoothstep(.16,.55,lum(texture2D(s,u).rgb));
  float hx=lum(texture2D(s,u+vec2(e,0.)).rgb)-lum(texture2D(s,u-vec2(e,0.)).rgb),hy=lum(texture2D(s,u+vec2(0.,e)).rgb)-lum(texture2D(s,u-vec2(0.,e)).rgb);
  float lit=.45+.9*max(dot(normalize(vec2(hx,hy)+1e-5),ld),0.)*min(1.,length(vec2(hx,hy))*6.);
  return vec4(vec3(.82,.84,.86)*lit,m*.85);}   // a = 덮는 양(새긴 자리만)
vec4 pic(vec2 u,vec2 ld){vec4 a=picOne(uImgA,uKnd.x,u,ld);if(uMix<=0.)return a;return mix(a,picOne(uImgB,uKnd.y,u,ld),uMix);}
// 무지개(박막 간섭 근사): 위상에 따라 색이 도는 코사인 팔레트(Inigo Quilez 「palettes」, MIT 기법)
vec3 irid(float ph){return .5+.5*cos(6.2832*(ph+vec3(0.,.33,.67)));}
void main(){
  float aw=uKnd.z>0.?uKnd.z:1.,sc=uKnd.w>0.?uKnd.w:.64;float nr=min(uRes.x*aw*1.55,uRes.y)*sc;
  vec2 cen=vec2(.5*uRes.x+uOff*uScale,.53*uRes.y);vec2 uv=(gl_FragCoord.xy-cen)/nr;float ps=1./nr;   // ps = 화면 한 픽셀(카드 단위)
  float k=uRot.z,still=uShp.z;
  float hd=uFx.w>0.?uFx.x:1.;CF=smoothstep(.45,1.,hd);float sp2=smoothstep(.15,.85,hd);   // 굳음 · 깎인 모서리 · 두 장으로 나뉨
  // 바탕은 투명: T = 뒤(모래시계 무대)가 비치는 몫, E = 카드가 더하는 빛(선형)
  float T=1.;vec3 E=vec3(0.);
  vec3 ro=vec3(0.,0.,6.),rd=normalize(vec3(uv,-2.45));
  float yaw=uRot.x-.26*k,pit=uRot.y+.05*k,rol=.045*k;   // 쉬는 자세: 세로축 약 15° · 평면 안 약 2.5°
  mat3 R=rY(yaw)*rX(pit)*rZ(rol),Ri=rZ(-rol)*rX(-pit)*rY(-yaw);
  vec3 lo=Ri*ro,ld=Ri*rd,nW=R*vec3(0.,0.,1.);
  float ct=abs(dot(nW,rd)),F=.04+.96*pow(1.-ct,5.);
  vec2 tl=vec2(-uRot.x-.26*k,uRot.y);
  vec2 L2=normalize(vec2(-.55,.85)+tl*1.6);   // 판 위 빛 방향 — 기울이면 돌아 모서리 빛이 변을 따라 흐름
  vec3 gt=uGt.w>0.?uGt.rgb:vec3(1.);
  vec3 ec=mix(vec3(1.),uHue.rgb,.14*uHue.w)*mix(vec3(1.),gt,.22);   // 모서리 빛: 흰빛 + 광원 · 유리 색을 아주 옅게(뒤 무대 빛과 같은 색)
  vec2 B=vec2(.66,.96);float zs=.1*sp2+.004,th=.022;
  vec2 BO=vec2(.055,-.065)*sp2;float BR=-.05*sp2;                    // 뒤판: 아래 · 오른쪽으로 밀리고 평면 안에서 약 3° 돎(굳으며 나뉨)
  float lv=uShp.w,amt=lv<.5?0.:lv<1.5?.01:lv<2.5?.02:.036;if(still>.5)amt*=.6;
  for(int pl=0;pl<2;pl++){
    bool back=pl==0;float zp=back?-zs:zs;vec2 bb=back?B*1.015:B;
    float t1=(zp-lo.z)/ld.z,t2=(zp-th-lo.z)/ld.z;vec2 q1=(lo+ld*t1).xy,q2=(lo+ld*t2).xy;
    if(back){q1=r2(-BR)*(q1-BO);q2=r2(-BR)*(q2-BO);}
    float d1=sdPlate(q1,bb,CP),d2=sdPlate(q2,bb,CP);
    vec2 e=vec2(.004,0.);vec2 gn=normalize(vec2(sdPlate(q1+e.xy,bb,CP)-sdPlate(q1-e.xy,bb,CP),sdPlate(q1+e.yx,bb,CP)-sdPlate(q1-e.yx,bb,CP))+1e-6);
    float an=atan(q1.y,q1.x),la=atan(L2.y,L2.x);
    float lit=(.18+.82*smoothstep(-.2,1.,dot(gn,L2))+.9*pow(.5+.5*cos(an-la),14.))*(.25+.75*CF);   // 빛 받는 변 + 흐르는 한 점(굳으며 섬)
    vec3 tint=ec*(1.+.07*vec3(sin(an*2.+1.),0.,-sin(an*2.+1.)));                                // 아주 옅은 청록 · 분홍 기운
    if(d1<0.){
      vec2 fq=q1-vec2(-bb.x,bb.y);float fs=dot(fq,normalize(vec2(1.,-1.3)))-(.55+.55*tl.x+.4*tl.y);
      float fr=exp(-fs*fs*5.)*smoothstep(1.6,.2,length(fq))*(back?.35:1.)*hd;
      T*=.93-.05*F;E=E*(.93-.05*F)+vec3(.9,.92,.95)*(back?F*.05+fr*.05:.012);
      if(!back){   // 앞판: 그림을 품음 — 맑은 아크릴 여백(폭의 약 6%) 안쪽에 꽉 참, 굳는 면 아래로 비쳐 올라옴
        vec2 pb=bb-vec2(PM);float t3=(zp-th*.5-lo.z)/ld.z;vec2 q3=(lo+ld*t3).xy;float dp=sdPlate(q3,pb,CP-PM*.5858);
        float pl3=0.;
        if(dp<0.){vec2 u=q3/(2.*pb)+.5;vec4 pc=pic(u,L2);float pa=pc.a*smoothstep(.1,.9,hd);pl3=lum(pc.rgb)*pa;
          T*=1.-pa;E=E*(1.-pa)+pc.rgb*pa*(.6+.4*hd);
          if(uShp.y>.5){float fw=smoothstep(ps*1.2,0.,abs(dp+.018))*.8*CF;T*=1.-fw;E=mix(E,vec3(.92),fw);   // 안쪽 테(비교용): 흰 가는 선
            float gw=smoothstep(ps*1.2,0.,abs(q3.y+pb.y-.034))*step(abs(q3.x),pb.x-.018)*.85*CF;T*=1.-gw;E=mix(E,vec3(.76,.62,.4),gw);}}   // 아래 가는 금선
        E+=vec3(.6)*smoothstep(ps*1.5,0.,abs(dp))*.18*hd;
        E+=vec3(.9,.92,.95)*(F*.07+fr*.16);
        // 무지개 띠: 기울기로 자리가 옮겨 가는 얇은 비스듬한 띠 — 빛 받는 각도에서만 판 위를 지나감. 그림 밝은 곳에서는 더 약하게
        float sb=dot(q1,normalize(vec2(.8,.6)))-(1.8*tl.x+1.3*tl.y-.1);
        float wb=exp(-sb*sb*55.)*(1.-.65*pl3);
        vec3 rb=irid(sb*1.6+q1.y*.35+.15);rb=mix(rb,rb*uHue.rgb*1.15,.25*uHue.w);   // 광원 색을 25%만 섞음(제안)
        E+=rb*wb*amt*hd;
        if(uFx.w>0.){float sw=dot(q1,normalize(vec2(.8,.6)))-mix(-1.7,1.7,uFx.y);E+=rb*exp(-sw*sw*40.)*.05*sin(3.1416*clamp(uFx.y,0.,1.))*(1.-.5*pl3);}   // 굳은 뒤 한 번 지나감
      }
    }
    float side=(d1<0.)!=(d2<0.)?1.:0.;
    E+=tint*side*lit*(back?.06:.1);
    E+=tint*smoothstep(ps*1.6,0.,abs(d1))*lit*(back?.55:.85)+tint*smoothstep(ps*1.3,0.,abs(d2))*lit*(back?.25:.4);
    if(!back){vec2 cq=q1-vec2(bb.x-.03,bb.y-.18);float sp=exp(-dot(cq,cq)*900.)*pow(.5+.5*cos(an-la),4.)*smoothstep(ps*2.,0.,abs(d1))*CF;
      E+=irid(q1.x*3.+uRot.x*2.)*sp*.5;}   // 분산: 오른쪽 변 위쪽 한 점(무지개 띠와 같은 팔레트)
  }
  vec3 Eo=pow(aces(E*1.05),vec3(1./2.2));
  float a=clamp(max(1.-T,max(Eo.r,max(Eo.g,Eo.b))),0.,1.);
  gl_FragColor=vec4(a>0.?Eo/a:vec3(0.),a);
}
"""

# 이전 안 — 참고 이미지 전(어두운 판 · 은 광택 줄무늬). 비교용 한 칸에만 씀(kind 'card0').
SRC0 = r"""
precision highp float;
uniform vec2 uRes; uniform float uScale; uniform float uT; uniform float uOff;
uniform vec4 uRot;    // x 세로축 돌림(yaw) · y 가로축(pitch) · z 뒤집기 진행 0–1 · w 빛 줄기 세기
uniform vec4 uHue;    // 프로젝트 빛 색(밝기 1로 맞춘 RGB), w 쓰는 양
uniform vec4 uGt;     // 유리판 색(모래시계 「유리 색상」과 같음 — 곱하는 색, w>0이면 씀)
uniform vec4 uMt;     // 판 테 금속 색(모래시계와 같은 규칙 — 중립 은 위에 프로젝트 색조를 낮은 채도 · 어둡게)
uniform vec3 uBg;     // 무대 바탕(선형)
uniform sampler2D uImgA; uniform sampler2D uImgB; uniform float uMix; uniform vec4 uKnd;   // uKnd.x/y = A/B가 아이콘 각인(1)인지
mat3 rY(float a){float c=cos(a),s=sin(a);return mat3(c,0.,-s,0.,1.,0.,s,0.,c);}
mat3 rX(float a){float c=cos(a),s=sin(a);return mat3(1.,0.,0.,0.,c,s,0.,-s,c);}
float sdRR(vec2 p,vec2 b,float r){vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
// 스튜디오 환경: 위 소프트박스 · 왼쪽 긴 띠 · 오른쪽 옅은 띠 — 은 광택이 미끄러질 자리
vec3 env(vec3 r){
  vec3 c=vec3(.0048);   // 중립 은 — 푸른 기운 없음
  c+=vec3(1.,.985,.96)*2.4*smoothstep(.5,.9,r.y)*smoothstep(-.3,.5,r.z+.25);
  c+=vec3(.94)*1.3*exp(-pow((r.x+.7)*5.,2.))*smoothstep(-.5,.3,r.y+.2);
  c+=vec3(.8)*.55*exp(-pow((r.x-.75)*6.,2.));
  return c;}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
vec3 L(vec3 c){return pow(c,vec3(2.2));}
vec3 tex(sampler2D s,vec2 u){return L(texture2D(s,u).rgb);}
// 아이콘 각인: 그림의 밝기를 높이로 보고 법선을 구해 빛을 받게(기울이면 각인 면의 빛이 움직임)
vec3 engrave(sampler2D s,vec2 u,vec3 ld,vec3 vd){
  float e=1./360.;float h=dot(texture2D(s,u).rgb,vec3(.3,.6,.1));
  float hx=dot(texture2D(s,u+vec2(e,0.)).rgb,vec3(.3,.6,.1))-dot(texture2D(s,u-vec2(e,0.)).rgb,vec3(.3,.6,.1));
  float hy=dot(texture2D(s,u+vec2(0.,e)).rgb,vec3(.3,.6,.1))-dot(texture2D(s,u-vec2(0.,e)).rgb,vec3(.3,.6,.1));
  vec3 n=normalize(vec3(-hx*5.,-hy*5.,1.));vec3 c=L(texture2D(s,u).rgb);
  float df=max(dot(n,ld),0.);float sp=pow(max(dot(reflect(-ld,n),vd),0.),40.);
  return c*(.55+.7*df)+vec3(.92)*uMt.rgb*sp*.8*h;}
vec3 pic(vec2 u,vec3 ld,vec3 vd){
  vec3 a=uKnd.x>.5?engrave(uImgA,u,ld,vd):tex(uImgA,u);
  if(uMix<=0.)return a;
  vec3 b=uKnd.y>.5?engrave(uImgB,u,ld,vd):tex(uImgB,u);
  return mix(a,b,uMix);}
void main(){
  float aw=uKnd.z>0.?uKnd.z:1.,sc=uKnd.w>0.?uKnd.w:.72;float nr=min(uRes.x*aw*1.55,uRes.y)*sc;   // z = 모래시계 영역 폭 비율, w = 카드 크기
  vec2 uv=(gl_FragCoord.xy-vec2(.5*uRes.x+uOff*uScale,.53*uRes.y))/nr;   // 모래시계와 같은 자리(화면 위에서 47%)
  vec3 ro=vec3(0.,0.,6.);vec3 rd=normalize(vec3(uv,-2.45));
  mat3 R=rY(uRot.x)*rX(uRot.y);mat3 Ri=rX(-uRot.y)*rY(-uRot.x);
  vec3 lo=Ri*ro,ld=Ri*rd;
  vec3 nW=R*vec3(0.,0.,1.);                       // 판의 법선(세계)
  vec3 lt=normalize(Ri*vec3(-.35,.6,.75));         // 빛 방향(판 좌표) — 각인용
  vec3 vd=normalize(-ld);
  float k=uRot.z;
  // 바탕: 무대 먹 + 그림 뒤 은은한 프로젝트 빛 번짐
  vec3 col=uBg*(1.06-.45*dot(uv,uv))+uHue.rgb*uHue.w*.035*exp(-dot(uv,uv)*4.)*k;
  vec2 B=vec2(.66,.96);float zs=.19;              // 판 반폭 · 반높이 · 판 사이 간격
  // 1) 뒤판 — 옅게 물든 유리, 가장자리 빛
  float t=(-zs-lo.z)/ld.z;vec2 q=(lo+ld*t).xy;float d=sdRR(q,B*1.04,.07);
  float ct=abs(dot(nW,rd));float F=.04+.96*pow(1.-ct,5.);
  if(d<0.){vec3 gt=uGt.w>0.?uGt.rgb:vec3(1.);col=mix(col,col*.55*gt+gt*.008+env(reflect(rd,nW))*F*.5*gt,.8);}   // 뒤판 = 유리 색
  col+=vec3(.68)*uMt.rgb*exp(-abs(d)*110.)*(.25+.75*F)*.35;
  // 2) 그림 — 판 사이에 떠 있음(살짝 작게), 가장자리는 아주 얇게 어둡게
  t=(0.-lo.z)/ld.z;q=(lo+ld*t).xy;d=sdRR(q,B-vec2(.07),.035);
  if(d<0.){vec2 u=q/(2.*(B-vec2(.07)))+.5;vec3 c=pic(u,lt,vd);c*=.85+.15*smoothstep(0.,.04,-d);col=c;}
  col+=vec3(.05)*exp(-abs(d)*200.);
  // 3) 앞판 — 겉 반사 · 은 광택 띠(기울기에 따라 자리 이동) · 가는 줄무늬 · 가장자리 빛
  t=(zs-lo.z)/ld.z;q=(lo+ld*t).xy;d=sdRR(q,B,.06);
  if(d<0.){
    vec3 rf=env(reflect(rd,nW));
    col=col*(1.-F)*.95*mix(vec3(1.),uGt.w>0.?uGt.rgb:vec3(1.),.35)+rf*F*(uGt.w>0.?uGt.rgb:vec3(1.));   // 앞판 = 유리 색(그림을 가리지 않게 35%)
    float s=dot(q,normalize(vec2(.78,.62)))-(uRot.x*1.5+uRot.y*1.1);
    float band=exp(-pow(s*3.6,2.))+.4*exp(-pow((s-.6)*6.,2.));
    vec3 sc=mix(vec3(.9),uHue.rgb,.32*uHue.w);
    float ln=smoothstep(.82,1.,sin((q.x+q.y)*360.))*.6+smoothstep(.9,1.,sin((q.x-q.y)*190.))*.4;
    col+=sc*band*(.08+.025*ln*band)*uRot.w;   // 줄무늬는 광택 띠 한가운데서만 살짝
  }
  col+=vec3(.86)*uMt.rgb*exp(-abs(d)*150.)*(.3+.7*F)*.55;
  col=aces(col*1.08);
  gl_FragColor=vec4(pow(col,vec3(1./2.2)),1.);
}
"""

# 데모 그림(직접 그린 것, 테마 색만): 0 유리등 항로 = 밤바다 등대(사진 표지), 1 소금 공국 = 소금 평원 성(사진 표지),
# 2 잿빛 정원 = 아이콘만(잎), 3 등대지기 노트 = 아이콘만(책). 2D 캔버스 → GLX.tex('p0'…)
PAINT = r"""
const cardPaint = () => {
  const W = 360, H = 540, mk = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return [c, c.getContext('2d')]; };
  const lg = (x, y0, y1, st) => { const g = x.createLinearGradient(0, y0, 0, y1); st.forEach(([o, c]) => g.addColorStop(o, c)); return g; };
  const rg = (x, cx, cy, r, st) => { const g = x.createRadialGradient(cx, cy, 0, cx, cy, r); st.forEach(([o, c]) => g.addColorStop(o, c)); return g; };
  const out = [];
  { // 0 — 밤바다 등대(사진처럼 그린 그림)
    const [c, x] = mk();
    x.fillStyle = lg(x, 0, H * .62, [[0, '#111111'], [.55, '#283152'], [1, '#3A4A8C']]); x.fillRect(0, 0, W, H * .62);
    for (let i = 0; i < 70; i++) { const a = Math.sin(i * 91.7) * .5 + .5, b = Math.sin(i * 37.3) * .5 + .5; x.globalAlpha = .25 + .6 * Math.sin(i * 13.1) ** 2; x.fillStyle = '#eeeeee'; x.fillRect(a * W, b * H * .5, 1.4, 1.4); }
    x.globalAlpha = 1;
    x.fillStyle = lg(x, H * .62, H, [[0, '#283152'], [.25, '#191919'], [1, '#111111']]); x.fillRect(0, H * .62, W, H * .38);
    x.globalAlpha = .55; x.fillStyle = rg(x, W * .72, H * .3, W * .7, [[0, '#C2AE98'], [.25, '#76685A'], [1, '#111111']]); x.globalCompositeOperation = 'lighter';
    x.beginPath(); x.moveTo(W * .72, H * .3); x.lineTo(-W * .1, H * .12); x.lineTo(-W * .1, H * .34); x.closePath(); x.fill(); x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1;
    x.fillStyle = '#111111'; x.beginPath(); x.moveTo(W * .66, H * .62); x.lineTo(W * .69, H * .33); x.lineTo(W * .75, H * .33); x.lineTo(W * .78, H * .62); x.fill();
    x.fillRect(W * .55, H * .6, W * .4, H * .03);
    x.fillStyle = rg(x, W * .72, H * .3, 26, [[0, '#eeeeee'], [.3, '#C2AE98'], [1, '#111111']]); x.globalCompositeOperation = 'lighter'; x.fillRect(W * .72 - 26, H * .3 - 26, 52, 52); x.globalCompositeOperation = 'source-over';
    x.strokeStyle = '#C2AE98'; for (let i = 0; i < 16; i++) { x.globalAlpha = .12 + .25 * (1 - i / 16); x.lineWidth = 1.2; const y = H * (.64 + i * .021), w = 30 + i * 9; x.beginPath(); x.moveTo(W * .72 - w * .5, y); x.lineTo(W * .72 + w * .5, y); x.stroke(); }
    x.globalAlpha = 1; x.fillStyle = '#111111'; x.beginPath(); x.moveTo(W * .12, H * .7); x.lineTo(W * .34, H * .7); x.lineTo(W * .3, H * .735); x.lineTo(W * .16, H * .735); x.fill(); x.fillRect(W * .22, H * .6, 2, H * .1);
    out.push(['p0', c, 0]);
  }
  { // 1 — 소금 평원 위 성(해 질 녘)
    const [c, x] = mk();
    x.fillStyle = lg(x, 0, H * .58, [[0, '#262319'], [.6, '#76685A'], [1, '#C2AE98']]); x.fillRect(0, 0, W, H * .58);
    x.fillStyle = rg(x, W * .35, H * .55, W * .5, [[0, '#eeeeee'], [.12, '#C2AE98'], [1, '#262319']]); x.globalAlpha = .55; x.globalCompositeOperation = 'lighter'; x.fillRect(0, 0, W, H * .58); x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1;
    x.fillStyle = lg(x, H * .58, H, [[0, '#D7D5E4'], [.3, '#A08F7C'], [1, '#262319']]); x.fillRect(0, H * .58, W, H * .42);
    x.strokeStyle = '#eeeeee'; for (let i = 0; i < 22; i++) { x.globalAlpha = .18; x.lineWidth = 1; const y = H * (.6 + i * .018); x.beginPath(); x.moveTo(0, y); x.lineTo(W, y + (i % 3 - 1) * 6); x.stroke(); }
    x.globalAlpha = 1; x.fillStyle = '#2a2a2a'; const base = H * .58;
    [[.52, .2, .1], [.6, .28, .06], [.68, .16, .08], [.76, .24, .05], [.46, .12, .06]].forEach(([cx, h, w]) => { x.fillRect(W * (cx - w / 2), base - H * h, W * w, H * h); x.beginPath(); x.moveTo(W * (cx - w / 2), base - H * h); x.lineTo(W * cx, base - H * (h + .06)); x.lineTo(W * (cx + w / 2), base - H * h); x.fill(); });
    x.fillRect(W * .4, base - H * .06, W * .44, H * .06);
    x.globalAlpha = .3; x.scale(1, -1); x.translate(0, -2 * base); x.fillRect(W * .4, base - H * .06, W * .44, H * .06); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1;
    out.push(['p1', c, 0]);
  }
  const icon = (key, bg0, bg1, fg, path) => {
    const [c, x] = mk(); x.fillStyle = lg(x, 0, H, [[0, bg0], [1, bg1]]); x.fillRect(0, 0, W, H);
    x.save(); x.translate(W / 2 - 132, H / 2 - 132); x.scale(11, 11); x.lineCap = x.lineJoin = 'round'; const p = new Path2D(path);
    x.filter = 'blur(6px)'; x.strokeStyle = fg; x.lineWidth = 2.6; x.globalAlpha = .55; x.stroke(p);   // 각인 높이를 부드럽게(셰이더가 빛을 받게 함)
    x.filter = 'blur(1.5px)'; x.globalAlpha = 1; x.lineWidth = 1.7; x.stroke(p); x.restore();
    out.push([key, c, 1]);
  };
  icon('p2', '#24212E', '#111111', '#BDB6CF', 'M12 3C6 8 5 14 8 20c6 0 10-5 10-11 0-2-1-4-6-6zM8 20l7-10');
  icon('p3', '#251F3D', '#111111', '#8F72E6', 'M5 4h9a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h9');
  icon('p4', '#111111', '#111111', '#111111', 'M0 0');   // 끝 칸(현상 액자 보기): 그림 없는 빈 아크릴 — 새긴 선 없음, 가운데 「+」는 화면 단추
  out.forEach(([k, c]) => GLX.tex(k, c));
  return out;
};
"""
