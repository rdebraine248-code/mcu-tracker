// ---------- light, glass and stone ----------
const COMMON=`precision highp float; precision highp int; uniform vec3 Cam,Sd; uniform float Mo,T; uniform vec4 Fo; uniform vec4 Or;
float h1(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y); }
float fbm(vec2 p){ float a=.5,s=0.; for(int i=0;i<4;i++){ s+=a*vn(p); p=p*2.03+17.; a*=.5; } return s; }
vec3 skyc(vec3 d){ float y=max(d.y,0.), m=dot(d,Sd), g=pow(max(m*.5+.5,0.),3.); 
  vec3 zen=vec3(.105,.155,.33), mid=vec3(.52,.40,.46), hor=mix(vec3(.62,.46,.44),vec3(1.55,.70,.24),g);
  vec3 a=mix(hor,mid,smoothstep(0.,.20,y)); a=mix(a,zen,smoothstep(.10,.72,y)); a+=vec3(1.9,.85,.26)*pow(max(m,0.),24.)*.55+vec3(2.6,1.5,.7)*pow(max(m,0.),220.)*.9;
  vec3 b=mix(vec3(.60,.70,.76),vec3(.13,.19,.27),smoothstep(0.,.62,y)); b+=vec3(.42,.46,.46)*pow(max(dot(d,vec3(0.,.24,.97)),0.),7.); return mix(a,b,Mo); }
vec3 haze(vec3 d){ d.y=abs(d.y)*.35+.012; return skyc(normalize(d))*mix(.80,.92,Mo); }
vec3 tone(vec3 c){ c*=mix(1.02,1.12,Mo); c=mix(c,c*c*1.25+c*.35,Mo*.55); c=c*(2.51*c+.03)/(c*(2.43*c+.59)+.14); return pow(clamp(c,0.,1.),vec3(1./2.2)); }`;
// the Mirror Dimension: past a line the ground leaves the flat and rolls up on a great wheel, each side on its own. Buildings go whole, streets bend.
const BEND=`vec3 bend(vec2 c, vec3 p, float rg, inout vec3 n){ if(dot(Fo,vec4(1.))<.0005) return p; vec2 d=c-Or.xy; vec2 ax; float th; if(abs(d.y)*1.0>=abs(d.x)*1.25){ ax=vec2(0.,sign(d.y)); th=d.y>0.?Fo.x:Fo.w; } else { ax=vec2(sign(d.x),0.); th=d.x<0.?Fo.y:Fo.z; }
  float fw=step(.5,abs(ax.y)), t0=mix(Or.z*.40,Or.z,fw), R=mix(Or.w*.58,Or.w,fw), tp=dot(p.xz-Or.xy,ax), tc=dot(d,ax), t=mix(tp,tc,rg), e=t-t0; if(e<=0.) return p; vec2 lat=p.xz-Or.xy-ax*tp; float a=min(e/R,th), x=max(e-th*R,0.), C=cos(a), S=sin(a); vec2 b=vec2(t0+R*S+x*C, R*(1.-C)+x*S), q=b+vec2(C,S)*(tp-t)+vec2(-S,C)*p.y;
  float nt=dot(n.xz,ax); vec2 nl=n.xz-ax*nt; vec2 m=vec2(C,S)*nt+vec2(-S,C)*n.y; n=vec3(nl.x+ax.x*m.x,m.y,nl.y+ax.y*m.x); return vec3(Or.x+lat.x+ax.x*q.x,q.y,Or.y+lat.y+ax.y*q.x); }`;
