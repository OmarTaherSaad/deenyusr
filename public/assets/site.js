/* Shared by every page. Built to /assets/site.js. */
(function(){
  "use strict";
  var d=document.documentElement;
  // the language of the page last read is the site-wide choice (entry pages use it to pick a language)
  try{localStorage.setItem("lang",{"en":"en","ar-EG":"eg"}[d.lang]||"ar")}catch(e){}

  var btn=document.getElementById("themeBtn");
  if(!btn)return;
  // light unless the visitor picked dark
  function dark(){return d.getAttribute("data-theme")==="dark";}
  function paint(){
    var k=dark();
    d.classList.toggle("is-dark",k);
    var label=btn.getAttribute(k?"data-light":"data-dark");
    btn.setAttribute("aria-label",label);btn.title=label;
  }
  paint();
  btn.addEventListener("click",function(){
    var next=dark()?"light":"dark";
    d.setAttribute("data-theme",next);
    try{localStorage.setItem("theme",next)}catch(e){}
    paint();
  });
})();
