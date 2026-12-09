"""홈 — 모래시계를 누르면 「유리판 두 장 사이의 표지 그림」(시안, 2026-12-09).

조사: research/home-glass-card.md. 붕괴: 스타레일 「광추」(©HoYoverse)는 기법 참고만 — 카드 틀 모양 · 장식 · 로고 · 화면 구성은 쓰지 않음.
층 셋(뒤판 · 그림 · 앞판)을 실제 3D 평면으로 놓아 기울기에 따라 시차가 저절로 생기게 하고(Apple tvOS 겹친 이미지의 생각),
앞판에는 겉 반사(프레넬) · 은 광택 띠(기울기 각도로 자리가 움직임) · 아주 가는 줄무늬만 — 무지개 포일은 쓰지 않음.
공용 WebGL 문맥(GLX)의 한 종류 'card'. 그림은 GLX.tex 로 올린 2D 캔버스(데모: 직접 그린 그림 둘 · 아이콘 각인 둘).
"""

SRC = r"""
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
  out.forEach(([k, c]) => GLX.tex(k, c));
  return out;
};
"""