const VS_CITY=`#version 300 es
${COMMON} uniform mat4 VP; layout(location=0) in vec3 aP; layout(location=1) in float aR; layout(location=2) in vec3 aC; layout(location=3) in vec4 aN; layout(location=4) in vec4 aS; out vec3 w,o,n,no; out float r; flat out vec4 s; flat out float H; ${BEND}
void main(){ o=aP; no=aN.xyz; n=aN.xyz; r=aR; s=aS; H=aC.z; vec3 p=aP; float F=dot(Fo,vec4(1.)); if(F>.001&&aS.x<2.5&&aS.y>110.){ float q=smoothstep(0.,1.,clamp(F*1.1-aS.y/255.*1.2,0.,1.))*1.5708*(mod(aS.y,2.)<1.?1.:-1.), c=cos(q), z=sin(q); vec2 d=p.xz-aC.xy; p.xz=aC.xy+vec2(c*d.x-z*d.y,z*d.x+c*d.y); n.xz=vec2(c*n.x-z*n.z,z*n.x+c*n.z); } w=bend(aC.xy,p,1.,n); gl_Position=VP*vec4(w,1.); }`;
const FS_CITY=`#version 300 es
${COMMON} in vec3 w,o,n,no; in float r; flat in vec4 s; flat in float H; out vec4 O; uniform sampler2D Sh,Mh,Em; uniform vec4 Gb; uniform vec3 Lp;
float bx(float x,float wd,float f){ float a=abs(fract(x)-.5), c=clamp((wd*.5-a)/max(f,1e-4)+.5,0.,1.); return mix(c,wd,clamp(f*1.7-.35,0.,1.)); }
float lit(vec3 p,vec3 m){ float S=texture(Sh,(p.xz+m.xz*2.6-Gb.xy)/Gb.zw).r; return smoothstep(S-5.,S+7.,p.y); }
void main(){ vec3 V=normalize(w-Cam), m=normalize(n), mo=normalize(no); float D=length(w-Cam), k=s.x*1.; int K=int(k+.5); float sd=s.y/255.; vec2 bu=(o.xz-Gb.xy)/Gb.zw; float mh=texture(Mh,bu).r; bool in1=all(greaterThan(bu,vec2(0.)))&&all(lessThan(bu,vec2(1.)));
  float L=in1?lit(o,mo):1.; vec3 sun=mix(vec3(3.7,1.72,.62),vec3(0.),Mo); float nd=max(dot(mo,Sd),0.); float open=clamp((o.y+6.)/(mh*1.35+16.),0.,1.); open=mix(.20,1.,open*open*(3.-2.*open)); 
  vec3 amb=mix(mix(vec3(.25,.225,.27),vec3(.32,.35,.48),mo.y*.5+.5)+vec3(.40,.19,.08)*max(-mo.x,0.)+vec3(.13,.075,.035)*abs(mo.z),vec3(.25,.31,.38)*(.40+.60*(mo.y*.5+.5))+vec3(.26,.27,.26)*max(mo.z,0.)+vec3(.05,.07,.09)*max(mo.x,0.),Mo)*open; amb+=mix(vec3(.10,.05,.02),vec3(0.),Mo)*(1.-open);
  float nv=abs(dot(m,V)), fr=.045+.955*pow(1.-nv,5.); vec3 c; vec3 e=vec3(0.); float gl=0.; vec3 base; float y=o.y; vec2 fw=vec2(fwidth(r),fwidth(y));
  if(K<=3||K==6||K==7||K==14){ float bay,fl,ww,wh; vec3 wall; float dark=0.;
    if(K==0){ bay=2.5+sd*1.3; fl=3.5+fract(sd*7.)*.5; ww=.40+.14*fract(sd*13.); wh=.52; float q=fract(sd*5.3); wall=q<.30?vec3(.50,.43,.34):q<.50?vec3(.34,.17,.12):q<.68?vec3(.44,.31,.21):q<.84?vec3(.40,.38,.36):vec3(.27,.19,.15); wall*=.80+.4*fract(sd*17.); }
    else if(K==1){ bay=3.+sd*2.4; fl=3.5; ww=.66+.3*fract(sd*3.); wh=.46; float q=fract(sd*5.3); wall=q<.4?vec3(.52,.47,.40):q<.62?vec3(.38,.24,.17):q<.80?vec3(.27,.21,.18):vec3(.22,.24,.27); }
    else if(K==2){ bay=1.55+sd*.4; fl=3.9; ww=.93; wh=.80+.14*fract(sd*9.); float q=fract(sd*5.3); wall=q<.5?vec3(.13,.15,.17):q<.8?vec3(.30,.32,.34):vec3(.08,.07,.07); dark=1.; }
    else if(K==3){ bay=5.6; fl=3.7; ww=.46; wh=.72; wall=vec3(.52,.47,.40); }
    else if(K==14){ bay=3.4; fl=30.; ww=.7; wh=.9; wall=vec3(.50,.50,.50); }
    else if(K==6){ bay=2.9; fl=4.6; ww=.42; wh=.86; wall=vec3(.115,.125,.145); dark=1.; }
    else { bay=3.0; fl=4.4; ww=.86; wh=.84; wall=vec3(.16,.16,.17); dark=1.; }
    float top=H-y; float A=bx(r/bay,ww,fw.x/bay), Bb=bx(y/fl,wh,fw.y/fl); float win=A*Bb; if(K==0||K==1){ float cor=smoothstep(2.2,1.9,top); win*=1.-cor; wall*=1.+cor*.28; float belt=bx(y/(fl*6.)+.5,.05,fw.y/(fl*6.)); wall*=1.+.22*belt; }
    vec2 id=vec2(floor(r/bay),floor(y/fl)); float rn=h1(id+sd*91.), near=1.-smoothstep(.25,1.1,fw.x/bay+fw.y/fl);
    if(K==0||K==1) wall*=.90+.20*mix(.5,vn(vec2(r*.35,y*.18)+sd*50.),1.)-.10*smoothstep(12.,0.,y);
    // the panes: each one hangs a hair off true, so the sky breaks across them
    vec3 t=normalize(cross(vec3(0.,1.,0.),m)+1e-4), up=cross(m,t); float jx=(h1(id+3.1)-.5)*near, jy=(h1(id+7.7)-.5)*near, wob=K==2||K==7?.030:.016; vec3 rf=reflect(V,normalize(m+t*jx*wob+up*jy*wob)); vec3 ry=rf; float below=smoothstep(.02,-.10,rf.y); ry.y=abs(rf.y); vec3 sk=skyc(normalize(ry)); float blk=(1.-smoothstep(-.02,.10+.35*(1.-open),rf.y))*(1.-.35*open); sk=mix(sk,mix(vec3(.10,.085,.10),vec3(.15,.18,.21),Mo)*(.5+.5*open),clamp(blk+below*.4,0.,.92));
    float fz=dark>.5?.20+.80*fr:.07+.93*fr; vec3 room=mix(vec3(.020,.024,.032),vec3(.05,.06,.07),Mo); 
    float fl0=vn(vec2(id.x*(K==2?.13:.45)+sd*70.,id.y*.83+sd*31.)), on=K==7?step(.28,rn):smoothstep(K==2?.60:.62,K==2?.74:.70,fl0)*step(.22,rn); on=mix(K==7?.72:.22,on,near)*(1.-Mo*.72); vec3 lamp=mix(vec3(1.,.60,.26),vec3(1.,.80,.56),h1(id+.7))*(.18+.80*h1(id+9.2)*h1(vec2(id.y,sd*9.)));
    vec3 g=room+sk*fz+lamp*on*(K==7?1.05:.62)*(1.-fr); vec3 sg=pow(max(dot(rf,Sd),0.),90.)*sun*1.8*L; g+=sg*(K==0?.35:1.)*(1.-Mo);
    // the street floor: shopfronts, awnings, light on the pavement
    if(y<5.2&&K<4){ float sb=bx(r/7.3,.90,fw.x/7.3)*smoothstep(.5,.9,y)*(1.-smoothstep(3.7,3.9,y)); float id2=floor(r/7.3), hs=h1(vec2(id2,sd*77.)); vec3 sc=mix(vec3(1.,.72,.42),vec3(.72,.88,1.),step(.72,hs))*(.4+.9*h1(vec2(id2,sd*31.))); g=room+sc*mix(.95,.40,Mo)+sk*fr; win=sb; wall*=.75; float aw=smoothstep(3.7,3.9,y)*(1.-smoothstep(4.9,5.1,y))*step(.45,h1(vec2(id2,sd*13.))); wall=mix(wall,.5*vec3(.12+.5*h1(vec2(id2,1.)),.10+.2*h1(vec2(id2,2.)),.12+.25*h1(vec2(id2,3.))),aw); }
    vec3 dif=wall*(amb+sun*nd*L); if(K==6){ dif+=sk*(.10+.55*fr)*(.5+.5*A); g=dif*.75+sk*.10+lamp*step(.90,rn)*near*.4; } if(K==3){ dif*=1.06; }
    c=mix(dif,g,win); if(K==2||K==7){ float mu=1.-bx(r/bay,.93,fw.x/bay)*1.; c+=mu*wall*.2; } }
  else if(K==4){ // the crown: steel, and the triangular lights that run round each arch
    float rr=abs(r); base=vec3(.50,.50,.51); vec3 rf=reflect(V,m); rf.y=abs(rf.y); vec3 sk=skyc(rf); c=base*(amb*.8+sun*nd*L*.5)+sk*.42; float yy=y-(203.); float a=r*5.5, tri=smoothstep(.42,.36,abs(fract(a)-.5)+.0)*step(.12,fract(y/3.4))*step(fract(y/3.4),.86-1.2*abs(fract(a)-.5)); float aa=1.-smoothstep(.3,1.2,fwidth(a)); c=mix(c,mix(vec3(1.7,1.25,.66),vec3(.9,.95,.95),Mo*.8),tri*aa*.9*step(.25,rr)+.18*(1.-aa)); }
  else if(K==5){ base=vec3(.36,.37,.39); vec3 rf=reflect(V,m); rf.y=abs(rf.y); c=base*(amb+sun*nd*L)+skyc(rf)*(.10+.5*fr); }
  else if(K==8){ base=vec3(.17,.18,.20); c=base*(amb+sun*max(mo.y*.12,nd)*L); float d=r; float px=fwidth(d); c+=vec3(.8,.92,1.)*(smoothstep(px+.3,px,abs(d-20.))+smoothstep(px+.22,px,abs(d-12.5))*.6)*.8; }
  else if(K==9){ float q=fract(sd*3.7); base=mix(vec3(.17,.16,.16),vec3(.34,.32,.30),q)*(.8+.4*vn(o.xz*.22)); base=mix(base,base*.72,bx(o.x/9.,.05,fwidth(o.x)/9.)); float rim=0.; c=base*(amb*1.05+sun*L*.10); }
  else if(K==10){ base=vec3(.62,.64,.68); vec3 rf=reflect(V,m); rf.y=abs(rf.y); c=base*(amb+sun*nd*L)+skyc(rf)*.35; }
  else if(K==11){ base=vec3(.25,.16,.10)*(.7+.5*vn(vec2(atan(o.x-s.y,o.z)*9.,o.y*.6))); c=base*(amb+sun*nd*L); }
  else if(K==13){ vec2 u=vec2(fract(r*.5)*2.,0.); float v2=floor(r*.5); c=vec3(0.); discard; }
  if(s.x>12.5&&s.x<13.5) discard;
  float dn=mix(.00052,.00036,Mo), hz=1.-exp(-D*dn*mix(1.,.55,smoothstep(0.,420.,max(w.y,Cam.y)*.5))); hz=pow(hz,1.25); if(!in1) hz=max(hz,.35); c=mix(c,haze(V),clamp(hz,0.,1.)); 
  O=vec4(tone(c+e),1.); }`;
