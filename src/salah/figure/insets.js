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
/* front view of the worshipper's head, laid out from the user's flat reference sheet (Front View):
   long face, wide jaw, flat chin, wide neck, ears from brow to nose base, thick brows, dark irises with a
   highlight, nose as one side line and a base, mouth as one line with a short lower-lip mark. Thin dark lines,
   no blush; clean-shaven, short dark hair at the sides under the kufi. */
var EYE="#353235",FL="#493629",HAIR="#45454d",CAPD="#c9d0dc",SKS="#d9a383";
function frontHead(){
  var h="";
  /* hair at the sides, behind the face and ears */
  h+=P("M46.2,38 C43,38.4 41.6,42 41.6,46.4 C41.6,50.4 42.4,53.6 43.6,56 L46.4,56 Z",HAIR,null)+P("M73.8,38 C77,38.4 78.4,42 78.4,46.4 C78.4,50.4 77.6,53.6 76.4,56 L73.6,56 Z",HAIR,null);
  /* wide neck with the shadow under the jaw, and the thobe's round collar */
  h+=P("M47.6,70 L47.2,93 L72.8,93 L72.4,70 Z",SK,FL,1.2)+P("M47.6,72 C51,78.6 55.4,82.6 60,82.6 C64.6,82.6 69,78.6 72.4,72 L72.4,78 C68,85.4 64,87 60,87 C56,87 52,85.4 47.6,78 Z",SKS,null);
  /* stand collar and the front opening of the thobe, as in the reference */
  h+=P("M47,85.6 L47,93 C52,96.4 68,96.4 73,93 L73,85.6 C68,89 52,89 47,85.6 Z",RB,RBL,1.4)+P("M60,95.6 L60,114",null,RBL,1.2);
  /* ears */
  h+=P("M45.4,56 C43.4,54.8 41.6,55.4 41.8,57.6 C42,60.6 42.8,64 44.2,66.6 C44.8,67.8 45.8,68.2 46.4,67.6 Z",SK,FL,1.2)+P("M74.6,56 C76.6,54.8 78.4,55.4 78.2,57.6 C78,60.6 77.2,64 75.8,66.6 C75.2,67.8 74.2,68.2 73.6,67.6 Z",SK,FL,1.2);
  h+=P("M44.8,57.8 C43.6,57.8 43.4,59.4 44.2,61.8 C44.6,63.2 45.2,64 45.6,64",null,FL,.8)+P("M75.2,57.8 C76.4,57.8 76.6,59.4 75.8,61.8 C75.4,63.2 74.8,64 74.4,64",null,FL,.8);
  /* face: long, straight sides, angular jaw corner, flat chin */
  h+=P("M45.5,44.6 C45.2,50 45.2,54 45.4,57 C45.6,61 45.9,65 46.2,67.9 C46.8,70.6 47.6,72.4 48.7,73.7 C50.4,75.6 52,77 53.5,78.3 C55,79.6 56.2,80.4 57.2,80.6 C58.4,80.9 61.6,80.9 62.8,80.6 C63.8,80.4 65,79.6 66.5,78.3 C68,77 69.6,75.6 71.3,73.7 C72.4,72.4 73.2,70.6 73.8,67.9 C74.1,65 74.4,61 74.6,57 C74.8,54 74.8,50 74.5,44.6 Z",SK,FL,1.3);
  /* brows */
  h+=P("M49,54 C51,52.6 54.6,52.2 57.4,52.8 C57.8,53 57.8,53.8 57.4,53.9 C54.6,53.5 51.4,53.8 49.4,54.9 C48.9,55 48.7,54.3 49,54 Z",HAIR,null)+P("M71,54 C69,52.6 65.4,52.2 62.6,52.8 C62.2,53 62.2,53.8 62.6,53.9 C65.4,53.5 68.6,53.8 70.6,54.9 C71.1,55 71.3,54.3 71,54 Z",HAIR,null);
  /* eyes: white almond, large dark iris with a highlight, thick upper lid */
  [53.5,66.5].forEach(function(x){
    h+=P("M"+(x-3.7)+",57.3 C"+(x-2.2)+",55.2 "+(x+2.2)+",55.2 "+(x+3.7)+",57.3 C"+(x+2.2)+",59 "+(x-2.2)+",59 "+(x-3.7)+",57.3 Z","#ffffff",null);
    h+='<circle cx="'+x+'" cy="57.2" r="1.75" fill="'+EYE+'"/><circle cx="'+(x+0.6)+'" cy="56.6" r=".5" fill="#fff"/>';
    h+=P("M"+(x-3.9)+",57.5 C"+(x-2.2)+",55.1 "+(x+2.2)+",55.1 "+(x+3.9)+",57.3",null,FL,1.05);});
  /* nose: left side line, then the base with the nostrils */
  h+=P("M57.8,58.6 C57.6,61 57.2,63 56.6,64.6",null,FL,.9);
  h+=P("M56.6,64.6 C55.8,65.8 56.6,66.8 57.8,66.6 C58.8,67.4 61.2,67.4 62.2,66.6 C63.4,66.8 64.2,65.8 63.4,64.6",null,FL,.9);
  /* mouth and lower lip */
  h+=P("M54.6,71.2 C57.6,71.6 62.4,71.6 65.4,71.2",null,FL,1)+P("M57.8,73.4 C59.2,73.8 60.8,73.8 62.2,73.4",null,FL,.8);
  /* kufi over the hairline */
  h+=P("M44.2,45 C43.2,31 50.4,23.6 60,23.6 C69.6,23.6 76.8,31 75.8,45 C69.4,42.6 50.6,42.6 44.2,45 Z","#fbfaf5",CAPL,1.8);
  h+=P("M44.6,42.2 C50.6,40.2 69.4,40.2 75.4,42.2",null,CAPL,1.1);
  for(var r=0;r<3;r++)for(var k=0;k<6;k++)h+='<circle cx="'+(47.4+k*5+(r%2)*2.5).toFixed(1)+'" cy="'+(37.4-r*4.2)+'" r=".8" fill="'+CAPD+'"/>';
  return h;
}
var A={};

/* takbir: front view; palms at the shoulders, fingertips at the tops of the ears, fingers together, palms forward */
A.takbir={cap:"الكفّان حذو المنكبين، وأطراف الأصابع عند أعلى الأذنين، والأصابع مضمومة وباطن الكفين إلى القبلة",svg:
  P("M8,120 C10,104 24,94 44,90 L76,90 C96,94 110,104 112,120 Z",RB,RBL,1.5)+frontHead()+
  /* hands first, so each sleeve cuff covers its wrist */
  hand(28,99,0,1,1.1,1.2,true)+hand(92,99,0,-1,1.1,1.2,true)+
  sleeve(24,120,26,98,17)+sleeve(96,120,94,98,17)};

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
  P("M12,0 L52,0 C54,30 57,46 56,62 C55,82 52,100 50,120 L14,120 C12,100 10,82 10,62 C10,44 10,26 12,0 Z",RB,RBL,1.5)+
  P("M68,0 L108,0 C110,26 110,44 110,62 C110,82 108,100 106,120 L70,120 C68,100 65,82 64,62 C63,46 66,30 68,0 Z",RB,RBL,1.5)+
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
  return P("M10,120 C10,80 12,40 16,24 C20,10 50,10 54,24 C58,40 60,80 60,120 Z",RB,RBL,1.5)+
         P("M60,120 C60,80 62,40 66,24 C70,10 100,10 104,24 C108,40 110,80 110,120 Z",RB,RBL,1.5)+
         '<path d="M60,40 L60,120" stroke="'+RBL+'" stroke-width="2.4"/>';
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
