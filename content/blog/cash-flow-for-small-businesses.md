---
title: 'Cash flow for small businesses: a simple 13-week forecast'
description: Profit is not cash. Build a 13-week cash forecast, avoid shortfalls and
  speed up payments, with a free cash flow calculator and chart.
slug: cash-flow-for-small-businesses
type: guide
topic: business-finance
tags:
- money
date: '2026-11-14'
updated: '2026-12-02'
author: waleed-khan
image: /assets/og/cash-flow-for-small-businesses.png
image_alt: ''
draft: false
sponsored: false
redirect_from:
- /entrepreneurialism/cash-flow-for-small-businesses.html
html: true
---
<div class="takeaways"><h2>In short</h2><ul><li>Profit and cash are different: a business can be profitable on paper and still run out of money because customers pay late.</li><li>A 13-week cash forecast shows your weekly balance and warns you of a shortfall weeks before it happens.</li><li>The three levers are: collect sooner, spend later or smaller, and hold a buffer of about three months of fixed costs.</li><li>Use deposits, milestone invoices and clear payment terms to shorten the gap between work and cash.</li></ul></div>
<p>Many profitable businesses close because they ran out of cash. The work was done, the invoices were sent, the accounts showed a profit, but the money was not there on the day the rent, the salaries and the suppliers had to be paid. This is the most common financial surprise for small business owners, and it is largely avoidable. In this guide you will learn the difference between profit and cash, how to build a simple 13-week cash forecast, and how to close a gap if you see one coming. A calculator below does the arithmetic and draws the chart.</p>

<h2 id="profit-is-not-cash">Profit is not cash</h2>
<p>Imagine you finish a project in January and invoice 400,000. The accounting books show 400,000 of revenue in January. But your customer pays after 45 days, in mid-February. Meanwhile, you pay your freelancer, your rent and your software every week. In January you have profit on paper and an empty bank account. If the gap lasts longer than your reserves, you are in trouble.</p>
<p>That is why a cash view is different from a profit view. A profit and loss statement records when you earned and when you incurred costs. A cash forecast records when money actually moves in and out of your bank account. For survival, the second matters more day to day.</p>

<h2 id="the-four-things-that-drain-cash">The four things that drain cash</h2>
<ul>
<li><strong>Late customers.</strong> The longer they take to pay, the larger the gap you must fund.</li>
<li><strong>Growth.</strong> New customers need work, materials or staff before they pay you. Fast growth can drain cash faster than slow growth.</li>
<li><strong>Big one-off costs.</strong> Equipment, annual licences, deposits, taxes and insurance often arrive in lumps.</li>
<li><strong>Seasonality.</strong> Many businesses have slow months. In the Gulf and in Pakistan, holidays and religious seasons, school terms and summer travel can change demand and payment timing, so look at last year's pattern if you have it.</li>
</ul>

<h2 id="build-a-13-week-forecast">Build a 13-week forecast</h2>
<p>Thirteen weeks is a quarter. It is long enough to see problems coming, and short enough to be reasonably accurate. Follow these steps in a spreadsheet, or use the calculator below.</p>
<ol>
<li><strong>Start with the opening cash balance.</strong> The real figure in your accounts today, not an estimate.</li>
<li><strong>List expected cash coming in, week by week.</strong> Use the date you expect to be paid, not the date you invoice. Be cautious: use the customer's real payment history, not what the contract says.</li>
<li><strong>List cash going out, week by week.</strong> Rent, salaries, subscriptions, suppliers, loan repayments, tax payments, and the owner's pay. Include one-off costs in the weeks they fall due.</li>
<li><strong>Calculate the closing balance for each week.</strong> Opening balance plus cash in minus cash out. That is next week's opening balance.</li>
<li><strong>Find the lowest point.</strong> That is the number that matters. If it dips below zero, or below your comfort buffer, you have a problem to solve now, while there is time.</li>
<li><strong>Update every week.</strong> Replace forecasts with actual numbers and extend the forecast by one more week. After a few weeks you will see how accurate you are.</li>
</ol>

