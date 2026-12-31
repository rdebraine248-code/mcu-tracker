uniform float Bk;
  float n3(vec3 p){ float z=floor(p.z),f=p.z-z; f=f*f*(3.-2.*f); vec2 q=p.xy+z*vec2(37.,17.); return mix(n(q),n(q+vec2(37.,17.)),f); }
  float dens(vec3 p,float fine){ float h=(p.y+1.9)/2.7; if(h<0.||h>1.) return 0.; float b=n3(p*vec3(.40,.44,.40)+vec3(2.,1.,0.))*.60+n3(p*vec3(.95,1.05,.95)+5.)*.30; float d=b-mix(.345,.71,h*h*(1.5-.5*h))-.12*smoothstep(.12,0.,h); if(d<-.12) return 0.; d+=(abs(n3(p*2.1+9.)-.5)*2.-.42)*.12; if(fine>.5) d+=(abs(n3(p*4.7+2.)-.5)*2.-.42)*.066+(n3(p*10.)-.5)*.034; return clamp(d*8.,0.,1.); }
  void main(){ vec2 u=(v-vec2(.5,.40)*R)/(.5*max(R.y,R.x*.62)); u=mat2(cos(Bk),-sin(Bk),sin(Bk),cos(Bk))*u; float e=-u.y;
    vec3 rd=normalize(vec3(u.x,e-.05,1.30)), L=normalize(vec3(.225,.33,1.)), Ls=normalize(vec3(.62,.55,.42)), ro=vec3(1.7,1.22,3.+T*1.35); float cs=dot(rd,L);
    vec3 hz=vec3(.99,.91,.80), md=vec3(.44,.68,.92), zn=vec3(.08,.25,.55); vec3 c=mix(md,zn,smoothstep(.12,.62,rd.y)); c=mix(hz,c,smoothstep(-.05,.26,rd.y)); if(rd.y<0.){ float z=(ro.y+3.2)/-rd.y; vec2 w=ro.xz+rd.xz*z; float r=n(w*vec2(1.6,3.2))*.5+n(w*vec2(5.,9.))*.5; vec3 sea=mix(vec3(.07,.22,.40),vec3(.16,.37,.57),r)+vec3(1.,.86,.66)*smoothstep(.62,.95,r)*pow(max(dot(normalize(vec3(rd.x,-rd.y,rd.z)),L),0.),10.)*.5; c=mix(sea,hz,exp(-pow(-rd.y*4.6,1.2))); }
    if(rd.y>0.){ vec2 q=rd.xz/(rd.y+.14); float ci=fbm(q*vec2(1.3,.50)+vec2(3.3,T*.05)); c=mix(c,vec3(1.,.97,.93),smoothstep(.46,.90,ci+.10*n(q*vec2(8.,2.)))*smoothstep(.05,.24,rd.y)*.42); }
    vec3 sg=vec3(1.,.82,.58)*(pow(max(cs,0.),10.)*.20+pow(max(cs,0.),70.)*.30); c+=sg+vec3(1.,.96,.88)*smoothstep(.9996,.9999,cs)*1.0+vec3(1.,.90,.72)*pow(max(cs,0.),1400.)*.7;
    vec3 acc=vec3(0.); float tr=1., s=max(.25,rd.y<0.?(ro.y-.80)/-rd.y:99.), fs=pow(max(cs,0.),6.); s*=1.+.035*h2(floor(v*3.)+.5);
    for(int i=0;i<72;i++){ if(tr<.02||s>34.) break; vec3 p=ro+rd*s; if(p.y<-1.9) break; float st=.030+s*.021; float d=dens(p,s<11.?1.:0.);
      if(d>.003){ float sh=dens(p+Ls*.13,1.)*.8+dens(p+Ls*.34,0.)*1.1+dens(p+Ls*.72,0.)*.8; float li=exp(-sh*1.75), h=clamp((p.y+1.9)/2.7,0.,1.); vec3 k=mix(vec3(.38,.50,.72)*(.55+.75*h),vec3(1.06,.985,.89),li*(.45+.55*h)); k+=vec3(1.,.80,.55)*li*fs*.28; k=mix(k,hz+sg*.6,1.-exp(-s*.050)); float a=1.-exp(-d*st*13.); acc+=tr*a*k; tr*=1.-a; }
      s+=st*(d>.003?.70:1.5); }
    c=c*tr+acc; gl_FragColor=vec4(c,1.); }
