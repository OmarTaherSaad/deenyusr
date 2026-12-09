/* 2D side-view prayer figure. Math coords: x forward (qibla, screen right), y up.
   Angle convention for every segment: 0 = pointing down, 90 = forward, 180 = up, -90 = backward. */
(function(root){
"use strict";
var L={torso:108,neck:33,ua:64,fa:56,hand:34,thigh:94,shin:90,foot:26,toe:13};
var C={
  robe:"#93a6bd",robeFar:"#7a8fa8",robeLine:"#34445a",fold:"#6f84a0",
  skin:"#f2c29c",skinFar:"#dfad87",skinLine:"#a0674a",
  hair:"#2b2525",cap:"#ffffff",capLine:"#8b95a1",capDot:"#c4ccd6",
  eye:"#2a211b",lip:"#c07a62",blush:"#e8907a"
};
var OW=2; /* outline width */
function rad(a){return a*Math.PI/180;}
function dir(a){var r=rad(a);return [Math.sin(r),-Math.cos(r)];}
function add(p,a,l){var d=dir(a);return [p[0]+d[0]*l,p[1]+d[1]*l];}
function ang(v){return Math.atan2(v[0],-v[1])*180/Math.PI;}
function sub(a,b){return [a[0]-b[0],a[1]-b[1]];}
function len(v){return Math.hypot(v[0],v[1]);}
function lerp(a,b,t){return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t];}

/* Forward kinematics from hip at origin. p = pose (absolute angles). */
function fk(p){
  var J={};J.hip=[0,0];
  J.sh=add(J.hip,p.torso,L.torso);            /* shoulder line, top of torso */
  J.sa=add(J.hip,p.torso,L.torso-10);         /* arm socket */
  J.chest=add(J.hip,p.torso,L.torso*0.62);
  J.head=add(J.sh,p.neckA==null?p.hd:p.neckA,L.neck*0.45);
  J.head=add(J.head,p.hd,L.neck*0.55);
  J.butt=add(J.hip,p.torso-205,11);
  ["R","Lf"].forEach(function(s){
    var g=p[s];
    var k=add(J.hip,g.th,L.thigh),a=add(k,g.sh,L.shin),b=add(a,g.ft,L.foot),t=add(b,g.to,L.toe);
    J[s+"knee"]=k;J[s+"ank"]=a;J[s+"ball"]=b;J[s+"tip"]=t;J[s+"heel"]=add(a,g.ft-105,9);
    J[s+"hem"]=add(k,g.sh,L.shin*(p.stool?0.5:0.9)); /* seated for wudu: thobe pulled up off the shins */
    if(g.fx){["ank","ball","tip","heel"].forEach(function(n){J[s+n]=[J[s+n][0]+g.fx,J[s+n][1]];});}
    if(g.ax!=null){a=[g.ax,g.ay];b=add(a,g.ft,L.foot);t=add(b,g.to,L.toe);J[s+"ank"]=a;J[s+"ball"]=b;J[s+"tip"]=t;J[s+"heel"]=add(a,g.ft-105,9);}
    var A=p["A"+s];
    var ua=L.ua*(A.us||1),fa=L.fa*(A.fs||1);
    var e=add(J.sa,A.ua,ua),w=add(e,A.fa,fa),f=add(w,A.hd,L.hand*(A.hs||1));
    J[s+"elb"]=e;J[s+"wri"]=w;J[s+"fin"]=f;
  });
  /* head contact points */
  J.fore=add(J.head,p.hd-50,21);J.nose=add(J.head,p.hd-92,24);
  return J;
}
/* 2-bone IK: returns {ua,fa} angles; bend=+1 elbow on one side, -1 other */
function ik(sa,target,bend,us,fs){
  var a1=L.ua*(us||1),a2=L.fa*(fs||1),v=sub(target,sa),d=Math.max(1e-3,Math.min(a1+a2-0.01,len(v)));
  var base=ang(v),al=Math.acos(Math.max(-1,Math.min(1,(a1*a1+d*d-a2*a2)/(2*a1*d))))*180/Math.PI;
  var ua=base+bend*al,e=add(sa,ua,a1),w=add(sa,base,d);
  return {ua:ua,fa:ang(sub(w,e))};
}
/* elbow for a wrist target with fixed segment lengths lu, lf, on side sd (+1/-1: sign of the wrist x elbow
   cross product), so arms keep their length mid-move instead of folding up (used by both animation players).
   Between poses whose elbows sit on opposite sides (arm swinging out of the picture plane) sd passes 0 and
   the plain guess G is kept. */
/* 0 for an arm folded flat (over 160 degrees): there the side is unstable, so it is just interpolated */
function side(sa,E,W){var a=sub(W,sa),b=sub(E,sa),c=sub(W,E),f=Math.abs(((ang(c)-ang(b))%360+540)%360-180);
  return f>160?0:a[0]*b[1]-a[1]*b[0]>=0?1:-1;}
function armIK(sa,W,G,lu,lf,sd){
  if(Math.abs(sd)<0.99)return {E:G,W:W};
  var v=sub(W,sa),d=Math.max(1e-3,Math.min(lu+lf-0.01,Math.max(Math.abs(lu-lf)+0.01,len(v)))),u=[v[0]/len(v),v[1]/len(v)];
  var x=(lu*lu-lf*lf+d*d)/(2*d),h=Math.sqrt(Math.max(0,lu*lu-x*x)),m=[sa[0]+u[0]*x,sa[1]+u[1]*x];
  var Wd=[sa[0]+u[0]*d,sa[1]+u[1]*d],E=[m[0]-u[1]*h,m[1]+u[0]*h];
  var b=sub(E,sa);if((v[0]*b[1]-v[1]*b[0]>=0)!==(sd>0))E=[m[0]+u[1]*h,m[1]-u[0]*h];
  return {E:E,W:Wd};
}
/* Place pose: ground the lowest contact on y=0 and keep the near toe tip at x=0 (seated: the seat, so moving a foot does not slide him) */
function place(p){
  var J=fk(p),cs=[["Rtip",3],["Rball",7],["Rheel",6],["Lftip",3],["Lfball",7],["Lfheel",6],["Rknee",15],["Lfknee",15],["butt",12],["fore",3],["nose",3]];
  var m=Infinity;cs.forEach(function(c){var y=J[c[0]][1]-c[1];if(y<m)m=y;});
  var dx=p.stool?100-J.butt[0]:-J.Rtip[0],dy=-m,out={};
  Object.keys(J).forEach(function(k){out[k]=[J[k][0]+dx,J[k][1]+dy];});
  return out;
}

/* ---------- drawing helpers (emit screen coords: y flipped) ---------- */
function S(p){return (p[0]).toFixed(1)+","+(-p[1]).toFixed(1);}
function pl(pts){return "M"+pts.map(S).join("L");}
function smooth(pts,closed){
  var n=pts.length,d="M"+S(pts[0]);
  var g=function(i){return closed?pts[(i+n)%n]:pts[Math.max(0,Math.min(n-1,i))];};
  var last=closed?n:n-1;
  for(var i=0;i<last;i++){
    var p0=g(i-1),p1=g(i),p2=g(i+1),p3=g(i+2);
    var c1=[p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6],c2=[p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6];
    d+="C"+S(c1)+" "+S(c2)+" "+S(p2);
  }
  return d+(closed?"Z":"");
}
function stroke(d,col,w,extra){return '<path d="'+d+'" fill="none" stroke="'+col+'" stroke-width="'+w+'" stroke-linecap="round" stroke-linejoin="round"'+(extra||"")+'/>';}
function fill(d,col,line,w){return '<path d="'+d+'" fill="'+col+'"'+(line?' stroke="'+line+'" stroke-width="'+(w||OW)+'" stroke-linejoin="round"':'')+'/>';}
/* group of thick strokes + polygons that merge into one outlined silhouette */
function blob(parts,col,line){
  var o="",f="";
  parts.forEach(function(q){
    if(q.poly){o+=fill(pl(q.poly)+"Z",line,line,OW*2);f+=fill(pl(q.poly)+"Z",col,col,1);}
    else{o+=stroke(q.d,line,q.w+OW*2);f+=stroke(q.d,col,q.w);}
  });
  return o+f;
}
function hull(P){
  P=P.slice().sort(function(a,b){return a[0]-b[0]||a[1]-b[1];});
  var cr=function(o,a,b){return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);},lo=[],up=[];
  P.forEach(function(p){while(lo.length>=2&&cr(lo[lo.length-2],lo[lo.length-1],p)<=0)lo.pop();lo.push(p);});
  P.slice().reverse().forEach(function(p){while(up.length>=2&&cr(up[up.length-2],up[up.length-1],p)<=0)up.pop();up.push(p);});
  return lo.slice(0,-1).concat(up.slice(0,-1));
}
function perp(a,b,r){var v=sub(b,a),l=len(v)||1;return [-v[1]/l*r,v[0]/l*r];}
function off(p,o,s){return [p[0]+o[0]*s,p[1]+o[1]*s];}

