"""(규칙 예외) 액체 은 — 모양 · 앱 화면 부품 · 순간 효과 · 화면 전환 (4판).

- 그리는 법: 2D 거리장(SDF) 위 「부풀린 높이장」. 부품마다 거리 d를 구하고 2차 smin(IQ, MIT)으로 붙인 뒤,
  가장자리 단면을 원호(둥근 관)로 보고 법선을 만들어 스튜디오 환경 맵을 반사한다(크롬 · 수은).
  레이마칭이 없어 싸다 — 폰 한 장 전체를 덮어도 한 프레임 수 ms.
- 모양은 2D 캔버스로 그린 그림을 거리 변환(Felzenszwalb & Huttenlocher 2012, TinySDF와 같은 방식)해 아틀라스로.
  같은 그리기 명령(SHAPES)으로 WebGL이 없을 때의 SVG 대체 그림도 만든다.
- 부품 · 순간 · 전환의 움직임은 JS가 매 프레임 부품 목록(최대 12개)을 계산하고, 셰이더는 그리기만 한다.
- 이 파일이 내는 CSS · HTML · JS는 모두 rx 블록 안(색 검사 예외). 바깥의 화면 HTML은 토큰 색만.
"""
import html as _h
import json

from base import ic, phone, top, sec_head, star4
import credits
import card

RXB, RXE = "/*rx:begin*/", "/*rx:end*/"
HXB, HXE = "<!--rx:begin-->", "<!--rx:end-->"


# ───────── 모양 (192px 칸, 가운데 96,96) — 그리기 명령 ─────────
# f 채움 · s 선(굵기) · c 원 · x 잘라냄 · xs 선으로 잘라냄 · xc 원으로 잘라냄 · t 글자 · T 변환(배율, x, y)
def _ell(cx, cy, rx, ry):
    return f"M{cx - rx} {cy}a{rx} {ry} 0 1 0 {2 * rx} 0a{rx} {ry} 0 1 0 {-2 * rx} 0Z"