// the A on the tower: the app's own emblem, lit
const VS_EM=VS_CITY, FS_EM=`#version 300 es
${COMMON} in vec3 w,o,n,no; in float r; flat in vec4 s; flat in float H; out vec4 O; uniform sampler2D Em; void main(){ if(s.x<12.5||s.x>13.5) discard; vec2 u=vec2(o.x,o.y); vec2 q=vec2((u.x-(-9.+(-.085-.105)*172.))/(.21*172.),(u.y-(1.16+.055-.105)*172.)/(.21*172.)); if(no.z<0.) q.x=1.-q.x; float a=texture(Em,vec2(q.x,1.-q.y)).a; if(a<.4) discard; vec3 V=normalize(w-Cam); float D=length(w-Cam); vec3 c=vec3(.50,.95,1.5)*1.15; c=mix(c,haze(V),1.-exp(-D*.0004)); O=vec4(tone(c),1.); }`;
const VS_GR=`#version 300 es
${COMMON} uniform mat4 VP; layout(location=0) in vec3 aP; layout(location=2) in vec3 aC; out vec3 w,o; ${BEND} void main(){ o=aP; vec3 n=vec3(0.,1.,0.); w=bend(aC.xy,aP,0.,n); gl_Position=VP*vec4(w,1.); }`;
const FS_GR=`#version 300 es
${COMMON} in vec3 w,o; out vec4 O; uniform sampler2D Sh,Mh,Lu; uniform vec4 Gb;
void main(){ vec3 V=normalize(w-Cam); float D=length(w-Cam); vec2 bu=(o.xz-Gb.xy)/Gb.zw; float S=texture(Sh,bu).r, mh=texture(Mh,bu).r; float px=length(vec2(length(dFdx(o.xz)),length(dFdy(o.xz))))*.7+.02;
  vec4 a=texelFetch(Lu,ivec2(clamp(int(floor(o.x+2300.)),0,7199),0),0), b=texelFetch(Lu,ivec2(clamp(int(floor(o.z+3600.)),0,7199),1),0); float da=a.r+fract(o.x+2300.), ha=a.g, db=b.r+fract(o.z+3600.), hb=b.g; float ea=ha-abs(da), eb=hb-abs(db); bool ra=ea>0., rb=eb>0.; float wa=ea-3.8, wb=eb-3.2;
  float open=clamp(16./(mh*1.1+16.),0.,1.); vec3 amb=mix(vec3(.26,.27,.36),vec3(.27,.33,.40),Mo)*(.30+.70*open); vec3 sun=mix(vec3(3.7,1.72,.62),vec3(0.),Mo); float L=smoothstep(7.,0.,S);
  float road=max(smoothstep(-px,px,wa),smoothstep(-px,px,wb)); vec3 walk=mix(vec3(.30,.29,.28),vec3(.19,.195,.20),Mo)*(.88+.2*vn(o.xz*.5)), as=mix(vec3(.080,.082,.088),vec3(.050,.054,.060),Mo)*(.8+.45*vn(o.xz*.13)+.12*vn(o.xz*1.7)); float pk=float(o.x>-1180.&&o.x<-335.&&o.z<-1232.), br=float(o.x>-612.&&o.x<-440.&&o.z>70.&&o.z<232.);
  vec3 c=mix(walk,as,road); float mk=0.; float nr=1.-smoothstep(.15,.9,px);
  if(ra&&wa>0.&&!(rb&&wb>-3.)){ float lane=3.3, q=da/lane; mk=smoothstep(.10+px,.10,abs(fract(q)-.5)*lane)*step(.72,fract(o.z/12.))*step(1.2,wa);  } if(rb&&wb>0.&&!(ra&&wa>-3.)&&hb>10.){ mk=max(mk,smoothstep(.13+px,.13,abs(abs(db)-.3))); }
  if(ra&&wa>.3&&rb==false&&eb>-5.&&eb<-1.2) mk=max(mk,step(.5,fract(o.x/1.25))); if(rb&&wb>.3&&ra==false&&ea>-5.&&ea<-1.2) mk=max(mk,step(.5,fract(o.z/1.25)));
  c=mix(c,vec3(.52,.51,.48),mk*nr*.8); vec3 gr=mix(vec3(.050,.085,.030),vec3(.085,.12,.045),vn(o.xz*.05))*(.75+.5*vn(o.xz*.35)); c=mix(c,gr,max(pk,br)*(1.-road*(1.-pk)));
  // the light comes straight down the cross streets: this is the night the sun sets on the grid
  float gz=max(-V.y,.0); vec3 rf=reflect(V,vec3(0.,1.,0.)); rf.y=max(rf.y,.02); float sp=pow(max(dot(normalize(rf),Sd),0.),14.); vec3 lit=c*(amb+sun*L*.42)+sun*L*sp*road*.34; float wet=mix(.10,.26,Mo)*road; vec3 rs=rf; rs.xz+=(vec2(vn(o.xz*.8),vn(o.xz*.8+9.))-.5)*.10; lit+=skyc(normalize(rs))*wet*pow(1.-gz,3.)*open;
  float wat=max(smoothstep(-2335.,-2345.,o.x),smoothstep(1238.,1248.,o.x)*(1.-smoothstep(2000.,2010.,o.x))); if(wat>0.){ vec3 wn=normalize(vec3((vn(o.xz*.05+T*.3)-.5)*.10,1.,(vn(o.xz*.05-T*.2+40.)-.5)*.10)); vec3 q=reflect(V,wn); q.y=abs(q.y); lit=mix(lit,skyc(normalize(q))*.75,wat); }
  float dn=mix(.00052,.00036,Mo), hz=pow(1.-exp(-D*dn*mix(1.,.55,smoothstep(0.,420.,max(w.y,Cam.y)*.5))),1.25); lit=mix(lit,haze(V),clamp(hz,0.,1.)); O=vec4(tone(lit),1.); }`;
