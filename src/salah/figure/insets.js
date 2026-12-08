/* Close-up hand details shown beside the side-view figure. viewBox 0 0 120 120. */
(function(root){
"use strict";
var SK="#f3bd99",SKL="#583822",RB="#7c90a9",RBD="#6c7f99",RBL="#484b53",CAP="#f4f7fc",CAPL="#484b53",BRD="#3b2b21"; /* palette from ref/ */
function P(d,f,s,w){return '<path d="'+d+'" fill="'+(f||"none")+'"'+(s?' stroke="'+s+'" stroke-width="'+(w||2)+'" stroke-linejoin="round" stroke-linecap="round"':'')+'/>';}
function L(d,w,o){return '<path d="'+d+'" fill="none" stroke="'+SKL+'" stroke-width="'+(w||1.1)+'" stroke-linecap="round" opacity="'+(o||.55)+'"/>';}
/* transform helper: point (a,b) in a hand frame at x,y, rotated by deg, mirrored by t, scaled by sc */
function fr(x,y,deg,t,sc){var r=deg*Math.PI/180,c=Math.cos(r),s=Math.sin(r);return function(a,b){a*=t*sc;b*=sc;return (x+a*c-b*s).toFixed(1)+","+(y+a*s+b*c).toFixed(1);};}
/* Open hand, wrist at (0,0) running into the sleeve below, fingers along -y, thumb on side t (+x).
   Style: one thin brown outline, flat skin fill, a soft shadow along the outer edge, slender fingers
   with small gaps between them, and a long thumb that grows out of the palm edge.
   palm=true adds the thumb-base crease (palm toward the viewer). spread fans the fingers (degrees). */
var FING=[ /* centre x at the web, web y, width, length from the web: index, middle, ring, little */
  [6.1,-20.5,3.9,16.5],[2,-21.6,4,19],[-2.1,-21,3.8,17.6],[-6,-19,3.3,13.4]];
var SKD="#d9a383";
function hand(x,y,deg,t,sc,spread,palm){
  var q=fr(x,y,deg,t,sc||1),sp=spread==null?2:spread;
  function R(f,i,px,py){var a=((1.5-i)*sp)*Math.PI/180,c=f[0],ky=f[1],dx=px-c,dy=py-ky;
    return q(c+dx*Math.cos(a)-dy*Math.sin(a),ky+dx*Math.sin(a)+dy*Math.cos(a));}
  var d="M"+q(6.4,9)+" L"+q(6.4,1)+" C"+q(6.8,-2.5)+" "+q(8.2,-4.6)+" "+q(10,-6.6)+
    /* thumb: outer edge up and out, rounded tip, inner edge back to the web */
    " C"+q(12.6,-9.6)+" "+q(15.4,-14.4)+" "+q(16.8,-18.8)+" C"+q(17.6,-21.4)+" "+q(15.6,-23)+" "+q(14.3,-21)+
    " C"+q(13,-18.6)+" "+q(10.8,-16)+" "+q(8.3,-15.4);
  FING.forEach(function(f,i){
    var c=f[0],ky=f[1],w=f[2]/2,ln=f[3],tip=ky-ln,wt=w*0.86;
    d+=" L"+R(f,i,c+w,ky)+" C"+R(f,i,c+w,ky-ln*0.45)+" "+R(f,i,c+wt,tip+wt*1.8)+" "+R(f,i,c+wt,tip+wt)+
      " C"+R(f,i,c+wt,tip-wt*0.4)+" "+R(f,i,c-wt,tip-wt*0.4)+" "+R(f,i,c-wt,tip+wt)+
      " C"+R(f,i,c-wt,tip+wt*1.8)+" "+R(f,i,c-w,ky-ln*0.45)+" "+R(f,i,c-w,ky);
    var n=FING[i+1];if(n)d+=" L"+q((c-w+n[0]+n[2]/2)/2,(ky+n[1])/2+1.6);
  });
  d+=" C"+q(-8.4,-14)+" "+q(-8.6,-6)+" "+q(-6.8,0)+" L"+q(-6.4,9)+" Z";
  /* fill, then a soft shadow band along the little-finger edge, then the outline on top */
  var h='<path d="'+d+'" fill="'+SK+'"/>';
  h+='<path d="M'+q(-6.4,9)+" L"+q(-6.8,0)+" C"+q(-8.6,-6)+" "+q(-8.4,-14)+" "+q(-7.7,-19)+" L"+q(-5.2,-18.4)+" C"+q(-5.6,-12)+" "+q(-5.2,-5)+" "+q(-3.8,0)+" L"+q(-3.6,9)+' Z" fill="'+SKD+'" opacity=".55"/>';
  h+='<path d="'+d+'" fill="none" stroke="'+SKL+'" stroke-width="1.3" stroke-linejoin="round"/>';
  if(palm)h+=L("M"+q(8.6,-15.6)+" C"+q(4.6,-12)+" "+q(3.4,-6)+" "+q(4.6,-0.5),0.9,.55);
  return h;
}
function sleeve(x1,y1,x2,y2,w,col){var dx=x2-x1,dy=y2-y1,l=Math.hypot(dx,dy),nx=-dy/l*w/2,ny=dx/l*w/2;
  return P("M"+(x1+nx).toFixed(1)+","+(y1+ny).toFixed(1)+" L"+(x2+nx).toFixed(1)+","+(y2+ny).toFixed(1)+" L"+(x2-nx).toFixed(1)+","+(y2-ny).toFixed(1)+" L"+(x1-nx).toFixed(1)+","+(y1-ny).toFixed(1)+" Z",col||RB,RBL,1.5);}
/* front view of the worshipper's head: the side figure's cartoon front head (rig.js), so both match,
   over a neck and the thobe's collar */
function frontHead(){
  var h=P("M50,66 L49.6,93 L70.4,93 L70,66 Z",SK,SKL,1.2);
  h+=P("M47,85.6 L47,93 C52,96.4 68,96.4 73,93 L73,85.6 C68,89 52,89 47,85.6 Z",RB,RBL,1.4)+P("M60,95.6 L60,114",null,RBL,1.2);
  return h+'<g transform="translate(60,56) scale(.95)">'+root.SalahRig.headFront([0,0],180,1)+'</g>';
}
var A={};

/* takbir: front view; palms at the shoulders, fingertips at the tops of the ears, fingers together, palms forward */
A.takbir={cap:"الكفّان حذو المنكبين، وأطراف الأصابع عند أعلى الأذنين، والأصابع مضمومة وباطن الكفين إلى القبلة",svg:
  P("M8,120 C10,104 24,94 44,90 L76,90 C96,94 110,104 112,120 Z",RB,RBL,1.5)+frontHead()+
  /* hands first, so each sleeve cuff covers its wrist */
  hand(24,92,0,1,0.9,1.2,true)+hand(96,92,0,-1,0.9,1.2,true)+
  sleeve(20,120,22,91,15)+sleeve(100,120,98,91,15)};

/* fold: front view of the chest; left forearm across, right hand laid over the left wrist */
A.fold={cap:"اليد اليمنى فوق ظهر الكف اليسرى والرسغ، على الصدر",svg:
  P("M8,0 L112,0 L112,120 L8,120 Z",RB,null)+
  P("M42,0 C46,10 74,10 78,0",null,RBL,1.5)+'<path d="M60,8 L60,30" stroke="'+RBL+'" stroke-width="1.4" opacity=".45"/>'+
  hand(72,48,-90,1,0.95,1)+sleeve(122,50,72,48,20,RBD)+
  hand(46,64,72,-1,1.0,1)+sleeve(-4,80,46,64,21)};

/* ruku: front view of the knees; palms on the kneecaps, fingers spread, thumbs on the inner side */
function kneeHand(x,t){
  /* hand pointing down, fingers spread over the kneecap, thumb on the inner side */
  return hand(x,30,180,-t,0.95,7)+sleeve(x-1*t,0,x,34,17);
}
A.ruku={cap:"الكفّان على الركبتين، والأصابع مفرّجة",svg:
  /* one thobe over both knees (a robe, not trouser legs): a soft fold between the knees */
  P("M4,0 L116,0 L116,120 L4,120 Z",RB,null)+
  '<path d="M60,0 C58,30 58,48 60,62 C62,80 61,100 60,120" stroke="'+RBL+'" stroke-width="1.3" fill="none" opacity=".35"/>'+
  '<ellipse cx="33" cy="62" rx="14" ry="10" fill="'+RBD+'" opacity=".35"/><ellipse cx="87" cy="62" rx="14" ry="10" fill="'+RBD+'" opacity=".35"/>'+
  kneeHand(33,1)+kneeHand(87,-1)};

/* sujud: front view from the qibla; palms flat beside the head, fingers together toward the qibla, elbows raised */
function flatFront(x,t){
  var q=fr(x,100,0,t,1);
  return P("M"+q(-11,0)+" C"+q(-11,-5)+" "+q(-6,-7)+" "+q(0,-7)+" C"+q(6,-7)+" "+q(11,-5)+" "+q(11,0)+" C"+q(11,3)+" "+q(6,4)+" "+q(0,4)+" C"+q(-6,4)+" "+q(-11,3)+" "+q(-11,0)+" Z",SK,SKL,2)+
    L("M"+q(-5,0)+" L"+q(-5,3.2))+L("M"+q(0,0.2)+" L"+q(0,3.8))+L("M"+q(5,0)+" L"+q(5,3.2));
}
A.sujud={cap:"الجبهة والأنف على الأرض، والكفّان بجوار الرأس، والمرفقان مرفوعان بعيدا عن الجنبين",svg:
  P("M0,100 L120,100 L120,120 L0,120 Z","#cdb790",null)+
  P("M28,96 C30,60 44,36 60,36 C76,36 90,60 92,96 Z",RB,RBL,1.5)+
  /* upper arms out to raised elbows, forearms down to the hands */
  P("M40,64 C30,62 20,60 14,62 C10,64 10,70 14,72 C22,74 32,76 42,78 Z",RB,RBL,1.5)+
  P("M80,64 C90,62 100,60 106,62 C110,64 110,70 106,72 C98,74 88,76 78,78 Z",RB,RBL,1.5)+
  P("M10,68 C12,62 19,62 21,68 L33,96 L22,97 Z",RB,RBL,1.5)+P("M110,68 C108,62 101,62 99,68 L87,96 L98,97 Z",RB,RBL,1.5)+
  flatFront(28,1)+flatFront(92,-1)+
  P("M46,90 C46,76 52,70 60,70 C68,70 74,76 74,90 C74,96 68,100 60,100 C52,100 46,96 46,90 Z",SK,SKL,2.2)+
  P("M46,88 C46,74 52,68 60,68 C68,68 74,74 74,88 C68,84 52,84 46,88 Z",CAP,CAPL,2)};

/* sitting: top view as the worshipper sees his own lap, knees at the top */
function thighs(){
  /* one thobe draped over both knees (a robe, not trouser legs): two knee bumps, a soft dip and fold between */
  return P("M10,120 C10,80 12,40 16,24 C20,10 50,10 54,24 C56,30 58,32 60,32 C62,32 64,30 66,24 C70,10 100,10 104,24 C108,40 110,80 110,120 Z",RB,RBL,1.5)+
         '<path d="M60,40 C58,70 61,95 60,120" stroke="'+RBL+'" stroke-width="1.3" fill="none" opacity=".35"/>';
}
function thighHand(x,t,y){return hand(x,y,0,t,1.0,1.5)+sleeve(x-2*t,124,x,y+2,18);}
A.sit={cap:"الكفّان على الفخذين قرب الركبتين، والأصابع مضمومة إلى القبلة",svg:thighs()+thighHand(35,1,72)+thighHand(85,-1,72)};

/* tashahhud: left hand flat; right hand with little and ring fingers curled, thumb touching the middle finger, index pointing forward */
A.tash={cap:"اليمنى: قبض الخنصر والبنصر، وتحليق الإبهام مع الوسطى، والإشارة بالسبابة إلى القبلة",svg:thighs()+thighHand(35,1,72)+
  sleeve(87,124,85,74,18)+
  /* back of the hand */
  P("M77,74 C76,66 77,58 80,54 L92,54 C95,58 96,66 94,74 Z",SK,SKL,2.2)+
  /* curled little and ring fingers (knuckles) */
  P("M86,55 C86,49 90,48 92,50 C94,52 94,56 92,58",SK,SKL,2)+P("M90,56 C90,51 94,50 96,53 C97,56 96,59 94,60",SK,SKL,2)+
  /* middle finger curled to meet the thumb: a ring */
  P("M80,56 C79,50 83,47 85,50 C86,53 84,56 81,57",SK,SKL,2)+
  P("M76,66 C72,62 72,56 76,53 C79,51 82,52 82,55",SK,SKL,2)+
  /* index finger, normal length, toward the qibla */
  P("M79,55 C79,46 79.5,40 80.5,35 C81,32 84.5,32 85,35 C85.8,40 86,46 86,55 Z",SK,SKL,2.2)+
  L("M80,44 L85,44")+
  '<path d="M82.8,22 L79,29 L86.6,29 Z" fill="#e0a030"/>'};

if(typeof module!=="undefined")module.exports=A;else root.SalahInsets=A;
})(this);
