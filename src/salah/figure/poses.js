/* Key postures. Each arm is placed by an explicit elbow (E) and wrist (W) in the hip frame, i.e. its
   side-view projection; us/fs carry the resulting foreshortened segment lengths. */
(function(root){
"use strict";
var R=root.SalahRig||require("./rig.js");
var L=R.L;
function leg(th,sh,ft,to){return {th:th,sh:sh,ft:ft,to:to};}
function clone(o){return JSON.parse(JSON.stringify(o));}
function addv(a,b){return [a[0]+b[0],a[1]+b[1]];}
function rot(v,t){var f=R.dir(t-90),u=R.dir(t);return [f[0]*v[0]+u[0]*v[1],f[1]*v[0]+u[1]*v[1]];}
function arm0(){return {ua:0,fa:0,hd:0,us:1,fs:1,hs:1,st:"hang",plant:0};}
/* set arm s of pose p from elbow E and wrist W (hip frame), hand angle hd, hand state st */
function setEW(p,s,E,W,hd,st,extra){
  var J=R.fk(p),A=p["A"+s]=p["A"+s]||arm0();
  /* no arm longer than it is: pull an out-of-reach wrist in and bend the elbow with true lengths */
  if(R.len(R.sub(E,J.sa))>L.ua*1.02||R.len(R.sub(W,E))>L.fa*1.02){var k=R.armIK(J.sa,W,E,L.ua,L.fa,R.side(J.sa,E,W)||1);E=k.E;W=k.W;}
  var ue=R.sub(E,J.sa),fw=R.sub(W,E);
  A.ua=R.ang(ue);A.us=R.len(ue)/L.ua;A.fa=R.ang(fw);A.fs=R.len(fw)/L.fa;A.hd=hd;A.st=st;
  for(var k in extra||{})A[k]=extra[k];
}
/* lowest leg/body contact in the hip frame */
function floorY(p){
  var J=R.fk(p),cs=[["Rtip",3],["Rball",7],["Rheel",6],["Rknee",15],["Lfknee",15],["butt",12]];
  var m=Infinity;cs.forEach(function(c){m=Math.min(m,J[c[0]][1]-c[1]);});return m;
}
function body(torso,hd,R_,Lf){return {torso:torso,hd:hd,R:R_,Lf:Lf,AR:arm0(),ALf:arm0()};}
/* both arms hanging relaxed beside the body */
function hang(p){
  var J=R.fk(p);
  var Er=addv(J.sa,rot([-3,-60],p.torso)),Wr=addv(Er,rot([6,-53],p.torso));
  setEW(p,"R",Er,Wr,p.torso-176,"hang");
  setEW(p,"Lf",addv(Er,[2,0]),addv(Wr,[2,0]),p.torso-176,"hang");
}
/* copy arms of src into p, keeping their pose relative to the torso */
function armsLike(p,src){
  var Js=R.fk(src),J=R.fk(p);
  ["R","Lf"].forEach(function(s){
    var d=src.torso,t=p.torso,A=src["A"+s];
    var El=R.sub(Js[s+"elb"],Js.sa),Wl=R.sub(Js[s+"wri"],Js.sa);
    var back=function(v){var f=R.dir(d-90),u=R.dir(d);return [v[0]*f[0]+v[1]*f[1],v[0]*u[0]+v[1]*u[1]];};
    setEW(p,s,addv(J.sa,rot(back(El),t)),addv(J.sa,rot(back(Wl),t)),A.hd-d+t,A.st);
  });
}

var STAND_LEG=leg(1,0,62,90);
var P={};
P.stand=body(180,170,STAND_LEG,STAND_LEG);hang(P.stand);

/* takbir: hands at shoulder height (fingertips near the earlobes), fingers up, palms toward the qibla.
   The upper arm swings out to the side, so in side view it is short. */
P.takbir=body(180,172,STAND_LEG,STAND_LEG);
(function(p){var J=R.fk(p);
  var W=[J.sa[0]+2,J.sa[1]-4],E=[J.sa[0]+12,J.sa[1]-36];
  setEW(p,"R",E,W,178,"edge");setEW(p,"Lf",[E[0]+2,E[1]],[W[0]+3,W[1]],178,"edge");})(P.takbir);

/* halfway up to takbir: forearms rising in front of the chest */
P.takbirMid=body(180,171,STAND_LEG,STAND_LEG);
(function(p){var J=R.fk(p);
  var E=[J.sa[0]+12,J.sa[1]-50],W=[J.sa[0]+34,J.sa[1]-20];
  setEW(p,"R",E,W,120,"hang");setEW(p,"Lf",[E[0]+2,E[1]],[W[0]+3,W[1]],120,"hang");})(P.takbirMid);

/* fold: right hand on the left wrist, on the chest; forearms run across the body, so they look short */
P.fold=body(180,170,STAND_LEG,STAND_LEG);
(function(p){var J=R.fk(p);
  setEW(p,"Lf",[-4,50],[12,62],78,"fold");
  setEW(p,"R",[-7,52],[11,65],76,"fold");})(P.fold);

/* ruku: back flat, arms straight, palms over the kneecaps */
P.ruku=body(90,90,leg(-3,0,62,90),leg(-3,0,62,90));
(function(p){var J=R.fk(p);
  ["R","Lf"].forEach(function(s,i){var K=J[s+"knee"],W=[K[0]+17+i*2,K[1]+19];
    setEW(p,s,R.lerp(J.sa,W,.52).map(function(v,j){return v+(j?3:-2);}),W,-9,"knee");});})(P.ruku);
P.rukuMid=body(135,128,leg(-2,0,62,90),leg(-2,0,62,90));
(function(p){var J=R.fk(p);
  ["R","Lf"].forEach(function(s,i){var K=J[s+"knee"],W=[K[0]+18+i*2,K[1]+40];
    setEW(p,s,R.lerp(J.sa,W,.5).map(function(v,j){return v+(j?2:-6);}),W,-6,"knee");});})(P.rukuMid);
/* rising from ruku with the hands raised as in takbir */
P.rise=body(135,135,leg(-2,0,62,90),leg(-2,0,62,90));armsLike(P.rise,P.takbir);

/* sujud: forehead and nose on the floor, palms flat beside the head, elbows raised, forearms off the floor */
var SUJ_LEG=leg(0,-102,2,92);
P.sujud=(function(){
  var p=body(62,72,SUJ_LEG,SUJ_LEG),lo=20,hi=110;
  for(var i=0;i<40;i++){var mid=(lo+hi)/2;p.torso=mid;var J=R.fk(p);if(J.fore[1]>floorY(p)+1)hi=mid;else lo=mid;}
  var J=R.fk(p),fy=floorY(p);
  ["R","Lf"].forEach(function(s,i){
    var W=[J.head[0]-32-i*2,fy+4.2],E=[J.sa[0]-16-i*2,fy+24];
    setEW(p,s,E,W,90,"flat",{plant:1});});
  return p;})();

/* sitting between the prostrations (iftirash): sit on the left foot, right foot upright, hands flat on the thighs */
function onThigh(p,s,frac,lift){var J=R.fk(p),k=J[s+"knee"],th=p[s].th,n=R.dir(th+90);
  var c=R.lerp(J.hip,k,frac);return [c[0]+n[0]*lift,c[1]+n[1]*lift];}
function sitArms(p,pointR){
  var J=R.fk(p);
  var Wr=onThigh(p,"R",.42,17),Wl=onThigh(p,"Lf",.4,16);
  setEW(p,"R",[J.sa[0]+7,J.sa[1]-52],Wr,pointR?p.R.th+8:p.R.th+2,pointR?"point":"flat");
  setEW(p,"Lf",[J.sa[0]+8,J.sa[1]-52],Wl,p.Lf.th+2,"flat");
}
var SIT_R=leg(76,-100,6,92);SIT_R.fx=-12;var SIT_L=leg(78,-90,-88,-90);
P.sit=body(180,172,SIT_R,SIT_L);sitArms(P.sit,false);
P.tash=body(180,172,SIT_R,SIT_L);sitArms(P.tash,true);

/* tawarruk: seat on the floor, left foot out under the right shin */
var TW_R=leg(84,-102,4,92),TW_L=leg(88,-93,-95,-95);TW_R.fx=-12;TW_L.fx=34;
(function(){var p=body(180,172,TW_R,TW_L),J=R.fk(p),fy=floorY(p);TW_L.ax=J.Rank[0]+20;TW_L.ay=fy+6;TW_L.ft=88;TW_L.to=90;})();
P.tawar=body(180,172,TW_R,TW_L);P.tawar.leftFootFront=true;sitArms(P.tawar,false);
P.tawarP=body(180,172,TW_R,TW_L);P.tawarP.leftFootFront=true;sitArms(P.tawarP,true);
P.salamR=clone(P.tawar);P.salamR.turn=1;P.salamR.hd=178;
P.salamL=clone(P.tawar);P.salamL.turn=-1;P.salamL.hd=178;

/* going down and coming up */
P.crouch=body(128,120,leg(55,-35,62,90),leg(55,-35,62,90));
(function(p){var J=R.fk(p);["R","Lf"].forEach(function(s,i){var K=J[s+"knee"],W=[K[0]+15-i*2,K[1]+18];
  setEW(p,s,R.lerp(J.sa,W,.5).map(function(v,j){return v+(j?2:-6);}),W,-4,"knee");});})(P.crouch);
P.kneel=body(172,165,leg(6,-102,2,92),leg(6,-102,2,92));hang(P.kneel);
/* hands reach the floor at exactly the spot they keep in sujud (same legs, so same hip frame) */
P.kneelHands=body(100,95,SUJ_LEG,SUJ_LEG);
(function(p){var J=R.fk(p);
  ["R","Lf"].forEach(function(s){var Js=R.fk(P.sujud),W=Js[s+"wri"],E=R.lerp(J.sa,W,.5).map(function(v,j){return v+(j?6:-8);});
    setEW(p,s,E,W,90,"flat",{plant:1});});})(P.kneelHands);

if(typeof module!=="undefined")module.exports=P;else root.SalahPoses=P;
})(this);
