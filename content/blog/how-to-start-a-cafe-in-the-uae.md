---
title: 'How to start a cafe in the UAE: licence, costs and break-even'
description: Cafeteria and cafe licensing in Dubai, the food permit, startup costs
  and a free cafe break-even calculator in cups per day.
slug: how-to-start-a-cafe-in-the-uae
type: guide
topic: business-finance
tags:
- start
date: '2026-11-18'
updated: '2026-12-02'
author: waleed-khan
image: /assets/og/how-to-start-a-cafe-in-the-uae.png
image_alt: ''
draft: false
sponsored: false
redirect_from:
- /entrepreneurialism/how-to-start-a-cafe-in-the-uae.html
html: true
---
<div class="takeaways"><h2>In short</h2><ul><li>A cafe in Dubai needs a trade licence with a cafe or cafeteria activity from DET and a food permit from Dubai Municipality.</li><li>A walk-in cafe usually needs a mainland licence, and the kitchen layout must be approved before fit-out.</li><li>Coffee has good margins per cup, but rent and staff decide whether you survive. Work out how many cups a day you need.</li><li>Start small: a compact unit in a good spot beats a large, expensive unit with few customers.</li></ul></div>
<div class="callout"><strong>Please read first</strong>
<p>This is general information, not legal or tax advice. I focus on Dubai because it has clear published steps. Other emirates differ. Fees and rules change, and the cost figures come from licensing-adviser guides that vary, so treat them as planning ranges and confirm with the authorities.</p></div>

<p>A cafe is one of the most popular first food businesses, because it is smaller than a restaurant and the product is simple. It is also crowded. People choose a cafe for location, quality, atmosphere and habit, and a new cafe has to win all four. This guide covers the licence route, the costs and a break-even calculator so you know how many customers you need each day.</p>

<h2 id="cafe-cafeteria-or-coffee-kiosk">Cafe, cafeteria or coffee kiosk?</h2>
<p>The business activity on your licence decides what you may sell and which approvals apply. In Dubai, licensing listings show a cafeteria activity for hot and cold drinks, light food, snacks and pastries, and a separate restaurant activity for fuller menus. A restaurant licence usually carries higher minimum area requirements, a more complex fit-out and higher fees than a cafe or cafeteria. Choose the activity that matches what you will really cook and serve, and ask the authority if you are unsure. Serving shisha, outdoor seating or delivery needs extra permits.</p>

<h2 id="the-licensing-route-in-dubai">The licensing route in Dubai</h2>
<ol>
<li><strong>Trade licence from DET</strong> with a cafe or cafeteria activity. A cafe open to walk-in customers is generally a mainland business, because mainland licences let you lease space in commercial areas of the emirate.</li>
<li><strong>Dubai Municipality food permit</strong>, which covers the kitchen layout, food safety and a physical inspection.</li>
<li><strong>Tenancy contract</strong> registered through Ejari.</li>
<li><strong>Staff paperwork:</strong> visas, labour cards and food handler health cards and training.</li>
<li><strong>Civil defence clearance</strong> for fire safety, where required.</li>
</ol>
<p>The most expensive mistake is the order: sign the lease, hand the unit to a contractor, then apply for the food permit. Submit the floor plan to Dubai Municipality for approval before fit-out, so you do not pay to rebuild what you just built.</p>

<h2 id="what-does-it-cost">What does it cost?</h2>
<p>Published guides quote the following planning ranges. They differ a lot between sources, so use them to know what to ask, not as prices.</p>
<div class="tw"><table>
<thead><tr><th>Item</th><th>Typical range quoted (AED)</th></tr></thead>
<tbody>
<tr><td>Trade name and initial approval</td><td>About 700 to 900 together</td></tr>
<tr><td>Cafeteria or cafe trade licence</td><td>About 10,000 to 15,000 (some guides quote more)</td></tr>
<tr><td>Dubai Municipality food permit</td><td>About 5,000 to 15,000</td></tr>
<tr><td>Small cafeteria, whole startup budget</td><td>Roughly 120,000 to 170,000 in one adviser guide; coffee shops with larger fit-outs cost much more</td></tr>
<tr><td>Coffee machine, grinders, fridges, display</td><td>Often a major share of equipment cost</td></tr>
<tr><td>Rent</td><td>The biggest fixed cost. Varies enormously by area</td></tr>
</tbody></table></div>
<p>Cheaper rent in residential neighbourhoods with many people can work better than an expensive mall unit. Visit at different times of day and count the people.</p>

