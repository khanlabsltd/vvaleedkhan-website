---
title: A simple checklist before starting any new venture
description: 'A free interactive checklist of questions to answer before you start
  a new business: problem, customer, money, time, people, competition, test, exit.'
slug: checklist-before-starting-a-new-venture
type: guide
topic: business-finance
tags:
- start
date: '2026-11-04'
updated: '2026-12-02'
author: waleed-khan
image: /assets/og/checklist-before-starting-a-new-venture.png
image_alt: ''
draft: false
sponsored: false
redirect_from:
- /entrepreneurialism/checklist-before-starting-a-new-venture.html
html: true
---
<div class="takeaways"><h2>In short</h2><ul><li>Answer eight groups of questions before you spend money on a new venture.</li><li>If most answers are guesses, spend a few weeks turning them into facts.</li><li>The question you cannot answer is usually the one that causes trouble later.</li><li>Always know your exit: how you stop and how much you lose.</li></ul></div>
<p>Most new ventures do not fail because the idea was terrible. They fail because something obvious was never checked. Before you spend money or time on a new business, answer these questions in writing. If you cannot answer one, find out before you start. For a business to succeed, there must be demand for the service or product. For a startup, it is very difficult to create new demand from scratch.</p>
<p>The checklist below is interactive: tick each question when you have a written answer, and the tool shows how ready you are and which areas still need work.</p>

<h2 id="why-a-written-checklist-works">Why a written checklist works</h2>
<p>Ideas feel clear in your head and fall apart on paper. Writing the answers forces you to find the gaps, gives you something to show a partner or adviser, and lets you compare your plan with what actually happens. It takes an hour or two and can save months. If you want a deeper test of demand, follow it with <a href="/blog/business-finance/how-to-validate-a-business-idea/">how to validate a business idea</a>.</p>

<h2 id="try-it-the-venture-readiness-checklist">Try it: the venture readiness checklist</h2>
<div class="tool" id="t-check">
<h3>Venture readiness checklist</h3>
<p class="sub">Tick a question only when you have written the answer down. Your ticks are saved in your browser.</p>
<div id="ck-list"></div>
<div class="out" id="ck-out" aria-live="polite"></div>
<div class="btns"><button type="button" id="ck-copy">Copy my open questions</button><button type="button" class="alt" id="ck-reset">Start again</button></div>
<noscript>This tool needs JavaScript. The full list of questions is below the tool.</noscript>
</div>
<script>
document.addEventListener('DOMContentLoaded',function(){
var G=[
["1. The problem",["What problem does this solve, in one sentence?","Who has this problem today, and how are they handling it now?","Would they pay to have it solved, or is it only \"nice to have\"?"]],
["2. The customer",["Who exactly is the first customer? Can you name five people or businesses?","Have you spoken to at least three of them?","Where will you find more of them?"]],
["3. The money",["What does it cost to start, and what does it cost every month to keep running?","How much will you charge, and how many sales cover your costs?","How long can you last if sales are slow for six months?"]],
["4. Your time",["How many hours a week will this take?","Which of your current businesses or commitments will get less of you?","Can it run for a week without you?"]],
["5. The people and the rules",["Who do you need: a supplier, a partner, a first hire?","What licences, registrations or taxes apply where you operate?","Is there a written agreement with everyone you depend on?"]],
["6. The competition",["Who else sells something similar, and what do they do well?","Why would a customer pick you over them?"]],
["7. The test",["What is the smallest version you can sell next month?","What result would tell you to continue, and what result would tell you to stop?"]],
["8. The exit",["If it does not work, how do you stop and how much do you lose?","Is that a loss you can accept?"]]
];
var box=document.getElementById('ck-list'),out=document.getElementById('ck-out');
var st=WK.load('checklist',{}),all=[];
G.forEach(function(g,gi){var f=document.createElement('fieldset');f.className='q';var h='<legend>'+g[0]+'</legend>';
 g[1].forEach(function(q,qi){var id='c'+gi+'_'+qi;all.push({id:id,g:g[0],q:q});h+='<label class="opt"><input type="checkbox" id="'+id+'"'+(st[id]?' checked':'')+'> <span>'+q+'</span></label>'});
 f.innerHTML=h;box.appendChild(f)});
function open_(){return all.filter(function(a){return !document.getElementById(a.id).checked})}
function calc(){
 var done=0,groups={};st={};
 all.forEach(function(a){var c=document.getElementById(a.id).checked;st[a.id]=c;if(c)done++;groups[a.g]=groups[a.g]||{d:0,t:0};groups[a.g].t++;if(c)groups[a.g].d++});
 WK.save('checklist',st);
 var pct=Math.round(done/all.length*100);
 var h='<p class="tag">Progress</p><p class="big">'+done+' of '+all.length+' answered</p><div class="bar"><i style="width:'+pct+'%"></i></div>';
 var gaps=Object.keys(groups).filter(function(k){return groups[k].d<groups[k].t});
 if(!gaps.length)h+='<h4>Ready for a small test</h4><p>Every question has a written answer. Next, run the smallest paid test and keep to your stop rule.</p>';
 else h+='<h4>Still open</h4><ul>'+gaps.map(function(k){return '<li>'+k+' ('+groups[k].d+' of '+groups[k].t+')</li>'}).join('')+'</ul>';
 out.innerHTML=h;
}
box.addEventListener('change',calc);calc();
document.getElementById('ck-copy').addEventListener('click',function(e){var o=open_();var t=o.length?'Open questions for my new venture:\n'+o.map(function(a){return '- ['+a.g+'] '+a.q}).join('\n'):'All questions answered.';WK.copy(t,e.target)});
document.getElementById('ck-reset').addEventListener('click',function(){all.forEach(function(a){document.getElementById(a.id).checked=false});calc()});
});
</script>