/* local -> world for a frame at origin o with "up" angle a (segment angle), x local = side */
function frame(o,a,sx,k){var u=dir(a),v=[u[1],-u[0]];sx=sx||1;k=k||1;return function(q){return [o[0]+(u[0]*q[1]+v[0]*q[0]*sx)*k,o[1]+(u[1]*q[1]+v[1]*q[0]*sx)*k];};}

/* ---------- hand ---------- */
/* Side views. Local coords: y runs from the wrist (0) to the fingertips (~35); for a hand pointing down, +x is backward.
   Each shape is a palm polygon plus finger/thumb chains [[x,y]...] with radii; they merge into one outlined silhouette.
   hang  = arm hanging, back of hand toward camera, thumb in front, fingers gently curled
   edge  = palm facing the qibla, fingers together and up (takbir); seen from the little-finger edge
   flat  = palm down on floor or thigh, fingers together and forward
   knee  = palm on the kneecap, fingers spread and curling over it
   fold  = right hand laid on the left wrist at the chest, fingers across the body (foreshortened)
   point = tashahhud: little and ring fingers closed, thumb and middle finger in a ring, index extended */
var HAND={
  hang:{palm:[[-5.6,0],[-6.6,7],[-6.8,15],[-5.2,19],[5.6,19],[6.6,14],[6.6,6],[5.8,0]],
        fing:[[[-4.3,17],[-4.6,27],[-5.4,31.5]],[[-1.4,18],[-1.6,29],[-2.4,34]],[[1.5,18],[1.5,29],[0.8,33.5]],[[4.4,17],[4.5,26.5],[3.9,30.5]]],
        fr:[2.05,1.75],
        thumb:[[-5.6,5],[-9.4,12],[-9.6,18.5]],tr:[2.9,2.3],thumbUnder:true,
        ln:[[[-2.9,20],[-3.3,30]],[[0.05,20.5],[-0.3,31.5]],[[3,20],[2.6,29.5]]]},
  edge:{palm:[[-4.6,0],[-5.2,9],[-5.3,18],[-5,26],[-4.2,31.5],[-2.2,35],[0.8,35.4],[3.1,33.4],[4.2,28],[4.7,18],[4.7,8],[4.2,0]],
        thumb:[[4.2,5.5],[8,11],[8.6,16.5]],tr:[2.7,2.2],
        ln:[[[-3.6,22.5],[3.6,23.3]],[[-3.2,28.5],[3.4,29.2]]]},
  flat:{palm:[[-4.4,0],[-5,8],[-5.4,16],[-5.2,22],[-4.4,28],[-3.2,32.6],[-1,35.2],[1.8,35],[3.4,32],[4,26],[4.4,17],[4.4,8],[4,0]],
        ln:[[[-1.8,22],[-1.4,33]],[[1.2,21],[1.6,32.8]],[[3.1,27.5],[1.9,31.5]]]},
  knee:{palm:[[-4.6,0],[-5.4,8],[-5.8,16],[-5.4,22],[4.6,21],[4.6,9],[4.2,0]],
        fing:[[[-3.6,20],[-2,27],[1.8,31.5]],[[-0.6,20.5],[1.6,28],[5.4,31.8]],[[2.2,20],[4.6,26.4],[7.6,28.6]]],
        fr:[2.2,1.8],
        ln:[]},
  fold:{palm:[[-7,0],[-7.8,6],[-7.4,10],[7.4,10],[7.8,6],[7,0]],
        fing:[[[-5.4,9],[-5.4,14.2]],[[-1.8,9],[-1.8,15.8]],[[1.8,9],[1.8,15.4]],[[5.4,9],[5.2,13.6]]],
        fr:[1.95,1.8],
        ln:[[[-3.6,10],[-3.6,14]],[[0,10],[0,15.2]],[[3.6,10],[3.6,14.4]]]},
  point:{palm:[[-5.2,0],[-6.6,7],[-6.4,13.5],[-3.6,18.2],[1.6,19.8],[6.4,17.6],[8.6,11.6],[8.2,4],[5.2,0]],
        fing:[[[-3.8,13],[-3.8,24],[-3.1,35]]],fr:[2.3,1.95],
        ring:[3.4,14.6,2.5],
        ln:[[[1,8],[7.6,9.6]],[[1.6,12.2],[7.4,13.6]]]}
};
/* merged silhouette from capsule chains and polygons (local -> world via T) */
function chainCaps(T,pts,r){var o=[];for(var i=0;i<pts.length-1;i++){var t0=i/(pts.length-1),t1=(i+1)/(pts.length-1);
  o.push({poly:capsule(T(pts[i]),T(pts[i+1]),r[0]+(r[1]-r[0])*t0,r[0]+(r[1]-r[0])*t1)});}return o;}