<h2 id="try-it-the-cafe-break-even-calculator">Try it: the cafe break-even calculator</h2>
<p>Enter your average sale, the cost of what you sell, and your monthly fixed costs. The tool shows how many customers you need each day to break even and the profit at your expected volume.</p>
<div class="tool" id="t-cafe">
<h3>Cafe break-even calculator</h3>
<p class="sub">Amounts in AED. Replace the defaults with your own quotes. Your numbers stay in your browser.</p>
<div class="grid">
<div><label for="cf-tkt">Average spend per customer</label><input type="number" id="cf-tkt" min="0" value="32" step="0.5"></div>
<div><label for="cf-cogs">Cost of drinks and food (% of sales)</label><input type="number" id="cf-cogs" min="0" max="100" value="28"></div>
<div><label for="cf-rent">Monthly rent</label><input type="number" id="cf-rent" min="0" value="12000"></div>
<div><label for="cf-staff">Monthly staff cost (salaries, visas, housing)</label><input type="number" id="cf-staff" min="0" value="14000"></div>
<div><label for="cf-oth">Other monthly costs (utilities, licences, marketing, card fees)</label><input type="number" id="cf-oth" min="0" value="4000"></div>
<div><label for="cf-days">Days open per month</label><input type="number" id="cf-days" min="1" max="31" value="30"></div>
<div><label for="cf-cust">Customers you expect per day</label><input type="number" id="cf-cust" min="0" value="90"></div>
<div><label for="cf-setup">One-time setup cost (fit-out, equipment, licences)</label><input type="number" id="cf-setup" min="0" value="150000"></div>
</div>
<div class="out" id="cf-out" aria-live="polite"></div>
<noscript>This tool needs JavaScript.</noscript>
</div>
<script>
document.addEventListener('DOMContentLoaded',function(){
var ids=['cf-tkt','cf-cogs','cf-rent','cf-staff','cf-oth','cf-days','cf-cust','cf-setup'];
var st=WK.load('cafe',null);if(st){ids.forEach(function(i){if(st[i]!==undefined)document.getElementById(i).value=st[i]})}
function calc(){
 var s={};ids.forEach(function(i){s[i]=document.getElementById(i).value});WK.save('cafe',s);
 var tkt=WK.num('cf-tkt'),gm=1-Math.min(WK.num('cf-cogs'),100)/100,fix=WK.num('cf-rent')+WK.num('cf-staff')+WK.num('cf-oth'),days=Math.max(WK.num('cf-days'),1),cust=WK.num('cf-cust'),setup=WK.num('cf-setup');
 var perCust=tkt*gm,beMonth=perCust>0?fix/perCust:Infinity,bePerDay=beMonth/days;
 var profit=cust*days*perCust-fix;
 var h='<p class="tag">Break-even</p><p class="big">'+(isFinite(bePerDay)?Math.ceil(bePerDay)+' customers a day':'Not possible')+'</p>';
 h+='<div class="tw"><table><tbody><tr><th>Gross profit per customer</th><td>'+perCust.toFixed(1)+' AED</td></tr><tr><th>Monthly fixed costs</th><td>'+WK.money(fix,'AED')+'</td></tr><tr><th>Monthly profit at '+cust+' customers a day</th><td class="'+(profit<0?'neg':'')+'">'+WK.money(profit,'AED')+'</td></tr>'+(profit>0?'<tr><th>Months to recover setup cost</th><td>'+Math.ceil(setup/profit)+'</td></tr>':'')+'</tbody></table></div>';
 if(profit<0)h+='<h4>Below break-even</h4><p>You need about '+Math.ceil(bePerDay-cust)+' more customers a day, a higher average spend, or lower fixed costs. A smaller unit or fewer staff changes the answer quickly.</p>';
 else if(cust<bePerDay*1.25)h+='<h4>Thin safety margin</h4><p>You are close to break-even. Quiet days or a price rise on coffee beans could put you in loss.</p>';
 else h+='<h4>Works on paper</h4><p>Check the customer count against real footfall near your unit before you trust it.</p>';
 document.getElementById('cf-out').innerHTML=h;
}
ids.forEach(function(i){document.getElementById(i).addEventListener('input',calc)});calc();
});
</script>