<h2 id="the-checklist-in-detail">The checklist in detail</h2>
<h2 id="1-the-problem">1. The problem</h2>
<ul>
  <li>What problem does this solve, in one sentence?</li>
  <li>Who has this problem today, and how are they handling it now?</li>
  <li>Would they pay to have it solved, or is it only "nice to have"?</li>
</ul>
<p>If the answer to the last question is "nice to have", be careful. People pay quickly for problems that cost them money, time or stress. They rarely pay for problems they can live with.</p>
<h2 id="2-the-customer">2. The customer</h2>
<ul>
  <li>Who exactly is the first customer? Can you name five people or businesses?</li>
  <li>Have you spoken to at least three of them?</li>
  <li>Where will you find more of them?</li>
</ul>
<p>"Everyone" is not a customer. A good test is whether you could send a message to five specific people today.</p>
<h2 id="3-the-money">3. The money</h2>
<ul>
  <li>What does it cost to start, and what does it cost every month to keep running?</li>
  <li>How much will you charge, and how many sales cover your costs?</li>
  <li>How long can you last if sales are slow for six months?</li>
</ul>
<p>Use real quotes and real prices, not guesses. The <a href="/blog/business-finance/cash-flow-for-small-businesses/">13-week cash flow forecast</a> and the <a href="/blog/business-finance/how-to-price-your-services/">pricing calculator</a> help here.</p>
<h2 id="4-your-time">4. Your time</h2>
<ul>
  <li>How many hours a week will this take?</li>
  <li>Which of your current businesses or commitments will get less of you?</li>
  <li>Can it run for a week without you?</li>
</ul>
<h2 id="5-the-people-and-the-rules">5. The people and the rules</h2>
<ul>
  <li>Who do you need: a supplier, a partner, a first hire?</li>
  <li>What licences, registrations or taxes apply where you operate?</li>
  <li>Is there a written agreement with everyone you depend on?</li>
</ul>
<p>Rules differ by country. See <a href="/blog/business-finance/register-a-business-in-pakistan/">registering a business in Pakistan</a> and <a href="/blog/business-finance/start-a-business-in-the-uae-as-a-foreigner/">starting a business in the UAE</a> for two examples, and always confirm on the official sites.</p>
<h2 id="6-the-competition">6. The competition</h2>
<ul>
  <li>Who else sells something similar, and what do they do well?</li>
  <li>Why would a customer pick you over them?</li>
</ul>
<h2 id="7-the-test">7. The test</h2>
<ul>
  <li>What is the smallest version you can sell next month?</li>
  <li>What result would tell you to continue, and what result would tell you to stop?</li>
</ul>
<h2 id="8-the-exit">8. The exit</h2>
<ul>
  <li>If it does not work, how do you stop and how much do you lose?</li>
  <li>Is that a loss you can accept?</li>
</ul>

<h2 id="how-to-use-it">How to use it</h2>
<p>Write one or two lines under each question. If most answers are guesses, spend a few weeks turning them into facts. If you cannot answer a question after that, it is the one that will cause trouble later. When every box is ticked, write your plan on one page with the <a href="/blog/business-finance/one-page-business-plan/">one-page business plan</a>, and start with the smallest test you can run.</p>
<section class="faq" aria-labelledby="faq"><h2 id="faq">Frequently asked questions</h2>
<details><summary>How long does it take to complete the checklist?</summary><p>One or two hours if you already know your market, longer if you need to talk to customers or get quotes. The time is well spent because it replaces guesses with facts before you spend money.</p></details>
<details><summary>What if I cannot answer some of the questions?</summary><p>That is the useful part. Treat each unanswered question as a task: find a person to ask, a price to check or a rule to look up. The question you cannot answer is usually the one that causes trouble later.</p></details>
<details><summary>Should I use this checklist for a second or third business?</summary><p>Yes, and pay special attention to the questions about your time and who gets less of you. Each extra venture takes attention from the others.</p></details>
<details><summary>Is this checklist enough to start a business?</summary><p>It is a first filter, not a full plan. After it, test demand with real customers and write a short plan with numbers.</p></details>
<details><summary>Does the tool save my answers?</summary><p>The ticks are saved in your browser on your device only. Nothing is sent to a server, and clearing your browser data removes them.</p></details>
</section>
  <div class="work">
    <h2 id="work-with-me">Work with me</h2>
    <p>I offer business consultancy, strategy and business development for founders and small businesses. If you are starting or growing a business and want a second pair of eyes, get in touch.</p>
    <p><a class="cta" href="/blog/work-with-me/">Work with me</a></p>
  </div>
