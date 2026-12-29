/* ---------- Battleworld itself, as it is at the end of Doomsday (owner, 29 December 2026: "a planet made up of different pieces of earth continents"): slabs of Earth's own land,
   torn out and set down at clashing angles, cloud and all, with deep black gaps between them. Sun from the left; on the night side the gaps glow green and there are still cities lit.
   Earth is the Atlas's own outline, so it costs nothing to carry. Two pictures are made once (what's on top of each slab; how high, how near its edge, where its lights are); then it's one ball, or eighteen loose slabs ---------- */
const BWN = 28, BW_HOME = [[45, -100], [-8, -58], [22, 8], [50, 18], [62, 100], [22, 78], [34, 100], [-25, 134], [72, -40], [-78, 20], [-14, 24], [63, -150], [27, 45], [-36, -66], [41, -4], [6, 18], [16, 102], [54, -72], [12, -72], [35, -112], [58, 30], [-2, 115], [40, 65], [-20, 46], [30, -90], [68, -100], [-30, 145], [48, 125]];
const m3 = { mul: (a, b) => { const o = []; for (let c = 0; c < 3; c++) for (let r = 0; r < 3; r++) o.push(a[r] * b[c * 3] + a[r + 3] * b[c * 3 + 1] + a[r + 6] * b[c * 3 + 2]); return o; }, ap: (m, v) => [0, 1, 2].map(r => m[r] * v[0] + m[r + 3] * v[1] + m[r + 6] * v[2]), T: m => [m[0], m[3], m[6], m[1], m[4], m[7], m[2], m[5], m[8]],
  ax: ([x, y, z], a) => { const c = Math.cos(a), s = Math.sin(a), t = 1 - c; return [t * x * x + c, t * x * y + s * z, t * x * z - s * y, t * x * y - s * z, t * y * y + c, t * y * z + s * x, t * x * z + s * y, t * y * z - s * x, t * z * z + c]; } };
const v3 = { n: v => { const l = Math.hypot(...v) || 1; return v.map(x => x / l); }, x: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], d: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2] };
const BW_SLABS = (() => { let s = 20151; const r = () => (s = s * 16807 % 2147483647) / 2147483647, L = [];
  for (let i = 0; i < BWN; i++) { const y = 1 - (i + .5) / BWN * 2, q = Math.sqrt(1 - y * y), a = i * 2.39996 + .5, c = v3.n([q * Math.cos(a) + (r() - .5) * .30, y + (r() - .5) * .30, q * Math.sin(a) + (r() - .5) * .30]), up = Math.abs(c[1]) > .9 ? [1, 0, 0] : [0, 1, 0], u = v3.n(v3.x(up, c)), w = v3.x(c, u), t = Math.PI / 2 + (r() - .5) * 1.5, ax = u.map((x, k) => x * Math.cos(t) + w[k] * Math.sin(t));
    const [la, lo] = BW_HOME[i].map(x => x * Math.PI / 180), h = [Math.cos(la) * Math.sin(lo), Math.sin(la), Math.cos(la) * Math.cos(lo)], cr = v3.x(c, h), sn = Math.hypot(...cr), to = sn < 1e-4 ? m3.ax([1, 0, 0], 0) : m3.ax(v3.n(cr), Math.atan2(sn, v3.d(c, h)));
    L.push({ c, ax, st: .22 + r() * .62, E: m3.mul(to, m3.ax(c, r() * 6.28)), r: [r(), r(), r(), r()] }); } return L; })();
const BW_NOISE = `float h3(vec3 p){ p=fract(p*vec3(.1031,.1030,.0973)); p+=dot(p,p.yxz+33.33); return fract((p.x+p.y)*p.z); }
  float n3(vec3 p){ vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(mix(h3(i),h3(i+vec3(1.,0.,0.)),f.x),mix(h3(i+vec3(0.,1.,0.)),h3(i+vec3(1.,1.,0.)),f.x),f.y),mix(mix(h3(i+vec3(0.,0.,1.)),h3(i+vec3(1.,0.,1.)),f.x),mix(h3(i+vec3(0.,1.,1.)),h3(i+vec3(1.)),f.x),f.y),f.z); }
  float f3(vec3 p){ float s=0.,a=.5; for(int i=0;i<6;i++){ s+=a*n3(p); p=p*2.03+17.1; a*=.5; } return s; }`;