<h2 id="try-it-13-week-cash-flow-forecast">Try it: 13-week cash flow forecast</h2>
<p>Enter your numbers and see your weekly balance. The tool assumes your sales are spread evenly across the weeks and that customers pay after the delay you set. It is a simplified model, so adjust the inputs to reflect your situation, and use a spreadsheet if your income is lumpy.</p>
<div class="tool" id="t-cash">
<h3>13-week cash forecast</h3>
<p class="sub">All amounts in one currency. Costs are assumed to be paid in the week they occur.</p>
<div class="grid">
<div><label for="c-cur">Currency</label><select id="c-cur"><option>PKR</option><option>AED</option><option>USD</option><option>GBP</option><option>EUR</option></select></div>
<div><label for="c-open">Cash in the bank today</label><input type="number" id="c-open" value="300000" min="0"></div>
<div><label for="c-owed">Money customers already owe you</label><input type="number" id="c-owed" value="200000" min="0"></div>
<div><label for="c-rev">New sales per month</label><input type="number" id="c-rev" value="600000" min="0"></div>
<div><label for="c-delay">Customers pay after (days)</label><input type="number" id="c-delay" value="45" min="0" max="120"></div>
<div><label for="c-fix">Fixed costs per month</label><input type="number" id="c-fix" value="350000" min="0"></div>
<div><label for="c-var">Direct costs (% of sales)</label><input type="number" id="c-var" value="25" min="0" max="100"></div>
<div><label for="c-one">One-off cost</label><input type="number" id="c-one" value="150000" min="0"></div>
<div><label for="c-onew">...in week number</label><input type="number" id="c-onew" value="6" min="1" max="13"></div>
</div>
<div class="out" aria-live="polite"><p class="tag">Result</p><p class="big" id="c-head">-</p><p class="note" id="c-det"></p>
<div class="chart" id="c-chart" role="img" aria-label="Weekly cash balance chart"></div><p class="note" style="margin:6px 0 0">Weekly closing balance, weeks 1 to 13. Black bars are above zero, red bars are below zero.</p>
<div class="tw"><table><thead><tr><th>Week</th><th>Cash in</th><th>Cash out</th><th>Balance</th></tr></thead><tbody id="c-tb"></tbody></table></div></div>
<noscript>This tool needs JavaScript. Use the steps in the article above in a spreadsheet.</noscript>
</div>
<script>
document.addEventListener('DOMContentLoaded',function(){
var ids=['c-cur','c-open','c-owed','c-rev','c-delay','c-fix','c-var','c-one','c-onew'];
var s=WK.load('cash',{});
ids.forEach(function(i){var e=document.getElementById(i);if(s[i]!==undefined)e.value=s[i];e.addEventListener('input',calc)});
function calc(){
 var st={};ids.forEach(function(i){st[i]=document.getElementById(i).value});WK.save('cash',st);
 var c=st['c-cur'],open=WK.num('c-open'),owed=WK.num('c-owed'),rev=WK.num('c-rev'),delay=Math.round(WK.num('c-delay')/7),fix=WK.num('c-fix'),vp=WK.num('c-var')/100,one=WK.num('c-one'),ow=Math.max(1,Math.min(13,Math.round(WK.num('c-onew'))));
 var wr=rev*12/52,wf=fix*12/52,bal=open,rows=[],min=Infinity,minW=0,neg=0;
 var spread=Math.max(delay,1);
 for(var w=1;w<=13;w++){
  var inn=(w<=spread?owed/spread:0)+(w>delay?wr:0);
  var out=wf+wr*vp+(w===ow?one:0);
  bal+=inn-out;rows.push([w,inn,out,bal]);
  if(bal<min){min=bal;minW=w}
  if(bal<0&&!neg)neg=w;
 }
 var head=document.getElementById('c-head'),det=document.getElementById('c-det');
 if(neg){head.textContent='Cash runs out in week '+neg;det.innerHTML='Lowest point: <span class="neg">'+WK.money(min,c)+'</span> in week '+minW+'. Act now: collect sooner, delay or shrink spending, or arrange a buffer.'}
 else{head.textContent='Lowest balance: '+WK.money(min,c);det.textContent='Week '+minW+' is the tightest. You stay above zero for 13 weeks with these assumptions. Keep about three months of fixed costs ('+WK.money(fix*3,c)+') as a safety buffer.'}
 var mx=Math.max.apply(null,rows.map(function(r){return Math.abs(r[3])}).concat([1]));
 document.getElementById('c-chart').innerHTML=rows.map(function(r){return '<i class="'+(r[3]<0?'n':'')+'" style="height:'+Math.max(2,Math.abs(r[3])/mx*100)+'%" title="Week '+r[0]+': '+WK.money(r[3],c)+'"></i>'}).join('');
 document.getElementById('c-tb').innerHTML=rows.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+WK.money(r[1],c)+'</td><td>'+WK.money(r[2],c)+'</td><td'+(r[3]<0?' class="neg"':'')+'>'+WK.money(r[3],c)+'</td></tr>'}).join('');
}
calc();
});
</script>
<p class="note">Try changing "Customers pay after" from 45 to 15 days and see how much the lowest balance improves. That is the power of collecting faster.</p>

