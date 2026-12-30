// Hold the bar code on your file and it goes the other way round here (owner, 30 December 2026: "for Hydra, I would like the asset egg to be reversed. So when you skin it, it becomes blue shield, and then the red guardian
// shield comes in and hits a back red"): what's under a HYDRA soldier's file is S.H.I.E.L.D.'s, blue, the page as S.H.I.E.L.D. has it, with the same person on it. Then Red Guardian's shield, off the same four walls, and it's HYDRA's again.
// The egg is the app's own (hydra(), in the page): this is only what it's given (THEMES.glance and hydraTurn in switch.js)
HSKIN.under = {
  // white that leans blue where the light's been, and a hit that gives off red
  wash: ".004,.02,.05", ring: "1.,.24,.16", beam: "vec3(1.,.80,.76)", glow: "vec3(1.,.16,.10)", spark: ["255,240,232", "255,96,60"],
  words: ({ ttl, lvl, say2 }) => { ttl.textContent = "S.H.I.E.L.D."; lvl.textContent = "Undercover"; say2("Cover blown"); },
  // Red Guardian's: a bare metal plate cut in panels, a big star on it with a ridge down the middle of each arm and a thick red line round it, and a red rim with a dark block set in it at each of the star's points
  disc: s => s.slice(0, s.indexOf("vec3 bev=")) + `float e=9., ta=mod(atan(l.x,-l.y)+.628319,1.256637)-.628319, so=-star(l.xy,.80), sv=0.; vec3 red=vec3(.60,.028,.034), dk=vec3(.085,.09,.10), pl=vec3(.60,.62,.645), k=vec3(0.);
    if(!back){ for(int i=0;i<4;i++){ float q=i==0?.835:i==1?.72:i==2?.60:.48, x=r-q; if(i>0&&(so>-.03||abs(ta)<.20||abs(ta)>.57)) continue; if(abs(x)<.013) n1=normalize(n1+vec3(rr*sign(x)*(i==0?.42:.26)*(1.-abs(x)/.013),0.)); e=min(e,i==0?abs(x):abs(x)+.004); }
      if(r<.835&&so<-.03){ float x=min(abs(abs(ta)-.20),abs(abs(ta)-.57))*r; e=min(e,x+.004); }
      if(so>.09&&Sp<.5) n1=normalize(n1+vec3(cos(an+1.5708),sin(an+1.5708),0.)*.24*sign(ta));
      for(int j=0;j<6;j++){ float a6=(float(j)-2.5)*.045*Sp; vec2 m=mat2(cos(a6),sin(a6),-sin(a6),cos(a6))*l.xy; float t=mod(atan(m.x,-m.y)+.628319,1.256637)-.628319, o=smoothstep(-.012,.012,-star(m,.80)), i=smoothstep(-.012,.012,-star(m,.80)-.052), bl=smoothstep(.135,.118,abs(t))*step(.85,r);
        vec3 w=r>.835?mix(red,dk,bl):pl; float g=r>.835?.25*bl:1.; w=mix(w,red,o); g=mix(g,0.,o); w=mix(w,t>0.?vec3(.86,.87,.89):vec3(.40,.415,.44),i); g=mix(g,1.,i); k+=w/6.; sv+=g/6.; } }
    ` + s.slice(s.indexOf("if(back)")).replace("rim*.8", "rim*.55")
};