const BW_BAKE = `precision highp float; varying vec2 u; uniform sampler2D E; uniform float M; uniform vec4 C[${BWN}]; uniform vec3 X[${BWN}]; uniform mat3 Er[${BWN}]; uniform vec4 Q[${BWN}]; ${BW_NOISE}
  vec2 eq(vec3 d){ return vec2(atan(d.x,d.z)/6.2831853+.5,.5-asin(clamp(d.y,-1.,1.))/3.1415927); }
  void main(){ float lo=(u.x-.5)*6.2831853, la=(u.y-.5)*3.1415927; vec3 p=vec3(cos(la)*sin(lo),sin(la),cos(la)*cos(lo));
    float tw=.62*sin(p.y*2.1+.4)+.9*(f3(p*1.3+50.)-.5), tc=cos(tw), ts=sin(tw); vec3 w=vec3(p.x*tc-p.z*ts,p.y,p.x*ts+p.z*tc); w+=.34*(vec3(f3(p*2.2+3.),f3(p*2.2+9.),f3(p*2.2+21.))-.5)+.13*(vec3(f3(p*9.),f3(p*9.+5.),f3(p*9.+11.))-.5)+.05*(vec3(f3(p*30.),f3(p*30.+5.),f3(p*30.+11.))-.5);
    float a=-9.,b=-9.; vec3 ca=vec3(0.),cb=vec3(0.),e=vec3(0.),xa=vec3(0.); vec4 kd=vec4(0.); float id=0.;
    for(int i=0;i<${BWN};i++){ float x=dot(w,X[i]), d=dot(w,C[i].xyz)+C[i].w*x*x; if(d>a){ b=a; cb=ca; a=d; ca=C[i].xyz; e=Er[i]*p; xa=Er[i]*X[i]; kd=Q[i]; id=float(i); } else if(d>b){ b=d; cb=C[i].xyz; } }
    float gap=.017+.115*smoothstep(.44,.72,f3(p*1.7+40.)), ed=(a-b)/length(ca-cb)-gap; ed+=.020*(f3(p*34.)-.5);
    // the land that's on this slab: Earth's, wherever it was torn from
    vec3 q=e; float L=smoothstep(.40,.56,max(texture2D(E,eq(q)).r,smoothstep(.40,.54,f3(q*2.6+70.)))+(f3(q*22.)-.5)*.34), lat=abs(q.y), m=f3(q*4.5+7.), rid=1.-abs(2.*f3(q*8.+31.)-1.), mt=smoothstep(.70,.93,rid)*smoothstep(.42,.60,f3(q*3.1+60.)), fine=f3(q*44.);
    vec3 grass=mix(vec3(.14,.19,.10),vec3(.40,.46,.25),fine), dry=mix(vec3(.58,.31,.16),vec3(.88,.62,.38),fine), rock=mix(vec3(.22,.14,.12),vec3(.60,.42,.37),fine), snow=vec3(.94,.96,.97);
    float arid=smoothstep(.42,.58,m+.24*exp(-pow((lat-.40)/.15,2.))-.02); vec3 wob0=vec3(f3(q*2.4+3.),f3(q*2.4+19.),0.); vec3 land=mix(grass,dry,arid); land=mix(land,rock,mt*.85); land=mix(land,snow,max(smoothstep(.80,.93,lat+(m-.5)*.25),smoothstep(.62,.95,mt)*smoothstep(.45,.75,fine+.12)));
    if(kd.x>.5&&kd.x<1.5) land=mix(vec3(.36,.12,.07),vec3(.74,.33,.18),fine*.7+.3*rid);                          // the red wasteland
    if(kd.x>1.5&&kd.x<2.5) land=mix(vec3(.30,.60,.68),vec3(1.,.97,.92),smoothstep(.34,.56,f3(q*vec3(5.,21.,5.)+wob0*2.)));                                   // the white kingdom
    if(kd.x>.5) L=max(L,smoothstep(.0,.05,ed)*.92);
    vec3 sea=mix(vec3(.05,.24,.31),vec3(.33,.72,.78),smoothstep(.10,.42,texture2D(E,eq(q)).r+(m-.5)*.4)); vec3 c=mix(sea,land,L); c=mix(c,rock,smoothstep(.030,.0,ed+.03*(f3(p*16.)-.5))*.55);
    // its own weather, cut off where the slab is
    vec3 z=q; float st=0.; if(kd.w>.5){ vec3 o=normalize(Er[0]*vec3(0.)+q); float r=acos(clamp(dot(p,normalize(ca*.97+vec3(.10,.05,0.))),-1.,1.)); float s=3.4*exp(-r*5.2); vec3 k=normalize(ca); z=q*cos(s)+cross(normalize(Er[0]*vec3(0.)+e),q)*0.; float cs=cos(s),sn=sin(s); vec3 pp=p*cs+cross(k,p)*sn+k*dot(k,p)*(1.-cs); z=pp; st=exp(-r*4.4)*smoothstep(.0,.05,r); }
    vec3 wv=vec3(f3(z*2.0+2.),f3(z*2.0+13.),f3(z*2.0+27.))-.5; vec3 ln=normalize(xa+1.5*wv); vec3 zs=z+wv*.42; zs-=ln*dot(zs,ln)*.86; float cl=f3(zs*3.6)+.46*(f3(zs*14.+wv*2.)-.5)+.40*(f3(zs*42.)-.5)+.22*(n3(zs*130.)-.5), th=mix(.66,.38,kd.y); float cd=smoothstep(th-.02,th+.26,cl+st*.24); cd*=smoothstep(-.02,.03,ed); 
    float H=(kd.x>1.5&&kd.x<2.5?.35:1.)*.30*L+.42*mt*L+(kd.x>1.5&&kd.x<2.5?.07:.26)*fine*L+.10*cd; vec3 tp=mix(c,vec3(.95,.96,.97),cd*.97); tp*=.90+.22*(n3(zs*70.)-.3);
    // people: lights in clusters, near the coasts
    float ct=L*(1.-cd)*smoothstep(.56,.72,f3(q*6.+80.))*smoothstep(.62,.78,n3(q*120.)*.6+n3(q*61.)*.4); if(kd.x>2.5) ct=max(ct,smoothstep(.01,.05,ed)*smoothstep(.66,.84,n3(q*170.)*.60+f3(q*6.)*.50)); if(kd.x>2.5) tp=mix(vec3(.07,.08,.11),vec3(.34,.32,.34),pow(n3(q*150.),2.));
    c=c; gl_FragColor=M<.5?vec4(tp,clamp(ed*3.+.25,0.,1.)):vec4((id+.5)/${BWN}.,H,ct,f3(p*5.+90.)); }`;
