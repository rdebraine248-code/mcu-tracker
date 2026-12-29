/* ---------- God Emperor Doom, as he sits on the throne: a pale stone mask, heavy angry brow, narrow slots, a slit of a mouth, and a white hood round it. Worked out as a surface and lit, once; then it's a picture.
   Units: 1 is half the width of the mask at the brow; the eyes are at 0, the chin at 1.69 ---------- */
const DOOM_FS = `precision highp float; varying vec2 u; uniform vec2 R; uniform float Pt; ${BW_NOISE}
  float ss(float a,float b,float x){ return smoothstep(a,b,x); } float box(vec2 p,vec2 b){ vec2 d=abs(p)-b; return length(max(d,0.))+min(max(d.x,d.y),0.); }
  float seg(vec2 p,vec2 a,vec2 b){ vec2 d=b-a; return length(p-a-d*clamp(dot(p-a,d)/dot(d,d),0.,1.)); }
  // half the width of the mask at each height
  float wd(float y){ float t=y<.0?1.02*sqrt(max(0.,1.-pow(-y/1.42,2.6))):1.02-.03*ss(0.,.9,y); float j=clamp((y-.80)/.90,0.,1.); return t*sqrt(max(0.,1.-pow(j,2.9)))*(1.-.10*j*(1.-j)*2.); }
  float face(vec2 p){ return abs(p.x)-wd(p.y); }
  float browY(float x){ return -.055-.115*ss(.10,.80,x)+.02*x; }
  // the slots: narrow, their tops sloping down to the nose
  float eye(vec2 p){ vec2 q=vec2(abs(p.x),p.y); float t=-.018-.150*(q.x-.17)/.56, b=.125-.050*(q.x-.17)/.56; float d=max(max(t-q.y,q.y-b),max(.18+.02*(q.y)-q.x,q.x-(.735-.10*q.y))); return d; }
  float mouth(vec2 p){ vec2 q=vec2(abs(p.x),p.y-.965); float d=box(q,vec2(.285,.048)); float k=seg(q,vec2(.30,-.045),vec2(.375,.075))-.022; return min(d,k); }
  float H(vec2 p){ float ax=abs(p.x), y=p.y, w=max(.05,wd(y)); float r=clamp(ax/w,0.,1.); float h=.62*sqrt(max(0.,1.-pow(r,2.6)))-.10*pow(max(0.,-y-.35),2.)-.10*pow(max(0.,y-1.1),2.);
    // the brow stands out over the eyes, and folds in at the middle
    float by=browY(ax); h+=.135*ss(by-.62,by-.10,y)*(1.-ss(by-.030,by+.045,y))*(1.-.95*ss(.70,.96,ax)); h-=.050*exp(-pow(p.x/.040,2.))*ss(-.62,-.20,y)*(1.-ss(-.10,.02,y)); h-=.032*exp(-pow((ax-.115-.30*(-.10-y))/.035,2.))*ss(-.48,-.16,y)*(1.-ss(-.12,.02,y));
    // the sockets go in
    h-=.15*ss(.09,-.05,eye(p))*ss(.86,.74,ax);
    // the nose: a flat wedge, wide at the foot, cut off underneath
    float ny=clamp((y+.12)/.78,0.,1.), nw=mix(.125,.335,pow(ny,1.25)), nt=mix(.075,.150,ny); float on=ss(-.30,.02,y)*(1.-ss(.655,.715,y)); h+=on*mix(.10,.285,ny)*(1.-ss(nt,nw,ax)); h-=.05*on*exp(-pow((ax-nw-.012)/.022,2.));
    // from the inside corners of the eyes, a fold runs out across each cheek; and a plate line comes down the jaw
    float f=seg(vec2(ax,y),vec2(.20,.16),vec2(.62,.62)); h-=.040*exp(-pow(f/.026,2.)); h+=.055*ss(.0,.34,ax-(.20+.92*(y-.16)))*ss(.12,.30,y)*(1.-ss(.55,1.05,y)); float g=min(seg(vec2(ax,y),vec2(.93,.30),vec2(.70,.72)),seg(vec2(ax,y),vec2(.70,.72),vec2(.615,1.33))); h-=.030*exp(-pow(g/.020,2.));
    // the mouth in its plate, and the chin
    h+=.105*(1.-ss(.0,.20,box(p-vec2(0.,.95),vec2(.34,.115)))); h-=.055*ss(.030,-.010,mouth(p)); h+=.15*exp(-pow(length((p-vec2(0.,1.43))*vec2(1.,1.35))/.30,2.)); h-=.035*exp(-pow((length((p-vec2(0.,1.50))*vec2(.92,1.))-.35)/.026,2.))*ss(1.36,1.20,y);
    
    h+=.010*(f3(vec3(p*5.,2.))-.5)+.004*(f3(vec3(p*26.,5.))-.5); return h; }
  // the hood: the cloth round the opening, and how far it hangs
  float hin(vec2 p){ float y=p.y+.15; return y<0.?(length(vec2(p.x/1.07,y/1.12))-1.)*1.07:abs(p.x)-(1.07+.24*ss(.0,2.0,y)); }
  float hout(vec2 p){ float y=p.y+.15; return y<0.?(length(vec2(p.x/1.44,y/(1.60+.10*exp(-p.x*p.x*9.))))-1.)*1.44:abs(p.x)-(1.44+.60*ss(0.,2.5,y)); }
  vec3 lite(vec3 n,vec3 al,float sp){ vec3 L=normalize(vec3(-.42,.62,.66)), L2=normalize(vec3(.75,.10,.45)); float d=max(0.,dot(n,L)), d2=max(0.,dot(n,L2)), up=.5+.5*n.y; vec3 c=al*(vec3(1.06,1.03,.98)*d*.92+vec3(.40,.50,.60)*d2*.30+mix(vec3(.20,.25,.29),vec3(.42,.47,.52),up)*.52); float h=pow(max(0.,dot(n,normalize(L+vec3(0.,0.,1.)))),38.); return c+vec3(1.,.98,.94)*h*sp; }
  void main(){ vec2 p=vec2(u.x*2.-1.,(1.-u.y)*2.-1.)*vec2(2.05,2.05*R.y/R.x); p.y+=.08; vec4 o=vec4(0.); float px=4.1/R.x;
    if(Pt<.5){ float d=face(p); float a=1.-ss(-px,px*.5,d*.9); if(a>0.){ float e=.008; float h=H(p); vec3 n=normalize(vec3(-(H(p+vec2(e,0.))-H(p-vec2(e,0.)))/(2.*e),(H(p+vec2(0.,e))-H(p-vec2(0.,e)))/(2.*e),1.)); 
        float oc=0.; for(int i=0;i<10;i++){ float an=float(i)*.628+.3; vec2 v=vec2(cos(an),sin(an)); oc+=clamp((H(p+v*.075)-h)*3.4,0.,1.)+clamp((H(p+v*.17)-h)*1.6,0.,1.); } oc=1.-clamp(oc/20.,0.,.78);
        float mb=f3(vec3(p*3.2,1.)), cr=1.-abs(2.*f3(vec3(p*4.6+3.,8.))-1.); vec3 al=mix(vec3(.76,.79,.81),vec3(.93,.94,.94),ss(.25,.72,mb)); al=mix(al,vec3(.50,.57,.63),ss(.95,.99,cr)*.16); al*=.93+.10*n3(vec3(p*70.,3.));
        vec3 c=lite(n,al,.20)*(.30+.70*oc); c*=1.-.45*ss(-.16,.0,d); c*=1.-.62*ss(.34,-.02,-hin(p)+.0)*ss(.25,-.55,p.y);  float ey=eye(p); c=mix(c,vec3(.018,.016,.016),ss(px,-px,ey)); c*=1.-.55*exp(-max(ey,0.)*26.)*step(0.,ey); float mo=mouth(p); c=mix(c,vec3(.05,.055,.06),ss(px,-px,mo)); c=mix(c,vec3(.44,.48,.52),ss(px*1.2,0.,abs(p.y-.965)-.012)*ss(.29,.27,abs(p.x))*ss(px,-px,mo)); o=vec4(c,1.)*a; } }
    else { float in_=hin(p), ou=-hout(p), a=ss(-px,px,ou);
      if(Pt>1.5){ vec3 dk=mix(vec3(.030,.038,.046),vec3(.13,.16,.19),ss(-.30,.05,in_)); a*=ss(px*6.,px*2.,in_); o=vec4(dk,1.)*a; }
      else { a*=ss(-px,px,in_); float e=.012;
        #define CL(q) (.30*pow(max(0.,sin(3.14159*pow(clamp(hin(q)/max(.05,hin(q)-hout(q)),0.,1.),.70))),.62)+.060*sin((abs((q).x)*1.0-.42*(q).y)*7.5+2.*f3(vec3((q)*1.2,3.)))*ss(.10,.40,hin(q))*ss(-.5,.8,(q).y)+.045*f3(vec3((q).x*4.,(q).y*1.6,4.))-.030*exp(-pow((hin(q)-.055)/.014,2.)))
        vec3 n=normalize(vec3(-(CL(p+vec2(e,0.))-CL(p-vec2(e,0.)))/(2.*e),(CL(p+vec2(0.,e))-CL(p-vec2(0.,e)))/(2.*e),1.)); vec3 al=vec3(.88,.87,.85)*(.93+.12*n3(vec3(p*90.,1.))); vec3 c=lite(n,al,.03); c*=.62+.38*ss(.0,.12,in_); c*=.66+.34*ss(.0,.16,ou); c*=1.-.30*ss(.8,2.2,p.y); o=vec4(c,1.)*a; } o*=1.-ss(1.62,2.08,p.y); }
    gl_FragColor=o; }`;
const DOOM = {}; function doomArt(px = 720) { if (DOOM.px === px) return DOOM; const cv = document.createElement("canvas"); cv.width = px; cv.height = px; const K = bwGL(cv); if (!K) return null; const { gl } = K, p = K.prog(DOOM_FS); gl.useProgram(p.p); gl.viewport(0, 0, px, px); gl.uniform2f(p.u("R"), px, px);
  ["mask", "hood", "dark"].forEach((nm, i) => { gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.uniform1f(p.u("Pt"), i); gl.drawArrays(gl.TRIANGLES, 0, 3); const c = DOOM[nm] = document.createElement("canvas"); c.width = c.height = px; c.getContext("2d").drawImage(cv, 0, 0); }); K.free(); DOOM.px = px; return DOOM; }