def _fp():
    """지문 — 고리 무늬 능선(직접 그림)."""
    ops = []
    import math
    for i in range(7):
        r = 12 + i * 9.5
        a0, a1 = 200 + i * 9, 520 - i * 13
        pts = []
        for k in range(0, 41):
            a = math.radians(a0 + (a1 - a0) * k / 40)
            pts.append((96 + r * math.cos(a), 104 + r * 1.2 * math.sin(a)))
        ops.append(("s", "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts), 5.2))
    ops.append(("s", "M90 112C88 98 100 92 104 102", 5.2))
    return ops


NIB_FLAME = "M54 86L40.5 63.5C39 56.5 41.5 49.5 46 43.5C47.5 49 50 51.5 52 52.5C50.5 41.5 52 31.5 57 22C62.5 32 69.5 40.5 68.5 53.5C68 57.5 67.5 60.5 67.5 63.5Z"

SHAPES = [
    ("blob", "물방울", [("f", _ell(96, 100, 60, 55))]),
    ("c", "「C」", [("s", "M139 60A56 56 0 1 0 139 132", 30)]),
    ("lens", "돋보기", [("s", _ell(82, 80, 44, 44), 17), ("s", "M115 113L158 156", 25)]),
    ("key", "열쇠", [("s", _ell(56, 96, 27, 27), 15), ("s", "M84 96H168", 14), ("f", "M136 100h11v22h-11zM155 100h11v15h-11z")]),
    ("watch", "회중시계", [("c", 96, 110, 56), ("s", _ell(96, 34, 12, 12), 7), ("f", "M88 44h16v14H88z"),
                       ("xs", _ell(96, 110, 46, 46), 3), ("xs", "M96 110V80M96 110L119 122", 5.5), ("xs", "M96 72v7M134 110h-7M96 148v-7M58 110h7", 3.5), ("xc", 96, 110, 4.5)]),
    ("pawn", "체스 말", [("c", 96, 48, 22), ("f", "M66 76h60a6 6 0 0 1 0 12H66a6 6 0 0 1 0-12z"), ("f", "M80 86C80 110 72 130 62 148H130C120 130 112 110 112 86Z"),
                      ("f", "M50 146h92a8 8 0 0 1 8 8v10H42v-10a8 8 0 0 1 8-8z"), ("f", "M38 162h116a5 5 0 0 1 0 10H38a5 5 0 0 1 0-10z")]),
    ("quill", "깃펜", [("f", "M158 24C128 32 96 58 78 92C68 112 62 132 58 150C74 138 96 124 113 104C135 76 151 50 158 24Z"), ("s", "M60 148L38 174", 5),
                     ("xs", "M108 76l-17 5M124 62l-10 9M92 108l-19 2M78 132l-10 0", 3)]),
    ("hat", "탐정 모자", [("f", "M22 130C22 116 170 116 170 130C170 144 22 144 22 130Z"),
                      ("f", "M50 128C48 94 54 64 66 54C78 46 88 58 96 58C104 58 114 46 126 54C138 64 144 94 142 128Z"), ("xs", "M50 112C80 119 112 119 142 112", 7)]),
    ("q", "물음표", [("t", "?", 96, 100, 176, 700, "'Noto Serif KR', serif")]),
    ("ex", "느낌표", [("t", "!", 96, 100, 176, 700, "'Noto Serif KR', serif")]),
    ("fp", "지문", _fp()),
    ("bust", "초상 실루엣", [("s", _ell(96, 96, 70, 84), 9), ("f", _ell(96, 74, 23, 27)), ("f", "M86 96h20v16H86z"), ("f", "M50 164C52 132 70 113 96 113C122 113 140 132 142 164Z")]),
    ("nib", "펜촉 불꽃 (앱 마크)", [("T", 2.3, -28.2, -28.2), ("f", NIB_FLAME), ("xs", "M54 69V87", 3)]),
    ("dots", "단서 점", [("c", 70, 82, 16), ("c", 120, 70, 11), ("c", 104, 120, 20), ("c", 58, 130, 9), ("c", 142, 114, 13), ("c", 86, 50, 7)]),
    ("hole", "열쇠 구멍 봉인", [("c", 96, 96, 64), ("xc", 96, 82, 15), ("x", "M88 88h16l6 40H82z"), ("xs", _ell(96, 96, 56, 56), 3)]),
    ("word", "Civilight", [("t", "Civilight", 384, 104, 150, 700, "'Noto Serif KR', serif")]),
]
SID = {k: i for i, (k, _, _) in enumerate(SHAPES)}
SEQ = ["blob", "c", "word", "nib", "lens", "key", "watch", "pawn", "quill", "hat", "bust", "fp", "q", "ex", "q", "dots"]


def shape_svg(key, size=96, uid=""):
    """WebGL이 없거나 셰이더 준비 전의 대체 그림 — 같은 그리기 명령을 크롬 그라디언트로."""
    i = SID[key]
    _, _, ops = SHAPES[i]
    w = 768 if key == "word" else 192
    gid = f"cg{uid}{key}"
    body, cut, tf = [], [], ""
    for o in ops:
        k = o[0]
        if k == "T":
            tf = f' transform="matrix({o[1]} 0 0 {o[1]} {o[2]} {o[3]})"'
            continue
        tgt = cut if k.startswith("x") else body
        if k in ("f", "x"):
            tgt.append(f'<path d="{o[1]}"{tf}/>')
        elif k in ("s", "xs"):
            tgt.append(f'<path d="{o[1]}" fill="none" stroke-width="{o[2]}" stroke-linecap="round" stroke-linejoin="round"{tf}/>')
        elif k in ("c", "xc"):
            tgt.append(f'<circle cx="{o[1]}" cy="{o[2]}" r="{o[3]}"{tf}/>')
        elif k == "t":
            tgt.append(f'<text x="{o[2]}" y="{o[3]}" font-size="{o[4]}" font-weight="{o[5]}" font-family="{_h.escape(o[6])}" text-anchor="middle" dominant-baseline="central">{_h.escape(o[1])}</text>')
    mask = (f'<mask id="m{gid}"><rect width="{w}" height="192" fill="#ffffff"/><g fill="#000000" stroke="#000000">{"".join(cut)}</g></mask>' if cut else "")
    return (f'<svg class="lqsv" viewBox="0 0 {w} 192" width="{size * w // 192}" height="{size}" aria-hidden="true">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".42" stop-color="#c9ccd2"/>'
            f'<stop offset=".56" stop-color="#1c1d22"/><stop offset=".7" stop-color="#7d8088"/><stop offset="1" stop-color="#e6e7ea"/></linearGradient>{mask}</defs>'
            f'<g fill="url(#{gid})" stroke="url(#{gid})"' + (f' mask="url(#m{gid})"' if cut else "") + f'>{"".join(body)}</g></svg>')


# ───────── 셰이더: 부풀린 높이장 크롬 ─────────
LIQ = r"""#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
uniform vec2 uRes; uniform float uScale; uniform float uT; uniform float uMode; uniform float uDark; uniform float uIr;
uniform vec3 uK1; uniform vec3 uK2; uniform vec3 uInk; uniform vec3 uBg; uniform vec3 uShc;
uniform float uN; uniform vec4 uR[48]; uniform vec4 uP[48]; uniform vec4 uQ[48];
uniform vec4 uRip; uniform float uFloor; uniform float uEnc; uniform vec2 uAtl; uniform sampler2D uAtlas; uniform float uGold; uniform vec4 uDust;
#define TAU 6.2831853
float h21(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
// 2차 smooth min + 섞임 비율 — Inigo Quilez (MIT, iquilezles.org/articles/smin)
float smw(float a,float b,float k,out float h){if(k<=0.){h=step(a,b);return min(a,b);}h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
// 2D 거리 함수 — IQ distfunctions2d (MIT)
float sdBox(vec2 p,vec2 b,float r){r=min(r,min(b.x,b.y));vec2 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,q.y),0.)-r;}
float sdSeg(vec2 p,vec2 a,vec2 b,float ra,float rb){vec2 pa=p-a,ba=b-a;float h=clamp(dot(pa,ba)/max(dot(ba,ba),1e-4),0.,1.);return length(pa-ba*h)-mix(ra,rb,h);}
float sdStar(vec2 p,float r,float m){float an=3.141593/5.,en=3.141593/m;vec2 acs=vec2(cos(an),sin(an)),ecs=vec2(cos(en),sin(en));
  float bn=mod(atan(p.x,p.y),2.*an)-an;p=length(p)*vec2(cos(bn),abs(sin(bn)));p-=r*acs;p+=ecs*clamp(-dot(p,ecs),0.,r*acs.y/ecs.y);return length(p)*sign(p.x);}
float atl(float idx,vec2 q){
  vec2 o,s;if(idx>14.5){o=vec2(0.,768.);s=vec2(768.,192.);}else{o=vec2(mod(idx,4.),floor(idx/4.+.01))*192.;s=vec2(192.);}
  vec2 l=q+s*.5;vec2 lc=clamp(l,vec2(2.),s-2.);
  float v=texture2D(uAtlas,(o+lc)/uAtl).r;if(uEnc>0.)v=(v-.5)*2.*uEnc;
  return v+length(l-lc);
}
float wave(float x,vec4 k){return k.y*(sin(x*k.z+k.w)+.45*sin(x*k.z*2.3-k.w*1.7));}
float part(vec2 p,vec4 r,vec4 k){
  float t=k.x;
  if(t<1.5){vec2 c=p-r.xy;c*=vec2(1.-.06*k.z,1.+.1*k.z);return sdBox(c,r.zw,k.y);}            // 둥근 상자(눌림 k.z)
  if(t<2.5)return abs(sdBox(p-r.xy,r.zw,k.y))-k.z;                                         // 테
  if(t<3.5)return length(p-r.xy)-r.z;                                                      // 원
  if(t<4.5)return sdSeg(p,r.xy,r.zw,k.y,k.z);                                              // 선분(두 반지름)
  if(t<5.5){vec2 c=p-r.xy;return sdStar(vec2(c.x,-c.y),r.z,k.y)-k.z;}                      // 별
  if(t<6.5){                                                                               // 아틀라스 모양 A → B
    vec2 c=(p-r.xy)/r.z;float m=k.w,wb=sin(3.14159*m);
    c+=6.*wb*vec2(sin(c.y*.045+uT*3.1),cos(c.x*.05-uT*2.7));
    float d=(mix(atl(k.y,c),atl(k.z,c),smoothstep(0.,1.,m))-5.*wb)*r.z;
    if(r.w!=0.)d=max(d,r.w*(p.x-r.x));
    return d;
  }
  if(t>7.5&&t<8.5){                                                                        // 방사 바늘 n개(극좌표 반복) — 검은 태양
    vec2 c=p-r.xy;float rr=length(c),sec=TAU/k.y,an=atan(c.y,c.x)+k.w,id=floor(an/sec+.5),a=an-id*sec;
    float L=r.w*(.4+.6*h21(vec2(id,4.1))),m=r.z+L*.5;
    return sdSeg(vec2(rr*cos(a)-m,rr*sin(a)),vec2(-L*.5,0.),vec2(L*.5,0.),k.z,k.z*.35);
  }
  if(t>8.5&&t<9.5){                                                                        // 기운 타원 철사(1차 근사 거리)
    vec2 c=p-r.xy;float cs=cos(k.w),sn=sin(k.w);c=vec2(cs*c.x+sn*c.y,-sn*c.x+cs*c.y);
    vec2 e=r.zw;float l=length(c/e);vec2 g=c/(e*e)/max(l,1e-3);return abs((l-1.)/max(length(g),1e-4))-k.z;
  }
  if(t>11.5&&t<12.5){                                                                      // 6판 소용돌이: 로그 나선 팔 5개(극좌표 반복) · 덮는 정도 k.y · 비틀림 k.z · 돌림 k.w
    vec2 c=p-r.xy;float rr=length(c)+1e-3,an=atan(c.y,c.x);                                // r.z = 바깥 반지름, r.w > 0이면 그 안은 비움(가장자리만)
    float g=k.z*rr/(rr+16.),cs=inversesqrt(1.+g*g);
    float f=fract((an-k.z*log(rr/16.+1.)+k.w)*5./TAU);
    float d=rr*cs*(abs(f-.5)*TAU/5.-k.y*3.14159/5.);
    d=min(d,rr-k.y*18.);d=max(d,rr-r.z);if(r.w>0.)d=max(d,r.w-rr);
    return d;
  }
  float w=wave(p.x,k);                                                                     // 물결 띠(y0..y1)
  return max(r.y+w-p.y,p.y-(r.z+w*.8))/sqrt(1.+k.y*k.y*k.z*k.z*1.3);
}
vec3 scene(vec2 p){
  float d=1e5,W=1.,F=0.;
  for(int i=0;i<48;i++){
    if(float(i)>=uN)break;
    vec4 q=uQ[i];float h;float di=part(p,uR[i],uP[i]);
    if(q.w>2.5){                                          // 타원 철사: 앞 반은 위로, 뒤 반은 물체 뒤로 숨음
      vec2 c=p-uR[i].xy;float fr=-sin(uP[i].w)*c.x+cos(uP[i].w)*c.y;
      if(fr>0.){if(di<0.){d=di;W=q.x;F=0.;}}else if(d>0.&&di<d){d=di;W=q.x;F=0.;}
      continue;
    }
    if(q.w>.5&&di<0.){d=di;W=q.x;F=q.z;}                 // 위에 얹는 부품(스위치 손잡이)
    else{d=smw(di,d,q.y,h);W=mix(W,q.x,h);F=mix(F,q.z,h);}
  }
  return vec3(d,W,F);
}
float rip(vec2 p){if(uRip.w<=0.)return 0.;
  if(uRip.w>=10.){float a=uRip.z,A=uRip.w-10.;return A*(sin(p.x*.02+p.y*.03-a*6.)+.6*sin(p.x*.034-p.y*.016+a*4.)+.4*sin(length(p-uRip.xy)*.03-a*8.));}   // 9판: 화면 가득 덮인 액체 은의 너울(넓게 출렁 · 반사가 흐름) — w = 10 + 세기
  float r=length(p-uRip.xy),a=uRip.z;return uRip.w*exp(-a*3.4)*sin(r*.42-a*17.)*exp(-r/40.)*smoothstep(0.,.06,a);}
float sbox(vec3 r,vec3 dir,vec2 sz,float sf){float d=dot(r,dir);if(d<=0.)return 0.;vec3 rp=r/d;
  vec3 rt=normalize(cross(dir,vec3(.001,0.,1.)));vec3 up=cross(rt,dir);vec2 q=vec2(dot(rp,rt),dot(rp,up));vec2 e=abs(q)-sz;return 1.-smoothstep(-sf,sf,max(e.x,e.y));}
// 밝은 종이용 스튜디오: 흰 벽 · 먹색 수평선 띠 하나 · 회색 바닥 · 위 소프트박스 · 왼쪽 띠 · 오른쪽 보라 테 (research 6.4)
vec3 envL(vec3 r){
  float y=r.y;
  vec3 c=mix(vec3(.58,.59,.62),vec3(1.),smoothstep(-.04,.62,y));
  c=mix(c,uInk*.5+.012,smoothstep(.02,-.1,y)*smoothstep(-.66,-.26,y));
  c=mix(c,vec3(.36,.365,.38),smoothstep(-.42,-.9,y));
  c+=vec3(1.)*2.4*sbox(r,normalize(vec3(.3,1.,.62)),vec2(.8,.3),.22);
  c+=vec3(1.)*1.3*sbox(r,normalize(vec3(-1.,.3,.55)),vec2(.06,.8),.05);
  c+=uK1*1.3*sbox(r,normalize(vec3(1.,.1,.4)),vec2(.05,.85),.04);
  return c;
}
vec3 envD(vec3 r){
  float y=r.y;
  vec3 c=vec3(.006,.0065,.009)+vec3(.03,.031,.04)*smoothstep(-.1,.8,y);
  c+=vec3(.9,.92,1.)*.4*exp(-abs(y+.05)*22.);
  // 카메라 쪽 큰 반사판(검은 무대의 제품 사진) — 정면을 향한 면에 위가 밝은 부드러운 그라디언트
  c+=vec3(.2,.205,.22)*smoothstep(-.1,.95,r.z)*smoothstep(-.7,.8,y);
  c+=vec3(1.,.985,.96)*3.*sbox(r,normalize(vec3(.3,1.,.6)),vec2(.85,.32),.22);
  c+=vec3(.62,.82,1.)*1.6*sbox(r,normalize(vec3(-1.,.22,.45)),vec2(.06,1.),.08);
  c+=uK1*2.8*sbox(r,normalize(vec3(1.,.08,.32)),vec2(.05,.9),.035);
  c+=uK2*.16*smoothstep(-.1,-.7,y);
  c+=vec3(1.)*9.*smoothstep(.9962,.9995,dot(r,normalize(vec3(-.45,.62,.75))));
  return c;
}
vec3 chromeAt(vec2 p,vec3 s,vec2 g,float my){
  float W=max(s.y,.5);
  float a=clamp(-s.x/W,0.,1.),b=clamp(-s.x/(W*3.2),0.,1.);
  float t=(1.-a)/sqrt(max(a*(2.-a),.002))+.24*(1.-b)/sqrt(max(b*(2.-b),.002));
  vec2 gr=vec2(rip(p+vec2(.7,0.))-rip(p),rip(p+vec2(0.,.7))-rip(p))/.7;
  vec2 sl=g*t-gr;
  vec3 n=normalize(vec3(sl.x,-sl.y*my,1.));
  vec2 cc=uRes/uScale*.5;
  vec3 v=normalize(vec3((p.x-cc.x)/(max(cc.x,cc.y)*7.),-(p.y-cc.y)/(max(cc.x,cc.y)*7.)*my,-1.));
  float an=.18*sin(uT*.35);v.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*v.xz;
  vec3 r=reflect(v,n);float ct=clamp(dot(n,-v),0.,1.);
  vec3 F0=mix(vec3(.78,.79,.82),vec3(1.,.77,.33),uGold);vec3 Fr=F0+(1.-F0)*pow(1.-ct,5.);
  vec3 env=uDark>.5?envD(r):envL(r);
  // 박막 간섭 근사(코사인 팔레트, IQ MIT) — 가장자리에만 옅게
  float th=.5+.5*sin(p.x*.031+p.y*.023-uT*.5)*sin(p.y*.027-p.x*.012+uT*.35);
  vec3 film=.5+.5*cos(TAU*(vec3(0.,.33,.67)+th*.85+(1.-ct)*1.15));
  vec3 c=env*Fr*mix(vec3(1.),film*1.3,(.06+.42*pow(1.-ct,1.6))*uIr*(1.-.65*uGold));
  float pm=smoothstep(.55,.97,a)*s.z;
  if(pm>0.){float fs=.04+.96*pow(1.-ct,5.);c=mix(c,uInk*(1.-fs)+env*fs*.8,pm);}
  return c;
}
// 톤 매핑: 「액체 은 모핑」과 같은 ACES 근사(Krzysztof Narkowicz, 공개 글 — knarkowicz.wordpress.com)
vec3 tone(vec3 c){c*=1.05;c=clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.);return pow(c,vec3(1./2.2));}
vec2 grad(vec2 p,float d0){float e=.6;return vec2(scene(p+vec2(e,0.)).x-d0,scene(p+vec2(0.,e)).x-d0)/e;}
void main(){
  vec2 p=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y)/uScale;
  vec3 s0=scene(p);
  vec3 base;float ba;
  if(uMode>.5){
    vec2 cc=uRes/uScale*.5;vec2 uv=(p-cc)/cc.y;
    base=uBg*(1.15-.55*dot(uv,uv));ba=1.;
    if(uFloor>0.&&p.y>uFloor){
      float dy=p.y-uFloor;vec2 pm=vec2(p.x,2.*uFloor-p.y);vec3 sm=scene(pm);
      float cm=clamp(.5-sm.x*uScale*.5,0.,1.);
      if(cm>0.){vec2 g=grad(pm,sm.x);g/=max(length(g),.2);base=mix(base,chromeAt(pm,sm,g,-1.)*.24,cm*exp(-dy/(cc.y*.55)));}
      vec2 q=vec2(p.x-cc.x,dy)/cc.y;
      float c1=abs(sin(q.x*13.+sin(dy*.06+uT*.9)*1.4+uT*.55)),c2=abs(sin(dy*.11+sin(q.x*8.-uT*.7)*1.6-uT*.35));
      float ca=pow(1.-min(c1,c2),9.)+.35*pow(1.-max(c1,c2),14.);
      float prox=exp(-max(sm.x,0.)/(cc.y*.18))*exp(-dy/(cc.y*.3));
      vec3 ct=.68+.32*cos(TAU*(vec3(0.,.33,.67)+q.x*.5+uT*.05));
      base+=ct*ca*prox*.07;
      base*=1.-.6*exp(-max(sm.x,0.)/(cc.y*.05))*exp(-dy/(cc.y*.06));
    }
    base=pow(max(base,0.),vec3(1./2.2));
  }else{
    vec3 ss=scene(p-vec2(0.,3.5));
    ba=(1.-smoothstep(-3.,10.,ss.x))*(uDark>.5?.5:.17)+(1.-smoothstep(0.,2.2,s0.x))*(uDark>.5?.3:.12);
    base=pow(uShc,vec3(1./2.2));
  }
  float cov=clamp(.5-s0.x*uScale,0.,1.);
  vec3 col=base;float al=ba;
  if(cov>0.){
    vec2 g=grad(p,s0.x);g/=max(length(g),.2);
    vec3 c=tone(chromeAt(p,s0,g,1.));
    al=cov+ba*(1.-cov);col=(c*cov+base*ba*(1.-cov))/max(al,1e-4);
  }
  if(uDust.w>0.){                                        // 금 먼지: 작은 금 구슬 22개(구 법선으로 환경 반사 → 빛을 받음)
    for(int i=0;i<22;i++){
      float fi=float(i);vec3 hh=vec3(h21(vec2(fi,1.3)),h21(vec2(fi,7.1)),h21(vec2(fi,3.7)));
      vec2 c=uDust.xy+vec2((hh.x-.5)*2.,(fract(hh.y-uT*.05*(.5+hh.z))-.5)*1.1)*uDust.z;
      float rr=.9+1.5*hh.z,dd=length(p-c);
      float a=clamp((rr-dd)*uScale+.5,0.,1.)*uDust.w*smoothstep(0.,.25,fract(hh.y-uT*.05*(.5+hh.z)))*smoothstep(1.,.75,fract(hh.y-uT*.05*(.5+hh.z)));
      if(a<=0.)continue;
      vec2 o=(p-c)/rr;vec3 n=normalize(vec3(o.x,-o.y,sqrt(max(1.-dot(o,o),.02))));
      vec3 rf=reflect(vec3(0.,0.,-1.),n);rf.xz=mat2(cos(fi+uT),-sin(fi+uT),sin(fi+uT),cos(fi+uT))*rf.xz;
      vec3 g=tone((uDark>.5?envD(rf):envL(rf))*vec3(1.,.77,.33));
      col=mix(col,g,a/max(al+a*(1.-al),1e-4));al=al+a*(1.-al);
    }
  }
  col+=(h21(gl_FragCoord.xy+fract(uT))-.5)/255.;
  gl_FragColor=vec4(col,uMode>.5?1.:al);
}
"""


# ───────── JS: 아틀라스 · 보기 · 부품 · 순간 · 전환 ─────────
LJS = r"""
const LQ2 = (() => {
  if (typeof GLX === 'undefined' || !GLX) return null;
  const SH = __SHAPES__, SID = {}; SH.forEach((s, i) => { SID[s[0]] = i; });
  const SEQ = __SEQ__, T = __TOK__;
  const rmOn = () => document.body.classList.contains('rm') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const bez = (x1, y1, x2, y2) => (x) => {
    let t = x; for (let i = 0; i < 8; i++) { const cx = 3 * x1 * t * (1 - t) ** 2 + 3 * x2 * t * t * (1 - t) + t ** 3 - x; const d = 3 * x1 * (1 - t) ** 2 + 6 * (x2 - x1) * t * (1 - t) + 3 * (1 - x2) * t * t; if (Math.abs(d) < 1e-6) break; t -= cx / d; t = Math.min(1, Math.max(0, t)); }
    return 3 * y1 * t * (1 - t) ** 2 + 3 * y2 * t * t * (1 - t) + t ** 3;
  };
  const EMD = bez(.05, .7, .1, 1), STD = bez(.2, 0, 0, 1), EMA = bez(.3, 0, .8, .15), SP = bez(.4, 0, .2, 1);   // SP = 가운데가 보이는 앞뒤 대칭 곡선(6판 전환 이동)
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t, sg = (t, a, b) => cl((t - a) / (b - a));
  const hs = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  // ── 부품(셰이더 한 칸) ──
  const BOX = (cx, cy, hw, hh, rad, sq, W, F, k = 0) => ({ r: [cx, cy, hw, hh], k: [1, rad, sq, 0], q: [W, k, F, 0] });
  const RING = (cx, cy, hw, hh, rad, th, W, k = 0) => ({ r: [cx, cy, hw, hh], k: [2, rad, th, 0], q: [W, k, 0, 0] });
  const CIR = (cx, cy, r, k = 0, W) => ({ r: [cx, cy, Math.max(r, -4), 0], k: [3, 0, 0, 0], q: [W ?? Math.max(r, .5), k, 0, 0] });
  const SEG = (ax, ay, bx, by, ra, rb, W, k = 0, top = 0) => ({ r: [ax, ay, bx, by], k: [4, ra, rb, 0], q: [W, k, 0, top] });
  const STAR = (cx, cy, R, m, rnd, W, k = 0) => ({ r: [cx, cy, R, 0], k: [5, m, rnd, 0], q: [W, k, 0, 0] });
  const ATL = (cx, cy, sc, a, b, m, W, k = 0, clip = 0) => ({ r: [cx, cy, sc, clip], k: [6, a, b, m], q: [W, k, 0, 0] });
  const BAND = (y0, y1, amp, fr, ph, W, k = 0) => ({ r: [0, y0, y1, 0], k: [7, amp, fr, ph], q: [W, k, 0, 0] });
  const SPH = (x, y, z, r, k = 0) => ({ r: [x, y, z, r], k: [11, 0, 0, 0], q: [0, k, 0, 0] });                 // 3D 구슬(무대)
  const RIB = (a, b, pa, pb, w, th, k = 0) => ({ r: [a[0], a[1], a[2], pa], k: [10, b[0], b[1], b[2]], q: [w, k, th, pb] });   // 3D 띠 조각
  const RAYS = (cx, cy, r0, L, n, th, ph, W) => ({ r: [cx, cy, r0, L], k: [8, n, th, ph], q: [W, 0, 0, 0] });   // 방사 바늘
  const SWL = (cx, cy, R, cover, tw, ph, hole, W) => ({ r: [cx, cy, R, hole], k: [12, cover, tw, ph], q: [W, 0, 0, 0] });   // 6판 소용돌이 팔
  const ELL = (cx, cy, rx, ry, th, tl, W) => ({ r: [cx, cy, rx, ry], k: [9, 0, th, tl], q: [W, 0, 0, 3] });       // 기운 타원 철사(앞 반만 위로)
  const wave = (x, amp, fr, ph) => amp * (Math.sin(x * fr + ph) + .45 * Math.sin(x * fr * 2.3 - ph * 1.7));
  // ── 거리장 아틀라스 ──
  const drawOps = (x, ops) => {
    x.save(); x.fillStyle = x.strokeStyle = '#ffffff'; x.lineCap = x.lineJoin = 'round';
    for (const o of ops) {
      const k = o[0];
      if (k === 'T') { x.transform(o[1], 0, 0, o[1], o[2], o[3]); continue; }
      x.globalCompositeOperation = k[0] === 'x' ? 'destination-out' : 'source-over';
      if (k === 'f' || k === 'x') x.fill(new Path2D(o[1]));
      else if (k === 's' || k === 'xs') { x.lineWidth = o[2]; x.stroke(new Path2D(o[1])); }
      else if (k === 'c' || k === 'xc') { x.beginPath(); x.arc(o[1], o[2], o[3], 0, Math.PI * 2); x.fill(); }
      else if (k === 't') { x.font = o[5] + ' ' + o[4] + 'px ' + o[6]; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(o[1], o[2], o[3]); }
    }
    x.restore();
  };
  const INF = 1e20;
  // 1D 거리 변환 — Felzenszwalb & Huttenlocher 2012 알고리즘(직접 구현)
  const edt = (f, n, v, z, d) => {
    let k = 0; v[0] = 0; z[0] = -INF; z[1] = INF;
    for (let q = 1; q < n; q++) {
      let s = ((f[q] + q * q) - (f[v[k]] + v[k] * v[k])) / (2 * q - 2 * v[k]);
      while (s <= z[k]) { k--; s = ((f[q] + q * q) - (f[v[k]] + v[k] * v[k])) / (2 * q - 2 * v[k]); }
      k++; v[k] = q; z[k] = s; z[k + 1] = INF;
    }
    for (let q = 0, j = 0; q < n; q++) { while (z[j + 1] < q) j++; d[q] = (q - v[j]) * (q - v[j]) + f[v[j]]; }
  };
  const sdf = (a, w, h) => {
    const N = w * h, fo = new Float64Array(N), fi = new Float64Array(N);
    for (let i = 0; i < N; i++) { const c = a[i]; if (c >= .999) { fo[i] = 0; fi[i] = INF; } else if (c <= .001) { fo[i] = INF; fi[i] = 0; } else { const e = .5 - c; fo[i] = e > 0 ? e * e : 0; fi[i] = e < 0 ? e * e : 0; } }
    const n = Math.max(w, h), f = new Float64Array(n), d = new Float64Array(n), v = new Int32Array(n), z = new Float64Array(n + 1);
    const pass = (g) => {
      for (let x = 0; x < w; x++) { for (let y = 0; y < h; y++) f[y] = g[y * w + x]; edt(f, h, v, z, d); for (let y = 0; y < h; y++) g[y * w + x] = d[y]; }
      for (let y = 0; y < h; y++) { for (let x = 0; x < w; x++) f[x] = g[y * w + x]; edt(f, w, v, z, d); for (let x = 0; x < w; x++) g[y * w + x] = d[x]; }
    };
    pass(fo); pass(fi);
    const o = new Float32Array(N); for (let i = 0; i < N; i++) o[i] = Math.sqrt(fo[i]) - Math.sqrt(fi[i]);
    return o;
  };
  let atlasOK = false, fontsOK = !document.fonts, atlasMs = 0;
  if (document.fonts) document.fonts.ready.then(() => { fontsOK = true; kick(); });
  const buildAtlas = () => {
    if (atlasOK || !fontsOK) return; const t0 = performance.now();
    const AW = 768, AH = 960, C = 192, out = new Float32Array(AW * AH).fill(40);
    const cv = document.createElement('canvas'), x = cv.getContext('2d', { willReadFrequently: true });
    SH.forEach((s, i) => {
      const wd = s[0] === 'word', w = wd ? AW : C, h = C, ox = wd ? 0 : (i % 4) * C, oy = wd ? 768 : Math.floor(i / 4) * C;
      cv.width = w; cv.height = h; x.fillStyle = '#000000'; x.fillRect(0, 0, w, h); drawOps(x, s[2]);
      const im = x.getImageData(0, 0, w, h).data, a = new Float32Array(w * h);
      for (let k = 0; k < w * h; k++) a[k] = im[k * 4] / 255 * im[k * 4 + 3] / 255;
      const d = sdf(a, w, h); for (let y = 0; y < h; y++) out.set(d.subarray(y * w, y * w + w), (oy + y) * AW + ox);
    });
    GLX.setAtlas(AW, AH, out); atlasOK = true; atlasMs = Math.round(performance.now() - t0);
  };
  // ── 보기(캔버스) ──
  const views = [];
  const io = new IntersectionObserver((es) => es.forEach((e) => { const v = e.target.__lq; if (v) { v.vis = e.isIntersecting; if (v.vis) kick(); } }), { rootMargin: '160px' });
  const dpr = () => Math.min(window.devicePixelRatio || 1, 1.5);
  const cssv = (el, n) => getComputedStyle(el).getPropertyValue(n).trim();
  const hx = (h, d) => (/^#[0-9a-f]{6}$/i.test(h) ? h : d);
  const lumi = (h) => { const c = GLX.lin(h); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; };
  const add = (el, o) => { const v = Object.assign({ el, vis: false, drawn: false, dirty: true, an: {}, host: el.parentElement }, o); el.__lq = v; views.push(v); io.observe(el); return v; };
  const slowK = () => (document.querySelector('[data-lq2="slow:1"][aria-pressed="true"]') ? 3 : 1);   // 「3배 천천히」 단추는 여럿이어도 한 상태
  const play = (v, key, dur, o = {}) => { v.an[key] = { t0: performance.now(), dur: dur * slowK(), rev: !!o.rev }; v.dirty = true; kick(); };
  const pr = (v, key, now, rest = 1) => { if (v.freeze != null) return v.freeze; const a = v.an[key]; if (!a) return rest; const t = cl((now - a.t0) / a.dur); return a.rev ? 1 - t : t; };
  const running = (v, now) => Object.values(v.an).some((a) => now - a.t0 < a.dur + 40);
  const rel = (el, rc) => { const r = el.getBoundingClientRect(); const x = r.left - rc.left, y = r.top - rc.top; return { x, y, w: r.width, h: r.height, cx: x + r.width / 2, cy: y + r.height / 2 }; };
  const pack = (list) => { const R = new Float32Array(192), P = new Float32Array(192), Q = new Float32Array(192); const n = Math.min(list.length, 48); for (let i = 0; i < n; i++) { R.set(list[i].r, i * 4); P.set(list[i].k, i * 4); Q.set(list[i].q, i * 4); } return [R, P, Q, n]; };
  const render = (v, now, scale) => {
    const rc = v.el.getBoundingClientRect(); if (rc.width < 2) return true;
    if (v.atlas && !atlasOK) { buildAtlas(); if (!atlasOK) return false; }
    let S = scale || dpr() * (v.live && !v.still ? .85 : 1);
    if (!scale && v.bud && v.live && !rmOn()) S = Math.min(S, Math.sqrt(v.bud * CVQ.cur.res / Math.max(1, rc.width * rc.height)));   // 6판: 품질 단계의 해상도 배율   // 늘 도는 3D 무대(리본 · 모래시계)만 픽셀 예산 — 모양 무대 · 정지 · 동작 줄이기는 원래 해상도
    const w = Math.max(2, Math.round(rc.width * S)), h = Math.max(2, Math.round(rc.height * S));
    const theme = v.theme || v.host; const bgc = hx(cssv(theme, '--bg'), T.ink);
    const st = v.build(now, rc, v); const [R, P, Q, N] = pack(st.parts);
    const U = { uScale: S, uT: st.t ?? now / 1000, uMode: v.stage ? 1 : 0, uDark: v.stage || lumi(bgc) < .25 ? 1 : 0, uIr: st.ir ?? (v.stage ? 1 : .5), uGold: st.gold || 0,
      uDust: new Float32Array(st.dust || [0, 0, 0, 0]),
      uK1: GLX.lin(T.glow), uK2: GLX.lin(T.markL), uInk: GLX.lin(hx(cssv(theme, '--prim'), T.ink)), uBg: GLX.lin(st.bgc || T.night),   /* 홈 밝은 무대: st.bgc */ uShc: GLX.lin(hx(cssv(theme, '--shc'), T.ink)),
      uN: N, uR: R, uP: P, uQ: Q, uRip: new Float32Array(st.rip || [0, 0, 0, 0]), uFloor: st.floor || 0 };
    if (v.kind === 'lq3') { U.uMl = new Float32Array(4); U.uMs = new Float32Array(4); U.uOp = new Float32Array(4); U.uOq = new Float32Array([1e5, 0, 0, 0]); }   // 녹아 다시 굳음 — 안 쓰는 무대는 늘 0(같은 프로그램을 나눠 써서 앞 무대 값이 남지 않게)
    if (st.U) Object.assign(U, st.U);   // 홈 유리 카드 등 — 종류마다 따로 넘기는 값
    if (v.kind === 'lq3') {
      // 3D 무대: 물체 돌림(yaw · pitch) · 바닥 px · 뒤 빛, 유리 · 고리 · 먼지, z 범위(px) — 돌림만큼 넓힘
      const cam = st.cam || [0, 0]; U.uCam = new Float32Array([cam[0], cam[1], st.floor || 0, st.back || 0]); U.uQl = new Float32Array(v.bud ? CVQ.cur.ql : [100, 1, 1, 1]);
      U.uGl = new Float32Array(st.glass || [0, 0, 1, 0]); U.uOrb = new Float32Array(st.orbit || [0, 0, 0, 0]);
      U.uLt = new Float32Array(st.light || [0, 0, 0, 0]); U.uHue = new Float32Array(st.hue || [1, 1, 1, 0]); U.uMt = new Float32Array(st.mt || [1, 1, 1, 0]); U.uGt = new Float32Array(st.gt || [1, 1, 1, 0]); U.uLq = new Float32Array(st.lq || [1, 1, 1, 0]); U.uFoc = new Float32Array(st.foc || [0, 0, 0, 0]); U.uOff = st.off || 0; U.uLA = new Float32Array(st.la || [0, 0, 0, 0]); U.uLB = new Float32Array(st.lb || [0, 0, 0, 0]);
      U.uB0 = new Float32Array(st.box ? [...st.box[0], 1] : [0, 0, 0, 0]); U.uB1 = new Float32Array(st.box ? [...st.box[1], 1] : [0, 0, 0, 0]);
      U.uZb = (st.zb || 40) + rc.width * .5 * Math.abs(Math.sin(cam[0])) + rc.height * .5 * Math.abs(Math.sin(cam[1]));
    }
    const a0 = performance.now();
    const cv = GLX.draw(v.kind || 'liq', w, h, U); if (!cv) return false;
    if (v.el.width !== w || v.el.height !== h) { v.el.width = w; v.el.height = h; }
    const ctx = v.ctx || (v.ctx = v.el.getContext('2d'));
    ctx.clearRect(0, 0, w, h); ctx.drawImage(cv, 0, cv.height - h, w, h, 0, 0, w, h);
    v.ms = performance.now() - a0;
    v.drawn = true; v.dirty = false;
    if (!v.on) { v.on = true; (v.onEl || v.host).classList.add('lqon'); }
    if (st.after) st.after();
    return true;
  };
  let raf = 0; const kick = () => { if (!raf) raf = requestAnimationFrame(frame); };
  const frame = (now) => {
    raf = 0; if (document.hidden) return;
    let more = false;
    for (const v of views) {
      if (!v.vis) continue;
      const act = running(v, now) || (v.live && !rmOn() && !v.still) || (v.act && v.act(now));
      if (!act && v.drawn && !v.dirty) continue;
      // 7판: 늘 도는 모래시계 · 금 리본은 60fps로(사용자 「60fps로 낮춤」) — 120Hz 화면에서 한 프레임 걸러 그림, 품질은 그대로
      if (v.cap60 && v.drawn && !v.dirty && v.last60 && now - v.last60 < 15) { more = true; continue; }
      if (v.cap60) v.last60 = now;
      if (render(v, now) === false) more = true; else if (act) more = true;
    }
    if (more) kick();
  };
  const redraw = () => { views.forEach((v) => { v.dirty = true; }); kick(); };
  document.getElementById('tgDark')?.addEventListener('click', () => setTimeout(redraw, 30));
  document.getElementById('tgRm')?.addEventListener('click', () => setTimeout(redraw, 30));
  new MutationObserver(() => setTimeout(redraw, 30)).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
  matchMedia('(prefers-color-scheme: dark)').addEventListener?.('change', () => setTimeout(redraw, 30));
  document.addEventListener('visibilitychange', () => { if (!document.hidden) kick(); });
  window.addEventListener('resize', () => { clearTimeout(window.__lqR); window.__lqR = setTimeout(redraw, 120); });
  const fade = (el, fn) => { el.style.transition = 'opacity 150ms linear'; el.style.opacity = '0'; setTimeout(() => { fn(); el.style.opacity = '1'; }, 150); };

  // ═════ 1. 모양 무대 ═════
  const stEl = document.querySelector('#lqShape canvas');
  const shapeName = (k) => SH[SID[k]][1];
  const scOf = (k, W, H) => (k === 'word' ? Math.min(W * .92 / 768, H * .62 / 192) : H * .76 / 192);
  const stage = stEl ? add(stEl, { kind: 'lq3', stage: true, atlas: true, live: true, a: 'blob', b: 'c', m0: 0, seq: -1, onEl: stEl.parentElement,
    build(now, rc, v) {
      const W = rc.width, H = rc.height, cx = W / 2, cy = H * .45;
      let m = 1;
      const an = v.an.m; if (an) m = EMD(cl((now - an.t0) / an.dur));
      if (v.seq >= 0 && !rmOn()) {
        const st = 1600 * slowK(), k = Math.floor((now - v.seqT0) / st), ph = ((now - v.seqT0) % st) / st;
        const i = k % SEQ.length; v.a = SEQ[i]; v.b = SEQ[(i + 1) % SEQ.length]; m = EMD(cl(ph / .44));
      }
      const sc = mix(scOf(v.a, W, H), scOf(v.b, W, H), m), t = v.still ? 2 : now / 1000;
      const parts = [ATL(cx, cy, sc, SID[v.a], SID[v.b], m, 15 * sc)];
      const bo = Math.sin(Math.PI * m);
      for (let i = 0; i < 5; i++) {
        const an2 = t * (.42 + .07 * i) + i * 1.2566, R = H * (.36 + .05 * Math.sin(i * 2.1 + t * .6));
        const r = H * (.011 + .006 * hs(i)) * (1 + 1.6 * bo);
        parts.push(SPH(cx + Math.cos(an2) * R * 1.25, cy + Math.sin(an2 * 1.3 + i) * R * .42, Math.sin(an2) * R * .5, r, H * .05 * (.4 + bo)));
      }
      const rd = document.getElementById('lqShapeS');
      if (rd) rd.textContent = (v.seq >= 0 ? 'SEQ ' : '') + shapeName(v.a) + ' → ' + shapeName(v.b) + ' · M ' + m.toFixed(3);
      return { parts, floor: cy + H * .33, t, cam: [.42 * Math.sin(t * .31) + .18, .16 * Math.sin(t * .23) - .08], zb: H * .26 };
    } }) : null;
  const morphTo = (k, from) => {
    if (!stage) return; stage.seq = -1;
    const cur = from || (pr(stage, 'm', performance.now()) >= .5 ? stage.b : stage.a);
    if (rmOn()) { fade(stage.el, () => { stage.a = k; stage.b = k; stage.an = {}; stage.dirty = true; kick(); }); return; }
    stage.a = cur; stage.b = k; play(stage, 'm', 900);
  };
  document.querySelectorAll('canvas[data-lqg]').forEach((el) => {
    const k = el.dataset.lqg;
    add(el, { kind: 'lq3', stage: true, atlas: true, onEl: el.parentElement, build(now, rc) { const W = rc.width, H = rc.height, sc = scOf(k, W * 1.1, H); return { parts: [ATL(W / 2, H * .45, sc, SID[k], SID[k], 1, 15 * sc)], floor: H * .8, t: 2, cam: [.34, -.05], zb: 18 * sc }; } });
  });

  // ═════ 2. 앱 화면 부품 ═════
  // 노드 연결선 수은 줄기 — fix면 6판 값(f = 1: 선 1.5 → 자라는 끝 2.6 · 머리 2.6 · 흐르는 구슬 2.2 + smin 2)에 7판 두께 옵션 f를 부푸는 몫에 곱함, 아니면 5판(끝 4.1 · 구슬 3.4 + smin 5)
  // 7판: 연결 줄 두께 옵션(캡슐바 얇게 · 보통 · 굵게) — 부푸는 몫에 곱하는 배율. 잰 값은 앱 반영안 2절 표
  const LKF = () => ({ thin: .4, mid: 1, thick: 2.1 })[document.body.dataset.lk || 'mid'] ?? 1;
  const linkParts = (x1, y1, x2, y2, t, fix) => {
    const f = LKF();
    const g = EMD(cl(t / .55)), ex = mix(x1, x2, g), ey = mix(y1, y2, g);
    const out = fix ? [SEG(x1, y1, ex, ey, 1.5, 1.5 + 1.1 * f * (1 - g), 1.6, 0), CIR(x1, y1, 3.4, 2), CIR(ex, ey, 1.6 + 1.0 * f * (1 - g), 1)]
      : [SEG(x1, y1, ex, ey, 1.5, 1.5 + 2.6 * (1 - g), 1.6, 0), CIR(x1, y1, 3.4, 3.5), CIR(ex, ey, 3.4 + 1.6 * (1 - g), 3.5)];
    if (t > .5 && t < 1) { const u = EMD(sg(t, .5, 1)); out.push(fix ? CIR(mix(x1, x2, u), mix(y1, y2, u), (.9 + 1.0 * f) * Math.sin(Math.PI * u) + .3, 2 * Math.sqrt(f)) : CIR(mix(x1, x2, u), mix(y1, y2, u), 3.1 * Math.sin(Math.PI * u) + .3, 5)); }
    return out;
  };
  const PART = {
    btn(v, el, b, now, out) { const a = el.__a; let sq = 0; if (a) { const t = (now - a.t0) / 1000 / slowK(); sq = Math.exp(-t * 7) * Math.sin(t * 24); }
      out.push(BOX(b.cx, b.cy, b.w / 2, b.h / 2, Math.min(b.h / 2, +(el.dataset.rad || 999)), sq, +(el.dataset.bev || 4.2), 1)); },
    ring(v, el, b, now, out) {
      out.push(RING(b.cx, b.cy, b.w / 2, b.h / 2, b.h / 2, 1.15, 1.25));
      const a = el.__a; if (!a) return; const t = cl((now - a.t0) / (650 * slowK())); if (t >= 1) return;
      const r = b.h / 2, Lx = b.w - 2 * r, tot = 2 * Lx + 2 * Math.PI * r;
      const pt = (u) => { let s = (((u % 1) + 1) % 1) * tot;
        if (s < Lx) return [b.x + r + s, b.y]; s -= Lx;
        if (s < Math.PI * r) { const q = -Math.PI / 2 + s / r; return [b.x + b.w - r + r * Math.cos(q), b.cy + r * Math.sin(q)]; } s -= Math.PI * r;
        if (s < Lx) return [b.x + b.w - r - s, b.y + b.h]; s -= Lx;
        const q = Math.PI / 2 + s / r; return [b.x + r + r * Math.cos(q), b.cy + r * Math.sin(q)]; };
      const u0 = (2 * Lx + Math.PI * r * 1.5) / tot, e = EMD(t) * .5, rr = 3.4 * Math.pow(1 - t, .6) + .3;
      const [x1, y1] = pt(u0 + e), [x2, y2] = pt(u0 - e); out.push(CIR(x1, y1, rr, 5), CIR(x2, y2, rr, 5));
    },
    seg(v, el, b, now, out) {
      const ops = [...el.children]; const s = el.__s || (el.__s = { sel: Math.max(0, ops.findIndex((o) => o.classList.contains('on'))) });
      const R = (i) => rel(ops[i], v.rc); const a = el.__a; let L, Rr;
      if (a && now - a.t0 < 420 * slowK()) { const t = (now - a.t0) / slowK(), A = R(a.from), B = R(a.to), lead = EMD(cl(t / 280)), tr = EMD(cl((t - 70) / 300));
        if (a.to > a.from) { Rr = mix(A.x + A.w, B.x + B.w, lead); L = mix(A.x, B.x, tr); } else { L = mix(A.x, B.x, lead); Rr = mix(A.x + A.w, B.x + B.w, tr); }
      } else { const A = R(s.sel); L = A.x; Rr = A.x + A.w; }
      const A0 = R(s.sel), hh = A0.h / 2, st = cl((Rr - L) / A0.w - 1), h2 = hh * (1 - .14 * st);
      out.push(BOX((L + Rr) / 2, A0.cy, (Rr - L) / 2, h2, h2, 0, 2.6, 1));
    },
    sw(v, el, b, now, out) {
      const on = el.classList.contains('on'), a = el.__a, r = b.h / 2 - 3, xL = b.x + 3 + r, xR = b.x + b.w - 3 - r;
      let lead = on ? xR : xL, tr = lead;
      if (a) { const t = (now - a.t0) / slowK(), f = on ? xL : xR, to = on ? xR : xL; lead = mix(f, to, EMD(cl(t / 230))); tr = mix(f, to, EMD(cl((t - 60) / 260))); }
      const p = cl((Math.min(lead, tr) - xL) / (xR - xL) + (on ? .5 : 0) * 0);
      out.push((on ? p > .35 : p > .65) ? BOX(b.cx, b.cy, b.w / 2, b.h / 2, b.h / 2, 0, 2.4, 1) : RING(b.cx, b.cy, b.w / 2 - .8, b.h / 2 - .8, b.h / 2 - .8, .9, 1));
      out.push(SEG(tr, b.cy, lead, b.cy, r * (1 - .1 * cl(Math.abs(lead - tr) / r)), r, r, 0, 1));
    },
    prog(v, el, b, now, out) {
      const a = el.__a; let p = +(el.dataset.v || .62), wob = 0;
      if (a) { const t = (now - a.t0) / slowK(); const ks = [[0, 0, .38], [520, .38, .62], [1040, .62, 1]]; p = 0;
        for (const [t0, f, to] of ks) if (t >= t0) p = mix(f, to, STD(cl((t - t0) / 420)));
        wob = Math.exp(-((t % 520) / 1000) * 6) * Math.sin((t % 520) / 1000 * 30);
        const lab = el.parentElement.querySelector('.lpv'); if (lab) lab.textContent = Math.round(p * 100) + '%';
      }
      const r = b.h / 2, x = b.x + r + (b.w - 2 * r) * p;
      out.push(RING(b.cx, b.cy, b.w / 2, b.h / 2, r, .7, .9));
      if (p > .01) out.push(SEG(b.x + r, b.cy, x, b.cy, r - .9, r - .9, r - .9, 0, 1), CIR(x, b.cy, r - .2 + .8 * wob, 3));
    },
    dots(v, el, b, now, out) {
      const a = el.__a, t = a ? (now - a.t0) / 1000 / slowK() : 0, go = a && t < 2.6;
      for (let i = 0; i < 3; i++) { const y = go ? -4.5 * Math.max(0, Math.sin(t * Math.PI * 2 * 1.3 - i * .95)) : 0; out.push(CIR(b.x + 6 + i * 12, b.cy + y, 3.6, 6)); }
    },
    link(v, el, b, now, out) {
      const ln = el.querySelector('line'), s = el.getBoundingClientRect(), ox = s.left - v.rc.left, oy = s.top - v.rc.top;
      const x1 = ox + +ln.getAttribute('x1'), y1 = oy + +ln.getAttribute('y1'), x2 = ox + +ln.getAttribute('x2'), y2 = oy + +ln.getAttribute('y2');
      const a = el.__a, t = a ? cl((now - a.t0) / (900 * slowK())) : 1;
      const g = EMD(cl(t / .55)), ex = mix(x1, x2, g), ey = mix(y1, y2, g);
      out.push(...linkParts(x1, y1, x2, y2, t, true));
    },
    star(v, el, b, now, out) {
      const on = el.classList.contains('on'), a = el.__a; let s = on ? 1 : 0, drop = 0;
      if (a) { const t = cl((now - a.t0) / (420 * slowK())); s = on ? EMD(sg(t, .25, 1)) * (1 + .16 * Math.sin(Math.PI * sg(t, .25, 1))) : 1 - EMD(t); drop = on ? Math.sin(Math.PI * cl(t / .6)) : 0; }
      if (s > .02) out.push(STAR(b.cx, b.cy, 8.6 * s, 2.7, 1.1 * s, 3.2 * s + .3, 4));
      if (drop > .02) out.push(CIR(b.cx, b.cy - 2, 5.5 * drop, 5));
    },
  };
  const phoneViews = [];
  document.querySelectorAll('.lqp canvas.lqo').forEach((el) => {
    const host = el.closest('.ph');
    const v = add(el, { host, rip: null,
      act(now) { return !!(this.rip && now - this.rip.t0 < 1300 * slowK()) || [...host.querySelectorAll('[data-lqp]')].some((e) => e.__a && now - e.__a.t0 < 2700 * slowK()); },
      build(now, rc, v) {
        v.rc = rc; const out = [];
        host.querySelectorAll('[data-lqp]').forEach((e) => { const f = PART[e.dataset.lqp]; if (f) f(v, e, rel(e, rc), now, out); });
        let rip = null; if (v.rip) { const age = (now - v.rip.t0) / 1000 / slowK(); if (age < 1.3) rip = [v.rip.x, v.rip.y, age, v.rip.amp]; }
        return { parts: out, rip };
      } });
    phoneViews.push(v);
  });
  const trigger = (v, el, opt, fx, fy) => {
    const now = performance.now(), k = el.dataset.lqp, rc = v.el.getBoundingClientRect(), b = rel(el, rc);
    if (rmOn()) { if (k === 'sw' || k === 'star') el.classList.toggle('on'); if (k === 'seg' && opt != null) setSeg(el, opt, true); v.dirty = true; kick(); return; }
    if (k === 'btn') { el.__a = { t0: now }; v.rip = { x: b.x + b.w * fx, y: b.y + b.h * fy, t0: now, amp: 1.5 }; }
    else if (k === 'seg') { if (opt == null) return; setSeg(el, opt, false); }
    else if (k === 'sw' || k === 'star') { el.classList.toggle('on'); el.__a = { t0: now }; }
    else el.__a = { t0: now };
    v.dirty = true; kick();
  };
  const setSeg = (el, j, instant) => {
    const ops = [...el.children]; const s = el.__s || (el.__s = { sel: Math.max(0, ops.findIndex((o) => o.classList.contains('on'))) });
    if (j === s.sel) return; if (!instant) el.__a = { from: s.sel, to: j, t0: performance.now() }; s.sel = j;
    setTimeout(() => ops.forEach((o, i) => o.classList.toggle('on', i === j)), instant ? 0 : 120 * slowK());
  };
  document.addEventListener('click', (e) => {
    const p = e.target.closest('[data-lqp]'); if (!p) return; const host = p.closest('.lqp'); if (!host) return;
    const v = phoneViews.find((x) => x.host === host); if (!v) return;
    const list = [...host.querySelectorAll('[data-lqp]')], idx = list.indexOf(p);
    let opt = null; if (p.dataset.lqp === 'seg') { const c = e.target.closest('.seg > span'); if (!c) return; opt = [...p.children].indexOf(c); }
    const r = p.getBoundingClientRect(), fx = cl((e.clientX - r.left) / r.width), fy = cl((e.clientY - r.top) / r.height);
    trigger(v, p, opt, fx, fy);
    const pair = host.dataset.pair; if (!pair) return;
    document.querySelectorAll(`.lqp[data-pair="${pair}"]`).forEach((h) => { if (h === host) return; const w = phoneViews.find((x) => x.host === h); const q = h.querySelectorAll('[data-lqp]')[idx]; if (w && q) trigger(w, q, opt, fx, fy); });
  });
  const demo = (pair) => {
    const hosts = [...document.querySelectorAll(`.lqp[data-pair="${pair}"]`)]; if (!hosts.length) return;
    const n = hosts[0].querySelectorAll('[data-lqp]').length;
    for (let i = 0; i < n; i++) setTimeout(() => hosts.forEach((h) => { const v = phoneViews.find((x) => x.host === h), q = h.querySelectorAll('[data-lqp]')[i]; if (!v || !q) return;
      if (q.dataset.lqp === 'seg') { const s = q.__s ? q.__s.sel : [...q.children].findIndex((o) => o.classList.contains('on')); trigger(v, q, s === 0 ? 1 : 0, .5, .5); } else trigger(v, q, null, .5, .5); }), i * 380 * slowK());
  };

  // ═════ 3. 순간 효과 ═════
  const MO = {
    save: { dur: 900, atlas: false, rest: 1, build(t, rc, host) {
      const L = rel(host.querySelector('[data-a=line]'), rc), x = L.x + L.w * .62, out = [SEG(L.x, L.cy, L.x + L.w, L.cy, 2, 2, 2)];
      const f = sg(t, 0, .42), u = sg(t, .42, 1); let rip = null;
      if (t < .42) { const y = mix(-20, L.cy - 8, EMA(f)), len = 6 + 22 * EMA(f); out.push(SEG(x, y - len, x, y, 3.4, 8, 8, 0)); }
      else { const e = EMD(u); if (u < .97) out.push(CIR(x, L.cy, 9 * (1 - e), 9 * (1 - e), 7), CIR(x - L.w * .5 * e, L.cy, 5 * (1 - u), 6 * (1 - u)), CIR(x + L.w * .36 * e, L.cy, 5 * (1 - u), 6 * (1 - u))); rip = [x, L.cy, (t - .42) * .9, 1.2]; }
      host.classList.toggle('done', t > .8); return { parts: out, rip }; } },
    // 6판: 줄 굵기 상한 — 기본 반지름 2.2(굵기 4.4px), 자라는 끝 3.0(1.4배), 맞붙는 순간 smin 2로 부푸는 몫까지 약 1.6배
    solve: { dur: 900, rest: 1, build(t, rc, host) {
      const A = rel(host.querySelector('[data-a=na]'), rc), B = rel(host.querySelector('[data-a=nb]'), rc);
      const ax = A.x + A.w, ay = A.cy, bx = B.x, by = B.cy, mx = (ax + bx) / 2, my = (ay + by) / 2, L0 = 2.2, CAP = 3.0;
      const g = EMD(sg(t, 0, .22)), r = EMD(sg(t, .12, .6)), s = EMD(sg(t, .55, 1)), out = [];
      const f = LKF(), nr = 3.6 + 1.2 * g * (1 - s), tip = mix(L0 + (CAP - L0) * f * Math.sin(Math.PI / 2 * r), L0, s);
      out.push(CIR(ax, ay, nr, 2), CIR(bx, by, nr, 2));
      if (r > 0) { const kk = 2 * Math.min(f, 1.4) * (1 - s); out.push(SEG(ax, ay, mix(ax, mx, r), mix(ay, my, r), L0, tip, tip, kk), SEG(bx, by, mix(bx, mx, r), mix(by, my, r), L0, tip, tip, kk)); }   // 다 붙으면 이음매 부풂(smin)도 0으로
      host.classList.toggle('done', t > .7); return { parts: out, rip: t > .58 && t < .95 ? [mx, my, (t - .58) * .9, .6] : null }; } },
    solve0: { dur: 900, rest: 1, build(t, rc, host) {   // 5판(고치기 전) — 끝 반지름 7.5 + smin 9 + 가운데 방울 9
      const A = rel(host.querySelector('[data-a=na]'), rc), B = rel(host.querySelector('[data-a=nb]'), rc);
      const ax = A.x + A.w, ay = A.cy, bx = B.x, by = B.cy, mx = (ax + bx) / 2, my = (ay + by) / 2, out = [];
      const g = EMD(sg(t, 0, .25)), r = sg(t, .2, .62), s = EMD(sg(t, .58, 1));
      if (t < .62) { const e = EMD(r); out.push(CIR(ax, ay, 4 + 4 * g, 4), CIR(bx, by, 4 + 4 * g, 4));
        if (r > 0) out.push(SEG(ax, ay, mix(ax, mx, e), mix(ay, my, e), 3, 7.5, 7.5, 9), SEG(bx, by, mix(bx, mx, e), mix(by, my, e), 3, 7.5, 7.5, 9)); }
      else { out.push(SEG(ax, ay, bx, by, 2.2, 2.2, 2.2), CIR(ax, ay, 4.4 + 3.6 * (1 - s), 4), CIR(bx, by, 4.4 + 3.6 * (1 - s), 4)); if (s < .97) out.push(CIR(mx, my, 9 * (1 - s), 10 * (1 - s))); }
      host.classList.toggle('done', t > .7); return { parts: out, rip: t > .6 ? [mx, my, (t - .6) * .9, 1] : null }; } },
    link: { dur: 900, rest: 1, build(t, rc, host) { const A = rel(host.querySelector('[data-a=na]'), rc), B = rel(host.querySelector('[data-a=nb]'), rc);
      host.classList.toggle('done', t > .7); return { parts: linkParts(A.x + A.w, A.cy, B.x, B.cy, t, true) }; } },
    link0: { dur: 900, rest: 1, build(t, rc, host) { const A = rel(host.querySelector('[data-a=na]'), rc), B = rel(host.querySelector('[data-a=nb]'), rc);
      host.classList.toggle('done', t > .7); return { parts: linkParts(A.x + A.w, A.cy, B.x, B.cy, t, false) }; } },
    clue: { dur: 700, rest: 1, build(t, rc, host) {
      const B = rel(host.querySelector('[data-a=badge]'), rc), W = rc.width, out = [];
      const k = 1 - Math.exp(-t * 7.5) * Math.cos(t * 6.5), x = mix(W + 12, B.cx, k), vx = Math.abs(Math.exp(-t * 7.5) * 9);
      out.push(SEG(x, B.cy, x + Math.min(34, vx * 4.5), B.cy, 6.2, 2.6, 6.2, 0));
      for (let i = 0; i < 2; i++) { const td = .12 + i * .12, u = sg(t, td, td + .45); if (u > 0 && u < 1) out.push(CIR(mix(W - 10 - i * 30, B.cx + 8, EMD(u)), B.cy, 3.4 * (1 - u), 7)); }
      host.classList.toggle('done', t > .55); return { parts: out }; } },
    vault: { dur: 1100, atlas: true, rest: 0, build(t, rc, host) {
      const W = rc.width, H = rc.height, cx = W / 2, cy = H * .5, sc = H * .62 / 192, u = EMD(sg(t, .22, 1)), dx = W * .3 * u, out = [];
      const pulse = 1 + .03 * Math.sin(Math.PI * sg(t, 0, .22));
      out.push(ATL(cx - dx, cy, sc * pulse, SID.hole, SID.hole, 1, 13 * sc, 0, 1), ATL(cx + dx, cy, sc * pulse, SID.hole, SID.hole, 1, 13 * sc, 0, -1));
      const br = 1 - sg(t, .26, .55); if (br > 0 && t > .22) for (let i = 0; i < 3; i++) { const y = cy + (i - 1) * H * .14, th = (i === 1 ? 6 : 4) * br; out.push(SEG(cx - dx, y, cx + dx, y, th, th, th + .3, 9)); }
      host.classList.toggle('done', t > .5); return { parts: out }; } },
    del: { dur: 800, rest: 1, build(t, rc, host) {
      const R = rel(host.querySelector('[data-a=row]'), rc), out = [];
      const sh = 1 - EMD(sg(t, .08, .55));
      if (sh > .01) out.push(BOX(R.cx, R.cy, R.w / 2 * (.3 + .7 * sh), Math.max(R.h / 2 * sh, 3 * sh), 8 * sh, 0, 6 * sh + .5, 0, 0));
      for (let i = 0; i < 10; i++) { const u = sg(t, .06 + .02 * i, .85 + .01 * i); if (u <= 0 || u >= 1) continue;
        const x0 = R.x + R.w * (.08 + .84 * hs(i)), y0 = R.cy + R.h * .3 * (hs(i + 9) - .5), ang = -Math.PI / 2 + (hs(i + 3) - .5) * 2.2, d = (18 + 34 * hs(i + 5)) * EMD(u);
        out.push(CIR(x0 + Math.cos(ang) * d, y0 + Math.sin(ang) * d, (3 + 4.5 * hs(i + 7)) * Math.pow(1 - u, .8), 8)); }
      host.classList.toggle('gone', t > .02); host.classList.toggle('done', t > .72); return { parts: out.slice(0, 12) }; } },
    splash: { dur: 1600, atlas: true, rest: 1, build(t, rc, host) {
      const W = rc.width, H0 = rc.height, H = Math.min(H0, W * .62), cx = W / 2, cy = H0 * .5, s1 = H * .5 / 192,   // 6판: 세로로 긴 폰 화면에서는 폭 기준(카드 무대는 그대로)
        s2 = Math.min(W * .86 / 768, H * .42 / 192);
      let a = 'blob', b = 'c', m = EMD(sg(t, .05, .45)), sc = s1; if (t > .5) { a = 'c'; b = 'word'; m = EMD(sg(t, .5, .92)); sc = mix(s1, s2, m); }
      const out = [ATL(cx, cy, sc, SID[a], SID[b], m, 13 * sc)], bo = Math.sin(Math.PI * m);
      for (let i = 0; i < 4; i++) { const an = t * 5 + i * 1.57; out.push(CIR(cx + Math.cos(an) * H * .3, cy + Math.sin(an) * H * .16, H * .016 * bo, H * .06)); }
      host.classList.toggle('done', t > .92); return { parts: out }; } },
  };
  // 참고 B — 실에 매달린 단서 카드가 내려와 흔들리다 멈춤(감쇠 진자)
  MO.hang = { dur: 1300, rest: 1, build(t, rc, host) {
    const Cd = host.querySelector('[data-a=hc]'), W = rc.width, ax = W * .5, ay = -8, L0 = 70, top0 = 62;
    const dr = 1 - Math.exp(-t * 6.5) * Math.cos(t * 9), L = mix(-70, L0, dr), phi = t >= 1 ? 0 : .2 * Math.exp(-t * 3.2) * Math.sin(t * 13);
    const px = ax + L * Math.sin(phi), py = ay + L * Math.cos(phi);
    Cd.style.transform = `translate(${(px - ax).toFixed(2)}px,${(py - top0).toFixed(2)}px) rotate(${(-phi).toFixed(4)}rad)`;
    host.classList.toggle('done', t > .62);
    return { parts: py > ay + 2 ? [SEG(ax, ay, px, py, .85, .85, .85), CIR(px, py, 2.8, 2)] : [] }; } };
  // 참고 B — 사건 해결: 금 방울 둘이 합쳐지고, 기운 빛 고리(금 철사)가 퍼지며 금 먼지가 떠오름
  MO.orbit = { dur: 1600, rest: 1, build(t, rc, host) {
    const W = rc.width, H = rc.height, cx = W / 2, cy = H * .47, g = EMD(sg(t, 0, .42)), out = [];
    const x = mix(W * .16, cx, g), r = 10 + 5 * g;
    out.push(CIR(x, cy, r, 16), CIR(W - x, cy, r, 16));
    const e = EMD(sg(t, .36, 1)); if (e > 0) out.push(ELL(cx, cy, mix(14, W * .36, e), mix(4, W * .07, e), 1, -.14, 1));
    host.classList.toggle('done', t > .7);
    return { parts: out, gold: 1, dust: [cx, cy, W * .3, sg(t, .45, .9)], rip: t > .38 && t < .9 ? [cx, cy, (t - .38) * .9, 1] : null }; } };
  const moViews = [];
  document.querySelectorAll('.lqm canvas.lqo, .lqm6 canvas.lqo').forEach((el) => {
    const host = el.closest('.lqm, .lqm6'), id = host.dataset.mo, M = MO[id];
    moViews.push(add(el, { host, atlas: !!M.atlas, id, grp: host.dataset.grp || '', build(now, rc, v) { const t = pr(v, 'm', now, M.rest); const r = M.build(t, rc, host); return Object.assign({ t: 2 + t }, r); } }));
  });
  const playMo = (id, grp = '') => moViews.filter((v) => v.id === id && v.grp === grp).forEach((v) => {
    if (rmOn()) { fade(v.host, () => { v.an.m = { t0: -1e9, dur: 1 }; v.dirty = true; kick(); }); return; }
    v.host.classList.remove('done', 'gone'); play(v, 'm', MO[v.id].dur);
  });

  // ═════ 4. 화면 전환 ═════
  // 6판: 시간은 선형으로 받고 단계마다 따로 곡선을 준다(5판은 시간 전체에 강조 감속을 씌운 뒤 안에서 또 씌워 첫 두세 프레임에 대부분 끝남 → 점멸처럼 보임)
  // steps = 「한 단계씩」에서 멈출 자리와 이름
  const TR = {
    sweep: { fwd: 760, back: 570, steps: [[0, '처음'], [.12, '막이 아래에서 올라옴'], [.5, '화면 가운데 — 위는 앞 화면, 아래는 다음 화면'], [.88, '막이 위로 빠져나감'], [1, '끝']],
      build(t, rc, host) {
      const W = rc.width, H = rc.height, Hb = 16, u = SP(t), lead = H + 8 - u * (H + Hb + 24), tr = lead + Hb, ph = t * 7, amp = 9 * Math.sin(Math.PI * t) + 2;
      const B = host.querySelector('.trB'); clipBelow(B, tr, W, H, amp * .8, .028, ph);
      const out = [BAND(lead, tr, amp, .028, ph, Hb * .62)];
      for (let i = 0; i < 3; i++) { const x = W * (.2 + .3 * i), y = tr + wave(x, amp * .8, .028, ph) + 6 + 8 * Math.sin(t * 9 + i); out.push(CIR(x, y, 3.2 * Math.sin(Math.PI * t), 9)); }
      return { parts: out }; } },
    melt: { fwd: 1000, back: 750, steps: [[0, '처음'], [.15, '녹기 — 카드 테두리부터 은이 차오름'], [.3, '녹기 끝 — 카드가 은 방석'], [.5, '퍼짐 — 가운데가 녹아 뚫리며 커짐'], [.72, '퍼짐 끝 — 은 테 안에 다음 화면'], [.86, '드러남 — 테가 가장자리 밖으로'], [1, '끝']],
      build(t, rc, host) {
      const W = rc.width, H = rc.height, C = rel(host.querySelector('.trA [data-a=card]'), rc);
      const m = EMD(sg(t, 0, .3)), e = SP(sg(t, .26, .74)), hol = EMD(sg(t, .3, .72)), rv = EMD(sg(t, .68, 1));
      const pad = 12 + 26 * rv;   // 드러남: 테가 화면 밖으로 밀려남
      const droop = C.h * .06 * Math.sin(Math.PI * m) * (1 - e);   // 녹을 때 아래로 살짝 처짐
      const x0 = mix(C.x, -pad, e), y0 = mix(C.y, -pad, e), x1 = mix(C.x + C.w, W + pad, e), y1 = mix(C.y + C.h + droop, H + pad, e), rad = mix(14, 34, e);
      const hw0 = (x1 - x0) / 2, hh0 = (y1 - y0) / 2, full = Math.max(2, Math.min(hw0, hh0) - 1);
      // 테 두께: 녹기 = 테두리에서 안으로 차오름(2 → 가득), 퍼짐 = 가운데가 뚫려 가늘어짐(가득 → 7), 드러남 = 7 → 0
      const th = t <= .005 ? 0 : Math.max(0, mix(mix(2, full, m), 7, hol) * (1 - rv));
      const B = host.querySelector('.trB');
      const ins = th + 1;
      B.style.clipPath = hol <= 0 ? 'inset(50% 50% 50% 50%)' : `inset(${(y0 + ins).toFixed(1)}px ${(W - x1 + ins).toFixed(1)}px ${(H - y1 + ins).toFixed(1)}px ${(x0 + ins).toFixed(1)}px round ${Math.max(0, rad - ins).toFixed(1)}px)`;
      B.style.opacity = hol > 0 ? '1' : '0';
      host.querySelector('[data-a=card]').style.visibility = m > .45 ? 'hidden' : '';
      const out = [];
      if (th > .3) { const cxm = (x0 + x1) / 2, cym = (y0 + y1) / 2; out.push(RING(cxm, cym, hw0 - th, hh0 - th, Math.max(0, rad - th), th, Math.max(2, th * .85), 0)); }
      return { parts: out, rip: t > 0 && t < .5 ? [C.cx, C.cy, t * .9, 1.3] : null }; } },
    // 9판(사용자, 2026-12-09): 「은빛 액체가 쓸고 지나가며 화면 전역을 은빛 액체로 뒤덮고, 거기서 한번더 밀려올라가며(혹은 밀려내려가며) 다음 기능이 열리는거지」
    // 세 박자 — ① 쓸고 들어옴 0–.36 · ② 가득 덮고 너울 .36–.5 · ③ 밀려 올라가며 다음 장 .5–1. 거꾸로 재생 = 위에서 밀려 내려와 덮고 → 내려가며 이전 장
    wave: { fwd: 960, back: 700, steps: [[0, '처음'], [.18, '① 물결이 아래에서 쓸고 들어옴'], [.36, '② 화면 가득 덮음'], [.43, '② 덮인 채 너울 — 반사가 흐름'], [.5, '③ 밀려 올라가기 시작'], [.75, '③ 아래에서 다음 장이 드러남'], [1, '끝']],
      build(t, rc, host) {
      const W = rc.width, H = rc.height, a = sg(t, 0, .36), b = sg(t, .5, 1), ph = t * 9;
      const yT = t <= 0 ? H + 60 : H + 16 - SP(a) * (H + 70), yB = H + 60 - SP(b) * (H + 130);
      const amp = 13 * Math.sin(Math.PI * a) * (1 - b) + 13 * Math.sin(Math.PI * b) + 2;
      clipBelow(host.querySelector('.trB'), yB, W, H, amp, .022, ph);
      const sw = Math.sin(Math.PI * sg(t, .3, .62));   // 너울: 가득 덮인 동안 가장 셈
      const out = t <= 0 || yB < -40 ? [] : [BAND(yT, yB, amp, .022, ph, 9)];
      if (b > 0 && b < 1) for (let i = 0; i < 4; i++) { const x = W * (.14 + .24 * i), d = (t * 3 + hs(i)) % 1; out.push(CIR(x, yB + wave(x, amp, .022, ph) + 8 + 34 * d, 3.4 * (1 - d) * Math.sin(Math.PI * b), 7)); }
      return { parts: out, rip: sw > .02 ? [W / 2, H * .45, t * 2.2, 10 + 1.8 * sw] : null }; } },
  };
  // 참고 A — 검은 태양: 가운데 작은 문이 맺히고(바늘이 자람) → 열리며 커짐 → 바늘이 사라짐
  TR.sun = { fwd: 900, back: 650, steps: [[0, '처음'], [.12, '문이 맺힘 — 은 고리 + 바늘'], [.24, '열리기 시작'], [.6, '열리는 중'], [.9, '바늘이 사라짐'], [1, '끝']],
    build(t, rc, host) {
    const W = rc.width, H = rc.height, cx = W / 2, cy = H * .46, f = EMD(sg(t, 0, .24)), o = SP(sg(t, .2, 1)), R = 6 + 16 * f + (Math.hypot(W, H) * .62 - 22) * o;
    const a = Math.min(f, 1 - sg(t, .78, 1));
    host.querySelector('.trB').style.clipPath = `circle(${Math.max(0, (R - 2) * o).toFixed(1)}px at ${cx.toFixed(1)}px ${cy.toFixed(1)}px)`;
    if (a < .01 || t <= 0) return { parts: [] };
    return { parts: [RING(cx, cy, R, R, R, 1.6 * a + .2, 2, 0), RAYS(cx, cy, R + 6, 34 * a + 6, 72, .7 * a + .15, t * .6, 1)] }; } };
  // 9판 — 홈에서 「열기」(사용자, 2026-12-09): 모래시계가 녹아(녹아 다시 굳음의 녹기) → 녹은 은이 화면 전체로 퍼져 가득 덮고 → 너울 → 밀려 올라가며 프로젝트가 열림. 거꾸로 = 위에서 내려와 덮고 → 모여 모래시계로 굳음
  // 9판 보충(사용자, 2026-12-09 — 「녹아서 뭉쳐지는 오브젝트 -> 별도의 오브젝트 생성 후 확장 … 너무 빨리 녹아버려서」): 처음부터 끝까지 한 덩이 액체.
  // 모래시계 물질이 위에서부터 무르게 처지고(유리 굴절은 살아 있음) → 줄기 · 방울이 흘러내려 아래에 고이고 → 웅덩이가 그대로 퍼지며 카메라가 내려다봐 막이 화면을 덮고
  // → 너울 → 막의 끝이 둥글게 말리며 밀려 올라가 프로젝트(개요). 모두 3D 무대 한 셰이더(거리장 하나) — 따로 만든 물체 · 교차 페이드 없음.
  const lowQ = () => !!(CVQ.cur && CVQ.cur.res < .5);   // 연출 품질 「낮음」 = 짧은 대안(물결 세 박자)
  TR.hmopen = { get fwd() { return lowQ() ? TR.wave.fwd : 1800; }, get back() { return lowQ() ? TR.wave.back : 1500; }, ff: .39,
    steps: [[0, '처음 — 홈'], [.12, '① 무르기 시작 — 위가 처짐'], [.24, '① 처진 덩이가 겉을 타고 흘러내림'], [.34, '① 흘러내려 바닥에 고이기 시작'], [.44, '① 한 웅덩이로 모임'], [.56, '② 웅덩이가 퍼짐 — 내려다봄'], [.7, '② 화면을 덮음'], [.76, '② 덮인 채 너울'], [.88, '③ 끝이 말리며 밀려 올라감'], [1, '끝 — 프로젝트 개요']],
    build(t, rc, host) {
      const st = host.querySelector('.trA .lqst'), A = host.querySelector('.trA');
      if (lowQ()) { if (st) delete st.dataset.op; return TR.wave.build(t, rc, host); }
      const W = rc.width, H = rc.height, sm = (x) => x * x * x * (x * (x * 6 - 15) + 10);   // 녹기 = 아주 천천히 시작(smootherstep)
      const m = ((x) => x * x * (3 - 2 * x))(sg(t, 0, .47)), sp = sm(sg(t, .39, .7)), dv = sm(sg(t, .42, .74)), rp = Math.sin(Math.PI * sg(t, .64, .84)), b = sg(t, .78, 1);
      if (A) A.style.setProperty('--uio', (1 - sg(t, .02, .26)).toFixed(3));   // 글자 · 단추는 녹기 시작과 함께 옅어짐
      const yB = H + 60 - SP(b) * (H + 130), amp = 12 * Math.sin(Math.PI * b) + 2, ph = t * 9;
      clipBelow(host.querySelector('.trB'), yB, W, H, amp, .022, ph);
      if (st) { const top = st.getBoundingClientRect().top - rc.top;
        if (t <= 0) delete st.dataset.op; else st.dataset.op = [m, sp, dv, b > 0 ? yB - top : 1e5, amp, ph, rp].map((x) => +x.toFixed(4)).join(',');
        const cv = st.querySelector('canvas:not(.cardcv)'); if (cv && cv.__lq) cv.__lq.dirty = true; }
      return { parts: [] };
    } };
  TR.hmopenS = TR.hmopen;   // 단계별 정지 그림(같은 길, data-trfix로 멈춤)
  // 6판 — 「누른 카드가 녹아 펼쳐짐」 길이 셋
  TR.melt8 = Object.assign({}, TR.melt, { fwd: 800, back: 600 }); TR.melt10 = TR.melt; TR.melt12 = Object.assign({}, TR.melt, { fwd: 1200, back: 900 });
  // 6판 — 은빛 액체 소용돌이: 감김(팔이 돌며 굵어져 화면을 덮음) → 덮인 순간 다음 화면으로 바뀜 → 풀림(같은 방향으로 돌며 가늘어짐)
  const swirl = (o) => ({ fwd: o.dur, back: Math.round(o.dur * .75),
    steps: [[0, '처음'], [.2, '감김 — 팔 다섯이 ' + (o.tap ? '누른 자리' : '가운데') + '에서 돌며 자람'], [.42, o.full ? '거의 덮음' : '둘레가 가장 두꺼움'], [.5, o.full ? '덮인 순간 — 아래 화면이 바뀜' : '가운데 글이 반쯤 바뀜(교차 페이드)'], [.7, '풀림 — 팔이 가늘어짐'], [1, '끝']],
    build(t, rc, host) {
      const W = rc.width, H = rc.height, C = o.tap ? rel(host.querySelector('.trA [data-a=card]'), rc) : null;
      const cx = C ? C.cx : W / 2, cy = C ? C.cy : H * .47, Rm = Math.hypot(Math.max(cx, W - cx), Math.max(cy, H - cy)) + 40;
      const wi = sg(t, 0, .5), un = sg(t, .5, 1), spin = -(o.full ? 2.4 : 1.6) * Math.PI * SP(t);
      const B = host.querySelector('.trB');
      let cover, R, hole = 0;
      if (o.full) {
        cover = t < .5 ? mix(.08, 1.18, SP(wi)) : mix(1.18, 0, SP(un));
        R = t < .5 ? mix(30, Rm, EMD(wi)) : Rm;
        B.style.clipPath = 'none'; B.style.opacity = t >= .5 ? '1' : '0';
      } else {   // 가장자리만: 화면 둘레로만 팔이 돌고, 가운데는 교차 페이드
        cover = .45 + .4 * Math.sin(Math.PI * t); R = Rm; hole = mix(Rm * .98, Math.min(W, H) * .62, Math.sin(Math.PI * t));
        B.style.clipPath = 'none'; B.style.opacity = SP(sg(t, .3, .7)).toFixed(3);
      }
      const on = o.full ? (t > .004 && cover > .02) : Math.sin(Math.PI * t) > .02;
      return { parts: on ? [SWL(cx, cy, R, cover, mix(1.6, 2.6, Math.sin(Math.PI * t)), spin, hole, 36)] : [], rip: C && t < .3 ? [cx, cy, t * .9, 1.4] : null };
    } });
  TR.swA = swirl({ tap: true, full: true, dur: 1100 }); TR.swB = swirl({ tap: false, full: true, dur: 1100 }); TR.swC = swirl({ tap: false, full: false, dur: 900 });
  const clipBelow = (el, y, W, H, amp, fr, ph) => {
    if (y >= H + 30) { el.style.clipPath = 'inset(100% 0 0 0)'; return; } if (y <= -60) { el.style.clipPath = 'none'; return; }
    const pts = []; for (let i = 0; i <= 24; i++) { const x = W * i / 24; pts.push(`${x.toFixed(1)}px ${(y + wave(x, amp, fr, ph)).toFixed(1)}px`); }
    el.style.clipPath = `polygon(${pts.join(',')},${W}px ${H}px,0px ${H}px)`;
  };
  const trViews = [];
  document.querySelectorAll('.lqt canvas.lqo').forEach((el) => {
    const host = el.closest('.lqt'), id = host.dataset.tr, X = TR[id];
    const fx = host.dataset.trfix; trViews.push(add(el, { host, id, freeze: fx != null ? +fx : null, build(now, rc, v) { const a = v.an.m;
      let t = v.freeze != null ? v.freeze : a ? (a.rev ? 1 - cl((now - a.t0) / a.dur) : cl((now - a.t0) / a.dur)) : 0;
      if (a && a.ff && v.freeze == null) { const f = a.ff, dt = now - f.n0, dR = (f.to - f.tv) * a.dur / f.k; t = cl(dt < dR ? f.tv + dt * f.k / a.dur : f.to + (dt - dR) / a.dur); }   // 녹는 동안 누르면 남은 녹기를 3배로 빨리 감기
      v.t = t; return Object.assign({ t: 3 + t }, X.build(t, rc, host)); } }));
    if (X.ff) host.addEventListener('pointerdown', () => { const v = trViews.find((x) => x.host === host), a = v && v.an.m; if (!a || a.rev || a.ff || v.freeze != null) return; const now = performance.now(), tv = v.t || 0; if (tv >= X.ff) return;
      a.ff = { n0: now, tv, to: X.ff, k: 3 }; a.t0 = now + (X.ff - tv) * a.dur / 3 + (1 - X.ff) * a.dur - a.dur + 80; v.dirty = true; });   // +80ms: 끝 프레임(t = 1)을 확실히 그림
  });
  const playTr = (id, back) => trViews.filter((v) => v.id === id).forEach((v) => {
    const X = TR[id]; v.freeze = null; v.stepI = 0; const lab = document.querySelector(`[data-trlab="${id}"]`); if (lab) lab.textContent = '';
    const at = v.t || 0;
    if (back && at < .5) return; if (!back && at > .5) { v.an = {}; v.t = 0; }
    if (rmOn()) { const B = v.host.querySelector('.trB'); fade(v.host, () => { v.an.m = { t0: -1e9, dur: 1, rev: !!back }; v.dirty = true; kick(); }); return; }
    play(v, 'm', back ? X.back : X.fwd, { rev: !!back });
  });
  // 6판 「한 단계씩」: 누를 때마다 다음 단계 자리에서 멈춤(라이트 · 다크 함께)
  const stepTr = (id) => { const X = TR[id], st = X.steps || [[0, ''], [.5, ''], [1, '']]; let lab = '';
    trViews.filter((v) => v.id === id).forEach((v) => { v.an = {}; v.stepI = ((v.stepI ?? 0) + 1) % st.length; v.freeze = st[v.stepI][0]; v.dirty = true; lab = `${v.stepI}/${st.length - 1} · ${Math.round(st[v.stepI][0] * X.fwd)}ms · ${st[v.stepI][1]}`; });
    const el = document.querySelector(`[data-trlab="${id}"]`); if (el) el.textContent = lab; kick(); };

  // ═════ 5. 참고 그림 A · B에서 (사용자 제공, © Elementa) — 기법 · 분위기만 ═════
  const ribEl = document.querySelector('#lqRib canvas');
  const rib = ribEl ? add(ribEl, { kind: 'lq3', stage: true, live: true, cap60: true, gold: 1, bud: 3e5, onEl: ribEl.parentElement,
    build(now, rc, v) {
      const W = rc.width, H = rc.height, t = rmOn() ? 4 : now / 1000, a = v.an.m, k = a ? EMD(cl((now - a.t0) / a.dur)) : 1;
      // 리본 중심선: 무대를 비스듬히 한 바퀴 감는 3D 곡선(z = 깊이, 앞뒤로 지나감)
      const C = (u) => { const s = u * 6.2832 * .9 + .5 + t * .045; return [W * .5 + W * .36 * Math.sin(s), H * .46 + H * .2 * Math.sin(2 * s + .7) + H * .05 * Math.cos(3 * s + t * .4), Math.min(H * .3, W * .16) * Math.cos(s)]; };
      // 너비 방향은 휘는 면에 수직(종이 띠처럼 얇은 축으로 휨) ± 1.05rad 비틀림 — 접힌 자국 없이 매끈하게
      // 회전 최소 틀(평행 이동)로 너비 방향을 이어 가고 ± 1.05rad 비틀림 → 조각마다 자기 틀의 각으로 바꿔 넘김(이음매에서 같은 방향)
      const TW = (u) => 1.05 * Math.sin(u * 6.2832 * 1.5 + t * .55);
      const N = 46, u1 = mix(.05, 1, k), parts = [], P = [];
      for (let i = 0; i <= N; i++) P.push(C(u1 * i / N));
      const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
      const crs = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], nz = (a) => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
      const WD = []; let n = null;
      for (let i = 0; i <= N; i++) {
        const T = nz(sub(P[Math.min(i + 1, N)], P[Math.max(i - 1, 0)]));
        n = n ? nz(sub(n, T.map((x) => x * dot(n, T)))) : nz(crs(crs(T, [0, 0, 1]), T));
        const b2 = crs(T, n), a = TW(u1 * i / N); WD.push([0, 1, 2].map((j) => Math.cos(a) * n[j] + Math.sin(a) * b2[j]));
      }
      for (let i = 1; i <= N; i++) {
        const e = nz(sub(P[i], P[i - 1])), n1 = nz(crs(e, [0, 0, 1])), n2 = crs(e, n1);
        const pa = Math.atan2(dot(WD[i - 1], n2), dot(WD[i - 1], n1)); let pb = Math.atan2(dot(WD[i], n2), dot(WD[i], n1));
        pb += Math.round((pa - pb) / 6.2832) * 6.2832;
        const u = u1 * i / N, tp = Math.min(1, u / .07, (u1 - u + .015) / .08);
        parts.push(RIB(P[i - 1], P[i], pa, pb, H * .032 * (.3 + .7 * tp), 1.3, 0));
      }
      const rd = document.getElementById('lqRibS'); if (rd) rd.textContent = (v.gold ? 'AU' : 'AG') + ' · F0 ' + (v.gold ? '1.00 .77 .33' : '.74 .76 .80') + ' · TWIST ±1.05 · ' + (t * .55 % 6.28).toFixed(2);
      const m = H * .07;   // 띠를 감싸는 상자 — 밖의 광선은 걷지 않음
      return { parts, floor: H * .9, t, gold: v.gold, cam: [.12 * Math.sin(t * .2), .06], zb: H * .55, ir: .8,
        box: [[W * .14 - m, H * .21 - m, -H * .3 - m], [W * .86 + m, H * .71 + m, H * .3 + m]] };
    } }) : null;
  const hgEl = document.querySelector('#lqHg canvas');
  // 모래시계 안 수은: 위(T) · 아래(B) 배치를 원 넷 + 줄기 + 방울 둘로, 뒤집을 땐 아래 배치 → 뒤집힌 위 배치로 섞음
  const TOPL = (f) => { const r = Math.sqrt(f); return [[0, 8 + 26 * r, 22 * r], [0, 6 + 6 * r, 7 * r], [-14 * r, 22 + 30 * r, 15 * r], [14 * r, 22 + 30 * r, 15 * r]]; };
  const POOL = (g) => { const r = Math.sqrt(g); return [[0, -86 + 16 * r, 16 * r], [0, -86 + 24 * r, 9 * r], [-22 * r, -86 + 12 * r, 12 * r], [22 * r, -86 + 12 * r, 12 * r]]; };
  // 모래시계 장면(큰 무대 · 작은 칸이 같이 씀). 속 수은이 광원(참고 B): 빛줄기 · 블룸 · 렌즈 줄기, 둘레에 매달린 실 · 단서 조각
  // 6판 — 기울기(자이로 · 끌기): 중력 각 grav(화면 아래 기준, 오른쪽 +), 앞뒤 pitch. 스프링(강성 60 · 감쇠비 0.7)으로 따라감, 동작 줄이기면 0
  const TILT = { tg: { g: 0, p: 0 }, g: 0, p: 0, vg: 0, vp: 0, last: 0, src: '', drag: null };
  const GMAX = .61, PMAX = .15;   // 중력 ±35° · 앞뒤 ±8.6°
  const tiltStep = (now) => {
    const dt = Math.min(.05, TILT.last ? (now - TILT.last) / 1000 : 0); TILT.last = now; if (!dt) return;
    const k = 60, c = 2 * .7 * Math.sqrt(k);
    for (const a of ['g', 'p']) { const tg = rmOn() ? 0 : TILT.tg[a]; const va = 'v' + a; TILT[va] += (k * (tg - TILT[a]) - c * TILT[va]) * dt; TILT[a] += TILT[va] * dt; }
    if (rmOn()) { TILT.g = TILT.p = TILT.vg = TILT.vp = 0; }
  };
  const hgBuild = (now, rc, v, hud) => {
      const W = rc.width, H = rc.height, Wa = W * (v.aw || 1), off = W * ((v.ax ?? .5) - .5), cx = W / 2 + off, cy = H * .47, Hh = Math.min(H * .34, Wa * .3) * (v.hs || 1), s = Hh / 100,   /* v.aw · v.ax: 펼친 화면 옆 요약 — 모래시계 영역 폭 · 가운데(무대 폭 비율) */   /* v.hs: 펼친 화면 전체 화면은 작게 — 무대가 넓음 */ FLOW = 5200 * slowK(), FLIP = 1000 * slowK();
      const ph = rmOn() ? FLOW * .55 : v.hold != null ? v.hold : (now - v.t0) % (FLOW + FLIP), tt = rmOn() ? 3 : now / 1000;   // v.hold = 홈의 꺼진 모래시계(모래가 멈춤)
      let L, th = 0, f = 1, flow = false;
      if (v.tilt) tiltStep(now);
      const grav = (v.tilt ? TILT.g : 0) + (v.nud || 0), roll = grav * .5, al = grav - roll;   // v.nud = 누르면 살짝 기울었다 돌아옴(홈 보기 반응)   // 유리는 중력의 반만 기울고(매달린 그릇), 속 액체는 남은 각만큼 낮은 쪽으로 쏠림
      const lean = (c, k) => [c[0] + Math.sin(al) * k * Math.sqrt(Math.max(c[2], 0) + 1), c[1], c[2]];
      if (ph < FLOW) { f = 1 - ph / FLOW; flow = f > .01 && f < .99; const T = TOPL(f).map((c) => lean(c, 2.2)), B = POOL(1 - f).map((c) => lean(c, 5)); L = T.map((c, i) => [c, B[i]]).flat(); }
      else { const q = EMD((ph - FLOW) / FLIP); th = Math.PI * q; const B = POOL(1), T = TOPL(1); L = B.map((c, i) => [c[0] * (1 - q) - T[i][0] * q, c[1] * (1 - q) - T[i][1] * q, mix(c[2], T[i][2], q)]); }
      const thR = th + roll;   // 매달린 그릇처럼 아래가 중력 쪽(오른쪽이면 아래가 오른쪽)으로
      const X = (x, y) => [cx + s * (x * Math.cos(thR) - y * Math.sin(thR)), cy - s * (x * Math.sin(thR) + y * Math.cos(thR))];
      const mk = v.ml || 0;   // 녹는 동안 속 액체도 가운데로 모여 줄어듦(한 덩이로 흘러 합쳐짐)
      const parts = mk >= .99 ? [] : L.map(([x, y, r]) => { const [a, b] = X(x, y); return CIR(cx + (a - cx) * (1 - .7 * mk), b + (cy + Hh * .25 - b) * .6 * mk, r * s * (1 - mk), 10 * s); });
      if (flow && mk <= 0) { const top = -86 + 32 * Math.sqrt(1 - f), [a1, b1] = X(0, 5), len = (5 - top) * s, a2 = a1 + Math.sin(grav) * len, b2 = b1 + Math.cos(grav) * len;   // 줄기는 화면의 중력 방향으로 떨어짐
        parts.push(SEG(a1, b1, a2, b2, 1.4 * s, 1.4 * s, 1.4 * s, 4 * s));
        for (let i = 0; i < 2; i++) { const d = (tt * 1.6 + i * .5) % 1; parts.push(CIR(mix(a1, a2, d), mix(b1, b2, d), 2.6 * s, 4 * s)); } }
      // 매달린 실 넷 + 끝의 단서 조각(종이 쪽 둘 · 수정 둘) — 3D 은 철사, 속 빛을 받아 반짝임
      const HANG = [[-.4, .52, -.5, 0], [-.27, .3, .35, 1], [.29, .42, -.3, 1], [.41, .24, .45, 0]];
      HANG.forEach(([ox, ey, oz, kind], i) => {
        const sw = rmOn() ? 0 : Math.sin(tt * .6 + i * 1.9) * 3 * s, x = cx + ox * Wa, Lh = H * ey + 6, z = oz * Hh;
        const ex = x + sw + Math.sin(grav) * Lh, y1 = -6 + Math.cos(grav) * Lh, gx = Math.sin(grav), gy = Math.cos(grav);   // 실은 중력 방향으로 늘어짐
        parts.push(RIB([x, -6, z], [ex, y1, z], 0, 0, .7, .7, 0));
        if (kind === 0) { const r = (rmOn() ? .4 : tt * .5) + i; parts.push(RIB([ex, y1, z], [ex + gx * 16 * s, y1 + gy * 16 * s, z], r, r + .2, 7 * s, .8, 0)); }
        else parts.push(SPH(ex + gx * 4 * s, y1 + gy * 4 * s, z, 3.6 * s, 0));
      });
      if (hud) { const rd = document.getElementById('lqHgS'); if (rd) rd.textContent = (th > 0 ? 'FLIP ' + (th / Math.PI).toFixed(2) : 'FLOW ' + (1 - f).toFixed(2)) + ' · IOR 1.47/1.50/1.535'; }
      if (v.tilt) { const rd = v.onEl.querySelector('.tiltS'); if (rd) rd.textContent = `TILT ${(grav * 57.3).toFixed(1)}° · GLASS ${(roll * 57.3).toFixed(1)}° · ${TILT.src || 'IDLE'}`; }
      const ta = X(0, 30), tb = X(0, -76);
      return { parts: parts.slice(0, 22), t: tt, cam: [.3 * Math.sin(tt * .27) + .08, .06 * Math.sin(tt * .2) + .03 + (v.tilt ? TILT.p : 0)], zb: Hh * 1.45, back: 1,
        glass: [1, thR, Hh, cy - H / 2], orbit: [1, .42, Hh * 1.32, tt * 1.4], dust: [0, 0, Hh * 1.3, 0], ir: .7,   // 9판: 모래시계 = 금 먼지 · 반짝임 없음(사용자 「시계에서는 없애야지」, 2026-12-09)
        light: [1, 1, 1, grav], la: [ta[0], ta[1], th > 0 ? 1 : f, 0], lb: [tb[0], tb[1], th > 0 ? 1 : 1 - f, 0], off };
  };
  const hg = hgEl ? add(hgEl, { kind: 'lq3', stage: true, live: true, cap60: true, bud: 3.6e5, onEl: hgEl.parentElement, t0: performance.now(), build: (now, rc, v) => hgBuild(now, rc, v, true) }) : null;
  const hgmEl = document.querySelector('#lqHgM canvas');
  const hgm = hgmEl ? add(hgmEl, { kind: 'lq3', stage: true, live: true, cap60: true, bud: 1.2e5, onEl: hgmEl.parentElement, t0: performance.now() - 1800, build: (now, rc, v) => hgBuild(now, rc, v, false) }) : null;
  // ═════ 홈 시안 — 가운데 모래시계: host의 data-hue(빛 색, 밝기 1로 맞춘 RGB + 섞는 양) · data-lit(켜짐 0–1)을 home.py가 손가락을 따라 바꿈 ═════
  const hgHome = (now, rc, v) => {
    const h = v.onEl, lit = +(h.dataset.lit ?? 1), hue = (h.dataset.hue || '1,1,1,0').split(',').map(Number);
    const CYC = (5200 + 1000) * slowK();
    if (lit <= .02 && v.hold == null) v.hold = (now - v.t0) % CYC;              // 다 꺼지면 모래가 그 자리에서 멈춤
    if (lit > .02 && v.hold != null) { v.t0 = now - v.hold; v.hold = null; }     // 다시 켜지면 멈춘 자리에서 흐름
    // 녹아 다시 굳음(8판 · 사용자 고름 「3번」): 뒤집기 진행 fl 0–1 = 녹기 0–.3 · 퍼짐 .3–.62 · 굳음 .62–1. 주변 장식(실 · 번짐 · 먼지 · 무대)은 그대로, 빛 고리 · 빛줄기는 녹으며 사라짐
    const fl = +(h.dataset.flip || 0), rmM = rmOn(), sgm = (x, a, b) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); };
    const mlM = rmM ? (fl > .5 ? 1 : 0) : sgm(fl, 0, .42), mlS = rmM ? (fl > .5 ? 1 : 0) : sgm(fl, .42, .68), mlH = rmM ? (fl > .5 ? 1 : 0) : sgm(fl, .68, 1);   // 9판 보충: 녹기를 300 → 420ms로(무르게 시작), 합 1000ms 그대로
    v.ml = h.dataset.op ? Math.min(1, +h.dataset.op.split(',')[0] * 2.4) : fl > 0 ? mlM : 0;   // 열기: 속 모래는 녹기 앞쪽에서 몸에 녹아듦
    // 누르면 살짝 반응(사용자, 2026-12-09 — 뒤집기 대신): 모래시계 보기 = 340ms 동안 살짝 기울었다 돌아오며 속 모래가 출렁임(감쇠 진동 1.5번)
    { const nd = +(h.dataset.nudge || 0), u = nd && !rmM ? (now - nd) / (340 * slowK()) : 1; v.nud = u > 0 && u < 1 ? .2 * Math.sin(Math.PI * 1.5 * u) * Math.pow(1 - u, 1.4) : 0; if (u > 0 && u < 1) v.dirty = true; }
    const st = hgBuild(now, rc, v, false);
    st.light = [lit, lit * (1 - mlM), lit * (1 - mlM), st.light[3]];   // 카드 면 = 빛줄기 · 렌즈 줄기도 없음(사용자 「둘다 빼기」, 2026-12-09) — 빛 고리와 같이 녹기 구간에서 옅어지고 돌아갈 때 다시 굳는 구간에서 나타남. 번짐(x)은 남김 st.la = [st.la[0], st.la[1], st.la[2] * lit, 0]; st.lb = [st.lb[0], st.lb[1], st.lb[2] * lit, 0];
    st.orbit = [st.orbit[0] * (.25 + .75 * lit) * (1 - mlM), st.orbit[1], st.orbit[2], st.orbit[3]];   // 카드 면 = 빛 고리 없음(사용자, 2026-12-09) — 녹기 구간에서 옅어져 사라지고, 돌아갈 때 마지막 구간(다시 굳어 모래시계)에서 나타남. 0이면 셰이더에서 고리를 아예 안 그림 st.dust = [st.dust[0] * lit, st.dust[1], st.dust[2], st.dust[3]]; st.hue = hue;
    if (h.dataset.bgc) { st.bgc = h.dataset.bgc; st.light = st.light.map((x, i) => i < 3 ? x * .75 : x); }   // 밝은 무대(종이빛) — 빛은 조금 낮춤
    // 모래시계 색 네 칸(8판 보충) — 시계(금속) · 유리 · 액체 · 광원. 처음 값은 프로젝트 색에서 자동 배분, 칸마다 직접 고른 색(data-cm/cg/cl/cx)이 있으면 그것
    const ch = chOf(h, hue, lit); st.mt = ch.mt; st.gt = ch.gt; st.lq = ch.lq; st.hue = ch.lt;
    const fo = h.dataset.foc, pu = fo ? .5 + .5 * Math.sin(now / 1000 * Math.PI * 1.6) : 0;   // 고치는 칸을 숨 쉬듯 은은하게 강조(미리보기)
    st.foc = [fo === 'm' ? pu : 0, fo === 'g' ? pu : 0, fo === 'l' ? pu : 0, fo === 'x' ? pu : 0];
    if (fo === 'x') st.light = st.light.map((x, i) => i < 3 ? x * (1 + .35 * pu) : x);
    if (fl > 0) {
      const W = rc.width, Hc = rc.height, nrc = Math.min(W * (v.aw || 1) * 1.55, Hc) * +(h.dataset.cs || .64), tt = now / 1000;
      const wob = rmM ? 0 : (Math.sin(Math.PI * mlS) * .9 + (mlS >= .999 ? (1 - mlH) * (1 - mlH) * Math.cos(mlH * 14) * .7 : 0)) * st.glass[2] * .06;   // 퍼지며 출렁이다 굳으며 잦아듦
      st.U = { uMl: new Float32Array([mlM, mlS, mlH, 1]), uMs: new Float32Array([.268 * nrc, .392 * nrc, wob, tt * 9]) };
      if (fl >= .999 || (rmM && fl > .5)) st.glass = [0, st.glass[1], st.glass[2], st.glass[3]];   // 다 굳으면 모래시계 몸은 없음 — 그 자리에 카드 캔버스
      st.dust = [.6 * mlH * lit, 7, st.glass[2] * 1.3, 0];   // 9판: 현상 액자 = 먼지 일곱 점만 천천히(「광추에선 보이더라도」) — 굳는 구간에서 나타남
      st.la = [st.la[0], st.la[1], st.la[2] * (1 - mlM), 0]; st.lb = [st.lb[0], st.lb[1], st.lb[2] * (1 - mlM), 0];
    }
    if (h.dataset.op) {   // 9판 보충 「열기」 — 한 덩이로 녹아 처지고 · 흘러내려 고이고 · 퍼져 화면을 덮음(liquid3d sdSlump · sdDrips · sdPool). TR.hmopen이 값을 씀
      const [m, sp, dv, cut, amp, ph, rp] = h.dataset.op.split(',').map(Number);
      { const g1 = st.glass[1], n0 = Math.PI * Math.round(g1 / Math.PI); st.glass = [st.glass[0], n0 + (g1 - n0) * (1 - sgm(m, 0, .2)), st.glass[2], st.glass[3]]; }   // 뒤집히는 중에 눌러도 녹기 첫머리에 바로 섬(가까운 쪽으로) — 기운 채 녹지 않게
      v.ml = Math.min(1, m * 2.4); st.U = { uOp: new Float32Array([m, sp, dv, 1]), uOq: new Float32Array([cut, amp, ph, rp]) };
      st.light = [st.light[0] * (1 - m) * (1 - m), st.light[1] * (1 - m), st.light[2] * (1 - m), st.light[3]];   // 빛줄기 · 속 빛은 녹는 만큼 옅어짐(갑자기 꺼지지 않게)
      st.orbit = [st.orbit[0] * (1 - m) * (1 - m), st.orbit[1], st.orbit[2], st.orbit[3]];
      st.la = [st.la[0], st.la[1], st.la[2] * (1 - m), 0]; st.lb = [st.lb[0], st.lb[1], st.lb[2] * (1 - m), 0];
      st.cam = [st.cam[0] * (1 - dv), st.cam[1] * (1 - Math.min(1, m * 3))]; st.zb = 1e5; st.dust = [0, 0, 0, 0];
      st.floor = st.glass[3] + rc.height / 2 + st.glass[2] * .99 + 1.5;   // 받침 면(옅은 바닥 되비침) — 모래시계 밑판 높이, 셰이더가 녹기와 함께 나타나게
    }
    if (v.aw) st.off = rc.width * ((v.ax ?? .5) - .5);
    return st;
  };
  document.querySelectorAll('.hm6 canvas:not(.cardcv)').forEach((el) => { const host = el.parentElement;
    const st0 = host.classList.contains('hmb');   // 몸체 색 비교 칸 — 정지 그림 한 장
    add(el, { kind: 'lq3', stage: true, live: !st0, cap60: true, bud: +(host.dataset.bud || 1.1e5), onEl: host, t0: performance.now() - 2400, tilt: !st0, hs: +(host.dataset.hs || 1),
      aw: host.dataset.aw ? +host.dataset.aw : 0, ax: host.dataset.ax ? +host.dataset.ax : .5, build: hgHome }); });
  // ═════ 홈 유리 카드(8판, 다시) — 맑은 아크릴 두 장(그림 품은 앞판 + 어긋난 뒤판), 지난 안은 card0. 기울기(TILT) · 뒤집기 진행(data-flip) · 그림 교차(data-ta/tb/tm) ═════
  GLX.addKind('card', __CARD__); GLX.addKind('card0', __CARD0__);   // card0 = 이전 안(참고 이미지 전) 비교 한 칸
  __CARDPAINT__
  try { const o = cardPaint(); document.querySelectorAll('canvas.cvthumb').forEach((c) => { const m = o.find((x) => x[0] === c.dataset.tex); if (m) c.getContext('2d').drawImage(m[1], 0, 0, c.width, c.height); }); } catch (e) { console.warn('card paint', e); }
  // 모래시계 색 네 칸 — 자동 배분 규칙(data-cmode): old = 예전(하늘색 고정, 비교용) · ga = 한 계열, 깊이만 다르게(추천) · na = 유리만 색상 비켜 · da = 금속 짙게 · 액체 옅게
  const lum3 = (c) => .299 * c[0] + .587 * c[1] + .114 * c[2];
  const desat3 = (c, k) => { const l = lum3(c); return c.map((x) => l + (x - l) * k); };
  const norm3 = (c) => { const l = Math.max(lum3(c), .05); return c.map((x) => x / l); };
  const rot3 = (c, deg) => { const a = deg * Math.PI / 180, co = Math.cos(a), si = Math.sin(a), k = 1 / Math.sqrt(3), m = (c[0] + c[1] + c[2]) / 3;
    const d = c.map((x) => x - m), cr = [k * (d[2] - d[1]), k * (d[0] - d[2]), k * (d[1] - d[0])]; return d.map((x, i) => m + x * co + cr[i] * si); };
  const hex3 = (x) => [1, 3, 5].map((i) => parseInt(x.slice(i, i + 2), 16) / 255);
  // ② 여러 빛 — 대표색끼리 너무 멀면 당김(사용자 확정, 2026-12-09): 대표색과 색상 차이가 PULL_DEG(90°)를 넘으면 넘은 만큼의 PULL_K(40%)를 대표색 쪽으로 돌림. 채도 낮은 회색 계열(크로마 < .06)은 색상이 불안정해 그대로
  const PULL_DEG = 90, PULL_K = .4;
  const hue3 = (c) => { const x = 2 * c[0] - c[1] - c[2], y = Math.sqrt(3) * (c[1] - c[2]); return [Math.atan2(y, x) * 180 / Math.PI, Math.hypot(x, y) / 2]; };
  const hdif = (a, b) => { let d = a - b; while (d > 180) d -= 360; while (d < -180) d += 360; return d; };
  const pull3 = (p, c) => { const [hp, cp] = hue3(p), [hc] = hue3(c), d = Math.abs(hdif(hp, hc)); if (cp < .06 || d <= PULL_DEG) return p;
    const amt = (d - PULL_DEG) * PULL_K, A = rot3(p, amt), B = rot3(p, -amt); return Math.abs(hdif(hue3(A)[0], hc)) < Math.abs(hdif(hue3(B)[0], hc)) ? A : B; };
  const hueOfHex = (x) => { const c = hex3(x), l = Math.max(lum3(c), .05); return [...c.map((v) => 1 + (v / l - 1) * 1.9), 1]; };   // 빛 · 액체: 밝기 1, 채도 1.9배(HDR 빛이라)
  const tintOfHex = (x, keep) => { const c = hex3(x), l = Math.max(lum3(c), .05); return [...c.map((v) => (1 + (v / l - 1) * keep) * (.55 + .45 * Math.min(1, l * 1.6))), 1]; };   // 금속 · 유리: 곱하는 색, 어두운 색일수록 어둡게
  const blend = (c, k, dk) => [...c.map((x) => (1 + (x - 1) * k) * dk), 1];
  function chOf(h, hue, lit) {
    const md = h.dataset.cmode || 'ga', w = (hue[3] || 0) * Math.max(0, Math.min(1, lit)), c = hue.slice(0, 3);
    if (md === 'old') return { mt: [1, 1, 1, 0], gt: [1, 1, 1, 0], lq: [1, 1, 1, 0], lt: hue };
    // 프리셋(8판 보충, 사용자 「갤럭시의 컬러팔레트처럼」): ga ① 한 빛 · ra ② 여러 빛(사진 대표색 넷 — data-pal = 짙은 선명 · 은은한 · 선명 · 밝은 선명) · na ③ 짙은 유리 · da ④ 짙은 시계. 금속 물들임 75% → 50%(사용자 「더 약하게」)
    const pal = md === 'ra' && h.dataset.pal ? h.dataset.pal.split(',').map((x) => pull3(hex3('#' + x), c)) : null;
    const km = (md === 'da' ? .73 : .5) * w, kg = (md === 'na' ? .85 : .35) * w;
    let mt = blend(norm3(desat3(pal ? pal[0] : c, .8)), km, 1 - (md === 'da' ? .34 : .24) * Math.min(km, 1));
    let gt = blend(norm3(desat3(pal ? pal[1] : md === 'na' ? rot3(c, 28) : c, md === 'na' ? .9 : .55)), kg, 1);
    let lq = md === 'da' ? [...norm3(desat3(c, .45)), hue[3] || 0] : pal ? [...norm3(pal[2]).map((x) => 1 + (x - 1) * 1.9), hue[3] || 0] : [...c, hue[3] || 0];
    let lt = pal ? [...norm3(pal[3]).map((x) => 1 + (x - 1) * 1.9), hue[3] || 0] : hue;
    if (h.dataset.cm) mt = blend(tintOfHex(h.dataset.cm, .9).slice(0, 3), lit, 1); if (h.dataset.cg) gt = blend(tintOfHex(h.dataset.cg, .8).slice(0, 3), .9 * lit, 1);
    if (h.dataset.cl) lq = hueOfHex(h.dataset.cl); if (h.dataset.cx) lt = hueOfHex(h.dataset.cx);
    return { mt, gt, lq, lt };
  }
  const cardB = (now, rc, v) => {
    const h = v.onEl, fl = +(h.dataset.flip || 0), hue = (h.dataset.hue || '1,1,1,0').split(',').map(Number), tt = now / 1000;
    if (v.tilt) tiltStep(now);
    const g = (v.tilt ? TILT.g : 0) + +(h.dataset.tx || 0), p = (v.tilt ? TILT.p : 0) + +(h.dataset.ty || 0), still = rmOn();
    const sgm = (x, a, b) => { const t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t); }, hd = still ? (fl > .5 ? 1 : 0) : sgm(fl, .68, 1), k = hd, yaw = 0;   // 녹아 다시 굳음: 굳는 동안 정면 → 쉬는 자세
    const idle = still ? 0 : 1;
    // 누르면 살짝 반응 — 현상 액자 보기: 320ms 동안 판이 살짝 눌렸다(3.5%) 돌아오며 무지개 띠가 한 번 지나감
    const nd = +(h.dataset.nudge || 0), nu = nd ? (now - nd) / (320 * slowK()) : 1, nk = nu > 0 && nu < 1 ? nu : 0, press = nk ? 1 - .035 * Math.sin(Math.PI * Math.min(1, nk * 1.6)) * (still ? 0 : 1) : 1; if (nk) v.dirty = true;
    const ax = v.aw ? rc.width * ((v.ax ?? .5) - .5) : 0;
    return { parts: [], t: still ? 7 : tt, U: { uShp: new Float32Array([+(h.dataset.shape ?? 0), +(h.dataset.frame || 0), still ? 1 : 0, +(h.dataset.irid ?? 2)]), uFx: new Float32Array([hd, nk ? (still ? 1 : nk) : still ? 1 : cl((fl - .8) / .2), 0, 1]),   /* y: 굳기 끝 무렵 무지개 띠가 한 번 지나감 */ uRot: new Float32Array([yaw + (still ? 0 : g * .55) + idle * .06 * Math.sin(tt * .45), (still ? 0 : p * .9) + idle * .045 * Math.sin(tt * .33 + 1), k, 1]),
      ...(() => { const c = chOf(h, hue, 1); return { uHue: new Float32Array(c.lt), uMt: new Float32Array(c.mt), uGt: new Float32Array(c.gt) }; })(), uBg: GLX.lin(T.night), uOff: ax,
      uImgA: { tex: h.dataset.ta || 'p0' }, uImgB: { tex: h.dataset.tb || 'p0', unit: 3 }, uMix: +(h.dataset.tm || 0),
      uKnd: new Float32Array([+(h.dataset.ka || 0), +(h.dataset.kb || 0), v.aw || 0, +(h.dataset.cs || (v.kind === 'card0' ? .72 : .64)) * press]) } };
  };
  document.querySelectorAll('.hm6 canvas.cardcv').forEach((el) => { const host = el.parentElement;
    add(el, { kind: host.dataset.cardv === '0' ? 'card0' : 'card', stage: true, live: true, cap60: true, bud: +(host.dataset.bud || 1.1e5), onEl: host, tilt: true, aw: host.dataset.aw ? +host.dataset.aw : 0, ax: host.dataset.ax ? +host.dataset.ax : .5, build: cardB }); });
  // ═════ 6판 — 반영안 절의 무대: 모래시계(기울기) · 금 리본 · 펼친 화면 폭 무대 ═════
  document.querySelectorAll('.st6 canvas').forEach((el) => {
    const host = el.parentElement, kind6 = host.dataset.st6;
    if (kind6 === 'hg') add(el, { kind: 'lq3', stage: true, live: true, cap60: true, bud: +(host.dataset.bud || 3.6e5), onEl: host, t0: performance.now() - 2400, tilt: true, build: (now, rc, v) => hgBuild(now, rc, v, false) });
    if (kind6 === 'rib' && rib) add(el, { kind: 'lq3', stage: true, live: true, cap60: true, bud: +(host.dataset.bud || 3e5), gold: 1, onEl: host, build: (now, rc, v) => rib.build(now, rc, v) });
    // 끌어서 기울이기(센서가 없거나 꺼져 있을 때) — 놓으면 스프링으로 돌아옴
    if (kind6 === 'hg') {
      host.addEventListener('pointerdown', (e) => { if (e.target.closest('button')) return; TILT.drag = { x: e.clientX, y: e.clientY, w: host.clientWidth, h: host.clientHeight }; host.setPointerCapture?.(e.pointerId); if (TILT.src !== '센서') TILT.src = '끌기'; });
      host.addEventListener('pointermove', (e) => { const d = TILT.drag; if (!d) return; TILT.tg.g = cl((e.clientX - d.x) / d.w * 2.2, -GMAX, GMAX); TILT.tg.p = cl((e.clientY - d.y) / d.h * .6, -PMAX, PMAX); });
      const up = () => { if (!TILT.drag) return; TILT.drag = null; if (TILT.src !== '센서') { TILT.tg.g = 0; TILT.tg.p = 0; } };
      host.addEventListener('pointerup', up); host.addEventListener('pointercancel', up);
    }
  });
  // 기울기 센서 켜기 — iOS Safari는 사용자가 누를 때 권한을 물어야 함(requestPermission). 2초 안에 값이 안 오면 끌기만
  const onOri = (e) => { if (e.gamma == null) return; TILT.src = '센서'; TILT.tg.g = cl(e.gamma / 57.3, -GMAX, GMAX); TILT.tg.p = cl(((e.beta ?? 45) - 45) / 57.3 * .3, -PMAX, PMAX);
    const st = document.getElementById('tiltSt'); if (st) st.textContent = `센서 켜짐 · 좌우 ${e.gamma.toFixed(0)}° · 앞뒤 ${(e.beta ?? 0).toFixed(0)}°`; };
  const tiltOn = async (b) => {
    const st = document.getElementById('tiltSt'); const say = (t) => { if (st) st.textContent = t; };
    try {
      if (typeof DeviceOrientationEvent !== 'undefined' && typeof DeviceOrientationEvent.requestPermission === 'function') { const r = await DeviceOrientationEvent.requestPermission(); if (r !== 'granted') { say('권한을 받지 못했어요 — 끌어서 기울여 보세요'); return; } }
      if (typeof DeviceOrientationEvent === 'undefined') { say('이 브라우저엔 기울기 센서가 없어요 — 끌어서 기울여 보세요'); return; }
      window.addEventListener('deviceorientation', onOri); say('센서 기다리는 중…'); b.setAttribute('aria-pressed', 'true');
      setTimeout(() => { if (TILT.src !== '센서') say('센서 값이 오지 않아요(데스크톱 · 권한 없는 화면) — 끌어서 기울여 보세요'); }, 2000);
    } catch (err) { say('센서를 켜지 못했어요 — 끌어서 기울여 보세요'); }
  };
  // 품질 단계 바꾸기 — 6판 무대 · 4판 무대(금 리본 · 모래시계) · 밀랍 봉인이 함께 바뀜
  const setQ = (q) => { document.body.dataset.q = q; document.querySelectorAll('[data-lq2^="q:"]').forEach((x) => x.setAttribute('aria-pressed', x.dataset.lq2 === 'q:' + q ? 'true' : 'false'));
    redraw(); window.SEALQ?.redraw(); };
  // 품질 단계마다 한 프레임 비용 — 무대를 그 단계로 21번 그리고(GPU 동기화까지) 가운데값
  const cost6 = (btn) => {
    const keep = document.body.dataset.q, out = {}; const pick = { hg: views.find((v) => v.tilt), rib: views.find((v) => v.onEl?.dataset?.st6 === 'rib'), wide: views.find((v) => v.onEl?.dataset?.st6 === 'hg' && v.onEl.classList.contains('wide6')) };
    for (const q of ['hi', 'mid', 'lo']) { document.body.dataset.q = q; out[q] = {};
      for (const k in pick) { const v = pick[k]; if (!v) continue; const now = performance.now(); render(v, now); GLX.sync(); const ts = [];
        for (let i = 0; i < 21; i++) { const t0 = performance.now(); render(v, now + i * 16); GLX.sync(); ts.push(performance.now() - t0); }
        ts.sort((x, y) => x - y); out[q][k] = { ms: ts[10], px: v.el.width * v.el.height }; }   // 21번 그린 값의 가운데값
      const sq = window.SEALQ?.cost(q, 21); if (sq) out[q].seal = { ms: sq.ms, px: sq.w * sq.h }; }
    if (keep) document.body.dataset.q = keep; else delete document.body.dataset.q; redraw(); window.SEALQ?.redraw();
    document.querySelectorAll('[data-c6]').forEach((el) => { const [q, k] = el.dataset.c6.split(':'); const r = out[q]?.[k]; if (r) el.textContent = `${r.ms.toFixed(1)} ms · ${(r.px / 1e4).toFixed(0)}만 px`; });
    if (btn) btn.textContent = '다시 재기(이 기기)'; window.__cost6 = out; return out;
  };
  const ribGold = (b) => { if (!rib) return; rib.gold = rib.gold ? 0 : 1; b.setAttribute('aria-pressed', rib.gold ? 'true' : 'false'); b.textContent = rib.gold ? '금 → 은' : '은 → 금'; rib.dirty = true; kick(); };

  // ═════ 단추 ═════
  document.addEventListener('click', (e) => {
    const b = e.target.closest('[data-lq2]'); if (!b) return; const [k, a] = b.dataset.lq2.split(':');
    if (k === 'shape') { if (a.includes('>')) { const [f, to] = a.split('>'); morphTo(to, f); } else morphTo(a); }
    if (k === 'seq' && stage) { if (rmOn()) return; stage.seq = 0; stage.seqT0 = performance.now(); kick(); }
    if (k === 'mo') playMo(a);
    if (k === 'tr') playTr(a, false);
    if (k === 'trb') playTr(a, true);
    if (k === 'demo') demo(a);
    if (k === 'rib' && rib) { if (a === 'gold') ribGold(b); else if (!rmOn()) play(rib, 'm', 1800); }
    if (k === 'hg' && hg && !rmOn()) { hg.t0 = performance.now() - 5200 * slowK(); kick(); }
    if (k === 'slow') { const on = b.getAttribute('aria-pressed') !== 'true'; document.querySelectorAll('[data-lq2="slow:1"]').forEach((x) => x.setAttribute('aria-pressed', on ? 'true' : 'false')); }
    if (k === 'step') stepTr(a);
    if (k === 'lk') { document.body.dataset.lk = a; document.querySelectorAll('[data-lq2^="lk:"]').forEach((x) => { const on = x.dataset.lq2 === 'lk:' + a; x.classList.toggle('on', on); x.setAttribute('aria-checked', on ? 'true' : 'false'); });
      ['solve', 'link'].forEach((id) => { playMo(id, '6c'); playMo(id, 'set'); }); playMo('solve', '6'); }
    if (k === 'mo6') playMo(a, '6');
    if (k === 'mo6c') a.split(',').forEach((id) => playMo(id, '6c'));
    if (k === 'q') setQ(a);
    if (k === 'tilt') tiltOn(b);
    if (k === 'cost6') cost6(b);
    if (k === 'cost') cost(b);
  });
  // 비용 재기 — 이 기기에서 한 프레임(그리기 + 읽어 들이기) 평균
  const cost = (btn) => {
    const pick = { stage: stage, phone: phoneViews[0], mo: moViews.find((v) => v.id === 'del'), tr: trViews[0], rib, glass: hg };
    const c = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
    const res = {};
    for (const k in pick) { const v = pick[k]; if (!v) continue; const now = performance.now(); render(v, now); const t0 = performance.now();
      for (let i = 0; i < 6; i++) { render(v, now + i * 16); c.drawImage(v.el, 0, 0, 1, 1); c.getImageData(0, 0, 1, 1); } res[k] = ((performance.now() - t0) / 6).toFixed(1); }
    document.querySelectorAll('[data-cost]').forEach((el) => { const k = el.dataset.cost; if (res[k]) el.textContent = res[k] + ' ms'; });
    if (btn) btn.textContent = '이 기기: 무대 ' + (res.stage || '–') + ' · 금 ' + (res.rib || '–') + ' · 유리 ' + (res.glass || '–') + ' · 폰 ' + (res.phone || '–') + ' · 순간 ' + (res.mo || '–') + ' · 전환 ' + (res.tr || '–') + ' ms';
    return res;
  };
  kick();
  const freeze = (sel, t) => { views.forEach((v) => { if (v.host.matches(sel) || v.el.matches(sel)) { v.freeze = t; v.dirty = true; } }); kick(); };
  return { cost, views, freeze, get atlasMs() { return atlasMs; }, buildAtlas, render };
})();
"""


def js(tok):
    return (LJS.replace("__SHAPES__", json.dumps([[k, n, o] for k, n, o in SHAPES], ensure_ascii=False))
            .replace("__SEQ__", json.dumps(SEQ)).replace("__TOK__", json.dumps(tok))
            .replace("__CARD__", json.dumps(card.SRC)).replace("__CARD0__", json.dumps(card.SRC0)).replace("__CARDPAINT__", card.PAINT))


# ───────── 쓰는 곳 · 길이 · 비용 · 구현 메모 (카드 · 표 · README가 함께 쓰는 목록) ─────────
# 비용 = M1 맥북(크롬, ANGLE Metal)에서 한 프레임 그리기 + 읽어 들이기, DPR 1.5 — 쟤는 법은 페이지 「이 기기에서 비용 재기」
COST = {"stage": "13–51 ms", "phone": "2.3–2.8 ms", "mo": "1.4–2.0 ms", "tr": "1.9–2.6 ms", "rib": "31 ms", "glass": "44 ms (작은 칸 13)"}
ITEMS = [
    ("모양", "모양 모핑 16가지 — 「C」 · Civilight 글자 · 펜촉 불꽃(앱 마크) · 탐정 소품 · ? → ! · ? → 단서 점 · 지문 · 초상", "스플래시 · 사건 해결 그림 · 빈 화면 그림(한 번)",
     "모핑 900ms · 연속 재생은 모양마다 1.6초(모핑 700 + 머묾 900)", "강조 감속", "stage",
     "거리장 아틀라스(반정밀 텍스처)를 `setInputBuffer`로, 두 칸 거리를 섞고 smin 방울. 모양 바꾸기 = 칸 번호 uniform 둘", "모양별 벡터 정지 그림(지금 대체 그림과 같은 SVG) · AnimatedVectorDrawable 경로 모핑"),
    ("부품", "액체 은 버튼 · 이어 쓰기 큰 버튼 · + 단추", "누를 때 — 출렁(눌림 + 물결)", "출렁 600ms 감쇠", "스프링(감쇠 7, 24rad/s)", "phone",
     "부품 사각형 · 상태를 `float[48]` 셋으로(vec4 배열 대신 펼침). 은 테 + 먹 면(반사 4%) 위 글자는 Compose Text", "기존 먹 단추 + 0.97배 눌림"),
    ("부품", "선택 표시 미끄러짐 — 진행 중 · 보관", "세그먼트 · 탭을 바꿀 때", "앞 가장자리 280ms · 뒤 가장자리 70ms 늦게 300ms", "강조 감속(앞뒤 다르게)", "phone",
     "왼쪽 · 오른쪽 가장자리를 Animatable 둘로, 늘어난 만큼 높이 14% 줄임", "기존 선택 면 슬라이드"),
    ("부품", "검색 막대 은 테 — 쓰지 않음", "검색을 시작할 때 — 방울 둘이 테를 돌아 만남", "650ms", "강조 감속", "phone", "테 = |둥근 상자| − 두께, 방울 = 둘레 위 원", "테 색만 바뀜"),
    ("부품", "토글 · 스위치 — 쓰지 않음", "켜고 끌 때 — 손잡이가 늘어나며 옮겨 감", "230ms(뒤 끝 60ms 늦게 260ms)", "강조 감속", "phone", "손잡이 = 두 끝 원의 선분(앞 · 뒤 끝 따로)", "M3 Switch 기본"),
    ("부품", "진행 · 불러오기", "백업 진행 · 불러오는 중", "값 따라가기 420ms씩 · 방울 셋 1.3Hz(불러오는 동안만)", "표준", "phone",
     "채움 = 선분 + 앞 원(출렁), 방울 셋은 smin 6px로 붙었다 떨어짐", "LinearProgressIndicator · 점 셋"),
    ("부품", "노드 연결선 수은 줄기", "추리 보드에서 단서를 이을 때", "자라기 500ms + 구슬 흐름 400ms", "강조 감속", "phone", "선분 + 끝 원 + 흐르는 구슬(smin 5px)", "기존 선 그리기(M4)"),
    ("부품", "즐겨찾기 별", "즐겨찾기에 넣을 때 — 방울이 별로 맺힘", "420ms", "강조 감속 + 16% 넘침", "phone", "별 거리 함수(IQ sdStar, n=5) + 방울 원", "기존 별 채움"),
    ("순간", "저장 — 방울 하나가 떨어져 맺힘", "원고를 저장한 순간", "900ms (CvMotion.Moment)", "떨어짐 강조 가속 → 퍼짐 강조 감속", "mo", "선 위 낙하 캡슐 → 원 + 양쪽 구슬, 물결 uniform", "기존 M7 · 「저장됨」 글자"),
    ("순간", "사건 해결 · 연결 성공 — 두 방울이 합쳐짐", "마지막 빈 자리를 채움 · 단서 연결 성공", "900ms", "강조 감속", "mo", "두 선분이 가운데로 자라 smin 8px로 붙음", "선 그리기 + 「연결됨」"),
    ("순간", "새 단서 도착", "조사 수첩에 새 단서가 들어올 때", "700ms", "넘침 뒤 안착(감쇠 6.5)", "mo", "꼬리가 늘어나는 캡슐 + 흡수되는 작은 방울", "새 단서 별 표식"),
    ("순간", "기밀 서고 열기", "잠금을 풀었을 때", "1100ms", "강조 감속", "mo", "열쇠 구멍 봉인 모양을 반쪽씩 잘라 밀고, 가운데 수은 줄 셋이 늘어나다 끊김", "밀랍 봉인 풀기 또는 페이드"),
    ("순간", "삭제 — 흩어져 증발", "목록에서 지울 때(드물게)", "800ms", "강조 감속", "mo", "줄 → 은 상자 → 방울 10개가 위로 흩어지며 작아짐", "줄 접힘 200ms"),
    ("순간", "스플래시", "앱 첫 실행", "1600ms + 서재로 교차 페이드", "강조 감속", "mo", "물방울 → 「C」 → Civilight 글자(아틀라스)", "끝 프레임 정지 그림"),
    ("전환", "수은 막이 쓸고 지나감", "같은 높이 화면끼리(서재 → 조사 수첩)", "앞 760ms · 뒤 570ms(6판, 5판 500 · 400)", "가운데가 보이는 표준 곡선", "tr", "물결 띠 + 매달린 방울, 다음 화면은 같은 물결로 잘라 보임(clipPath)", "공유 축 전환(M3)"),
    ("전환", "누른 카드가 녹아 펼쳐짐 — 쓰지 않음", "카드 → 상세(서재 → 개요)", "앞 1000ms · 뒤 750ms(6판 — 녹기 → 퍼짐 → 드러남, 5판 500 · 400)", "단계마다 강조 감속", "tr", "둥근 상자가 화면 크기로, 은 테 6px 안쪽에 다음 화면", "Material container transform"),
    ("전환", "장 넘기기 — 쓸고 들어와 가득 덮고 밀려 올라감(9판 세 박자)", "원고에서 다음 장으로", "앞 960ms · 뒤 700ms(9판, 6판 820 · 600)", "가운데가 보이는 표준 곡선", "tr", "얇은 물결 띠 + 떨어지는 방울, 경계 아래가 다음 장", "공유 축 Y"),
    ("참고 A", "금 액체 리본 — 녹은 금 띠가 비틀리며 휘감음", "스플래시 · 사건 해결 그림 · 표지(한 번)", "감기 1800ms · 머무는 동안 천천히 흐름", "강조 감속", "rib",
     "3D 띠 조각 46개(평행 이동 틀 + 축 둘레 비틀림, 끝을 평평하게 잘라 이음)를 레이마칭. 금 반사율 F0(1.00, .77, .33) + 따뜻한 소프트박스 · 호박색 테두리 빛", "금빛 정지 그림(사전 렌더 WebP)"),
    ("참고 B", "유리 속 액체 — 속에서 빛이 쏟아지는 수정 모래시계 + 빛 고리 · 금 먼지 · 매달린 실", "기다림 · 불러오기 · 마감 시간", "흐름 5.2초 + 뒤집기 1000ms 반복 · 고리 한 바퀴 4.5초 · 빛줄기는 늘 천천히 흔들림(동작 줄이기면 멈춤)", "뒤집기 강조 감속",
     "glass", "육각 단면 회전체 유리 껍질(굴절 1.5 · 세 파장 1.47/1.50/1.535 분산 · 안쪽 반사 · 두께 따라 흡수) 속 빛나는 액체(HDR 자체 발광, 목이 가장 밝음). 빛 = 한 패스 해석식: 점광 매질 산란 적분(블룸) + 화면 공간 방사형 빛줄기(각도 잡음 둘 · 길이 잡음) + 가로 렌즈 줄기 + 판 꼭짓점 별 글린트. 실 · 조각 · 고리 · 먼지가 그 빛을 받음. 픽셀 예산으로 해상도를 줄여 그림", "정지 그림 + 기존 진행 표시"),
    ("참고 B", "매달린 단서 — 실에 매달린 카드가 내려옴", "새 단서 도착(조사 수첩)", "1300ms", "넘침 뒤 감쇠 진자(감쇠 3.2, 13rad/s)", "mo",
     "실 = 둥근 은 철사(선분 부풀림) + 매듭 구슬, 카드는 Compose graphicsLayer(translation · rotationZ)", "카드가 위치만 내려옴 300ms"),
    ("참고 B", "사건 해결 — 금 방울 둘이 합쳐지고 빛 고리 · 금 먼지", "사건 해결(마지막 빈 자리를 채움)", "1600ms", "강조 감속", "mo",
     "금 반사율 + 기운 타원 철사(앞 반만 물체 위로) + 환경을 비추는 금 구슬 22개", "선 그리기 + 「사건 해결」"),
    ("참고 A", "검은 태양 — 둥근 문이 열리고 가는 바늘이 방사", "장 넘기기 · 기밀 서고 열기", "앞 900ms · 뒤 650ms(6판, 5판 700 · 500)", "강조", "tr",
     "원 clipPath + 은 고리 + 은 바늘 72개(극좌표 반복 거리 함수 하나)", "원형 드러냄(circular reveal) 300ms"),
]


def items_md():
    rows = ["| 묶음 | 안 | 쓰는 순간 | 길이 | 곡선 | 비용(M1) | AGSL · Compose | 낮은 API | 영감 · 출처 |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for g, n, mo, ln, cv, ck, memo, fb in ITEMS:
        rows.append(f"| {g} | {n} | {mo} | {ln} | {cv} | {COST[ck]} | {memo} | {fb} | {credits.insp(n)} |")
    return "\n".join(rows)


def items_html():
    tr = "".join(f'<tr><td>{g}</td><td><b>{_h.escape(n)}</b></td><td>{_h.escape(mo)}</td><td>{_h.escape(ln)}</td><td>{_h.escape(cv)}</td>'
                 f'<td class="n" data-cost="{ck}">{COST[ck]}</td><td>{_h.escape(memo).replace("`", "")}</td><td>{_h.escape(fb)}</td><td>{_h.escape(credits.insp(n))}</td></tr>' for g, n, mo, ln, cv, ck, memo, fb in ITEMS)
    return ('<div class="scroll" style="margin-top:12px"><table class="mt" style="min-width:1300px"><thead><tr><th>묶음</th><th>안</th><th>쓰는 순간</th><th>길이</th><th>곡선</th>'
            f'<th>비용 · 한 프레임</th><th>AGSL(RuntimeShader, API 33+) · Compose</th><th>낮은 API 대체</th><th>영감 · 출처</th></tr></thead><tbody>{tr}</tbody></table></div>')


# ───────── 화면 HTML ─────────
def _pair(html, pair, theme):
    return html.replace('<div class="ph ', f'<div data-pair="{pair}" class="ph ', 1)


def scr_lib():
    from screens import cover, PROJ
    hero = (f'<div class="hero">{cover(PROJ[0], 70, 94)}<div class="hx"><small class="sub">이어 쓰기</small>'
            f'<b class="serif" style="font-size:18px">{PROJ[0][0]}</b><span class="meta">{PROJ[0][1]} · {PROJ[0][2]}</span>'
            f'<span class="btn ink" data-lqp="btn" data-bev="5">{ic("pen", 16)}이어 쓰기</span></div></div>')
    shelf = "".join(f'<div class="shelfi">{cover(x, 62, 80)}<small class="meta">{x[2]}</small></div>' for x in PROJ[1:3])
    favs = "".join(f'<div class="lr"><span class="lic">{ic(i, 16)}</span><span>{t}</span><small>{s}</small><span class="lstar{" on" if on else ""}" data-lqp="star">{ic("star", 16)}</span></div>'
                   for i, t, s, on in (("person", "하늬", "인물", True), ("hour", "안개해의 밤", "사건", False)))
    return (top("서재", right=("search",), rule=True, serif=True, size=20) + '<div class="pad">'
            + f'<div class="srch" data-lqp="ring" style="height:38px">{ic("search", 16)}<span>서재에서 찾기 · 이름 · 본문</span></div>' + hero
            + sec_head("진행 중 사건", '<span class="seg" data-lqp="seg"><span class="on">진행 중</span><span>보관</span></span>') + f'<div class="shelf">{shelf}</div>'
            + sec_head("즐겨찾기") + f'<div class="rowl">{favs}</div></div>'
            + f'<span class="fab" data-lqp="btn" data-rad="16" data-bev="4.5">{ic("plus", 22, 2)}</span>')


def scr_board():
    from screens import board_core
    tb = ('<div class="btools">' + "".join(f'<span class="ib">{ic(i, 18)}</span>' for i in ("undo", "search"))
          + '<span class="ldw"><span class="ldots" data-lqp="dots"><i></i><i></i><i></i></span><small>불러오는 중</small></span></div>')
    bd = board_core(468).replace('<svg class="edge', '<svg data-lqp="link" class="edge')
    return top("추리 보드", sub="유리등 항로", right=("more",)) + tb + bd


def scr_set():
    sw = "".join(f'<div class="lr"><span class="lic">{ic(i, 16)}</span><span>{t}</span><small>{s}</small><span class="lsw{" on" if on else ""}" data-lqp="sw" role="switch" aria-checked="{"true" if on else "false"}"><i></i></span></div>'
                 for i, t, s, on in (("lock", "기밀 서고 잠금", "", True), ("finger", "지문 · 얼굴로 풀기", "", True), ("motion", "동작 줄이기", "", False)))
    return (top("앱 설정", left="back", rule=True, serif=True) + '<div class="pad">' + sec_head("기밀 서고") + f'<div class="rowl">{sw}</div>'
            + sec_head("백업") + '<div class="lpg"><div class="lpt"><span>원고 백업 중</span><b class="lpv">62%</b></div>'
            '<span class="lprog" data-lqp="prog" data-v=".62"><i style="width:62%"></i></span><small class="meta">유리등 항로 · 3장까지</small></div>'
            f'<span class="btn ink" data-lqp="btn" data-bev="4.2" style="margin-top:6px">{ic("folder", 16)}지금 백업</span></div>')


SCREENS = [("lib", "서재", scr_lib, "검색 막대 은 테 · 이어 쓰기 큰 버튼 · 선택 표시(진행 중 · 보관) · 즐겨찾기 별 · + 단추", "검색 막대 · 이어 쓰기 · 「보관」 · 별을 눌러 보세요."),
           ("bd", "추리 보드", scr_board, "노드 연결선 수은 줄기(끝 원 + 흐르는 구슬) · 불러오기 방울 셋", "「모두 움직여 보기」로 선이 다시 자라고 구슬이 흐릅니다."),
           ("st", "앱 설정", scr_set, "토글 · 스위치 셋 · 진행 막대(백업) · 액체 은 버튼", "스위치 · 진행 막대 · 「지금 백업」을 눌러 보세요.")]


def _pl(pairs):
    return '<p class="insp"><b>영감 · 출처</b> ' + " / ".join(f"{_h.escape(n)} — {_h.escape(credits.insp(k))}" for n, k in pairs) + "</p>"


PARTS_INSP = {
    "lib": _pl([("검색 막대", "검색 막대"), ("버튼 · + 단추", "액체 은 버튼"), ("선택 표시", "선택 표시"), ("별", "즐겨찾기 별")]),
    "bd": _pl([("연결선", "노드 연결선"), ("불러오기 방울", "진행")]),
    "st": _pl([("토글", "토글"), ("진행 막대", "진행"), ("버튼", "액체 은 버튼")]),
}


def parts_html():
    out = []
    for pid, name, fn, what, how in SCREENS:
        phs = "".join(f'<figure style="margin:0">{_pair(phone(fn() + "<canvas class=\'lqo\' aria-hidden=\'true\'></canvas>", f"{th} lqp"), pid, th)}<figcaption class="note" style="margin:6px 0 0">{lab}</figcaption></figure>'
                      for th, lab in (("lt", "라이트"), ("dk", "다크")))
        out.append(f'<div class="lqscr"><h3 class="serif" style="font-size:19px;margin:22px 0 4px">{name}</h3><p class="note" style="margin:0 0 8px">{what}. {how}</p>' + PARTS_INSP[pid] +
                   f'<div class="btns" style="margin:0 0 10px"><button type="button" class="play main" data-lq2="demo:{pid}">{ic("motion", 14)}모두 움직여 보기</button></div>'
                   f'<div class="lqphr">{phs}</div></div>')
    return "".join(out)


MOMENTS = [
    ("save", "저장 — 방울 하나가 떨어져 맺힘",
     '<div class="mfr"><small class="meta">원고 · 유리등 항로</small><b class="serif mt">3장 · 첫 번째 등</b><span class="mline" data-a="line"></span><span class="mst">저장됨</span></div>'),
    ("solve", "사건 해결 · 연결 성공 — 두 방울이 합쳐짐",
     '<div class="mfr"><small class="meta">추리 보드</small><div class="nc" data-a="na" style="left:14px;top:62px;width:84px"><small>인물</small><b>무진</b></div>'
     '<div class="nc" data-a="nb" style="right:14px;top:62px;width:84px"><small>인물</small><b>하늬</b></div><span class="mst" style="top:132px">연결됨 · 스승</span></div>'),
    ("clue", "새 단서 도착",
     '<div class="mfr"><small class="meta">조사 수첩</small><div class="mrow"><b>등대선의 두 번째 렌즈</b><span class="mbadge" data-a="badge"></span><span class="mst">새 단서</span></div>'
     '<div class="mrow dim"><b>등대선 실제 구조</b></div><div class="mrow dim"><b>안개해 지도</b></div></div>'),
    ("vault", "기밀 서고 열기",
     '<div class="mfr"><small class="meta">기밀 서고</small><div class="mopen"><div class="mrow"><b>하늬의 진짜 출신</b></div><div class="mrow"><b>여름별 설계도 원본</b></div></div><span class="mst" style="top:150px">열림</span></div>'),
    ("del", "삭제 — 흩어져 증발",
     '<div class="mfr"><small class="meta">조사 수첩 · 지우기</small><div class="mrow"><b>안개해 지도</b></div><div class="mrow mdel" data-a="row"><b>버린 추측 — 여울은 등지기</b></div><div class="mrow mup"><b>등대선 실제 구조</b></div></div>'),
    ("splash", "스플래시", '<div class="mfr"></div>'),
]


def moments_html(lst=None):
    out = []
    for mid, name, frag in (lst or MOMENTS):
        it = next((x for x in ITEMS if x[1] == name), None) or next(x for x in ITEMS if x[1].startswith(name.split(" — ")[0]))
        cards = "".join(f'<div class="lqm {th}" data-mo="{mid}">{frag}<canvas class="lqo" aria-hidden="true"></canvas></div>' for th in ("lt", "dk"))
        out.append(f'<article class="lqmw"><b class="serif" style="font-size:16px">{name}</b><small class="note" style="display:block;margin:2px 0 8px">{it[2]} · {it[3]}</small>'
                   f'<div class="lqmr">{cards}</div>{credits.line(it[1])}<div class="btns" style="margin-top:8px"><button type="button" class="play main" data-lq2="mo:{mid}">{ic("motion", 14)}재생</button></div></article>')
    return f'<div class="lqmg">{"".join(out)}</div>'


TRANS = [("sweep", "수은 막이 쓸고 지나감", "lib_ga", "nt_ga"), ("melt", "누른 카드가 녹아 펼쳐짐", "lib_ga", "ov_ga"), ("wave", "장 넘기기 — 액체 경계가 물결치며 올라감", "ed_ga", "ed4")]


def trans_html(lst=None):
    import screens
    def scr(n):
        if n == "ed4":
            return screens.ed_ga().replace('<span class="chn">3장</span><b class="serif">첫 번째 등</b>', '<span class="chn">4장</span><b class="serif">두 번째 등</b>').replace("3장 · 첫 번째 등", "4장 · 두 번째 등")
        s = getattr(screens, n)()
        return s.replace('<div class="hero">', '<div class="hero" data-a="card">', 1) if n == "lib_ga" else s
    out = []
    for tid, name, a, b in (lst or TRANS):
        it = next((x for x in ITEMS if x[1] == name), None) or next(x for x in ITEMS if x[1].startswith(name.split(" — ")[0]))
        inner = f'<div class="trL trA">{scr(a)}</div><div class="trL trB">{scr(b)}</div><canvas class="lqo" aria-hidden="true"></canvas>'
        phs = "".join(f'<figure style="margin:0">' + phone(inner, f"{th} lqt tr-{tid}").replace('<div class="ph ', f'<div data-tr="{tid}" class="ph ', 1)
                      + f'<figcaption class="note" style="margin:6px 0 0">{lab}</figcaption></figure>' for th, lab in (("lt", "라이트"), ("dk", "다크")))
        out.append(f'<div class="lqscr"><h3 class="serif" style="font-size:19px;margin:22px 0 4px">{name}</h3><p class="note" style="margin:0 0 8px">{it[2]} · {it[3]} · {it[4]}</p>'
                   f'<div class="btns" style="margin:0 0 10px"><button type="button" class="play main" data-lq2="tr:{tid}">{ic("motion", 14)}앞으로</button>'
                   f'<button type="button" class="play" data-lq2="trb:{tid}">{ic("back", 14)}뒤로(거꾸로)</button></div><div class="lqphr">{phs}</div>{credits.line(it[1])}</div>')
    return "".join(out)


def shapes_html():
    hud = ('<div class="hud" aria-hidden="true"><span class="c c1"></span><span class="c c2"></span><span class="c c3"></span><span class="c c4"></span>'
           '<span class="t tl"><b>CIVILIGHT</b> / LS-16<br>LIQUID SILVER · SHAPES</span><span class="t tr" id="lqShapeS">물방울 → 「C」</span>'
           '<span class="t bl">SDF ATLAS 768×960 · R16F<br>SMIN 2ND-ORDER · INFLATE</span><span class="t br">모양 16 · 소리 없음</span></div>')
    stage = (f'<div class="lqst" id="lqShape"><div class="lqfb">{shape_svg("c", 150, "st")}</div>'
             '<canvas role="img" aria-label="깊은 검정 위 액체 은이 여러 모양으로 맺히고 녹는 모핑"></canvas>' + hud + '</div>')
    chips = "".join(f'<button type="button" class="play" data-lq2="shape:{k}">{n}</button>' for k, n, _ in SHAPES)
    btn = (f'<div class="btns" style="margin:10px 0 0"><button type="button" class="play main" data-lq2="seq:1">{ic("motion", 14)}연속 재생 (16가지)</button>'
           '<button type="button" class="play main" data-lq2="shape:q>ex">? → ! (추리 → 해결)</button><button type="button" class="play main" data-lq2="shape:q>dots">? → 단서 점</button></div>'
           f'<div class="chipg">{chips}</div>')
    gal = "".join(f'<button type="button" class="lqgi" data-lq2="shape:{k}" aria-label="{_h.escape(n)}로 모핑"><span class="lqgc"><span class="lqfb">{shape_svg(k, 64, "g")}</span>'
                  f'<canvas data-lqg="{k}" aria-hidden="true"></canvas></span><small>{_h.escape(n)}</small></button>' for k, n, _ in SHAPES)
    return stage + btn + f'<div class="lqgal">{gal}</div>' + credits.line("모양 모핑")


REF_MO = [
    ("hang", "매달린 단서 — 실에 매달린 카드가 내려옴",
     '<div class="mfr"><small class="meta">조사 수첩</small><div class="hcard" data-a="hc"><small>새 단서</small><b class="serif">등대선의 두 번째 렌즈</b></div><span class="mst" style="top:158px">수첩에 들어옴</span></div>'),
    ("orbit", "사건 해결 — 금 방울 둘이 합쳐지고 빛 고리 · 금 먼지",
     '<div class="mfr"><small class="meta">추리 보드 · 마지막 빈 자리</small><span class="mst" style="top:158px;left:50%;transform:translateX(-50%)">사건 해결</span></div>'),
]
REF_TR = [("sun", "검은 태양 — 둥근 문이 열리고 가는 바늘이 방사", "ed_ga", "ed4")]


def ref_html():
    def hud(code, sub, rid, cap):
        return ('<div class="hud" aria-hidden="true"><span class="c c1"></span><span class="c c2"></span><span class="c c3"></span><span class="c c4"></span>'
                f'<span class="t tl"><b>CIVILIGHT</b> / {code}<br>{sub}</span><span class="t tr" id="{rid}"></span><span class="t br">{cap}</span></div>')
    fb_rib = ('<svg viewBox="0 0 400 160" width="70%" aria-hidden="true"><defs><linearGradient id="lqAu" x1="0" x2="1"><stop offset="0" stop-color="#5a3a10"/>'
              '<stop offset=".45" stop-color="#f3d27a"/><stop offset=".6" stop-color="#8a5a18"/><stop offset="1" stop-color="#e8bf62"/></linearGradient></defs>'
              '<path d="M20 110 C120 10 220 150 300 60 S390 40 380 90" fill="none" stroke="url(#lqAu)" stroke-width="9" stroke-linecap="round"/></svg>')
    fb_hg = ('<svg viewBox="-60 -100 120 200" height="70%" aria-hidden="true"><path d="M-50-90H50L45-56 5-6V6L45 56 50 90H-50L-45 56-5 6V-6L-45-56Z" fill="none" stroke="currentColor" stroke-width="1.4" opacity=".7"/></svg>')
    rib = (f'<div class="lqst" id="lqRib"><div class="lqfb">{fb_rib}</div><canvas role="img" aria-label="깊은 먹 바탕 위를 녹은 금 띠가 비틀리며 앞뒤로 휘감는 3D 렌더"></canvas>'
           + hud("AU-1", "MOLTEN GOLD · RIBBON", "lqRibS", "참고 A · 소리 없음") + '</div>'
           '<div class="btns" style="margin:10px 0 0"><button type="button" class="play main" data-lq2="rib:wrap">다시 감기</button>'
           '<button type="button" class="play" data-lq2="rib:gold" aria-pressed="true">금 → 은</button></div>')
    hg = (f'<div class="lqst" id="lqHg"><div class="lqfb" style="color:var(--hud,currentColor)">{fb_hg}</div><canvas role="img" aria-label="각진 수정 모래시계 속 수은이 흘러내리고 뒤집히며, 둘레를 빛 고리와 금 먼지가 도는 3D 렌더"></canvas>'
          + hud("GL-1", "CRYSTAL · IOR 1.50 · DISPERSION", "lqHgS", "참고 B · 소리 없음") + '</div>'
          '<div class="btns" style="margin:10px 0 0"><button type="button" class="play main" data-lq2="hg:flip">지금 뒤집기</button></div>'
          f'<div class="lqmini-row"><div class="lqst lqmini" id="lqHgM"><div class="lqfb" style="color:var(--hud,currentColor)">{fb_hg}</div><canvas role="img" aria-label="작은 칸의 모래시계 — 속 빛이 사방으로 퍼짐"></canvas></div>'
          '<p class="note" style="margin:0">작은 칸(불러오기 · 기다림, 높이 190px) — 빛줄기(9판: 렌즈 줄기 · 별 글린트 · 금 먼지는 뺌)는 화면 크기에 맞춰 함께 줄어들어 작게 써도 읽힙니다.</p></div>')
    return (f'<h4 class="serif" style="font-size:17px;margin:16px 0 4px">금 액체 리본</h4><p class="note" style="margin:0 0 8px">{_it("금 액체 리본")}</p>{rib}{credits.line("금 액체 리본")}'
            f'<h4 class="serif" style="font-size:17px;margin:22px 0 4px">유리 속 액체 — 속에서 빛이 쏟아지는 수정 모래시계 + 빛 고리 · 금 먼지 · 매달린 실</h4><p class="note" style="margin:0 0 8px">{_it("유리 속 액체")}</p>{hg}{credits.line("유리 속 액체")}'
            f'<div style="margin-top:22px">{moments_html(REF_MO)}</div>{trans_html(REF_TR)}')


def _it(prefix):
    it = next(x for x in ITEMS if x[1].startswith(prefix))
    return f"{it[2]} · {it[3]}"


def section(medal):
    return f"""<section class="blk" id="liquid2"><div class="rxh"><h2 class="sh2">액체 은 — 모양 · 부품 · 순간 · 전환</h2><span class="rx">(규칙 예외)</span></div><div class="sh2cap"><i></i>{medal(11)}</div>
<p class="rxwhy">걸리는 규칙: 0절 1(금속 광택 · 반사) · 3(발광) · 9(큰 움직임), 무지개 박막 반사는 팔레트 밖. 위 「액체 은 모핑」과 같은 질감을 2D 거리장 위 부풀린 높이장으로 그려 가볍게 만들고, 쓰는 곳을 넷으로 넓혔습니다 — 다양한 모양 · 앱 화면 부품 · 순간 효과 · 화면 전환. 소리 없음.</p>
{HXB}
<div class="btns" style="margin:0 0 6px"><button type="button" class="play" id="lqSlow" data-lq2="slow:1" aria-pressed="false">3배 천천히</button><button type="button" class="play" data-lq2="cost:1">이 기기에서 비용 재기</button></div>
<h3 class="serif" style="font-size:20px;margin:18px 0 6px">1. 다양한 모양 · 형상</h3>
<p class="note">모양마다 캔버스로 그린 그림을 거리장으로 바꿔 두고, 두 모양의 거리를 섞어 녹였다 맺습니다(섞는 동안 살짝 부풀고 은 방울이 붙었다 떨어짐). 「C」 · Civilight 글자 · 앱 마크(한 색 펜촉 불꽃)와 탐정 소품은 모두 직접 그린 단순 실루엣입니다. 아래 칸을 누르면 무대가 그 모양으로 모핑됩니다.</p>
{shapes_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 6px">2. 앱 화면 부품</h3>
<p class="note"><b>쓰지 않음(사용자, 2026-12-09)</b>: 토글 · 스위치에 액체 은을 입히는 것, 버튼 · 검색 막대 둘레에 은 테를 두르는 것. 아래 폰에는 비교를 위해 그대로 남겨 둡니다. 화면 전환 가운데 「누른 카드가 녹아 펼쳐짐」도 쓰지 않음(7판 — 물결 · 검은 태양 · 수은 막 셋만 씀).</p>
<p class="note">실제 화면 위 부품만 액체 은으로 바꾼 모습입니다. 글자가 올라가는 부품(버튼 · 선택 표시 · + 단추)은 <b>은 테 + 불투명 먹 면</b>(검은 옻칠처럼 반사 4%)이라 글자 대비는 원래 먹 단추와 같고, 글자가 없는 부품(별 · 스위치 손잡이 · 진행 막대 · 연결선 · 검색 테)만 통째로 은입니다. 라이트 종이 위에서는 흰 벽 + <b>먹색 수평선 띠 하나</b> + 짧은 접지 그림자로 크롬이 회색 플라스틱처럼 보이지 않게 했습니다(research 6.4). 라이트 · 다크 폰은 함께 움직입니다. 설정의 스위치 셋 · 백업 막대는 이 시안을 위해 넣은 줄입니다(앱 설정에 같은 줄이 있다는 뜻은 아님). WebGL이 없거나 셰이더 준비 전에는 원래 부품이 그대로 보입니다.</p>
{parts_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 6px">3. 순간 효과</h3>
<p class="note">한 번만 일어나는 순간. 라이트 · 다크를 함께 재생합니다. 동작 줄이기면 끝 상태로 150ms 교차 페이드.</p>
{moments_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 6px">4. 화면 전환</h3>
<p class="note">두 화면 사이를 액체가 지나갑니다. 다음 화면은 액체 경계와 같은 곡선으로 잘라 보여 주고(clip-path), 「뒤로」는 같은 길을 거꾸로 짧게 돌아갑니다. 길이는 Material container transform 기본값(앞 500 · 뒤 400ms)에 맞췄습니다.</p>
{trans_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 6px">5. 참고 그림에서 — 금 리본 · 유리 속 액체 · 매달린 단서 · 빛 고리 · 검은 태양</h3>
<p class="note">사용자가 준 참고 그림 두 장(A 카운트다운 티저 · B 테스트 서버 오픈 안내, 둘 다 《실버 팰리스》 · © Elementa · 사용자 제공 참고 — 맨 아래 「출처 · 영감」)에서 <b>기법과 분위기만</b> 가져왔습니다. 그림 · 로고 · 글꼴은 따라 그리지 않았습니다. A에서 — 녹은 금 띠가 크게 휘감는 모양, 가는 선이 방사하는 검은 태양. B에서 — 투명한 각진 유리 그릇 속 빛나는 액체, 그 둘레를 도는 빛 고리 · 금 먼지, 실에 매달린 단서. 금 · 푸른 흰빛은 팔레트 밖입니다.</p>
{ref_html()}
<h3 class="serif" style="font-size:20px;margin:26px 0 6px">6. 안마다 — 쓰는 순간 · 길이 · 비용 · 구현</h3>
{items_html()}
<p class="note" style="margin-top:8px">비용은 무대 · 폰 · 순간 · 전환 대표 한 칸씩 한 프레임 그리기 + 읽어 들이기 평균(2026-12-09 · 맥 미리보기 창 · DPR 2 · 1280폭에서 잰 값, 무대는 모핑 상태에 따라 오르내림). 늘 도는 3D 무대(금 리본 · 유리 모래시계)는 픽셀 예산(30–36만 px)으로 해상도를 줄여 그리고(모양 무대 · 동작 줄이기 정지는 원래 해상도), 금 리본은 띠를 감싸는 상자 밖 광선을 걷지 않습니다. 유리 · 리본은 휴대폰에서 그대로 쓰기엔 무거워 앱에서는 미리 렌더한 영상 · 정지 그림이 현실적입니다. 「이 기기에서 비용 재기」로 지금 기기 값으로 바꿀 수 있습니다. 화면 밖 칸은 그리지 않고(IntersectionObserver), 움직이지 않는 칸은 한 번만 그립니다. 셰이더는 처음 보일 때 컴파일(KHR_parallel_shader_compile)하고, 준비 전에는 SVG 크롬 그림 · 원래 부품이 보입니다.</p>
{HXE}
</section>"""


CSS = RXB + """
/* ─── (규칙 예외) 액체 은 2D — 모양 · 부품 · 순간 · 전환 ─── */
.lqst{position:relative;width:100%;aspect-ratio:16/7;min-height:300px;border-radius:18px;overflow:hidden;background:__NIGHT__;color:__HUD__}
.lqst canvas,.lqgc canvas{position:absolute;inset:0;width:100%;height:100%;display:block;opacity:0;transition:opacity .25s}
.lqon>canvas{opacity:1}
.lqfb{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;transition:opacity .25s;pointer-events:none}
.lqon>.lqfb{opacity:0}
.nogl .lqfb{opacity:1}
.lqgal{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:10px;margin-top:12px}
.lqgi{all:unset;cursor:pointer;display:block}
.lqgi:focus-visible .lqgc{outline:2px solid var(--acc);outline-offset:2px}
.lqgc{position:relative;display:block;aspect-ratio:1;border-radius:10px;overflow:hidden;background:__NIGHT__}
.lqgi small{display:block;font-size:12px;color:var(--ink2);margin-top:4px}
.lqphr{display:flex;gap:18px;flex-wrap:wrap}
.lqo{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:2;opacity:0;transition:opacity .2s}
.lqon .lqo{opacity:1}
.lqon [data-lqp]:not(.seg):not(.srch):not(.edge){z-index:3}
.lqon [data-lqp]:not(.seg):not(.srch):not(.edge):not(.fab){position:relative}
.lqon .seg[data-lqp]>span,.lqon .srch[data-lqp]>*{position:relative;z-index:3}
.lqon .btn[data-lqp],.lqon .fab[data-lqp]{background:transparent;box-shadow:none}
.lqon .seg[data-lqp]>span{transition:color .12s}
.lqon .seg[data-lqp]>span.on{background:transparent;box-shadow:none;color:var(--onPrim)}
.lqon .edge line,.lqon .edge circle{opacity:0}
.lqon .elab{z-index:3}
[data-lqp]{cursor:pointer}
.lstar{display:inline-flex;color:var(--ink2);flex:none;margin-left:6px}
.lstar svg path{fill:none;stroke:currentColor;stroke-width:1.6}
.lstar.on{color:var(--mark)}.lstar.on svg path{fill:currentColor;stroke:none}
.lqon .lstar.on svg{opacity:0}
.lsw{position:relative;flex:none;width:40px;height:24px;border-radius:12px;background:var(--sc);box-shadow:inset 0 0 0 1px var(--line2);margin-left:6px}
.lsw i{position:absolute;left:3px;top:3px;width:18px;height:18px;border-radius:50%;background:var(--surf);box-shadow:0 1px 2px color-mix(in srgb,var(--shc) 30%,transparent);transition:left .2s}
.lsw.on{background:var(--prim)}.lsw.on i{left:19px}
.lqon .lsw{background:transparent;box-shadow:none}.lqon .lsw i{opacity:0}
.lpg{display:flex;flex-direction:column;gap:6px}
.lpt{display:flex;justify-content:space-between;font-size:12px}
.lprog{position:relative;display:block;height:9px;border-radius:4px;background:var(--sc);overflow:hidden}
.lprog i{position:absolute;left:0;top:0;bottom:0;border-radius:4px;background:var(--prim)}
.lqon .lprog{background:transparent;overflow:visible}.lqon .lprog i{opacity:0}
.ldw{margin-left:auto;display:inline-flex;align-items:center;gap:6px;font-size:11px;color:var(--ink2)}
.ldots{position:relative;display:inline-flex;gap:5px;width:36px;height:12px;align-items:center}
.ldots i{width:7px;height:7px;border-radius:50%;background:var(--ink2)}
.lqon .ldots i{opacity:0}
.lqmg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,520px),1fr));gap:22px 26px}
.lqmr{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.lqm{position:relative;height:190px;border-radius:14px;overflow:hidden;background:var(--bg);color:var(--ink);box-shadow:0 0 0 1px var(--line2)}
.lqm .mfr{position:absolute;inset:0;padding:14px}
.lqm .meta{font-size:11px;color:var(--ink2)}
.lqm .mt{display:block;font-size:19px;margin-top:16px}
.lqm .mline{display:block;width:72%;height:1px;background:var(--markL);margin-top:12px}
.lqon.lqm .mline{background:transparent}
.lqm .mst{position:absolute;left:14px;top:118px;white-space:nowrap;font-size:12px;font-weight:600;color:var(--link);opacity:0;transition:opacity .2s}
.lqm.done .mst{opacity:1}
.lqm .nc{position:absolute}
.lqm .mrow{position:relative;display:flex;align-items:center;gap:8px;height:38px;border-bottom:1px solid var(--line);font-size:12.5px;transition:transform .2s cubic-bezier(.2,0,0,1),opacity .15s}
.lqm .mrow.dim{color:var(--ink2)}
.lqm .mrow .mst{position:static;margin-left:auto}
.lqm .mbadge{display:inline-block;width:12px;height:12px;border-radius:50%;flex:none}
.lqm.done .mbadge{background:var(--mark)}.lqon.lqm.done .mbadge{background:transparent}
.lqm[data-mo=vault] .mopen{margin-top:14px;opacity:0;transition:opacity .25s}
.lqm[data-mo=vault].done .mopen{opacity:1}
.lqm.gone .mdel{opacity:0}
.lqm.done .mup{transform:translateY(-38px)}
.lqt .pin{position:relative}
.trL{position:absolute;inset:0;display:flex;flex-direction:column;background:var(--bg)}
.trB{z-index:1;clip-path:inset(100% 0 0 0)}
.lqt .lqo{z-index:3}
.tr-melt .trB{z-index:4;opacity:0}
.lqt.bshow .trB{clip-path:none;opacity:1}
.nogl .lqo{display:none}
.lqm .hcard{position:absolute;left:calc(50% - 82px);top:62px;width:164px;padding:9px 11px;border-radius:6px;background:var(--surf);color:var(--ink);box-shadow:0 0 0 1px var(--line2),0 6px 14px -8px color-mix(in srgb,var(--shc) 60%,transparent);transform-origin:50% 0;display:flex;flex-direction:column;gap:2px}
.lqm .hcard small{font-size:10.5px;color:var(--link);font-weight:600}.lqm .hcard b{font-size:14px}
.lqm .hcard::before{content:"";position:absolute;left:50%;bottom:100%;height:70px;border-left:1px solid var(--ink2)}
.lqon.lqm .hcard::before{display:none}
.tr-sun .trB{clip-path:circle(0 at 50% 46%)}
.lqmini-row{display:flex;gap:16px;align-items:center;flex-wrap:wrap;margin-top:12px}
.lqst.lqmini{width:min(100%,300px);height:190px;min-height:0;aspect-ratio:auto;border-radius:14px;flex:none}
@media(max-width:600px){.lqmr{grid-template-columns:1fr}.lqst:not(.lqmini){aspect-ratio:4/5}}
""" + RXE


def css(tok):
    return CSS.replace("__NIGHT__", tok["night"]).replace("__HUD__", tok["hud"])