function blobW(parts,col,line,w){
  var o="",f="";parts.forEach(function(q){var d=smooth(q.poly,true);o+=fill(d,line,line,w*2);f+=fill(d,col,col,0.5);});
  return o+f;
}
function hand(w,a,state,col,thumb,scale){
  var sh=HAND[state]||HAND.hang,s=scale||1,Tf=frame(w,a,thumb||1);
  var T=function(p){return Tf([p[0]*s,p[1]*s]);},h="",lw=1.25;
  var parts=[{poly:sh.palm.map(T)}];
  (sh.fing||[]).forEach(function(c){parts=parts.concat(chainCaps(T,c,sh.fr));});
  var th=sh.thumb?chainCaps(T,sh.thumb,sh.tr):[];
  if(sh.thumbUnder&&th.length)h+=blobW(th,col,C.skinLine,lw);
  h+=blobW(parts,col,C.skinLine,lw);
  if(!sh.thumbUnder&&th.length)h+=blobW(th,col,C.skinLine,lw);
  (sh.ln||[]).forEach(function(l){h+=stroke(pl(l.map(T)),C.skinLine,0.9,' opacity=".55"');});
  if(sh.ring){var c=T([sh.ring[0],sh.ring[1]]);h+='<circle cx="'+c[0].toFixed(1)+'" cy="'+(-c[1]).toFixed(1)+'" r="'+(sh.ring[2]*s).toFixed(1)+'" fill="none" stroke="'+C.skinLine+'" stroke-width="1.1" opacity=".75"/>';}
  return h;
}

