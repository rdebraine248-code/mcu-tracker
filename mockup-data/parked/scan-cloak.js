/* ---------- "Let's vanish." Your ID is good for the Helicarrier's cloak: the reader takes it, and the whole page goes the way the ship does, one plate after another, each lighting up and then showing what's behind it, until there's only sky.
   Then it comes back. The same in every theme (owner, 31 December 2026: "the scanning and the access granted needs to produce some other effect", and "I don't think that eggs should be locked behind using one theme over the other").
   The film's people thought of the hull as hundreds of stadium screens, all fed what's above it: each plate is a screen, and you see its lamps before you see the picture ---------- */
const CLOAK_FRAG = `uniform vec4 Cd; uniform vec4 Tm; uniform float Gs,Bk;
  float bil(vec2 p){ float s=0.,a=.5; for(int i=0;i<4;i++){ s+=a*(1.-abs(2.*n(p)-1.)); p=mat2(1.6,1.2,-1.2,1.6)*p+3.7; a*=.48; } return s; }
  float hgt(vec2 w){ float b=n(w*.55)*.62+n(w*1.25+9.)*.30; return b*.85+.0; }
  float top(vec2 w){ return hgt(w)+.20*bil(w*2.6)-.10; }
  vec3 sky(vec2 p){ vec2 u=(p-vec2(.5,.47)*R)/(.5*max(R.y,R.x*.62)); u=mat2(cos(Bk),-sin(Bk),sin(Bk),cos(Bk))*u; float e=-u.y, t=T; vec2 sp=vec2(.30,.26);
    vec3 hz=vec3(1.,.90,.77), md=vec3(.40,.64,.88), zn=vec3(.07,.21,.46); float sd=length((u-vec2(sp.x,-sp.y))*vec2(1.,1.1));
    vec3 c=mix(md,zn,smoothstep(.12,1.,e)); c=mix(hz,c,smoothstep(-.02,.42,e)); 
    if(e>0.){ vec2 q=vec2(u.x,1.)/(e+.16); float ci=fbm(q*vec2(.9,.55)+vec2(1.3,t*.10)); ci=smoothstep(.46,.86,ci+.10*n(q*vec2(7.,1.6)))*smoothstep(.02,.34,e); c=mix(c,vec3(1.,.97,.93),ci*.55); }
    c+=vec3(1.,.84,.60)*(exp(-sd*2.6)*.36+exp(-sd*9.)*.40)+vec3(1.,.97,.90)*smoothstep(.050,.034,sd)*1.2;
    // the towers along the edge of it, one row behind the other
    for(int i=0;i<3;i++){ float f=float(i), x=u.x*(2.1+f*1.1)+f*17.+t*(.012+.010*f), b=n(vec2(x,f*3.1)), h=(.20-.055*f)*b*b*1.9+.030*bil(vec2(x*3.2,f*5.+e*9.))-.004; float m=smoothstep(-.004,.012,h-e); if(m>0.){ float g=clamp(e/max(h,.02),0.,1.), z=bil(vec2(x*2.6,e*13.+f*4.)); vec3 k=mix(vec3(.60,.70,.84),vec3(1.,.96,.90),clamp(g*.62+z*.52-.12,0.,1.)); k=mix(k,hz,.42-.12*f); c=mix(c,k,m*step(-.02,e)); } }
    // and the sea of it below: walked out to, top by top
    if(e<.02){ vec3 rd=vec3(u.x,min(-.004,e),1.); float z=0., hit=0.; float h0=1.18, zf=h0/(-rd.y); float s=max(0.,(h0-1.02)/(-rd.y)), ds=max(.02,(zf-s)/22.); vec2 w=vec2(0.); float mv=t*1.25;
      for(int i=0;i<22;i++){ s+=ds; w=vec2(rd.x*s,s+mv); float y=h0+rd.y*s; if(y<hgt(w)){ hit=1.; break; } }
      if(hit>.5){ s-=ds*.5; w=vec2(rd.x*s,s+mv); } vec2 ld=normalize(vec2(sp.x*1.2,1.)); float a=top(w), a2=top(w+ld*.16), a3=top(w+ld*.46), li=clamp(.62+(a-a2)*2.3+(a-a3)*.75,0.,1.35);
      vec3 k=mix(vec3(.36,.48,.68),vec3(1.,.955,.88),clamp(li*.80+a*.26-.10,0.,1.)); k+=vec3(1.,.80,.55)*pow(clamp(li-.6,0.,1.),2.)*.40*exp(-abs(u.x-sp.x)*1.6); float gp=smoothstep(.34,.20,a); k=mix(k,vec3(.22,.38,.58),gp*.75);
      float fg=1.-exp(-s*.085); k=mix(k,hz*vec3(.98,.98,1.),fg); c=mix(c,k,smoothstep(.018,-.010,e)); }
    // what goes by close to you
    vec2 r=u/(.55+.45*length(u)); float wi=fbm(r*1.5+vec2(-t*.35,-t*1.9)); c=mix(c,vec3(1.,.98,.95),smoothstep(.56,.98,wi)*.55*smoothstep(.10,.9,length(u)));
    return c; }
  float lum(vec2 q){ return dot(texture2D(P,clamp(q/R,0.,1.)).rgb,vec3(.3,.55,.15)); }
  void main(){ vec2 cs=vec2(R.x/floor(R.x/23.+.5)), id=floor(v/cs), c0=(id+.5)*cs, pl=floor(id/vec2(3.,2.)); float ms=T*1000.;
    vec2 dv=max(abs(c0-Cd.xy)-Cd.zw,0.); float far=length(vec2(max(Cd.x,R.x-Cd.x)-Cd.z,max(Cd.y,R.y-Cd.y)-Cd.w)), d=clamp(length(dv)/far,0.,1.), on=step(d,.0001), j=h2(pl+3.)*.68+h2(id+11.)*.32;
    float a=Tm.x+(1.-pow(d,.8))*Tm.y*(1.-on)+on*(Tm.y+150.)+j*210., b=Tm.z+pow(d,.8)*Tm.w+j*210., x=clamp((ms-a)/360.,0.,1.), y=clamp((ms-b)/300.,0.,1.);
    if(x<=0.||y>=1.){ gl_FragColor=vec4(page(v),1.); return; }
    vec3 pg=page(v); vec2 q=v-c0, e2=cs*.5-abs(q); float ed=min(e2.x,e2.y), up=min(x,1.-y);   // up: how far it's gone
    // everything that was on it, as glass for a moment: it bends what's behind it
    vec2 g=vec2(lum(v+vec2(1.6,0.))-lum(v-vec2(1.6,0.)),lum(v+vec2(0.,1.6))-lum(v-vec2(0.,1.6))); float ga=clamp(length(g),0.,.7);
    float led=1.-smoothstep(.50,.96,up), px=cs.x/7.; vec2 lp=c0+(floor(q/px)+.5)*px, at=mix(v,lp,step(.02,led)); at+=(vec2(h2(id+2.),h2(id+5.))-.5)*26.*led; at-=g*26.*Gs;
    vec3 s=sky(at); float dt=length(v-lp)/px; float lamp=smoothstep(.56,.30,dt)*1.45+.10; vec3 l=mix(s,s*lamp,led*.92);
    s=l+vec3(.80,.93,1.)*ga*.55*Gs*(1.-led);
    float sw=smoothstep(.10,.42,up), gl=exp(-pow((up-.26)/.17,2.)); vec3 c=mix(pg,s,sw); c+=vec3(.42,.70,1.)*gl*(.16+.55*exp(-ed*ed/1.6)+.18*smoothstep(.5,.2,dt)); c-=vec3(.10)*exp(-ed*ed/.5)*smoothstep(.35,.6,up)*led;
    c+=vec3(.75,.90,1.)*exp(-ed*ed/.35)*.10*Gs*(1.-led);
    So=2.; gl_FragColor=vec4(c,1.); }`;
