/* ===== 2D figure: side-view cartoon, keyframed timeline, animated camera ===== */
var RIG=window.SalahRig,PZ=window.SalahPoses;
var REDUCE=!!(window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches);
/* defaults so every pose has the same numeric leaves */
var DEF={turn:0,neckA:null};
var LEGD={th:0,sh:0,ft:62,to:90,fx:0},ARMD={ua:0,fa:0,hd:0,us:1,fs:1,hs:1,plant:0};
/* arms are interpolated as elbow and wrist positions relative to the shoulder, in the torso's own frame,
   so hands travel on short natural paths; a planted hand (on the floor) is held at its spot */
function toLoc(v,t){var f=RIG.dir(t-90),u=RIG.dir(t);return [v[0]*f[0]+v[1]*f[1],v[0]*u[0]+v[1]*u[1]];}
function toWld(v,t){var f=RIG.dir(t-90),u=RIG.dir(t);return [f[0]*v[0]+u[0]*v[1],f[1]*v[0]+u[1]*v[1]];}
function wrapA(a){a=((a+180)%360+360)%360-180;return a;}
function addArmFrame(q){
  var J=RIG.fk(q);
  ["R","Lf"].forEach(function(s){var A=q["A"+s];
    var E=toLoc(RIG.sub(J[s+"elb"],J.sa),q.torso),W=toLoc(RIG.sub(J[s+"wri"],J.sa),q.torso);
    A.ex=E[0];A.ey=E[1];A.wx=W[0];A.wy=W[1];A.ha=wrapA(A.hd-q.torso);A.hx=J[s+"wri"][0];A.hy=J[s+"wri"][1];});
}
function applyArms(p){
  var J=RIG.fk(p),La=RIG.L;
  ["R","Lf"].forEach(function(s){var A=p["A"+s];
    var E=RIG.sub(J.sa,[0,0]),W;
    var El=toWld([A.ex,A.ey],p.torso),Wl=toWld([A.wx,A.wy],p.torso);
    E=[J.sa[0]+El[0],J.sa[1]+El[1]];W=[J.sa[0]+Wl[0],J.sa[1]+Wl[1]];
    if(A.plant>0.001){var dx=(A.hx-W[0])*A.plant,dy=(A.hy-W[1])*A.plant;W=[W[0]+dx,W[1]+dy];E=[E[0]+dx*.5,E[1]+dy*.5];}
    var ue=RIG.sub(E,J.sa),fw=RIG.sub(W,E);
    A.ua=RIG.ang(ue);A.us=Math.max(.15,RIG.len(ue)/La.ua);A.fa=RIG.ang(fw);A.fs=Math.max(.15,RIG.len(fw)/La.fa);A.hd=A.ha+p.torso;});
  return p;
}
function norm(p){
  var q=JSON.parse(JSON.stringify(p));if(q.turn==null)q.turn=0;q.leftFootFront=!!q.leftFootFront;
  ["R","Lf"].forEach(function(s){for(var k in LEGD)if(q[s][k]==null)q[s][k]=LEGD[k];});
  ["AR","ALf"].forEach(function(s){for(var k in ARMD)if(q[s][k]==null)q[s][k]=ARMD[k];if(!q[s].st)q[s].st="hang";});
  addArmFrame(q);
  return q;
}
/* map numeric leaves of objects with the same shape; strings/booleans come from `pick` */
function comb(fn,objs,pick){
  var a=objs[0];
  if(typeof a==="number")return fn.apply(null,objs);
  if(a===null||typeof a!=="object")return objs[pick];
  var r={};for(var k in a)r[k]=comb(fn,objs.map(function(o){return o[k];}),pick);return r;
}
function mixPose(a,b,e){return comb(function(x,y){return x+(y-x)*e;},[a,b],e<0.5?0:1);}
var P={};Object.keys(PZ).forEach(function(k){P[k]=norm(PZ[k]);});
P.kneelBow=P.kneelHands;
P.sujudRise=mixPose(P.sujud,P.sit,0.45);