const BW_BALLFS = `precision highp float; varying vec2 u; uniform vec2 R; uniform vec3 C,L; uniform mat3 Vw; uniform float T,Heat,Grn,Atm,Lo,Al,Dk; uniform sampler2D A,B; uniform mat3 Sm[${BWN}]; uniform vec4 Sp[${BWN}]; uniform vec3 Sc[${BWN}]; const vec2 px=vec2(1./2048.,1./1024.);
  vec2 eq(vec3 d){ return vec2(atan(d.x,d.z)/6.2831853+.5,asin(clamp(d.y,-1.,1.))/3.1415927+.5); }
  float hit(vec3 o,vec3 d,float r,float far){ float b=dot(o,d),c=dot(o,o)-r*r,s=b*b-c; return s<0.?-1.:-b+far*sqrt(s); }
  float vein(vec3 n,float k){ float a=texture2D(B,eq(normalize(n.yzx+.0))).a, b=texture2D(B,eq(normalize(n.zxy))).a; return a*.6+b*.4; }
  vec3 floorC(vec3 n,float day){ float v=vein(n,1.), g=smoothstep(.56,.70,v), a1=texture2D(B,eq(n)).a, a2=texture2D(B,eq(normalize(n.yzx))).g, a3=texture2D(B,eq(normalize(n.zxy))).a, hot=max(pow(max(0.,1.-abs(a1-.5)*15.),1.6),max(pow(max(0.,1.-abs(a3-.52)*17.),1.6),pow(max(0.,1.-abs(a2-.30)*13.),2.)*.7))*(.55+.45*smoothstep(.42,.56,v)); vec3 c=vec3(.006,.009,.011)+vec3(.010,.018,.020)*day; c+=vec3(.10,.46,.07)*g*g*Grn*(.40+.25*(1.-day)); float em=smoothstep(.54,.64,vein(n.yxz,1.))*smoothstep(.62,.74,texture2D(B,fract(eq(n)*vec2(31.,31.))).a); c+=vec3(1.,.28,.07)*em*.85*Lo; c=mix(c,vec3(.13,.018,.006)+vec3(1.1,.34,.06)*hot+vec3(.9,.75,.42)*pow(hot,4.)+vec3(.30,.05,.01)*smoothstep(.40,.62,v),Heat); return c; }
  // n: where it is on the slab. N: which way that faces, in the open. dp: how far down its side
  vec3 slab(vec3 n,vec3 N,float dp,float hot,mat3 M){ vec2 e=eq(n); vec4 a=texture2D(A,e),b=texture2D(B,e); float nl=dot(N,L), day=smoothstep(-.06,.42,nl), nt=smoothstep(.10,-.18,nl); vec3 c;
    if(dp<.5){ float hx=texture2D(B,e+vec2(px.x*1.5,0.)).g-texture2D(B,e-vec2(px.x*1.5,0.)).g, hy=texture2D(B,e+vec2(0.,px.y*1.5)).g-texture2D(B,e-vec2(0.,px.y*1.5)).g; vec3 east=normalize(vec3(n.z,0.,-n.x)+1e-4), nor=cross(n,east); vec3 nn=normalize(n-(east*hx/max(.25,sqrt(1.-n.y*n.y))+nor*hy)*1.05); nn=normalize(M*nn); float li=max(0.,dot(nn,L)); c=a.rgb*(.004+1.62*pow(li,.92)); float ed=(a.a-.25)/3.; c*=.55+.45*smoothstep(.0,.014,ed); c+=vec3(1.,.66,.28)*b.b*b.b*nt*.70*Lo; c+=a.rgb*vec3(.010,.022,.010)*Grn*nt; c+=vec3(.08,.42,.07)*Grn*exp(-max(ed,0.)*46.)*.30*smoothstep(.56,.68,vein(n,1.)); }
    else { float s1=texture2D(B,fract(e*vec2(7.,3.5))).g, s2=texture2D(B,fract(e*vec2(23.,11.))).g, s=smoothstep(.15,.75,s1*.45+s2*.55); vec3 rk=mix(vec3(.05,.04,.035),vec3(.46,.35,.29),s)*exp(-dp*.52); c=rk*(.012+1.0*day); c+=vec3(.08,.40,.06)*Grn*(dp/3.)*.12*smoothstep(.56,.68,vein(n,1.)); }
    float ee=max(0.,(a.a-.25)/3.), bn=dp>.5?hot*(.16+.60*b.g):max(exp(-ee*mix(70.,9.,hot))*hot*1.25,smoothstep(.80,1.,hot)*.75); c=mix(c*(1.-.35*hot),mix(vec3(.62,.09,.015),vec3(1.,.66,.26),smoothstep(.30,.95,bn*(.55+.75*b.g))),clamp(bn,0.,1.)); return c; }
  void main(){ vec2 q=vec2(u.x*R.x,(1.-u.y)*R.y)-C.xy; q.y=-q.y; q/=C.z; float r2=dot(q,q), rl=sqrt(r2); vec4 o=vec4(0.); vec3 vo=vec3(q,4.), vd=vec3(0.,0.,-1.); float best=99.; vec3 col=vec3(0.); float cov=0.;
#ifdef LOOSE
    vec3 po=vo*Vw, pd=vd*Vw;
    for(int i=0;i<${BWN};i++){ vec4 sp=Sp[i]; if(sp.w<0.) continue; vec3 so=(po-sp.xyz)*Sm[i], sd=pd*Sm[i]; vec3 cc=so-Sc[i]*.94; if(length(cc-sd*dot(cc,sd))>.86) continue; float want=float(i)+.5;
      for(int k=0;k<5;k++){ float fk=float(k), rr=k<4?1.-fk*.032:.904, t=hit(so,sd,rr,k<4?-1.:1.); if(t<0.||t>best) continue; vec3 n=(so+sd*t)/rr; vec2 e=eq(n); if(abs(texture2D(B,e).r*${BWN}.-want)>.5) continue; float ed=(texture2D(A,e).a-.25)/3.; if(ed<fk*.003) continue; best=t; mat3 M=Vw*Sm[i]; col=slab(n,M*(k<4?n:-n),k<4?fk:3.,sp.w,M); cov=1.; if(k==0) break; } }
    if(Dk>0.){ float t=hit(vo,vd,.90*Dk,-1.); if(t>0.&&t<best){ vec3 N=(vo+vd*t)/(.90*Dk); col=floorC(N*Vw,smoothstep(-.1,.4,dot(N,L))); col*=.35+.65*N.z; cov=1.; } }
#else
    if(r2<1.){ float t0=0.; for(int k=0;k<12;k++){ float dp=float(k)*.0085, rr=1.-dp; if(r2>rr*rr) break; vec3 N=vec3(q,sqrt(rr*rr-r2))/rr, n=N*Vw; float ed=(texture2D(A,eq(n)).a-.25)/3.; float rg=texture2D(B,fract(eq(n)*vec2(19.,9.))).g; if(ed>-dp*(.20+.75*rg)){ col=slab(n,N,k==0?0.:.5+float(k)*.24,0.,Vw); cov=1.; break; } }
      if(cov<.5){ vec3 N=vec3(q,sqrt(max(0.,.81-r2)))/.9; if(r2<.81) col=floorC(N*Vw,smoothstep(-.1,.4,dot(N,L)))*(.45+.55*N.z); else col=vec3(.01,.016,.02); // the far lip throws its shadow on it
        cov=1.; } }
#endif
    float edge=1.-smoothstep(1.-1.6/C.z,1.,rl); 
#ifndef LOOSE
    cov*=edge;
#endif
    vec3 Nr=vec3(q/max(rl,1e-4),0.); float sun=smoothstep(-.25,.75,dot(Nr,normalize(vec3(L.xy,.0)))); if(rl<1.){ float z=sqrt(1.-r2), fr=pow(1.-z,2.6), dl=dot(vec3(q,z),L); col+=vec3(.26,.74,.86)*fr*(.02+.95*smoothstep(-.05,.5,dl))*Atm; float gr=smoothstep(.52,.64,texture2D(B,eq(vec3(q,z)*Vw)).a); col+=vec3(.05,.50,.10)*fr*gr*Grn*Atm*smoothstep(-.5,.2,dl); }
    float d=max(rl-1.,0.); vec3 air=vec3(.30,.78,.92)*(exp(-d*95.)*.80+exp(-d*24.)*.13)*sun*Atm*step(1.-1.6/C.z,rl); float dk=.90*max(Dk,.02); vec3 ht=vec3(1.,.34,.07)*exp(-max(rl-dk,0.)*4.6)*Heat*Dk*.46; float am=max(max(air.r,air.g),air.b);
    col=1.-exp(-col*2.05); col=mix(vec3(dot(col,vec3(.3,.59,.11))),col,1.22); col=max(col,0.); vec3 c=col*cov+(air+ht)*(1.-cov); float al=max(cov,min(1.,max(am,ht.r))); gl_FragColor=vec4(c,al)*Al; }`;
