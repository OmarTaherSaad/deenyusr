/* 2D side-view prayer figure. Math coords: x forward (qibla, screen right), y up.
   Angle convention for every segment: 0 = pointing down, 90 = forward, 180 = up, -90 = backward. */
(function(root){
"use strict";
var L={torso:108,neck:33,ua:64,fa:56,hand:34,thigh:94,shin:90,foot:26,toe:13};
var C={
  robe:"#a7bccf",robeFar:"#8aa1b6",robeLine:"#33465b",fold:"#7f97ad",
  skin:"#e9b892",skinFar:"#d6a17b",skinLine:"#9a5d3c",
  beard:"#3b2b21",hair:"#3a2c23",cap:"#fbfaf5",capLine:"#7c8894",capDot:"#d9dde2",
  eye:"#2a211b",lip:"#b8735a"
};
var OW=3; /* outline width */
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
    J[s+"hem"]=add(k,g.sh,L.shin*0.9);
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
/* Place pose: ground the lowest contact on y=0 and keep the near toe tip at x=0 */
function place(p){
  var J=fk(p),cs=[["Rtip",3],["Rball",7],["Rheel",6],["Lftip",3],["Lfball",7],["Lfheel",6],["Rknee",15],["Lfknee",15],["butt",12],["fore",3],["nose",3]];
  var m=Infinity;cs.forEach(function(c){var y=J[c[0]][1]-c[1];if(y<m)m=y;});
  var dx=-J.Rtip[0],dy=-m,out={};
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
/* Side views. Local coords: y runs from wrist (0) to fingertips (~35); for a hand pointing down, +x is backward.
   hang  = arm hanging, back of hand toward camera, thumb in front
   edge  = palm facing the qibla, fingers up (takbir); seen from the little-finger edge
   flat  = palm down on floor or thigh, fingers forward
   knee  = palm cupping the kneecap, fingers curling over it
   fold  = right hand laid on the left wrist at the chest, fingers pointing across the body
   point = tashahhud: fingers curled, index extended along the thigh */
var HAND={
  hang:{o:[[6,0],[7.5,8],[8,16],[7,24],[5.5,31],[2.5,35],[-1,35.5],[-4.5,33],[-6.5,26],[-7.5,16],[-7,6],[-6,0]],
        th:[[-6.5,4],[-11,9],[-12.5,16],[-11,21],[-8.5,20],[-7.5,13]],
        ln:[[[-3,21],[-3,32]],[[0.6,21],[0.6,33.5]],[[4,21],[4,31]]]},
  edge:{o:[[-4.5,0],[-5,7],[-6.2,13],[-5.5,21],[-5,27],[-3.5,32.5],[-0.5,35],[2.5,34],[4,28.5],[4.6,18],[4.6,8],[4,0]],
        th:[[4,5],[8.2,9.5],[8.8,15],[6.2,16.2],[4.4,12]],
        ln:[[[1.6,14],[4.4,14]],[[0.4,25.5],[3.8,26.5]]]},
  flat:{o:[[-4.5,0],[-5,7],[-6,13],[-5.4,21],[-4.6,27],[-3.2,32.5],[-0.3,35],[2.6,34.6],[4,30],[4.4,18],[4.4,8],[4,0]],
        ln:[[[-1.5,27],[-1,33.5]],[[1.4,27],[1.8,33.8]]]},
  knee:{o:[[-4.5,0],[-5.5,8],[-6,16],[-5.5,24],[-3.5,30],[0,33.5],[4,34.5],[6,32.5],[4.6,28.5],[4.4,20],[4.4,9],[4,0]],
        ln:[[[0.6,24],[2.8,30.5]],[[-1.8,25],[0.6,31.5]]]},
  fold:{o:[[-6.5,0],[-7.5,6],[-7,12],[-4,15.8],[0,16.4],[4,15.8],[7,12],[7.5,6],[6.5,0]],
        ln:[[[-3.2,8.5],[-3.2,15]],[[0,8.5],[0,16]],[[3.2,8.5],[3.2,15]]]},
  point:{o:[[-5,0],[-6.5,7],[-6,14],[-3,18],[2,19.5],[6.5,17],[8.5,11],[8,4],[5,0]],
        ix:[[-5.4,12],[-5.6,24],[-5,33],[-3.1,36.4],[-0.9,35.4],[-0.6,24],[-0.8,13]],
        ln:[[[1.5,7],[7.6,8.4]],[[1.8,11.5],[7.8,13]]]}
};
function hand(w,a,state,col,thumb,scale){
  var sh=HAND[state]||HAND.hang,s=scale||1,T=frame(w,a,thumb||1),h="";
  var q=function(pts){return pts.map(function(p){return T([p[0]*s,p[1]*s]);});};
  if(sh.th&&state==="hang")h+=fill(smooth(q(sh.th),true),col,C.skinLine,2.2);
  h+=fill(smooth(q(sh.o),true),col,C.skinLine,2.6);
  if(sh.ix)h+=fill(smooth(q(sh.ix),true),col,C.skinLine,2.4);
  if(sh.th&&state!=="hang")h+=fill(smooth(q(sh.th),true),col,C.skinLine,2);
  (sh.ln||[]).forEach(function(l){h+=stroke(pl(q(l)),C.skinLine,1.2,' opacity=".6"');});
  return h;
}

/* ---------- head ---------- */
var HK=1.12;
function headProfile(c,a,sx){
  var T=frame(c,a,sx,HK),q=function(pts){return pts.map(T);},h="";
  /* hair band at the back, under the cap */
  h+=fill(smooth(q([[-20,1],[-21,9],[-15,13],[-6,12],[-10,4],[-14,-6],[-19,-7]]),true),C.hair,C.hair,1);
  var face=q([[-19,-6],[-20,4],[-17,14],[-8,20],[4,21],[13,17],[18,9],[19.5,3],[21,-1],[25,-6.5],[21.5,-9.5],[22,-12],[21,-14.5],[19.5,-17],[16.5,-20.5],[11,-22.5],[4,-20],[-4,-15.5],[-12,-12]]);
  h+=fill(smooth(face,true),C.skin,C.skinLine);
  h+=stroke(smooth(q([[19,-11.8],[21.6,-12.2]]),false),C.lip,1.7);
  h+=stroke(smooth(q([[-2,-9],[3,-15],[10,-19]]),false),C.skinLine,1.1,' opacity=".35"');
  /* ear */
  h+=fill(smooth(q([[-3,4],[-6,2],[-6.5,-4],[-3.5,-7],[-1,-4],[-1,2]]),true),C.skin,C.skinLine,2);
  /* eye and brow */
  h+=fill(smooth(q([[9.5,3.8],[12.5,6],[16,4.4],[13,2.4]]),true),"#fffaf3",null);
  var e=T([13.6,4.1]);h+='<circle cx="'+e[0].toFixed(1)+'" cy="'+(-e[1]).toFixed(1)+'" r="1.7" fill="'+C.eye+'"/>';
  h+=stroke(smooth(q([[9.3,4.5],[12.5,6.6],[16.2,4.6]]),false),C.skinLine,1.3);
  h+=stroke(pl(q([[8.5,9],[13,10.3],[17,9.2]])),C.hair,2.4);
  h+='<ellipse cx="'+T([11,-4])[0].toFixed(1)+'" cy="'+(-T([11,-4])[1]).toFixed(1)+'" rx="4" ry="2.6" fill="#e58f78" opacity=".28"/>';
  /* kufi */
  var cap=[];for(var i=0;i<=16;i++){var t=rad(158-i*(122/16));cap.push([Math.cos(t)*22.6,Math.sin(t)*22.6+1]);}
  cap.push([16,10]);cap.push([2,12.5]);cap.push([-12,11.5]);cap.push([-21,8]);
  h+=fill(smooth(q(cap),true),C.cap,C.capLine,2.4);
  h+=stroke(pl(q([[-20.5,10.5],[-10,13.6],[3,14.6],[15.5,12.4]])),C.capLine,1.4,' opacity=".7"');
  for(var r=0;r<3;r++)for(var k=0;k<5;k++){var pp=T([-14+k*7+(r%2)*3,15.5+r*2.4]);h+='<circle cx="'+pp[0].toFixed(1)+'" cy="'+(-pp[1]).toFixed(1)+'" r=".9" fill="'+C.capDot+'"/>';}
  return h;
}
function headFront(c,a,sx){
  var T=frame(c,a,sx,HK),q=function(pts){return pts.map(T);},h="";
  h+=fill(smooth(q([[-16,-2],[-18,6],[-15,14],[0,18],[15,14],[18,6],[16,-2]]),true),C.hair,C.hair,1);
  [-1,1].forEach(function(s){h+=fill(smooth(q([[s*16,4],[s*21,3],[s*21,-5],[s*16,-6]]),true),C.skin,C.skinLine,2);});
  h+=fill(smooth(q([[-17,6],[-16.5,-6],[-12,-17],[-5,-22],[0,-23],[5,-22],[12,-17],[16.5,-6],[17,6],[13,15],[0,18],[-13,15]]),true),C.skin,C.skinLine);
  h+=stroke(smooth(q([[-5,-12.5],[0,-13.6],[5,-12.5]]),false),C.lip,1.7);
  h+=stroke(pl(q([[0,3],[-1.5,-4],[1.5,-4.5]])),C.skinLine,1.4,' opacity=".7"');
  [-1,1].forEach(function(s){var e=T([s*7,3]);h+='<circle cx="'+e[0].toFixed(1)+'" cy="'+(-e[1]).toFixed(1)+'" r="1.9" fill="'+C.eye+'"/>';h+=stroke(pl(q([[s*3.5,8],[s*7.5,9],[s*11,8]])),C.hair,2.2);});
  var cap=[];for(var i=0;i<=16;i++){var t=rad(170-i*(160/16));cap.push([Math.cos(t)*19.5,Math.sin(t)*17+6]);}
  cap.push([14,10]);cap.push([0,11.5]);cap.push([-14,10]);
  h+=fill(smooth(q(cap),true),C.cap,C.capLine,2.4);
  h+=stroke(pl(q([[-18,10.5],[0,13],[18,10.5]])),C.capLine,1.4,' opacity=".7"');
  return h;
}
function headBack(c,a,sx){
  var T=frame(c,a,sx,HK),q=function(pts){return pts.map(T);},h="";
  [-1,1].forEach(function(s){h+=fill(smooth(q([[s*16,4],[s*21,3],[s*21,-5],[s*16,-6]]),true),C.skin,C.skinLine,2);});
  h+=fill(smooth(q([[-17,6],[-16,-8],[-9,-18],[0,-20],[9,-18],[16,-8],[17,6],[12,15],[0,18],[-12,15]]),true),C.skin,C.skinLine);
  h+=fill(smooth(q([[-16.5,9],[-16,3],[-11,-1],[0,-2.5],[11,-1],[16,3],[16.5,9],[10,13],[-10,13]]),true),"#5a4636",null,1);
  var cap=[];for(var i=0;i<=16;i++){var t=rad(170-i*(160/16));cap.push([Math.cos(t)*19.5,Math.sin(t)*17+6]);}
  cap.push([14,10]);cap.push([0,11.5]);cap.push([-14,10]);
  h+=fill(smooth(q(cap),true),C.cap,C.capLine,2.4);
  return h;
}
function head(J,p){
  var t=p.turn||0,c=J.head,a=p.hd,at=Math.abs(t);
  /* turning: cross-fade profile and front/back views instead of squashing one flat */
  if(at<0.02)return headProfile(c,a,1);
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
  var parts=[capsule(H,B,6,5.2),capsule(A,B,6.5,5),capsule(B,T,4.6,3.6),capsule(A,H,6,5.6)];
  var h=blob2(parts,col,C.skinLine);
  var o=perp(B,T,3.2);[-1,0,1].forEach(function(i){var m=lerp(B,T,.55);h+=stroke(pl([off(m,o,i*.8),off(T,o,i*.7)]),C.skinLine,0.9,' opacity=".45"');});
  return h;
}
/* ---------- arm (sleeve + hand) ---------- */
function arm(J,p,s,robe,skin){
  var A=p["A"+s],h="";
  var E=J[s+"elb"],W=J[s+"wri"],cuff=lerp(E,W,0.88);
  h+=blob2([capsule(J.sa,E,12.5,10.5),capsule(E,cuff,10.5,10)],robe,C.robeLine);
  var o=perp(E,cuff,10.5);h+=stroke(pl([off(cuff,o,1),off(cuff,o,-1)]),C.robeLine,1.6,' opacity=".55"');
  h+=stroke(pl([off(lerp(J.sa,E,.15),perp(J.sa,E,6),1),off(lerp(J.sa,E,.85),perp(J.sa,E,6),1)]),"#ffffff",2,' opacity=".18"');
  h+=hand(W,A.hd,A.st||"hang",skin,1,A.hs);
  return h;
}
/* ---------- robe body ---------- */
function torsoPoly(J,p){
  var H=J.hip,Sh=J.sh,pts=[],prof=[[0,25,24],[0.3,23,22],[0.62,22.5,24.5],[0.86,21,22],[1,15,16]];
  var u=dir(p.torso),n=[u[1],-u[0]];/* n: toward back */
  var back=[],front=[];
  prof.forEach(function(q){var c=add(H,p.torso,L.torso*q[0]);back.push([c[0]+n[0]*q[1],c[1]+n[1]*q[1]]);front.push([c[0]-n[0]*q[2],c[1]-n[1]*q[2]]);});
  return back.concat(front.reverse());
}
function body(J,p,col){
  var parts=[{poly:torsoPoly(J,p)}];
  parts.push({poly:capsule(J.hip,J.butt,18,12)});
  ["Lf","R"].forEach(function(s){parts.push({poly:capsule(J.hip,J[s+"knee"],19,15)});parts.push({poly:capsule(J[s+"knee"],J[s+"hem"],15,15)});});
  var pts=[J.butt,J.hip];
  ["Lf","R"].forEach(function(s){
    var k=J[s+"knee"],m=J[s+"hem"],o=perp(k,m,14);
    var fl=Math.abs(J[s+"knee"][1]-J[s+"hem"][1])>60?2.3:1.5;pts.push(off(k,o,1.1),off(k,o,-1.1),off(m,o,fl),off(m,o,-fl));
    var o2=perp(J.hip,k,17);pts.push(off(lerp(J.hip,k,.5),o2,1),off(lerp(J.hip,k,.5),o2,-1));
  });
  parts.push({poly:hull(pts)});
  var o="",f="";
  parts.forEach(function(q){var d=q.poly.length>12&&q!==parts[parts.length-1]?smooth(q.poly,true):pl(q.poly)+"Z";o+=fill(d,C.robeLine,C.robeLine,OW*2);f+=fill(d,col,col,0.6);});
  var h=o+f;
  /* soft shading on the back edge and the lap */
  var u=dir(p.torso),n=[u[1],-u[0]];
  var b1=add(J.hip,p.torso,8),b2=add(J.hip,p.torso,L.torso*0.9);
  h+=stroke(pl([[b1[0]+n[0]*17,b1[1]+n[1]*17],[b2[0]+n[0]*15,b2[1]+n[1]*15]]),C.robeFar,5,' opacity=".28"');
  /* collar, front placket, hem line */
  var c1=add(J.sh,p.torso-90,9),c2=add(J.sh,p.torso+90,9);
  h+=stroke(smooth([c1,add(J.sh,p.torso+180,3),c2],false),C.robeLine,2.2,' opacity=".75"');
  var pk=add(J.sh,p.torso-90,15);
  h+=stroke(pl([add(pk,p.torso+180,4),add(pk,p.torso+180,40)]),C.robeLine,1.4,' opacity=".45"');
  ["R"].forEach(function(s){var k=J[s+"knee"],mid=lerp(J.hip,k,.55),q=perp(J.hip,k,8);
    h+=stroke(smooth([off(lerp(J.hip,k,.2),q,1),off(mid,q,1.4),off(lerp(J.hip,k,.92),q,1)],false),C.fold,2,' opacity=".7"');
    var m=J[s+"hem"],kk=J[s+"knee"],q2=perp(kk,m,14);
    h+=stroke(pl([off(lerp(kk,m,.55),q2,-.4),off(lerp(kk,m,.95),q2,-.9)]),C.fold,1.6,' opacity=".6"');});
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
  if(!p.leftFootFront)h+=foot(J,"Lf",C.skinFar);
  h+=blob2([capsule(add(J.sh,p.torso+180,4),J.head,9,8.5)],C.skin,C.skinLine);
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
var api={scene:scene,L:L,C:C,fk:fk,ik:ik,place:place,figure:figure,dir:dir,add:add,ang:ang,sub:sub,len:len,lerp:lerp};
if(typeof module!=="undefined")module.exports=api;else root.SalahRig=api;
})(this);