var TR=__TR__;
/* camera presets: "full" frames the whole prayer space; others follow joints */
var FULL={cx:92,cy:-168,w:388};
var CAMS={angle:FULL,side:FULL,front:FULL,low:{cx:96,cy:-150,w:388},
  hands:{follow:["head","Rwri","Lfwri"],w:230,dy:-10},knees:{follow:["Rknee","Rwri","chest"],w:270,dy:0},
  tash:{follow:["Rwri","head"],w:250,dy:6},face:{follow:["head","chest"],w:270,dy:-10}};
var ASPECT=0.86;

function prepTrack(i){
  var tr=TR[i];if(tr.prep)return tr.prep;
  var keys=tr.map(function(k){return {n:k[0],p:JSON.parse(JSON.stringify(P[k[0]])),cap:k[1],stop:k[1]!==null&&k[3]>0,m:k[2],h:k[3],cam:k[4],f:k[5],v:null};});
  keys.forEach(function(k,j){if(!j)return;["AR","ALf"].forEach(function(s){var a=keys[j-1].p[s].ha,b=k.p[s].ha;while(b-a>180)b-=360;while(b-a<-180)b+=360;k.p[s].ha=b;});});
  var T=0;keys.forEach(function(k){k.ts=T;k.te=T+k.m;k.th=k.te+k.h;T=k.th;});
  /* pass-through keys (no hold) get a velocity so motion flows through them */
  keys.forEach(function(k,j){
    var nx=keys[j+1],pv=keys[j-1];
    if(pv&&nx&&k.h===0&&k.m>0&&nx.m>0)k.v=comb(function(a,b){return (b-a)/(k.m+nx.m);},[pv.p,nx.p],0);
  });
  var cap=null;keys.forEach(function(k){if(k.cap!==null)cap=k.cap;else k.cap=cap;});
  /* the animation pauses when each captioned phase is reached and waits for the user to continue */
  var stops=keys.filter(function(k){return k.stop&&k.te>0&&k.te<T;});
  tr.prep={keys:keys,total:T,stops:stops};return tr.prep;
}
function sample(tr,t){
  var ks=tr.keys,i=0;while(i<ks.length-1&&t>=ks[i].th)i++;
  var k=ks[i],out;
  if(i>0&&t<k.te){
    var a=ks[i-1],m=k.m,s=REDUCE?1:Math.max(0,(t-k.ts)/m),s2=s*s,s3=s2*s;
    var h00=2*s3-3*s2+1,h10=s3-2*s2+s,h01=-2*s3+3*s2,h11=s3-s2;
    var zero=comb(function(){return 0;},[k.p],0);
    out=comb(function(pa,pb,va,vb){return h00*pa+h01*pb+h10*m*va+h11*m*vb;},[a.p,k.p,a.v||zero,k.v||zero],s<0.5?0:1);
  }else out=k.p;
  return {pose:out,i:i,key:k};
}