const VS_SKY=`#version 300 es
layout(location=0) in vec2 a; out vec2 v; void main(){ v=a; gl_Position=vec4(a,.99999,1.); }`;
const FS_SKY=`#version 300 es
${COMMON} in vec2 v; out vec4 O; uniform mat3 Vi; uniform vec2 Fv; void main(){ vec3 d=normalize(Vi*vec3(v*Fv,-1.)); vec3 c=skyc(d); if(d.y>-.02){ float az=atan(d.z,-d.x), el=asin(clamp(d.y,-1.,1.)); vec2 p=vec2(az*1.15+el*.35,el*3.4-az*.22); float wq=fbm(p*vec2(1.1,1.6)+9.); float f=fbm(p*vec2(1.2,2.6)+vec2(T*.004+wq*.8,wq*.5)), g=fbm(p*vec2(3.4,11.)+vec2(wq*1.4,3.)); float cl=smoothstep(.44,.80,f*.70+g*.36)*smoothstep(.02,.20,d.y); float m=pow(max(dot(d,Sd)*.5+.5,0.),2.); vec3 cc=mix(mix(vec3(.60,.36,.40),vec3(1.9,.86,.42),m),vec3(.80,.84,.87),Mo); c=mix(c,cc,cl*mix(.62,.55,Mo)); }
  float s=dot(d,Sd); float disc=smoothstep(.99955,.99972,s); c+=vec3(9.,5.2,2.2)*disc*(1.-Mo); c=mix(haze(d),c,smoothstep(-.004,.085,d.y)); if(d.y<.09) c+=vec3(9.,5.2,2.2)*disc*(1.-Mo)*smoothstep(0.,.02,d.y)*(1.-smoothstep(0.,.085,d.y)); O=vec4(tone(c),1.); }`;