/* ---------- head ---------- */
var HK=1.26;
function dot(p,r,col,op){return '<circle cx="'+p[0].toFixed(1)+'" cy="'+(-p[1]).toFixed(1)+'" r="'+r+'" fill="'+col+'"'+(op?' opacity="'+op+'"':'')+'/>';}
function ell(p,rx,ry,col,op,rot){return '<ellipse cx="'+p[0].toFixed(1)+'" cy="'+(-p[1]).toFixed(1)+'" rx="'+rx+'" ry="'+ry+'" fill="'+col+'"'+(op?' opacity="'+op+'"':'')+(rot!=null?' transform="rotate('+rot.toFixed(1)+' '+p[0].toFixed(1)+' '+(-p[1]).toFixed(1)+')"':'')+'/>';}
/* kufi dome: arc from the back rim over the top to the front rim, closed along the rim; dots inside */
function kufi(T,q,arc,rim,band,dots){
  var cap=[];for(var i=0;i<=18;i++){var t=rad(arc.a0-i*(arc.a0-arc.a1)/18);cap.push([arc.cx+Math.cos(t)*arc.rx,arc.cy+Math.sin(t)*arc.ry]);}
  var h=fill(smooth(q(cap.concat(rim)),true),C.cap,C.capLine,1.8);
  h+=stroke(smooth(q(band),false),C.capLine,1.1,' opacity=".55"');
  dots.forEach(function(d){h+=dot(T(d),0.85,C.capDot);});
  return h;
}
function capDots(cx,cy,rx,ry,y0){var o=[];for(var r=0;r<5;r++)for(var k=-5;k<=5;k++){var x=cx+k*5.2+(r%2)*2.6,y=y0+3.4+r*3.6;
  if(Math.pow((x-cx)/(rx-2.5),2)+Math.pow((y-cy)/(ry-2.5),2)<1)o.push([x,y]);}return o;}