var G=null;
var FOCUS={hands:["Rwri","Lfwri"],rhand:["Rwri"],rindex:["Rfin"],head:["head"],back:["chest"],legs:["Rknee","Lfknee"],seven:["fore","Rwri","Lfwri","Rknee","Lfknee","Rtip","Lftip"]};
function build2D(stage){
  var NS="http://www.w3.org/2000/svg",svg=document.createElementNS(NS,"svg");
  svg.setAttribute("role","img");svg.setAttribute("aria-label","رسم متحرك لهيئة المصلي");
  svg.innerHTML='<g class="scn"></g><g class="fx"></g><g class="fig"></g><g class="hl"></g>';
  svg.querySelector(".scn").innerHTML=RIG.scene(-300,1000,560,200,240);
  return {svg:svg,fig:svg.querySelector(".fig"),hl:svg.querySelector(".hl"),cam:{cx:FULL.cx,cy:FULL.cy,w:FULL.w},fw:{}};
}
function camGoal(name,J){
  var c=CAMS[name]||FULL;
  if(!c.follow)return {cx:c.cx,cy:c.cy,w:c.w};
  var x=0,y=0;c.follow.forEach(function(n){x+=J[n][0];y+=J[n][1];});x/=c.follow.length;y/=c.follow.length;
  return {cx:x-c.w*0.18,cy:-(y)+(c.dy||0),w:c.w};
}
function setView(){
  var c=G.cam,h=c.w/ASPECT;
  G.svg.setAttribute("viewBox",(c.cx-c.w/2).toFixed(1)+" "+(c.cy-h/2).toFixed(1)+" "+c.w.toFixed(1)+" "+h.toFixed(1));
}
function highlight(focus,J,dt,now){
  var h="",pulse=0.6+0.4*Math.sin(now*4.5);
  Object.keys(FOCUS).forEach(function(k){var cur=G.fw[k]||0;G.fw[k]=cur+((focus===k?1:0)-cur)*Math.min(1,dt*5);});
  Object.keys(FOCUS).forEach(function(k){
    var w=G.fw[k];if(w<0.02)return;
    FOCUS[k].forEach(function(n){var q=J[n];if(!q)return;
      var r=(k==="seven"?9:14)*(1+0.18*pulse);
      h+='<circle cx="'+q[0].toFixed(1)+'" cy="'+(-q[1]).toFixed(1)+'" r="'+r.toFixed(1)+'" fill="none" stroke="#e0a030" stroke-width="3" opacity="'+(w*(0.45+0.45*pulse)).toFixed(2)+'"/>';});
  });
  G.hl.innerHTML=h;
}
function frameLoop(ts){
  if(!G||!G.box||!G.box.isConnected){if(G)G.running=false;return;}
  requestAnimationFrame(frameLoop);
  var now=ts/1000,dt=G.last?Math.min(0.05,now-G.last):0;G.last=now;
  if(document.hidden)return;
  var tr=G.track;
  if(G.playing){var t0=G.t;G.t+=dt*1000*G.speed;
    tr.stops.some(function(k){if(t0<k.te&&G.t>=k.te){G.t=k.te;G.playing=false;return true;}});
    if(G.t>=tr.total){G.t=tr.total;G.playing=false;}}
  var s=sample(tr,G.t),p=s.pose;
  if(G.blend<1){G.blend=REDUCE?1:Math.min(1,G.blend+dt/0.6);p=mixPose(G.blendFrom,p,G.blend<.5?2*G.blend*G.blend:1-Math.pow(-2*G.blend+2,2)/2);}
  applyArms(p);G.cur=p;
  var f=RIG.figure(p);
  showInset(s,G.t);G.fig.innerHTML=f.svg;
  var goal=G.autoCam?camGoal(s.key.cam,f.J):FULL;
  var k=REDUCE?1:1-Math.exp(-dt*2.4);
  ["cx","cy","w"].forEach(function(q){G.cam[q]+=(goal[q]-G.cam[q])*k;});
  setView();
  highlight(s.key.f,f.J,dt,now);
  updateFigUI(s);
}
function stopAt(t){var r=null;G.track.stops.forEach(function(k){if(Math.abs(t-k.te)<1)r=k;});return r;}
function updateFigUI(s){
  var u=G.ui;if(!u)return;
  if(u.cap.textContent!==s.key.cap)u.cap.textContent=s.key.cap;
  if(!u.scrubbing)u.scrub.value=Math.round(G.t/G.track.total*1000);
  var lbl=G.playing?"إيقاف مؤقت":(G.t>=G.track.total?"إعادة":(stopAt(G.t)?"الحركة التالية":"تشغيل"));
  if(u.play.textContent!==lbl)u.play.textContent=lbl;
  if(u.lastI!==s.i){u.lastI=s.i;Array.prototype.forEach.call(u.dots,function(d,j){d.className=j===s.i?"on":"";});}
}
var INSET_FOR={takbir:"takbir",fold:"fold",ruku:"ruku",sujud:"sujud",sit:"sit",tawar:"sit",tash:"tash",tawarP:"tash"};
function showInset(s,t){
  var u=G.ui;if(!u||!u.inset)return;
  var k=s.key,name=(t>=k.te-150&&k.h>0)?INSET_FOR[k.n]:null;
  if(name!==u.insetName){u.insetName=name;
    if(name){var d=window.SalahInsets[name];u.insetArt.innerHTML='<svg viewBox="0 0 120 120" aria-hidden="true">'+d.svg+'</svg>';u.insetCap.textContent="تفصيل اليدين: "+d.cap;u.inset.classList.add("on");u.insetCap.classList.add("on");}
    else{u.inset.classList.remove("on");u.insetCap.classList.remove("on");}}
}
function initFig(box){
  if(!box)return;
  var stage=box.querySelector(".stage");
  if(!G){G=build2D(stage);G.speed=1;G.autoCam=true;}
  stage.appendChild(G.svg);
  var tr=prepTrack(+box.dataset.step);
  G.box=box;G.track=tr;G.t=0;G.playing=false;
  G.blendFrom=G.cur;G.blend=G.cur?0:1;
  var u=G.ui={inset:box.querySelector(".inset"),insetArt:box.querySelector(".inset-art"),insetCap:box.querySelector(".inset-cap"),insetName:null,cap:box.querySelector(".fig-cap"),scrub:box.querySelector(".scrub"),play:box.querySelector("[data-play]"),speed:box.querySelector("[data-speed]"),dots:box.querySelectorAll(".fig-dots button"),camBtns:box.querySelectorAll("[data-cam]"),lastI:-1,scrubbing:false};
  function camMode(){Array.prototype.forEach.call(u.camBtns,function(b){b.setAttribute("aria-pressed",(b.dataset.cam==="auto")===G.autoCam?"true":"false");});}
  u.speed.textContent=G.speed===1?"السرعة ×١":"السرعة ×½";
  u.play.addEventListener("click",function(){
    if(G.playing){G.playing=false;return;}
    if(G.t>=tr.total){G.t=0;G.playing=true;return;}
    var k=stopAt(G.t);
    /* skip the hold of the paused phase; if the next phase only changes the caption, show it and stay paused */
    if(k){G.t=k.th;if(stopAt(G.t))return;}
    G.playing=true;});
  u.speed.addEventListener("click",function(){G.speed=G.speed===1?0.5:1;u.speed.textContent=G.speed===1?"السرعة ×١":"السرعة ×½";});
  u.scrub.addEventListener("input",function(){u.scrubbing=true;G.playing=false;G.t=u.scrub.value/1000*tr.total;});
  u.scrub.addEventListener("change",function(){u.scrubbing=false;});
  Array.prototype.forEach.call(u.dots,function(d,j){d.addEventListener("click",function(){G.t=tr.keys[j].te;G.playing=false;});});
  Array.prototype.forEach.call(u.camBtns,function(b){b.addEventListener("click",function(){G.autoCam=b.dataset.cam==="auto";camMode();});});
  camMode();
  setTimeout(function(){if(G.box===box&&box.isConnected)G.playing=true;},450);
  if(!G.running){G.running=true;G.last=0;requestAnimationFrame(frameLoop);}
}
function figHtml(i){
  var n=TR[i].length,d="";for(var j=0;j<n;j++)d+='<button type="button" aria-label="المرحلة '+(j+1)+'"></button>';
  return '<div class="figure" data-step="'+i+'"><div class="stage"><div class="inset" aria-hidden="true"><div class="inset-art"></div></div></div><div class="fig-cap" aria-live="polite"></div><div class="inset-cap" aria-live="polite"></div>'+
    '<div class="fig-ctrl"><button class="btn" type="button" data-play>تشغيل</button>'+
    '<input class="scrub" type="range" min="0" max="1000" value="0" aria-label="التحكم في الحركة">'+
    '<button class="btn" type="button" data-speed>السرعة ×١</button></div>'+
    (n>1?'<div class="fig-dots">'+d+'</div>':'')+
    '<div class="cams" role="group" aria-label="طريقة العرض"><button type="button" data-cam="auto">تكبير تلقائي على الحركة</button><button type="button" data-cam="full">الجسم كاملا</button></div>'+
    '<p class="fig-hint">المصلّي متجه إلى القبلة جهة المحراب. استخدم الشريط لمشاهدة الحركة ببطء.</p></div>';
}

