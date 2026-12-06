/* Shared by every page. Built to /assets/site.js. */
(function(){
  "use strict";
  var d=document.documentElement;
  // the language of the page last read is the site-wide choice (entry pages use it to pick a language)
  try{localStorage.setItem("lang",d.lang==="en"?"en":"ar")}catch(e){}

  var btn=document.getElementById("themeBtn");
  if(!btn)return;
  var mq=window.matchMedia("(prefers-color-scheme: dark)");
  function dark(){var t=d.getAttribute("data-theme");return t?t==="dark":mq.matches;}
  function paint(){
    var k=dark();
    d.classList.toggle("is-dark",k);
    var label=btn.getAttribute(k?"data-light":"data-dark");
    btn.setAttribute("aria-label",label);btn.title=label;
  }
  paint();
  if(mq.addEventListener)mq.addEventListener("change",paint);
  btn.addEventListener("click",function(){
    var next=dark()?"light":"dark";
    d.setAttribute("data-theme",next);
    try{localStorage.setItem("theme",next)}catch(e){}
    paint();
  });
})();