function headProfile(c,a,sx,bare){
  var T=frame(c,a,sx,HK),q=function(pts){return pts.map(T);},h="";
  var face=q([[-15,-11],[-19,-3],[-20,6],[-17,14],[-9,20],[2,22],[11,19.5],[16.5,13],[18.6,6.5],[19.2,2.5],[22.4,-3],[21.8,-5],[19.4,-5.8],
              [18.6,-8.4],[17.4,-10.3],[17.6,-12.6],[15.4,-15.8],[10.6,-17.6],[4.6,-17.2],[-0.8,-15],[-7,-13]]);
  h+=fill(smooth(face,true),C.skin,C.skinLine,1.8);
  if(bare){var sk=[[17,12],[16,17.5],[12.4,22.2],[5,25],[-3,25.6],[-11,23.4],[-17,18.4],[-20.6,11.5],[-20.9,6]]; /* round skull */
    h+=fill(smooth(q(sk.concat([[-12,4],[8,6]])),true),C.skin)+stroke(smooth(q(sk),false),C.skinLine,1.8);}
  /* short hair at the back and a small sideburn, under the kufi */
  h+=fill(smooth(q([[-20.6,7],[-20.9,0.5],[-18.6,-5],[-15,-6.8],[-12,-3.6],[-9.6,1.8],[-4.5,4.6],[0.2,5.4],[1.6,8.8],[-7,10],[-15,9.5]]),true),C.hair,C.hair,0.6);
  h+=fill(smooth(q([[-0.4,8.6],[0.4,1.4],[2.6,0.4],[3.2,8.8]]),true),C.hair,C.hair,0.6);
  /* ear */
  h+=fill(smooth(q([[-3,4.2],[-7.2,5],[-10,1.6],[-9.8,-3.6],[-7,-7.6],[-3.6,-6.6],[-2.6,-1]]),true),C.skin,C.skinLine,1.6);
  h+=stroke(smooth(q([[-4.6,1.6],[-7.4,1],[-7.3,-3],[-5,-4.6]]),false),C.skinLine,1,' opacity=".55"');
  /* eye (lowered), lid, brow, nostril, mouth, cheek */
  h+=ell(T([12.6,2.9]),1.55,2.05,C.eye,null,-a+180);
  h+=stroke(smooth(q([[10.2,4.4],[12.7,5.5],[15.1,4.3]]),false),C.skinLine,1.1);
  h+=stroke(smooth(q([[9.4,8.8],[13,10],[16.6,9.2]]),false),C.hair,2);
  h+=stroke(pl(q([[20,-4.6],[18.8,-4.2]])),C.skinLine,1,' opacity=".5"');
  h+=stroke(smooth(q([[14.6,-10.7],[15.8,-11.1],[16.9,-10.6]]),false),C.lip,1.4);
  h+=ell(T([10.5,-5]),4,2.4,C.blush,".3",180-a);
  /* kufi */
  var arc={cx:-2,cy:6.5,rx:21.6,ry:19,a0:172,a1:18};
  /* bare head (kufi taken off to wipe the head in wudu): short hair above the hairline, on the skull drawn first */
  if(bare)return h+fill(smooth(q([[15,16],[14.4,19.6],[11.6,23.6],[5,26.6],[-3,27.2],[-11.5,24.8],[-17.8,19.4],[-21.6,12],[-21.8,5],
      [-18,7],[-12,9.8],[-6,10.4],[1,9.6],[4,11],[8,13.5],[11,15]]),true),C.hair,C.hair,0.6);
  h+=kufi(T,q,arc,[[17,11],[3,9.6],[-10,8.2],[-21.4,6]],[[-21,8.2],[-8,10.6],[4,12],[16.6,12.8]],capDots(-2,6.5,21.6,19,12));
  return h;
}
function headFront(c,a,sx){
  var T=frame(c,a,sx,HK),q=function(pts){return pts.map(T);},h="";
  [-1,1].forEach(function(s){h+=fill(smooth(q([[s*15.5,4.5],[s*20.6,3.8],[s*21.2,-2],[s*19,-6.4],[s*15.5,-6]]),true),C.skin,C.skinLine,1.6);
    h+=stroke(smooth(q([[s*17,1.6],[s*19.2,0.4],[s*18.4,-3.4]]),false),C.skinLine,1,' opacity=".5"');});
  h+=fill(smooth(q([[-16.4,7],[-16.6,-3],[-14.4,-11.5],[-8.6,-17.6],[0,-19.8],[8.6,-17.6],[14.4,-11.5],[16.6,-3],[16.4,7],[12,12],[0,13],[-12,12]]),true),C.skin,C.skinLine,1.8);
  [-1,1].forEach(function(s){h+=fill(smooth(q([[s*16.6,8.6],[s*16.9,3.4],[s*15.6,0.6],[s*14.6,4],[s*14.2,8.8]]),true),C.hair,C.hair,0.6);});
  [-1,1].forEach(function(s){
    h+=ell(T([s*6.4,0.6]),1.8,2.3,C.eye,null,180-a);h+=dot(T([s*6.4+0.6,1.4]),0.55,"#fff");
    h+=stroke(smooth(q([[s*3.4,5.4],[s*6.6,6.6],[s*9.8,5.6]]),false),C.hair,2);
    h+=ell(T([s*9.6,-6.4]),3.4,2,C.blush,".3",180-a);});
  h+=stroke(smooth(q([[0.6,-1.6],[1.4,-5.6],[-0.4,-6.4]]),false),C.skinLine,1.1,' opacity=".6"');
  h+=stroke(smooth(q([[-4.2,-10.6],[0,-12.4],[4.2,-10.6]]),false),C.lip,1.5);
  h+=kufi(T,q,{cx:0,cy:7,rx:18.6,ry:16.5,a0:174,a1:6},[[17.8,9],[0,11],[-17.8,9]],[[-17.6,11.4],[0,13.6],[17.6,11.4]],capDots(0,7,18.6,16.5,13.5));
  return h;
}
function headBack(c,a,sx){
  var T=frame(c,a,sx,HK),q=function(pts){return pts.map(T);},h="";
  [-1,1].forEach(function(s){h+=fill(smooth(q([[s*15.5,4.5],[s*20.6,3.8],[s*21.2,-2],[s*19,-6.4],[s*15.5,-6]]),true),C.skin,C.skinLine,1.6);});
  h+=fill(smooth(q([[-16.4,7],[-16.6,-3],[-14,-11.5],[-8,-16.4],[0,-17.6],[8,-16.4],[14,-11.5],[16.6,-3],[16.4,7],[12,12],[0,13],[-12,12]]),true),C.skin,C.skinLine,1.8);
  h+=fill(smooth(q([[-16.6,9],[-16.8,2],[-15,-3.4],[-8,-5.8],[0,-6.4],[8,-5.8],[15,-3.4],[16.8,2],[16.6,9],[0,11]]),true),C.hair,C.hair,0.6);
  h+=kufi(T,q,{cx:0,cy:7,rx:18.6,ry:16.5,a0:174,a1:6},[[17.8,9],[0,11],[-17.8,9]],[[-17.6,11.4],[0,13.6],[17.6,11.4]],capDots(0,7,18.6,16.5,13.5));
  return h;
}
function head(J,p){
  var t=p.turn||0,c=J.head,a=p.hd,at=Math.abs(t);
  /* turning: cross-fade profile and front/back views instead of squashing one flat */
  if(at<0.02)return headProfile(c,a,1,p.bare);
  var other=t>0?headFront:headBack,po=Math.max(0,Math.min(1,(0.55-at)/0.12)),fo=Math.max(0,Math.min(1,(at-0.45)/0.12)),h="";
  if(po>0)h+='<g opacity="'+po.toFixed(2)+'">'+headProfile(c,a,1-0.25*at)+'</g>';
  if(fo>0)h+='<g opacity="'+fo.toFixed(2)+'">'+other(c,a,0.8+0.2*at)+'</g>';
  return h;
}