function bwGL(cv) {
  const gl = cv.getContext("webgl", { alpha: true, premultipliedAlpha: true, antialias: false, preserveDrawingBuffer: true }); if (!gl) return null;
  const prog = (fs, df = "") => { const sh = (t, s) => { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) console.error("bw " + gl.getShaderInfoLog(x)); return x; }, p = gl.createProgram(); gl.attachShader(p, sh(gl.VERTEX_SHADER, "attribute vec2 a; varying vec2 u; void main(){ u=a*.5+.5; gl_Position=vec4(a,0.,1.); }")); gl.attachShader(p, sh(gl.FRAGMENT_SHADER, df + fs)); gl.bindAttribLocation(p, 0, "a"); gl.linkProgram(p); const L = {}; return { p, u: n => n in L ? L[n] : (L[n] = gl.getUniformLocation(p, n)) }; };
  const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  const tex = (w, h, src) => { const t = gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D, t); src ? gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src) : gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null); [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, src || w === 2048 && (w & w - 1) === 0 ? gl.REPEAT : gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([k, v]) => gl.texParameteri(gl.TEXTURE_2D, k, v)); return t; };
  return { gl, prog, tex, free: () => { const x = gl.getExtension("WEBGL_lose_context"); if (x) x.loseContext(); } };
}
// one planet for the whole app, drawn wherever it's wanted
function bwPlanet(W, H, k) {
  const cv = document.createElement("canvas"); cv.width = Math.round(W * k); cv.height = Math.round(H * k); const K = bwGL(cv); if (!K) return null; const { gl } = K;
  const ec = document.createElement("canvas"); ec.width = 1024; ec.height = 512; const g = ec.getContext("2d"); g.fillStyle = "#000"; g.fillRect(0, 0, 1024, 512); g.filter = "blur(2.2px)"; g.scale(1024 / 360, 512 / 180); g.fillStyle = "#fff"; g.fill(atlLand());
  const E = K.tex(0, 0, ec), bake = K.prog(BW_BAKE), fb = gl.createFramebuffer(), A = K.tex(2048, 1024), B = K.tex(2048, 1024); gl.useProgram(bake.p); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, E); gl.uniform1i(bake.u("E"), 0);
  BW_SLABS.forEach((s, i) => { gl.uniform4f(bake.u(`C[${i}]`), ...s.c, s.st); gl.uniform3f(bake.u(`X[${i}]`), ...s.ax); gl.uniformMatrix3fv(bake.u(`Er[${i}]`), false, s.E); gl.uniform4f(bake.u(`Q[${i}]`), i === 12 ? 1 : i === 9 ? 2 : i === 21 ? 3 : 0, i === 12 || i === 21 ? .05 : .30 + .70 * s.r[0], 0, i === 3 ? 1 : 0); });
  gl.bindFramebuffer(gl.FRAMEBUFFER, fb); gl.viewport(0, 0, 2048, 1024); [A, B].forEach((t, i) => { gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); gl.uniform1f(bake.u("M"), i); gl.drawArrays(gl.TRIANGLES, 0, 3); }); gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  const P = {}, get = l => P[l] || (P[l] = K.prog(BW_BALLFS, l ? "#define LOOSE\n" : ""));
  // o: at [x, y, radius], turn, lean, heat, green, air, lights, alpha; loose: a function giving each slab's place { m, p, hot } while it's being built
  const draw = o => { const lz = !!o.loose, p = get(lz ? 1 : 0), w = o.W || W, h = o.H || H; gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.useProgram(p.p); const f = (n, ...x) => gl["uniform" + x.length + "f"](p.u(n), ...x);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, A); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, B); gl.uniform1i(p.u("A"), 0); gl.uniform1i(p.u("B"), 1);
    f("R", w, h); f("C", ...o.at); f("L", ...v3.n(o.sun || [-.74, .50, .34])); f("T", o.t || 0); f("Heat", o.heat || 0); f("Grn", o.green ?? 1); f("Atm", o.air ?? 1); f("Lo", o.lights ?? 1); f("Al", o.alpha ?? 1); f("Dk", o.core ?? 1);
    gl.uniformMatrix3fv(p.u("Vw"), false, m3.mul(m3.ax([1, 0, 0], o.lean ?? .30), m3.ax([0, 1, 0], o.turn || 0)));
    if (lz) BW_SLABS.forEach((s, i) => { const z = o.loose(s, i); gl.uniform3f(p.u(`Sc[${i}]`), ...s.c); if (!z) { gl.uniform4f(p.u(`Sp[${i}]`), 0, 0, 0, -1); return; } gl.uniform4f(p.u(`Sp[${i}]`), ...z.p, z.hot); gl.uniformMatrix3fv(p.u(`Sm[${i}]`), false, z.m); });
    gl.drawArrays(gl.TRIANGLES, 0, 3); };
  return { cv, draw, free: K.free, W, H, k };
}