<h2 id="what-makes-a-cafe-succeed">What makes a cafe succeed</h2>
<ul>
<li><strong>Location and routine.</strong> Offices, schools, clinics and busy residential streets give regular customers. Check the number of people walking past and where they go.</li>
<li><strong>A few things done well.</strong> Great coffee, a short menu and fast service beat a long menu done badly.</li>
<li><strong>Repeat customers.</strong> A simple loyalty card, friendly staff who remember names and consistent quality matter more than advertising. Our guide on <a href="/blog/business-finance/find-your-first-10-customers/">finding your first 10 customers</a> applies to cafes too, for example with offices nearby.</li>
<li><strong>Average spend.</strong> A pastry with every coffee, a combo deal or a take-home bag of beans raises the ticket without more customers.</li>
<li><strong>Control costs.</strong> Waste, over-portioning and unnecessary staff hours slowly erase a thin margin. Count stock weekly.</li>
</ul>

<h2 id="delivery-and-online">Delivery and online</h2>
<p>Delivery apps can add orders but take commission, so price delivery items to protect your margin and keep your own ordering channel where you can. A cafe with a small delivery menu is cheaper to test than a full restaurant. If you want to run delivery only, read <a href="/blog/business-finance/how-to-start-a-cloud-kitchen-in-the-uae/">how to start a cloud kitchen in the UAE</a>.</p>

<h2 id="common-mistakes">Common mistakes</h2>
<ul>
<li>Falling for an expensive unit with high footfall of people who do not buy.</li>
<li>Starting fit-out before the layout is approved.</li>
<li>A menu too long for the kitchen and the equipment.</li>
<li>No cash buffer for the first slow months.</li>
<li>Hiring too many staff before sales are stable. See <a href="/blog/business-finance/when-to-hire-your-first-employee/">when to hire your first employee</a>.</li>
</ul>

<h2 id="what-to-do-this-week">What to do this week</h2>
<ol>
<li>Pick two or three candidate locations and count customers at different times of day.</li>
<li>Ask the licensing authority which activity fits your menu and what it costs.</li>
<li>Get real quotes for rent, fit-out and equipment and run the calculator.</li>
<li>Write a one-page plan with the <a href="/blog/business-finance/one-page-business-plan/">one-page business plan template</a>.</li>
</ol>
<p>Official information: <a href="https://www.dm.gov.ae" rel="noopener" target="_blank">Dubai Municipality</a> and <a href="https://u.ae" rel="noopener" target="_blank">u.ae</a>.</p>
<section class="faq" aria-labelledby="faq"><h2 id="faq">Frequently asked questions</h2>
<details><summary>What licence do I need to open a cafe in Dubai?</summary><p>A trade licence from DET with a cafe or cafeteria activity, and a food establishment permit from Dubai Municipality. You also need a registered tenancy contract and staff visas and health cards.</p></details>
<details><summary>Is a free zone licence enough for a cafe?</summary><p>A cafe open to walk-in customers is usually a mainland business, because free zone licences generally limit where you can serve customers. Ask the authority for your exact case.</p></details>
<details><summary>How much does it cost to open a cafe in Dubai?</summary><p>Licences and approvals are often quoted in the tens of thousands of dirhams, and the full budget including rent deposit, fit-out, equipment and working capital is usually much higher. Use real quotes in the calculator.</p></details>
<details><summary>How many customers do I need to break even?</summary><p>Divide your monthly fixed costs by the gross profit per customer and by the days you are open. The calculator above does this for you.</p></details>
<details><summary>Can I start a cafe from home?</summary><p>Rules for home-based food businesses depend on the emirate and on eligibility conditions, so check with the licensing authority before you start. Selling food without the right licence can lead to fines.</p></details>
</section>
  <div class="work">
    <h2 id="work-with-me">Work with me</h2>
    <p>I offer business consultancy, strategy and business development for founders and small businesses. If you are starting or growing a business and want a second pair of eyes, get in touch.</p>
    <p><a class="cta" href="/blog/work-with-me/">Work with me</a></p>
  </div>