/* ---------- shapes ---------- */
/* tapered capsule from a (radius r1) to b (radius r2) as a polygon */
function capsule(a,b,r1,r2){
  var v=sub(b,a),l=len(v)||1,u=[v[0]/l,v[1]/l],n=[-u[1],u[0]],pts=[],i,t;
  for(i=0;i<=8;i++){t=-Math.PI/2+Math.PI*i/8;pts.push([b[0]+(u[0]*Math.cos(t)+n[0]*Math.sin(t))*r2,b[1]+(u[1]*Math.cos(t)+n[1]*Math.sin(t))*r2]);}
  for(i=0;i<=8;i++){t=Math.PI/2+Math.PI*i/8;pts.push([a[0]+(u[0]*Math.cos(t)+n[0]*Math.sin(t))*r1,a[1]+(u[1]*Math.cos(t)+n[1]*Math.sin(t))*r1]);}
  return pts;
}
function blob2(parts,col,line,shade){
  var o="",f="",d=parts.map(function(q){return q.poly?smooth(q.poly,true):smooth(q,true);});
  d.forEach(function(x){o+=fill(x,line,line,OW*2);});
  d.forEach(function(x){f+=fill(x,col,col,0.6);});
  return o+f+(shade||"");
}
/* ---------- feet ---------- */
function foot(J,s,col){
  var A=J[s+"ank"],B=J[s+"ball"],T=J[s+"tip"],H=J[s+"heel"];
  var parts=[{poly:capsule(H,B,5.8,5)},{poly:capsule(A,B,6.2,4.9)},{poly:capsule(B,T,4.4,3.3)},{poly:capsule(A,H,5.8,5.4)}];
  var h=blobW(parts,col,C.skinLine,1.3);
  /* toe creases and a toenail hint at the big toe */
  var o=perp(B,T,3);[-1,0,1].forEach(function(i){var m=lerp(B,T,.5);h+=stroke(pl([off(m,o,i*.7),off(lerp(B,T,.9),o,i*.6)]),C.skinLine,0.8,' opacity=".4"');});
  h+=stroke(pl([lerp(A,H,.15),lerp(A,B,.45)]),C.skinLine,0.8,' opacity=".25"');
  return h;
}
/* ---------- arm (sleeve + hand) ---------- */
function arm(J,p,s,robe,skin){
  var A=p["A"+s],h="";
  var E=J[s+"elb"],W=J[s+"wri"],cuff=lerp(E,W,A.roll>0.5?0.14:0.86);
  /* sleeve rolled up past the elbow (wudu): bare forearm under it */
  if(A.roll>0.5)h+=blob2([capsule(E,W,6.6,5.2)],skin,C.skinLine);
  h+=blob2([capsule(J.sa,E,11.6,10),capsule(E,cuff,10,9.4)],robe,C.robeLine);
  /* cuff seam and a soft highlight along the upper arm */
  var o=perp(E,cuff,9.4);h+=stroke(pl([off(lerp(E,cuff,.86),o,1),off(lerp(E,cuff,.86),o,-1)]),C.robeLine,1.2,' opacity=".5"');
  h+=stroke(pl([off(lerp(J.sa,E,.18),perp(J.sa,E,5),1),off(lerp(J.sa,E,.82),perp(J.sa,E,5),1)]),"#ffffff",2.4,' opacity=".16"');
  h+=hand(W,A.hd,A.st||"hang",skin,1,A.hs);
  return h;
}
/* ---------- robe body ---------- */
/* torso cross-section along the spine: [fraction of torso, half-width toward back, half-width toward front];
   rounded, sloping shoulders at the top */
