/* Looping wudu animations. Every <div class="wfig" data-seq="name"> plays SEQ[name]: a list of
   [pose, move ms, hold ms] that repeats. Only figures on screen are drawn. */
(function(){
"use strict";
var R=window.SalahRig,PZ=window.WuduPoses;
var REDUCE=!!(window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches);
/* ponytail: arm interpolation copied from src/salah/figure/engine2d.js (elbow and wrist in the torso frame),
   so hands travel on short natural paths; move it to a shared file if a third guide needs it */
function toLoc(v,t){var f=R.dir(t-90),u=R.dir(t);return [v[0]*f[0]+v[1]*f[1],v[0]*u[0]+v[1]*u[1]];}
function toWld(v,t){var f=R.dir(t-90),u=R.dir(t);return [f[0]*v[0]+u[0]*v[1],f[1]*v[0]+u[1]*v[1]];}
function wrapA(a){return ((a+180)%360+360)%360-180;}
function norm(p){
  var q=JSON.parse(JSON.stringify(p)),J=R.fk(q);q.turn=0;
  ["R","Lf"].forEach(function(s){var A=q["A"+s];
    var E=toLoc(R.sub(J[s+"elb"],J.sa),q.torso),W=toLoc(R.sub(J[s+"wri"],J.sa),q.torso);
    A.ex=E[0];A.ey=E[1];A.wx=W[0];A.wy=W[1];A.lu=R.len(E);A.lf=R.len(R.sub(W,E));A.sd=R.side([0,0],E,W);A.ha=wrapA(A.hd-q.torso);});
  return q;
}
function applyArms(p){
  var J=R.fk(p);
  ["R","Lf"].forEach(function(s){var A=p["A"+s];
    var El=toWld([A.ex,A.ey],p.torso),Wl=toWld([A.wx,A.wy],p.torso);
    var E=[J.sa[0]+El[0],J.sa[1]+El[1]],W=[J.sa[0]+Wl[0],J.sa[1]+Wl[1]];
    var k=R.armIK(J.sa,W,E,A.lu,A.lf,A.sd);E=k.E;W=k.W; /* arm keeps its length mid-move */
    var ue=R.sub(E,J.sa),fw=R.sub(W,E);
    A.ua=R.ang(ue);A.us=Math.max(.15,R.len(ue)/R.L.ua);A.fa=R.ang(fw);A.fs=Math.max(.15,R.len(fw)/R.L.fa);A.hd=A.ha+p.torso;});
  return p;
}
function comb(fn,objs,pick){
  var a=objs[0];
  if(typeof a==="number")return fn.apply(null,objs);
  if(a===null||typeof a!=="object")return objs[pick];
  var r={};for(var k in a)r[k]=comb(fn,objs.map(function(o){return o[k];}),pick);return r;
}
function mix(a,b,e){return comb(function(x,y){return x+(y-x)*e;},[a,b],e<0.5?0:1);}
function ease(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;}
var P={};Object.keys(PZ).forEach(function(k){P[k]=norm(PZ[k]);});

/* hand-rubbing moves repeated n times */
function rep(n,a,b,m,h){var o=[];for(var i=0;i<n;i++)o.push([a,m,h],[b,m,h]);return o;}
var SEQ={
  intend:[["stand",0,2400]],
  hands:[["stand",0,500]].concat(rep(3,"handsA","handsB",420,80),[["stand",700,900]]),
  mouth:[["stand",0,400]].concat(rep(3,"mouth","mouthOff",650,350),[["stand",700,700]]),
  nose:[["stand",0,400]].concat(rep(3,"nose","noseOff",650,350),[["stand",700,700]]),
  face:[["stand",0,400]].concat(rep(3,"faceTop","faceLow",700,150),[["stand",700,700]]),
  arms:[["stand",0,400]].concat(rep(3,"armR1","armR2",650,100),rep(3,"armL1","armL2",650,100),[["stand",800,700]]),
  head:[["bare",0,500],["headF",800,250],["headB",900,250],["headF",900,300],["bare",800,700]],
  ears:[["bare",0,500],["ears",800,600],["earsOff",500,200],["ears",500,600],["bare",800,700]],
  feet:[["sitUp",0,600]].concat(rep(3,"feetRA","feetRB",600,100),[["sitUp",900,500]],rep(3,"feetLA","feetLB",600,100),[["sitUp",900,700]]),
  after:[["stand",0,2400]],
  /* ghusl and tayammum (src/ghusl/build.py) */
  pour:[["bare",0,500]].concat(rep(3,"pour","headF",700,250),[["bare",800,700]]),
  strike:[["stand",0,500],["wall",800,600],["blow",700,700],["stand",700,700]],
  wipeFace:[["stand",0,400],["faceTop",700,150],["faceLow",700,150],["stand",700,900]],
  wipeHands:[["stand",0,400]].concat(rep(3,"handsA","handsB",420,80),[["stand",700,900]])
};
/* the wall the tayammum palms strike: a step beyond the toes */
function wall(J){var x=J.Rtip[0]+52;return '<rect x="'+x.toFixed(1)+'" y="-380" width="60" height="380" fill="#cdb89a" stroke="#8f7a5c" stroke-width="2"/>';}
var WET={hands:1,mouth:1,nose:1,face:1,arms:1,head:1,ears:1,feet:1,pour:1};
function prep(name){
  var s=SEQ[name],t=0,keys=s.map(function(k){var o={p:P[k[0]],ts:t,te:t+k[1]};t=o.th=o.te+k[2];return o;});
  return {keys:keys,total:t};
}
function sample(tr,t){
  var ks=tr.keys,i=0;while(i<ks.length-1&&t>=ks[i].th)i++;
  var k=ks[i];if(i===0||t>=k.te)return k.p;
  return mix(ks[i-1].p,k.p,ease((t-k.ts)/(k.te-k.ts)));
}
function stool(J){var x=J.butt[0],y=-J.butt[1]+10;
  return '<rect x="'+(x-30).toFixed(1)+'" y="'+y.toFixed(1)+'" width="56" height="7" rx="3" fill="#a77b4f" stroke="#6e4f31" stroke-width="2"/>'+
    '<path d="M'+(x-24).toFixed(1)+','+(y+7).toFixed(1)+'L'+(x-28).toFixed(1)+',0M'+(x+20).toFixed(1)+','+(y+7).toFixed(1)+'L'+(x+24).toFixed(1)+',0" stroke="#6e4f31" stroke-width="5" stroke-linecap="round"/>';}
/* drops falling from the fingertips */
function drops(J,t){var h="";["Rfin","Lffin"].forEach(function(n,j){var f=J[n];
  for(var i=0;i<2;i++){var ph=((t/700)+i*.5+j*.25)%1,y=-f[1]+4+ph*34;
    h+='<path d="M'+(f[0]-2+i*3).toFixed(1)+','+y.toFixed(1)+'q2,4 0,6q-2,-2 0,-6z" fill="#3d8fd6" opacity="'+(0.85*(1-ph)).toFixed(2)+'"/>';}});return h;}
var BG='<rect x="-400" y="-500" width="900" height="500" fill="#f4efe6"/><rect x="-400" y="0" width="900" height="120" fill="#d9e2ea"/>'+
  '<line x1="-400" x2="500" y1="0" y2="0" stroke="#b9c6d2" stroke-width="2"/>';
function draw(f,t){
  var tr=f.tr,p=applyArms(JSON.parse(JSON.stringify(sample(tr,t)))),o=R.figure(p),J=o.J;
  /* up: head and hands; top: chest to above the head (raised hands); mid: chest and hands; otherwise the whole body */
  var c=f.cam,cx,cy,w;
  if(c==="up"){cx=J.head[0]+4;cy=-J.head[1]+44;w=170;}
  else if(c==="top"){cx=J.head[0]+4;cy=-J.head[1]+10;w=240;}
  else if(c==="mid"){cx=J.chest[0]+34;cy=-J.chest[1]-30;w=240;}
  else if(p.stool){cx=J.butt[0]+75;cy=-122;w=340;} /* seated: floor raised clear of the pause button */
  else{cx=(J.hip[0]+J.Rtip[0])/2;cy=-186;w=380;}
  f.svg.setAttribute("viewBox",(cx-w/2).toFixed(1)+" "+(cy-w/2).toFixed(1)+" "+w+" "+w);
  f.g.innerHTML=(p.stool?stool(J):"")+(f.wall?wall(J):"")+o.svg+(f.wet&&!REDUCE?drops(J,t):"");
}
/* at-a-glance strip: one still pose per step, same scale for all */
Array.prototype.forEach.call(document.querySelectorAll(".gfig"),function(el){
  var p=JSON.parse(JSON.stringify(PZ[el.dataset.pose])),o=R.figure(p),J=o.J,
    v=p.stool?[J.butt[0]-75,-290,300]:[J.head[0]-100,-J.head[1]-40,220]; /* sitting: whole body; else head to waist */
  el.innerHTML='<svg viewBox="'+v[0].toFixed(1)+' '+v[1].toFixed(1)+' '+v[2]+' '+v[2]+'" aria-hidden="true">'+BG+(p.stool?stool(J):"")+o.svg+'</svg>';
});
var figs=[];
Array.prototype.forEach.call(document.querySelectorAll(".wfig"),function(el){
  var NS="http://www.w3.org/2000/svg",svg=document.createElementNS(NS,"svg"),f;
  svg.setAttribute("role","img");svg.setAttribute("aria-label",el.dataset.label||"");
  svg.innerHTML=BG+'<g></g>';el.insertBefore(svg,el.firstChild);
  f={el:el,svg:svg,g:svg.lastChild,tr:prep(el.dataset.seq),cam:el.dataset.cam,wet:!!WET[el.dataset.seq],wall:el.dataset.seq==="strike",t:0,on:false,paused:REDUCE};
  var btn=el.querySelector("button");
  if(btn)btn.addEventListener("click",function(){f.paused=!f.paused;btn.textContent=f.paused?btn.dataset.play:btn.dataset.pause;btn.setAttribute("aria-pressed",f.paused?"true":"false");});
  if(btn&&REDUCE)btn.textContent=btn.dataset.play;
  figs.push(f);draw(f,0);
});
if(REDUCE)figs.forEach(function(f){var k=f.tr.keys,best=k.reduce(function(a,b){return (b.th-b.te)>(a.th-a.te)?b:a;});draw(f,best.te);});
if("IntersectionObserver" in window){
  var io=new IntersectionObserver(function(es){es.forEach(function(e){figs.forEach(function(f){if(f.el===e.target)f.on=e.isIntersecting;});});});
  figs.forEach(function(f){io.observe(f.el);});
}else figs.forEach(function(f){f.on=true;});
var last=0;
function loop(ts){
  requestAnimationFrame(loop);
  var dt=last?Math.min(50,ts-last):0;last=ts;
  if(document.hidden)return;
  figs.forEach(function(f){if(!f.on||f.paused)return;f.t=(f.t+dt)%f.tr.total;draw(f,f.t);});
}
requestAnimationFrame(loop);
})();