function cloak(strip) {
  strip.classList.remove("scan"); if (REDUCED) { found("hydra"); return; } if (hydraOn || pageFx.on) return; hydraOn = true;
  // what the reader says goes over the bar code, never on your number: that's printed on the card (owner, 27 December 2026: "it should be written elsewhere because it messes with the reality of the card")
  const fp = document.getElementById("filePanel"), card = strip.closest(".hf-id"), word = document.createElement("b"), say = s => { word.textContent = s; strip.appendChild(word); }, quit = () => { word.remove(); hydraOn = false; }; word.className = "hf-ok"; say("Access\ngranted"); haptic([10, 30, 10]);
  setTimeout(() => { if (!fp.isConnected || fp.hidden) { quit(); return; } say("Let's\nvanish"); const r = card.getBoundingClientRect();
    // GO: the first plate, OUT: how long till they've all begun, IN: when they start coming back, from the card out, over RE
    const GO = 520, OUT = 1050, IN = 3950, RE = 850, T = IN + RE + 640;
    pageFx("hydra", T, CLOAK_FRAG, ({ W, H, K, m, set, E, seg }) => { const k = Math.min(3, window.devicePixelRatio || 1); sheetOf = document.body; sheetAll = true; try { K.tex(1, pageSheet(W, H, k, false)); } finally { sheetAll = false; } set("Cd", r.left + r.width / 2, r.top + r.height / 2, r.width / 2, r.height / 2); set("Tm", GO, OUT, IN, RE); let hp = 0;
      return t => { const n = t < GO ? 0 : t < GO + OUT + 300 ? 1 + Math.floor((t - GO) / 130) : t < IN ? 40 : 41 + Math.floor((t - IN) / 130); if (n > hp) { hp = n; if (n !== 40) haptic(n === 41 ? 24 : 7); } if (t > IN - 300 && word.isConnected) word.remove(); set("Gs", Math.max(1 - E(seg(t, GO + OUT + 250, GO + OUT + 900)), E(seg(t, IN - 420, IN - 40)))); set("Bk", .16 * Math.sin((t - GO) / 1500) * E(seg(t, GO, GO + 1500)) * (1 - .6 * E(seg(t, IN - 500, IN + 500)))); }; }, { k: 1.6, sharp: 1, host: document.body, done: quit }); if (!pageFx.on) quit(); }, 700);
}