const VS_CAR=`#version 300 es
${COMMON} uniform mat4 VP; layout(location=0) in vec3 aP; layout(location=1) in vec4 aN; layout(location=2) in vec4 iA; layout(location=3) in vec4 iB; out vec3 w,n,l; flat out vec4 b; ${BEND}
void main(){ float L=iA.w, q=mod(iA.z+T*iB.x,L)-L*.5; vec3 p=aP*vec3(iB.w>.9?1.25:1.,iB.w>.9?1.55:1.,iB.w>.9?2.1:1.); vec2 at=iA.y>.5?vec2(iA.x,q-150.):vec2(q-500.,iA.x); float sg=iB.x>0.?1.:-1.; vec3 o; n=aN.xyz; if(iA.y>.5){ o=vec3(p.x*sg,p.y,p.z*sg); n=vec3(n.x*sg,n.y,n.z*sg); } else { o=vec3(p.z*sg,p.y,-p.x*sg); n=vec3(n.z*sg,n.y,-n.x*sg); } l=aP; b=iB; o.xz+=at; w=bend(at,o,1.,n); gl_Position=VP*vec4(w,1.); }`;
const FS_CAR=`#version 300 es
${COMMON} in vec3 w,n,l; flat in vec4 b; out vec4 O; void main(){ vec3 V=normalize(w-Cam), m=normalize(n); float D=length(w-Cam); vec3 k=b.y<.42?vec3(.62,.36,.02):b.y<.62?vec3(.03,.03,.035):b.y<.78?vec3(.42,.43,.45):b.y<.88?vec3(.16,.025,.02):vec3(.06,.09,.16); if(b.w>.9) k=vec3(.22,.32,.42); vec3 rf=reflect(V,m); rf.y=abs(rf.y); float gl=step(.92,l.y)*step(l.y,1.38)*step(abs(m.y),.5); vec3 c=mix(k,vec3(.02),gl)*mix(vec3(.55,.50,.55),vec3(.75),Mo)*(.5+.5*m.y+.25)+skyc(rf)*(.08+.25*gl); float e=step(2.12,abs(l.z))*step(.35,abs(l.x))*step(.45,l.y)*step(l.y,.80); c+=e*(l.z>0.?vec3(3.2,2.7,2.0):vec3(2.4,.12,.05))*mix(1.,.6,Mo); float hz=pow(1.-exp(-D*.00055),1.25); O=vec4(tone(mix(c,haze(V),hz)),1.); }`;
const VS_TR=`#version 300 es
${COMMON} uniform mat4 VP; layout(location=0) in vec3 aP; layout(location=2) in vec4 iA; out vec3 w,n; out float hh; flat out float sd; ${BEND} void main(){ n=normalize(aP); sd=iA.w; float bump=1.+.28*sin(aP.x*7.+sd*40.)*sin(aP.y*6.+sd*11.)*sin(aP.z*8.+sd*23.); vec3 o=vec3(iA.x,iA.z*.95,iA.y)+aP*vec3(iA.z*.62,iA.z*.55,iA.z*.62)*bump; hh=aP.y; w=bend(iA.xy,o,1.,n); gl_Position=VP*vec4(w,1.); }`;
const FS_TR=`#version 300 es
${COMMON} in vec3 w,n; in float hh; flat in float sd; out vec4 O; void main(){ vec3 V=normalize(w-Cam), m=normalize(n); float D=length(w-Cam); vec3 k=mix(vec3(.060,.095,.030),vec3(.12,.13,.035),fract(sd*7.))*(.6+.7*vn(w.xy*1.3+w.z)); vec3 c=k*(mix(vec3(.45,.47,.55),vec3(.8),Mo)*(.45+.55*hh)+mix(vec3(3.7,1.72,.62),vec3(0.),Mo)*max(dot(m,Sd)+.2,0.)*.4*smoothstep(-.4,.6,hh)); float hz=pow(1.-exp(-D*.00055),1.25); O=vec4(tone(mix(c,haze(V),hz)),1.); }`;
// ribbons (the webs, the sparks) and flat pictures (your shadow on a wall)
const VS_RB=`#version 300 es
precision highp float; uniform mat4 VP; layout(location=0) in vec3 aP; layout(location=1) in vec4 aC; out vec4 c; void main(){ c=aC; gl_Position=VP*vec4(aP,1.); }`;
const FS_RB=`#version 300 es
precision highp float; in vec4 c; out vec4 O; void main(){ O=vec4(c.rgb*c.a,c.a); }`;
const VS_SH=`#version 300 es
precision highp float; uniform mat4 VP; layout(location=0) in vec3 aP; layout(location=1) in vec4 aC; out vec4 c; void main(){ c=aC; gl_Position=VP*vec4(aP,1.); }`;
const FS_SH=`#version 300 es
precision highp float; in vec4 c; uniform sampler2D Em; out vec4 O; void main(){ float a=texture(Em,c.xy).a*c.a; O=vec4(vec3(.045,.03,.05)*a,a); }`;
// last: the sun's own shafts, the rush of speed, and Strange's mirrors
const FS_PO=`#version 300 es
precision highp float; in vec2 v; out vec4 O; uniform sampler2D A; uniform vec4 Su; uniform vec2 Px; uniform float Sp,Kn,Ka,As,T,Vg; uniform vec2 Kc;
vec2 kal(vec2 p){ if(Kn<.001) return p; vec2 q=(p-Kc)*vec2(1.,As); float n=3., seg=3.14159/n, r=length(q), a=atan(q.y,q.x)-1.5708+Ka; a=mod(a,2.*seg); a=abs(a-seg); a=a+1.5708-seg*.5; vec2 k=vec2(cos(a),sin(a))*r; k=k/vec2(1.,As)+Kc; k=abs(fract((k)*.5)*2.-1.); k=1.-abs(1.-k); return k; }
void main(){ vec2 u=v*.5+.5; vec2 k=kal(u); vec2 p=Kn>.001?mix(u,k,step(length((u-Kc)*vec2(1.,As)),Kn*1.6)):u; vec3 c=texture(A,p).rgb; float j=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
  if(Sp>.01){ vec2 d=(p-Su.zw); float l=smoothstep(.12,.75,length(d*vec2(1.,As*.6))); vec3 s=c; for(int i=1;i<7;i++){ s+=texture(A,p-d*(float(i)+j-.5)*.0052*Sp*l).rgb; } c=mix(c,s/7.,l); }
  if(Su.x>-4.){ vec2 d=(Su.xy-p); vec3 g=vec3(0.); float wt=1.; for(int i=1;i<=14;i++){ vec3 s=texture(A,p+d*(float(i)+j-.5)/15.).rgb; float b=max(dot(s,vec3(.5,.35,.15))-.62,0.); g+=s*b*wt; wt*=.90; } c+=g*vec3(1.,.66,.36)*.115*Vg; }
  float e=length((u-.5)*vec2(1.05,1.0)); c*=1.-.42*smoothstep(.36,.80,e); c+=(j-.5)/255.; O=vec4(c,1.); }`;
