/* Wudu postures for the shared side-view rig (src/salah/figure/rig.js). Coordinates are in the hip frame:
   x forward (screen right), y up, hip at the origin. Standing: arm socket (0,98), head centre about (6,140),
   mouth (25,123), nose tip (32,131), forehead (28,153), chin (16,114), ear (-3,141), top of head (9,170).
   Sleeves are rolled up (roll) and from the head wipe on the kufi is off (bare). */
(function(root){
"use strict";
var R=root.SalahRig;
var L=R.L;
function leg(th,sh,ft,to){return {th:th,sh:sh,ft:ft,to:to};}
function arm0(){return {ua:0,fa:0,hd:0,us:1,fs:1,hs:1,st:"hang",plant:0,roll:1};}
/* ponytail: same as setEW/body/hang in src/salah/figure/poses.js, which keeps them private */
function setEW(p,s,E,W,hd,st){
  var J=R.fk(p),A=p["A"+s]=p["A"+s]||arm0();
  /* no arm longer than it is: pull an out-of-reach wrist in and bend the elbow with true lengths */
  if(R.len(R.sub(E,J.sa))>L.ua*1.02||R.len(R.sub(W,E))>L.fa*1.02){var k=R.armIK(J.sa,W,E,L.ua,L.fa,R.side(J.sa,E,W)||1);E=k.E;W=k.W;}
  var ue=R.sub(E,J.sa),fw=R.sub(W,E);
  A.ua=R.ang(ue);A.us=R.len(ue)/L.ua;A.fa=R.ang(fw);A.fs=R.len(fw)/L.fa;A.hd=hd;A.st=st;A.roll=1;
}
function body(torso,hd,R_,Lf,bare){return {torso:torso,hd:hd,R:R_,Lf:Lf,AR:arm0(),ALf:arm0(),bare:bare?1:0,stool:0};}
function hangArm(p,s){var dx=s==="R"?0:2;setEW(p,s,[-3+dx,38],[3+dx,-15],4,"hang");}
function pose(hd,bare,fn){var p=body(180,hd,ST,ST,bare);hangArm(p,"R");hangArm(p,"Lf");if(fn)fn(p);return p;}
var ST=leg(1,0,62,90);
var P={};

P.stand=pose(170,0);
/* palms together in front of the belly, rubbing */
P.handsA=pose(150,0,function(p){setEW(p,"R",[4,50],[36,70],92,"flat");setEW(p,"Lf",[6,50],[34,64],88,"flat");});
P.handsB=pose(150,0,function(p){setEW(p,"R",[4,50],[44,72],96,"flat");setEW(p,"Lf",[6,50],[30,62],84,"flat");});
/* right palm cupped at the mouth, then lowered a little */
P.mouth=pose(172,0,function(p){setEW(p,"R",[16,48],[31,89],176,"edge");});
P.mouthOff=pose(166,0,function(p){setEW(p,"R",[16,46],[38,76],158,"edge");});
/* right palm at the nose: breathe the water in, then let it out */
P.nose=pose(172,0,function(p){setEW(p,"R",[16,50],[34,97],177,"edge");});
P.noseOff=pose(166,0,function(p){setEW(p,"R",[16,46],[40,80],158,"edge");});
/* both palms on the face, from the forehead down to the chin */
P.faceTop=pose(172,0,function(p){setEW(p,"R",[18,68],[25,122],178,"edge");setEW(p,"Lf",[20,68],[27,122],178,"edge");});
P.faceLow=pose(170,0,function(p){setEW(p,"R",[16,56],[22,102],178,"edge");setEW(p,"Lf",[18,56],[24,102],178,"edge");});
/* right forearm held forward, left hand rubbing it from the wrist to the elbow; then the other side */
P.armR1=pose(150,0,function(p){setEW(p,"R",[6,50],[56,60],92,"flat");setEW(p,"Lf",[14,62],[40,78],35,"flat");});
P.armR2=pose(150,0,function(p){setEW(p,"R",[6,50],[56,60],92,"flat");setEW(p,"Lf",[-2,66],[14,80],70,"flat");});
P.armL1=pose(150,0,function(p){setEW(p,"Lf",[8,50],[58,60],92,"flat");setEW(p,"R",[14,62],[42,78],35,"flat");});
P.armL2=pose(150,0,function(p){setEW(p,"Lf",[8,50],[58,60],92,"flat");setEW(p,"R",[-2,66],[16,80],70,"flat");});
/* kufi off; wet palms from the front of the head to the back of the neck, then back again */
P.bare=pose(170,1);
P.headF=pose(172,1,function(p){setEW(p,"R",[34,126],[27,160],-98,"flat");setEW(p,"Lf",[36,126],[29,160],-98,"flat");});
P.headB=pose(176,1,function(p){setEW(p,"R",[18,136],[-8,164],-70,"flat");setEW(p,"Lf",[20,136],[-6,164],-70,"flat");});
/* index fingers inside the ears, thumbs behind them */
P.ears=pose(170,1,function(p){setEW(p,"R",[12,74],[-3,108],178,"edge");});
P.earsOff=pose(170,1,function(p){setEW(p,"R",[12,70],[2,100],176,"edge");});
/* sitting on a stool, shins upright; to wash a foot it goes forward, he bends over it and both palms rub it
   from the toes to the ankle (near hand on top, far hand around the heel), right foot first, then the left */
var SIT=leg(86,-4,62,90),OUT=leg(82,20,62,90);
function reach(p,s,W,hd,bend){var J=R.fk(p),a=R.ik(J.sa,W,bend);setEW(p,s,R.add(J.sa,a.ua,L.ua),W,hd,"flat");}
function seat(torso,hd,Rl,Ll){var p=body(torso,hd,Rl,Ll,1);p.stool=1;return p;}
function wash(near,k){var p=near?seat(106,100,OUT,SIT):seat(106,100,SIT,OUT),J=R.fk(p),f=near?"R":"Lf",o=near?"Lf":"R",
  a=J[f+"ank"],t=[(J[f+"ball"][0]+J[f+"tip"][0])/2,J[f+"ball"][1]];
  /* k=0: hand on the toes; k=1: hand at the ankle */
  reach(p,f,R.lerp([t[0]-30,t[1]+16],[a[0]-2,a[1]+24],k),70-30*k,-1);
  reach(p,o,[a[0]-16,a[1]+24-6*k],38,-1);
  return p;}
P.feetRA=wash(1,0);P.feetRB=wash(1,1);P.feetLA=wash(0,0);P.feetLB=wash(0,1);
P.sitUp=seat(176,170,SIT,SIT);(function(J){reach(P.sitUp,"R",[J.Rknee[0]-34,J.Rknee[1]+14],96,-1);reach(P.sitUp,"Lf",[J.Lfknee[0]-30,J.Lfknee[1]+14],96,-1);})(R.fk(P.sitUp)); /* palms on the thighs */

root.WuduPoses=P;
})(window);