function torsoPoly(J,p){
  var H=J.hip,prof=[[0,26,25],[0.3,25,24.5],[0.6,24.5,25.5],[0.8,23,23.5],[0.92,18.5,18],[1,10,10]];
  var u=dir(p.torso),n=[u[1],-u[0]];/* n: toward back */
  var back=[],front=[];
  prof.forEach(function(q){var c=add(H,p.torso,L.torso*q[0]);back.push([c[0]+n[0]*q[1],c[1]+n[1]*q[1]]);front.push([c[0]-n[0]*q[2],c[1]-n[1]*q[2]]);});
  return back.concat(front.reverse());
}
function body(J,p,col){
  /* one continuous thobe: torso, seat, thighs and shins merge into one silhouette, slightly A-line to the hem */
  var parts=[{poly:torsoPoly(J,p)}];
  parts.push({poly:capsule(J.hip,J.butt,19,13)});
  ["Lf","R"].forEach(function(s){parts.push({poly:capsule(J.hip,J[s+"knee"],24.5,17.5)});parts.push({poly:capsule(J[s+"knee"],J[s+"hem"],17,17)});});
  var pts=p.stool?[J.hip]:[J.butt,J.hip]; /* on a stool the thobe hangs from the thighs, not from the seat */
  ["Lf","R"].forEach(function(s){
    var k=J[s+"knee"],m=J[s+"hem"],o=perp(k,m,14);
    var fl=Math.abs(k[1]-m[1])>60?1.6:1.3,m2=lerp(k,m,1.1);pts.push(off(k,o,1.2),off(k,o,-1.2),off(m2,o,fl),off(m2,o,-fl));
    var o2=perp(J.hip,k,23);pts.push(off(lerp(J.hip,k,.5),o2,1),off(lerp(J.hip,k,.5),o2,-1));
  });
  parts.push({poly:hull(pts)});
  var o="",f="";
  parts.forEach(function(q){var d=q.poly.length>12&&q!==parts[parts.length-1]?smooth(q.poly,true):pl(q.poly)+"Z";o+=fill(d,C.robeLine,C.robeLine,OW*2);f+=fill(d,col,col,0.6);});
  var h=o+f;
  /* soft shading down the back and a light edge down the front */
  var u=dir(p.torso),n=[u[1],-u[0]];
  var b1=add(J.hip,p.torso,6),b2=add(J.hip,p.torso,L.torso*0.88);
  h+=stroke(pl([[b1[0]+n[0]*19,b1[1]+n[1]*19],[b2[0]+n[0]*16,b2[1]+n[1]*16]]),C.robeFar,7,' opacity=".3"');
  var f1=add(J.hip,p.torso,14),f2=add(J.hip,p.torso,L.torso*0.8);
  h+=stroke(pl([[f1[0]-n[0]*20,f1[1]-n[1]*20],[f2[0]-n[0]*18.5,f2[1]-n[1]*18.5]]),"#ffffff",3,' opacity=".14"');
  /* mandarin collar band and front placket */
  var cb=add(J.sh,p.torso+180,1),c1=add(cb,p.torso-90,10),c2=add(cb,p.torso+90,9.5);
  h+=fill(smooth([c1,add(c1,p.torso,5.5),add(c2,p.torso,5),c2],true),col,C.robeLine,1.5);
  var pk=add(J.sh,p.torso-90,13);
  h+=stroke(pl([add(pk,p.torso+180,4),add(pk,p.torso+180,34)]),C.robeLine,1.2,' opacity=".45"');
  /* folds on the near thigh and shin */
  ["R"].forEach(function(s){var k=J[s+"knee"],mid=lerp(J.hip,k,.55),q=perp(J.hip,k,9);
    h+=stroke(smooth([off(lerp(J.hip,k,.25),q,1),off(mid,q,1.35),off(lerp(J.hip,k,.9),q,1)],false),C.fold,1.6,' opacity=".6"');
    var m=J[s+"hem"],kk=J[s+"knee"],q2=perp(kk,m,13);
    h+=stroke(pl([off(lerp(kk,m,.5),q2,-.35),off(lerp(kk,m,.95),q2,-.85)]),C.fold,1.3,' opacity=".5"');});
  return h;
}
function shadow(J){
  var xs=["Rtip","Rheel","Lftip","Rknee","Lfknee","butt","fore","Rfin","Lffin"].map(function(k){return J[k];}).filter(function(q){return q[1]<30;}).map(function(q){return q[0];});
  if(!xs.length)return "";
  var a=Math.min.apply(null,xs)-14,b=Math.max.apply(null,xs)+14;
  return '<ellipse cx="'+((a+b)/2).toFixed(1)+'" cy="2" rx="'+((b-a)/2).toFixed(1)+'" ry="6" fill="#5b4a35" opacity=".18"/>';
}
/* ---------- full figure ---------- */
function figure(p){
  var J=place(p),h="";
  h+=shadow(J);
  h+=arm(J,p,"Lf",C.robeFar,C.skinFar);
  if(p.stool)h+=blob2([capsule(J.Lfknee,J.Lfank,7.5,6)],C.skinFar,C.skinLine);
  if(!p.leftFootFront)h+=foot(J,"Lf",C.skinFar);
  h+=blob2([capsule(add(J.sh,p.torso+180,4),J.head,9,8.5)],C.skin,C.skinLine);
  if(p.stool)h+=blob2([capsule(J.Rknee,J.Rank,7.5,6)],C.skin,C.skinLine); /* bare shins under the pulled-up thobe */
  h+=body(J,p,C.robe);
  h+=foot(J,"R",C.skin);
  if(p.leftFootFront)h+=foot(J,"Lf",C.skin);
  h+=head(J,p);
  h+=arm(J,p,"R",C.robe,C.skin);
  return {svg:h,J:J};
}
/* ---------- scene: wall, qibla niche, carpet ---------- */
function scene(x0,w,top,floorH){
  var g="";
  g+='<defs><linearGradient id="sw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7f1e6"/><stop offset="1" stop-color="#ece2d0"/></linearGradient>'+
     '<linearGradient id="sf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cdb790"/><stop offset="1" stop-color="#bfa67c"/></linearGradient></defs>';
  g+='<rect x="'+x0+'" y="'+(-top)+'" width="'+w+'" height="'+top+'" fill="url(#sw)"/>';
  var mx=arguments[4]!=null?arguments[4]:x0+w-46;
  g+='<path d="M'+(mx-30)+',0 L'+(mx-30)+',-150 Q'+(mx-30)+',-196 '+mx+',-214 Q'+(mx+30)+',-196 '+(mx+30)+',-150 L'+(mx+30)+',0Z" fill="#e6d8bf" stroke="#cdb995" stroke-width="2"/>';
  g+='<path d="M'+(mx-20)+',0 L'+(mx-20)+',-146 Q'+(mx-20)+',-180 '+mx+',-194 Q'+(mx+20)+',-180 '+(mx+20)+',-146 L'+(mx+20)+',0Z" fill="#ddcca9"/>';
  g+='<rect x="'+x0+'" y="-6" width="'+w+'" height="6" fill="#e2d4bb"/>';
  g+='<rect x="'+x0+'" y="0" width="'+w+'" height="'+floorH+'" fill="url(#sf)"/>';
  for(var i=0;i<4;i++)g+='<line x1="'+x0+'" x2="'+(x0+w)+'" y1="'+(6+i*9)+'" y2="'+(6+i*9)+'" stroke="#b49a70" stroke-width="1" opacity=".35"/>';
  return g;
}
var api={armIK:armIK,side:side,headFront:headFront,scene:scene,L:L,C:C,fk:fk,ik:ik,place:place,figure:figure,dir:dir,add:add,ang:ang,sub:sub,len:len,lerp:lerp};
if(typeof module!=="undefined")module.exports=api;else root.SalahRig=api;
})(this);
