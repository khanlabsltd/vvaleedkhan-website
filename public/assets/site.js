(function(){
var d=document;
var bar=d.getElementById('progress');
function onScroll(){var h=d.documentElement,t=h.scrollHeight-h.clientHeight;if(bar)bar.style.width=(t>0?Math.min(100,h.scrollTop/t*100):0)+'%'}
addEventListener('scroll',onScroll,{passive:true});onScroll();
var links=[].slice.call(d.querySelectorAll('.toc a'));
if(links.length){
 var heads=links.map(function(a){return d.getElementById(a.getAttribute('href').slice(1))}).filter(Boolean);
 var tick=false;
 var mark=function(){tick=false;var cur=null;heads.forEach(function(h){if(h.getBoundingClientRect().top<=140)cur=h.id});links.forEach(function(a){a.classList.toggle('on',cur&&a.getAttribute('href')==='#'+cur)})};
 addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(mark)}},{passive:true});mark();
}
var cp=d.getElementById('copylink');
if(cp)cp.addEventListener('click',function(){var u=location.href.split('#')[0];(navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(function(){cp.textContent='Link copied'}).catch(function(){prompt('Copy this link',u)});});
var chips=d.querySelectorAll('.chip');
if(chips.length){chips.forEach(function(c){c.addEventListener('click',function(){chips.forEach(function(x){x.setAttribute('aria-pressed','false')});c.setAttribute('aria-pressed','true');var k=c.dataset.k;d.querySelectorAll('[data-cat]').forEach(function(li){li.style.display=(k==='all'||li.dataset.cat===k)?'':'none'})})})}
// shared helpers for tools
window.WK={
 save:function(k,v){try{localStorage.setItem('wk_'+k,JSON.stringify(v))}catch(e){}},
 load:function(k,f){try{var v=localStorage.getItem('wk_'+k);return v?JSON.parse(v):f}catch(e){return f}},
 money:function(n,c){if(!isFinite(n))return '-';return (n<0?'-':'')+Math.abs(Math.round(n)).toLocaleString('en-US')+' '+(c||'')},
 num:function(id){var v=parseFloat((d.getElementById(id)||{}).value);return isFinite(v)?v:0},
 copy:function(t,btn){var done=function(){if(btn){var o=btn.textContent;btn.textContent='Copied';setTimeout(function(){btn.textContent=o},1500)}};if(navigator.clipboard){navigator.clipboard.writeText(t).then(done).catch(function(){prompt('Copy:',t)})}else prompt('Copy:',t)}
};
})();
/* Travel pages: line the sticky menu's paper up with the page's paper, so the menu looks see-through. */
(function(){var b=document.body,m=document.querySelector('.menu');if(!m||!b.matches('.topic-travel.is-post,.journal'))return;
var t=false,set=function(){t=false;m.style.backgroundPositionY=-(m.getBoundingClientRect().top+window.pageYOffset)+'px'},on=function(){if(!t){t=true;requestAnimationFrame(set)}};
addEventListener('scroll',on,{passive:true});addEventListener('resize',on);addEventListener('load',on);set()})();