<h2 id="the-three-levers-when-cash-is-tight">The three levers when cash is tight</h2>
<h3>1. Collect sooner</h3>
<ul>
<li><strong>Take deposits.</strong> Asking for 30 to 50 percent upfront changes the shape of your cash flow.</li>
<li><strong>Invoice in milestones.</strong> For long projects, bill at defined stages, not only at the end.</li>
<li><strong>Invoice immediately.</strong> Send the invoice the day the work is done, not at the end of the month.</li>
<li><strong>Set clear terms.</strong> Seven or 14 days is common for small jobs. State late fees if they are lawful and reasonable where you operate.</li>
<li><strong>Follow up politely and early.</strong> A friendly reminder two days before the due date, and a call on the day after, works well.</li>
<li><strong>Make it easy to pay.</strong> Bank transfer details on every invoice, and card or wallet options if customers prefer them.</li>
</ul>
<h3>2. Spend later or smaller</h3>
<ul>
<li>Negotiate longer terms with suppliers, politely and honestly, and honour what you agree.</li>
<li>Delay non-essential purchases and annual payments, or pay monthly where possible.</li>
<li>Review subscriptions and cancel what you do not use.</li>
<li>Rent or lease before you buy, if cash is more limited than capital.</li>
<li>Scale hiring to cash: see <a href="/blog/business-finance/when-to-hire-your-first-employee/">when to hire your first employee</a> for the true cost of a hire.</li>
</ul>
<h3>3. Hold a buffer</h3>
<p>A reasonable target is three months of fixed costs in a separate account. Build it gradually, for example by moving 5 to 10 percent of each payment into it. It is the difference between a late customer being an annoyance and being a crisis. Also set aside money for taxes as soon as revenue arrives, because a tax bill is the most common surprise.</p>

<h2 id="warning-signs">Warning signs</h2>
<ul>
<li>You are using personal money to pay business bills.</li>
<li>You are paying suppliers late to cover payroll.</li>
<li>Your biggest customer is late and you have no plan for it.</li>
<li>Your forecast shows a dip below zero in the next 4 to 6 weeks.</li>
<li>You are saying yes to every job, including unprofitable ones, just to get cash in.</li>
</ul>
<p>If you see two or three of these, stop and run a forecast the same day.</p>

<h2 id="if-you-face-a-gap">If you face a gap</h2>
<ol>
<li><strong>Do the forecast and know the size and timing of the gap.</strong> It is easier to solve a specific problem than a vague worry.</li>
<li><strong>Call your biggest overdue customers</strong> and agree a payment date. Offer a small discount for immediate payment if it is worth it.</li>
<li><strong>Talk to your suppliers and landlord before you miss a payment.</strong> Most people prefer a plan to a surprise.</li>
<li><strong>Cut non-essential spending</strong> and pause new commitments.</li>
<li><strong>Consider financing carefully.</strong> A short-term line from a bank, a supplier credit or an advance from a customer may help, but be cautious with expensive short-term loans and personal guarantees. Get advice if you are unsure.</li>
</ol>

<h2 id="make-cash-flow-part-of-your-routine">Make cash flow part of your routine</h2>
<p>Choose one day a week, say Monday morning, for a 20-minute money check: update your bank balance, mark paid invoices, chase overdue ones, update the forecast for the next 13 weeks and note any big payments coming. Keep your business account separate from your personal one, a point I stress in the guides on <a href="/blog/business-finance/register-a-business-in-pakistan/">registering in Pakistan</a> and <a href="/blog/business-finance/start-a-business-in-the-uae-as-a-foreigner/">starting in the UAE</a>. Once your records are clean, forecasting takes minutes instead of hours.</p>
<p>Cash discipline also supports your pricing: if you know your costs and timing, you can set prices that actually work, as described in <a href="/blog/business-finance/how-to-price-your-services/">how to price your services</a>. If you want help building a cash plan or reviewing your finances with a fresh set of eyes, <a href="/blog/work-with-me/">get in touch</a>.</p>
<section class="faq" aria-labelledby="faq"><h2 id="faq">Frequently asked questions</h2>
<details><summary>What is the difference between profit and cash flow?</summary><p>Profit is revenue minus costs over a period, recorded when earned or incurred. Cash flow is the actual movement of money in and out of your bank account. A business can be profitable and still run out of cash if customers pay late or costs arrive before income.</p></details>
<details><summary>What is a 13-week cash flow forecast?</summary><p>A week-by-week forecast of your expected cash receipts, payments and bank balance for the next quarter. It helps you see shortfalls early and is updated weekly with actual figures.</p></details>
<details><summary>How much cash reserve should a small business keep?</summary><p>A common target is about three months of fixed costs, held separately. If your income is uneven or your customers are slow, aim higher.</p></details>
<details><summary>How can I get customers to pay faster?</summary><p>Ask for deposits, invoice in milestones, send invoices immediately, state clear payment terms, send friendly reminders before the due date and make paying easy.</p></details>
<details><summary>Should I use a loan to cover a cash gap?</summary><p>Only after you understand the size and cause of the gap and the full cost of the loan. Try faster collection, supplier terms and lower spending first, and get advice before giving personal guarantees.</p></details>
</section>
  <div class="work">
    <h2 id="work-with-me">Work with me</h2>
    <p>I offer business consultancy, strategy and business development for founders and small businesses. If you are starting or growing a business and want a second pair of eyes, get in touch.</p>
    <p><a class="cta" href="/blog/work-with-me/">Work with me</a></p>
  </div>
