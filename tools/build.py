import os,re,sys,shutil,json,html,datetime,yaml,markdown
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=os.path.join(ROOT,'content','blog')
SITE=os.path.join(ROOT,'public')
OUT=SITE
BASE='https://vvaleedkhan.com'
SAMEAS=['https://www.instagram.com/vvaleedkhan/','https://www.youtube.com/@vvaleedkhan','https://www.facebook.com/Vvaleedkhan/','https://medium.com/@vvaleedkhan','https://x.com/vvaleedkhan']
TOPICS={'guides':('Guides','Practical, step-by-step guides on living, working and getting things done in the UAE and Pakistan, written from real experience.'),
'travel':('Travel','Trips, places, things to do and getting around.'),
'food-drink':('Food and drink','Restaurants, street food, juices and what to order.'),
'technology':('Technology','Apps, phones, gadgets and digital services.'),
'lifestyle':('Lifestyle','Cost of living, where to live, health and everyday life.'),
'business-finance':('Business & Finance','Starting, pricing and growing a small business, plus cash flow and money basics, from someone who has done it since 2010.'),
'culture':('Culture','People, places, traditions and ideas.'),
'health-and-fitness':('Health and fitness','Fitness, wellbeing and healthy everyday habits.')}
ACTIVE=set()
MENU_ORDER=['food-drink','travel','technology','business-finance','lifestyle','health-and-fitness','culture']
def tl(): return [(k,v) for k,v in TOPICS.items() if k in ACTIVE]
def mt(): return [(k,TOPICS[k]) for k in MENU_ORDER if k in ACTIVE]
RESERVED={'archive','tags','page','reviews','videos','series','about','contact','work-with-me','feed.xml'}|set(TOPICS)
E_=html.escape
def load():
    posts=[];slugs=set()
    for f in sorted(os.listdir(SRC)):
        t=open(os.path.join(SRC,f),encoding='utf-8').read()
        _,fm,body=t.split('---',2); m=yaml.safe_load(fm)
        if m.get('draft'): continue
        assert re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',str(m['slug'])),('bad slug',f)
        m['date']=str(m['date']);m['updated']=str(m['updated']);m['body']=body.strip()
        assert m['topic'] in TOPICS,(f,m['topic'])
        assert m['slug'] not in slugs and m['slug'] not in RESERVED,m['slug']; slugs.add(m['slug'])
        assert m.get('title') and m.get('description'),f
        m['url']='/blog/%s/%s/'%(m['topic'],m['slug']); m['tags']=m.get('tags') or []
        posts.append(m)
    posts.sort(key=lambda p:p['date'],reverse=True); return posts
def emph(t):
    w=t.split(' ')
    if len(w)<4: return E_(t)
    return E_(' '.join(w[:-2]))+' <em>'+E_(' '.join(w[-2:]))+'</em>'
def fd(s): d=datetime.date.fromisoformat(s); return d.strftime('%-d %B %Y')
HEAD='''<!doctype html>
<html lang="en"><head>
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-P35D2DNC');</script>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="author" content="Waleed Khan">
<meta name="robots" content="%(robots)s">
<meta name="theme-color" content="#000000">
<link rel="canonical" href="%(canon)s">
<link rel="icon" href="/favicon.ico?v=2" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png?v=2">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="Waleed Khan: Blog" href="/blog/feed.xml">
<meta property="og:type" content="%(ogtype)s"><meta property="og:site_name" content="Waleed Khan"><meta property="og:title" content="%(title)s"><meta property="og:description" content="%(desc)s"><meta property="og:url" content="%(canon)s"><meta property="og:image" content="%(image)s">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="%(image)s">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
%(fonts)s
<link rel="stylesheet" href="/assets/site.css"><link rel="stylesheet" href="/assets/blog.css">
%(ads)s%(ld)s
</head><body class="blog %(bc)s">
<a class="skip" href="#main">Skip to content</a><div id="progress" aria-hidden="true"></div>
%(nav)s
<div class="wrap" id="main">
'''
FOOT='''</div>
%(footer)s
<script src="/assets/site.js" defer></script></body></html>
'''
def footerhtml():
    logo=open(os.path.join(ROOT,'content','brand','logo.svg'),encoding='utf-8').read()
    topics=''.join('<a href="/blog/%s/">%s</a>'%(k,E_(v[0]).replace('Technology','Tech &amp; gadgets').replace('Food and drink','Food &amp; drink')) for k,v in tl())+'<a href="/blog/reviews/">Reviews</a>'
    soc=''.join('<a href="%s" rel="noopener" aria-label="%s" title="%s">%s</a>'%(u,n,n,ab) for n,ab,u in [('Instagram','IG','https://www.instagram.com/vvaleedkhan/'),('Facebook','FB','https://www.facebook.com/Vvaleedkhan'),('X','X','https://x.com/VValeedkhan'),('Threads','TH','https://www.threads.com/@vvaleedkhan'),('TikTok','TT','https://www.tiktok.com/@vvaleedkhan_'),('YouTube','YT','https://www.youtube.com/@vvaleedkhan')])
    return '<footer class="foot2"><a class="flogo" href="/blog/" aria-label="Waleed Khan, blog home">%s</a><nav class="frow" aria-label="Topics">%s</nav><div class="fsoc">%s</div><div class="fbar"><span>&copy; 2026 Waleed Khan</span><span><a href="/blog/about/">About</a> &middot; <a href="/blog/work-with-me/">Work with me</a> &middot; <a href="/blog/contact/">Contact</a> &middot; <a href="/blog/archive/">All posts</a> &middot; <a href="/privacy">Privacy</a> &middot; <a href="/terms/">Terms</a> &middot; <a href="/disclaimer/">Disclaimer</a> &middot; <a href="/blog/feed.xml">RSS</a></span></div></footer>'%(logo,topics,soc)


TOPIC_TAGS={}
FONTS={'base':['Space+Grotesk:wght@500;700','Lora:ital,wght@0,400;0,500;0,600;1,400'],
'travel':['Playfair+Display:ital,wght@0,400;0,600;0,700;0,800;1,400;1,600'],
'food-drink':['Fraunces:opsz,wght@9..144,600;9..144,800','Nunito+Sans:wght@400;600;800','DM+Serif+Display'],
'technology':['JetBrains+Mono:wght@500;700'],
'guides':['IBM+Plex+Sans:wght@500;700','IBM+Plex+Serif:wght@400;500;600'],
'lifestyle':['Playfair+Display:ital,wght@0,400;0,600;0,700;0,800;1,400;1,600','Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500'],
'business-finance':['Manrope:wght@600;800','IBM+Plex+Sans:wght@500;700'],
'culture':['DM+Serif+Display'],
'health-and-fitness':['Nunito+Sans:wght@400;600;800']}
def fontlink(top):
    fam=FONTS['base']+FONTS.get(top,[]) if top else sum(FONTS.values(),[])
    fam=list(dict.fromkeys(fam))
    return '<link href="https://fonts.googleapis.com/css2?'+'&family='.join(['family='+fam[0]]+fam[1:])+'&display=swap" rel="stylesheet">'
import re as _re

ANS_H='<p><strong>The short answer</strong></p>'
ANS_BLK=_re.compile(r'\s*(<p>.*?</p>|<ol>.*?</ol>|<ul>.*?</ul>|<!-- answer-end -->)',_re.S)
# The scroll behind the travel 'short answer' box is a free Freepik/Magnific picture: credit required.
SCROLL_CREDIT='<p class="artcredit"><a href="https://www.magnific.com" rel="nofollow noopener">Designed by Magnific</a></p>'
def smallsrc(h):
    """Wrap the end-of-post Sources section (up to the next h2) in div.sources so it renders smaller."""
    m=re.search(r'<h2[^>]*>\s*(?:Sources?|References|News reports?)\s*</h2>',h,re.I)
    if not m: return h
    n=re.search(r'<h2[\s>]',h[m.end():])
    e=m.end()+n.start() if n else len(h)
    return h[:m.start()]+'<div class="sources">'+h[m.start():e]+'</div>'+h[e:]
def answer_card(body):
    """Wrap the 'The short answer' block in a styled card (text stays real HTML)."""
    i=body.find(ANS_H)
    if i<0: return body
    pos=i+len(ANS_H); blocks=[]; marker='<!-- answer-end -->'
    nxt=body.find('## ',pos); nxt=body.find('<h2',pos) if body.find('<h2',pos)>=0 else len(body)
    explicit=body.find(marker,pos,nxt)>=0
    while True:
        m=ANS_BLK.match(body,pos)
        if not m: break
        b=m.group(1)
        if b==marker: pos=m.end(); break
        if not explicit and blocks:
            if not (b.startswith('<p><strong>') or b.startswith('<ol>') or b.startswith('<ul>')): break
        blocks.append(b); pos=m.end()
    def tag(b):
        m=_re.match(r'<p><strong>(.*?)</strong>',b,_re.S)
        if not m: return b
        return b.replace('<p>','<p class="%s">'%('f' if m.group(1).rstrip().endswith(':') else 'st'),1)
    inner=''.join(tag(b) for b in blocks)
    return body[:i]+'<div class="answer"><p class="answer-k"><strong>The short answer</strong></p>'+inner+'</div>'+body[pos:]

# Travel journal design (travel topic page and travel posts).
JART='/assets/blog/travel/journal/'
# post slug -> (city name, stamp file) for the card stamp shown when a post has no photo
JCITY={'abu-dhabi-one-day-plan':('Abu Dhabi','abu-dhabi'),'al-layyah-canal-sharjah':('Sharjah','sharjah'),'dubai-beaches-guide':('Dubai','dubai'),
'dubai-miracle-garden-guide':('Dubai','dubai'),'dubai-safari-park-guide':('Dubai','dubai'),'dubai-travel-guide':('Dubai','dubai'),
'getting-around-sharjah':('Sharjah','sharjah'),'global-village-dubai-guide':('Dubai','dubai'),'hanging-gardens-kalba':('Kalba','kalba'),
'hatta-day-trip-from-dubai':('Hatta','hatta'),'jebel-hafeet-guide':('Al Ain','al-ain'),'jebel-jais-travel-guide':('Ras Al Khaimah','ras-al-khaimah'),
'kaghan-valley-travel-guide':('Kaghan','kaghan'),'khorfakkan-fujairah-one-day':('Khorfakkan','khorfakkan'),'liwa-desert-guide':('Liwa','liwa'),
'fly-jinnah-airlines-review':('Flights','flights'),'najd-al-maqsar-village-sharjah':('Sharjah','sharjah'),'peshawar-travel-guide':('Peshawar','peshawar'),'places-like-europe-in-dubai':('Dubai','dubai'),
'places-to-visit-in-al-ain':('Al Ain','al-ain'),'winter-things-to-do-in-sharjah':('Sharjah','sharjah')}
STAMPS=[('Dubai','/blog/tags/dubai/','dubai'),('Abu Dhabi','/blog/tags/abu-dhabi/','abu-dhabi'),('Sharjah','/blog/tags/sharjah/','sharjah'),
('Ras Al Khaimah','/blog/tags/ras-al-khaimah/','ras-al-khaimah'),('Al Ain','/blog/tags/al-ain/','al-ain'),('Khorfakkan','/blog/tags/khorfakkan/','khorfakkan'),
('Fujairah','/blog/tags/fujairah/','fujairah'),('Kalba','/blog/tags/kalba/','kalba'),('Hatta','/blog/travel/hatta-day-trip-from-dubai/','hatta'),
('Liwa','/blog/travel/liwa-desert-guide/','liwa'),('Peshawar','/blog/travel/peshawar-travel-guide/','peshawar'),('Kaghan Valley','/blog/travel/kaghan-valley-travel-guide/','kaghan')]
def journal_head(desc):
    st=''.join('<li><a href="%s"><img src="%sstamp-%s.webp" alt="%s" width="130" height="161" loading="lazy"></a></li>'%(u,JART,f,E_(n)) for n,u,f in STAMPS)
    extra=''.join('<a href="/blog/tags/%s/">%s</a>'%(t,E_(lbl(t))) for t in ('uae','desert'))
    return ('<div class="jhero"><div class="jtext"><h1>Travel</h1><p class="lede">%s</p></div><img class="jquaid" src="%sstamp-quaid-1949.webp" alt="Pakistan 3 annas postage stamp from 1949 in memory of Quaid-e-Azam" width="598" height="408"><img class="jbrass" src="%scompass-brass.webp" alt="" width="480" height="600"></div>'
      '<nav class="jcities" aria-label="Travel places"><p class="jlabel">Browse by city</p><ul>%s</ul><p class="jextra">Also: %s</p></nav>'
      '<div class="jpath" aria-hidden="true"><svg viewBox="0 0 900 100" preserveAspectRatio="none"><path d="M4,30 C170,100 330,100 470,70 S720,20 810,42" fill="none" stroke="#6d5640" stroke-width="3" stroke-dasharray="10 9" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg><img src="%splane.webp" alt="" width="210" height="210" loading="lazy"></div>')%(desc,JART,JART,st,extra,JART)
def cardstamp(p):
    f=JCITY.get(p['slug'],('UAE','uae'))[1] or 'uae'
    return '<span class="media jst" aria-hidden="true"><img src="%sstamp-%s-lg.webp" alt="" width="420" height="520" loading="lazy"></span>'%(JART,f)

def nb(t): return _re.sub(r'(\d{2,4}[-\u2013]\d{2,4})',r'<span class="nw">\1</span>',t)
def navhtml(path):
    parts=[x for x in path.strip('/').split('/')]
    top=parts[1] if len(parts)>1 and parts[0]=='blog' else ''
    legal=parts[0] in ('terms','disclaimer')
    def a(h,t,on): return '<li><a href="%s"%s>%s</a></li>'%(h,' aria-current="page"' if on else '',t)
    lab={'technology':'Technology','food-drink':'Food &amp; Drink','health-and-fitness':'Health &amp; Fitness'}
    items=''.join(a('/blog/%s/'%k,lab.get(k,E_(v[0])),top==k) for k,v in mt())
    def u(h,t,on): return '<a href="%s"%s>%s</a>'%(h,' aria-current="page"' if on else '',t)
    util='<div class="util"><nav aria-label="Secondary"><span>'+(u('/blog/guides/','Guides',top=='guides') if 'guides' in ACTIVE else '')+u('/blog/reviews/','Reviews',top=='reviews')+'</span><span>'+u('/blog/about/','About',top=='about')+u('/blog/work-with-me/','Work with me',top=='work-with-me')+u('/blog/contact/','Contact',top=='contact')+'</span></nav></div>'
    logo=open(os.path.join(ROOT,'content','brand','logo.svg'),encoding='utf-8').read()
    more='<details class="mmore"><summary aria-label="More">Menu</summary><div>'+u('/blog/guides/','Guides',top=='guides')*('guides' in ACTIVE)+u('/blog/reviews/','Reviews',top=='reviews')+u('/blog/about/','About',top=='about')+u('/blog/work-with-me/','Work with me',top=='work-with-me')+u('/blog/contact/','Contact',top=='contact')+'</div></details>'
    h=util+'<header class="sitehead"><a class="logo" href="/blog/" aria-label="Waleed Khan, blog home">%s</a>%s<p class="tagline"><i></i>Food &middot; Travel &middot; Tech &middot; Business &amp; Finance &middot; Lifestyle<i></i></p></header><nav class="menu" aria-label="Blog"><ul>%s</ul></nav>'%(logo,more,items)
    if top in TOPICS and TOPIC_TAGS.get(top) and not (top=='travel' and len(parts)==2):
        sub=''.join('<a href="/blog/tags/%s/">%s</a>'%(t,E_(lbl(t))) for t in TOPIC_TAGS[top])
        grp=sub
        chars=sum(len(lbl(t)) for t in TOPIC_TAGS[top])
        reps=max(6,int(3000/max(1,chars*9+28*(len(TOPIC_TAGS[top])+1)))+1)
        dur=max(30,int(reps*(chars*9+28*(len(TOPIC_TAGS[top])+1))/55))
        h+='<nav class="subnav" aria-label="%s"><div class="track" style="animation-duration:%ds"><div class="grp">%s</div><div class="grp" aria-hidden="true">%s</div></div></nav>'%(TOPICS[top][0],dur,grp*reps,(grp*reps).replace('<a ','<a tabindex="-1" '))
    return h
def bodyclass(path):
    parts=path.strip('/').split('/')
    top=parts[1] if len(parts)>1 and parts[0]=='blog' else ''
    c=('topic-'+top) if top in TOPICS else ''
    if top in TOPICS and len(parts)==3: c+=' is-post'
    if path=='/blog/travel/': c+=' journal'
    return c
def absimg(i):
    if not i: return BASE+'/assets/og/default.png'
    return BASE+i if i.startswith('/') else i
def review_ld(p):
    item={"@type":p.get('review_type','Organization'),"name":p['review_of']}
    if p.get('review_city'): item["address"]={"@type":"PostalAddress","addressLocality":p['review_city'],"addressCountry":p.get('review_country','')}
    return {"@type":"Review","name":p['title'],"datePublished":p['date'],"dateModified":p['updated'],"itemReviewed":item,"reviewRating":{"@type":"Rating","ratingValue":p['rating'],"bestRating":5,"worstRating":1},"author":{"@type":"Person","@id":BASE+"/#person","name":"Waleed Khan","url":BASE+"/about"},"mainEntityOfPage":BASE+p['url']}
def lbl(t):
    return ' '.join(w.upper() if w in ('uae','gcc','pseb','id') else w.capitalize() for w in t.split('-'))
def write(path,s):
    p=os.path.join(OUT,path.strip('/'),'index.html') if not path.endswith('.xml') else os.path.join(OUT,path.strip('/'))
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(s)
ADS=json.load(open(os.path.join(ROOT,'content','ads.json'),encoding='utf-8'))
KINDS={'display':'Display','inarticle':'In-article','infeed':'In-feed','multiplex':'Multiplex'}
def topic_of(path):
    parts=path.strip('/').split('/')
    return parts[1] if len(parts)>1 and parts[0]=='blog' and parts[1] in TOPICS else ''
def adbox(top,kind,cls='',chan=''):
    """Real AdSense unit if configured in content/ads.json, else a labelled placeholder (preview)."""
    units=(ADS.get('slots') or {}).get(top) or {}
    u=units.get(chan) or units.get(kind) or {}
    if isinstance(u,str): u={'slot':u}
    if u.get('slot'):
        fmt={'display':'data-ad-format="auto" data-full-width-responsive="true"','inarticle':'data-ad-layout="in-article" data-ad-format="fluid"','infeed':'data-ad-format="fluid" data-ad-layout-key="%s"'%u.get('layout_key',''),'multiplex':'data-ad-format="autorelaxed"'}[kind]
        guard="if(window.matchMedia('(min-width:1480px)').matches)" if chan.startswith('side-') else ''
        chanattr=(' data-ad-channel="%s"'%ADS['channels'][chan]) if chan and (ADS.get('channels') or {}).get(chan) else ''
        return '<aside class="adslot %s" aria-label="Advertisement"><ins class="adsbygoogle" style="display:block" data-ad-client="%s" data-ad-slot="%s" %s%s></ins><script>%s(adsbygoogle=window.adsbygoogle||[]).push({});</script></aside>'%(cls,ADS['client'],u['slot'],fmt,chanattr,guard)
    if not ADS.get('preview'): return ''
    return '<aside class="adslot adph %s" aria-label="Ad placeholder"><b>AD SPOT</b><span>%s &middot; %s%s</span></aside>'%(cls,KINDS[kind],E_(TOPICS[top][0]),(' &middot; '+chan) if chan else '')
def place_ads(body,top):
    hs=[m.start() for m in re.finditer(r'<h2 id=',body)]
    if not hs:
        ps=[m.start()+1 for m in re.finditer(r'\n<p>',body)]
        if len(ps)<6: return body
        pos=[(ps[2],adbox(top,'inarticle','ad-in','in-article'))]
        if len(ps)>=12: pos.append((ps[int(len(ps)*0.65)],adbox(top,'inarticle','ad-in','in-article')))
        for at,h in sorted(pos,reverse=True): body=body[:at]+h+body[at:]
        return body
    first=1 if len(hs)>=3 and body[hs[0]:hs[0]+40].startswith('<h2 id="in-this-') else 0  # keep the contents list above the first ad
    pos=[(hs[first],adbox(top,'inarticle','ad-in','in-article'))]
    if len(hs)>=4: pos.append((hs[int(len(hs)*0.6)],adbox(top,'inarticle','ad-in','in-article')))
    for at,h in sorted(pos,reverse=True): body=body[:at]+h+body[at:]
    return body
def sponsorhtml(path):
    top=topic_of(path)
    return adbox(top,'display','ad-bottom','bottom') if top else ''
def has_ads():
    return any(x for v in (ADS.get('slots') or {}).values() if isinstance(v,dict) for x in v.values())
ADS_HEAD='<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>'%ADS['client'] if has_ads() else ''
def page(path,title,desc,body,robots='index, follow, max-image-preview:large',ogtype='website',image=BASE+'/assets/og/default.png',ld=''):
    write(path,HEAD%dict(title=E_(title),desc=E_(desc),robots=robots,canon=BASE+path,ogtype=ogtype,image=E_(image),ld=ld,ads=ADS_HEAD,nav=navhtml(path),bc=bodyclass(path),fonts=fontlink(topic_of(path)))+body+FOOT%dict(footer=sponsorhtml(path)+footerhtml()))
def crumbs(items):
    return '<nav class="crumbs" aria-label="Breadcrumb">'+'<span>/</span>'.join('<a href="%s">%s</a>'%i if isinstance(i,tuple) else E_(i) for i in items)+'</nav>'
def media(p):
    if p.get('image') and not p.get('image','').startswith('/assets/og/'): return '<span class="media"><img src="%s" alt="%s" loading="lazy"></span>'%(E_(p['image']),E_(p.get('image_alt') or ''))
    return '<span class="media ph topic-%s"><b>%s</b></span>'%(p['topic'],E_(TOPICS[p['topic']][0]))
def card(p,journal=False):
    m=cardstamp(p) if journal and media(p).startswith('<span class="media ph') else media(p)
    return '<li class="card topic-%s"><a href="%s">%s<span class="k">%s</span><h3>%s</h3><p>%s</p><span class="date">%s</span></a></li>'%(p['topic'],p['url'],m,E_(TOPICS[p['topic']][0]),E_(p['title']),E_(p['description']),fd(p['date']))
def listing(ps,top='',journal=False):
    out=[card(p,journal) for p in ps]
    if top and len(out)>=4: out.insert(3,'<li class="adli">%s</li>'%adbox(top,'infeed','','in-feed'))
    if top and len(out)>=11: out.insert(10,'<li class="adli">%s</li>'%adbox(top,'infeed','','in-feed'))
    return '<ul class="cards">'+''.join(out)+'</ul>'
def featured(p):
    return '<section class="feature topic-%s"><a class="fmedia" href="%s">%s</a><div class="ftext"><span class="k">Latest &middot; %s</span><h2><a href="%s">%s</a></h2><p>%s</p><a class="more" href="%s">Read the post</a></div></section>'%(p['topic'],p['url'],media(p),E_(TOPICS[p['topic']][0]),p['url'],E_(p['title']),E_(p['description']),p['url'])
def paginate(base,title,desc,intro,ps,trail,per=12):
    if base=='/blog/': per=len(ps)
    n=max(1,-(-len(ps)//per))
    for i in range(n):
        chunk=ps[i*per:(i+1)*per]; path=base if i==0 else base+'page/%d/'%(i+1)
        nav=''
        if n>1:
            nav='<nav class="pager">'+(('<a href="%s">&larr; Newer</a>'%(base if i==1 else base+'page/%d/'%i)) if i>0 else '')+'<span>Page %d of %d</span>'%(i+1,n)+(('<a href="%s">Older &rarr;</a>'%(base+'page/%d/'%(i+2))) if i<n-1 else '')+'</nav>'
        t=title+(' (page %d)'%(i+1) if i else '')
        if base=='/blog/' and i==0:
            withimg=[p for p in ps if p.get('image')]
            feat=withimg[0] if withimg else ps[0]
            rest=[p for p in ps if p is not feat]
            by={}
            for p in rest: by.setdefault(p['topic'],[]).append(p)
            mix=[]
            while len(mix)<9 and any(by.values()):
                for k in TOPICS:
                    if by.get(k) and len(mix)<9: mix.append(by[k].pop(0))
            mix.sort(key=lambda p:p['date'],reverse=True)
            body='<div class="homeintro">%s</div>'%intro+featured(feat)+'<h2 class="sec">Fresh from every topic</h2>'+listing(mix)+'<p class="allposts"><a class="more" href="/blog/archive/">All posts</a></p>'
        else:
            body=crumbs(trail)+(journal_head(desc) if path=='/blog/travel/' else '<div class="head">%s</div>'%intro)+listing(chunk,base.strip('/').split('/')[1] if base.count('/')==3 and base.split('/')[2] in TOPICS else '',path=='/blog/travel/')+nav
        page(path,t,desc,body,robots='index, follow' if i==0 else 'noindex, follow')

import re as _re
PB=os.path.join(ROOT,'content','pages')+'/'
def legacy(name):
    t=open(PB+name,encoding='utf-8').read()
    t=_re.sub(r'<style.*?</style>','',t,flags=_re.S)
    t=t.replace('https://vvaleedkhan.blogspot.com/p/contact.html','/blog/contact/').replace('https://vvaleedkhan.blogspot.com/p/privacy-policy.html','/privacy').replace('/p/privacy-policy.html','/privacy').replace('/p/contact.html','/blog/contact/')
    t=t.replace('https://vvaleedkhan.blogspot.com/','https://vvaleedkhan.com/blog/').replace('vvaleedkhan.blogspot.com','vvaleedkhan.com/blog')
    return t
SOC=[('Instagram','1,848','https://www.instagram.com/vvaleedkhan/'),('Facebook','659','https://www.facebook.com/Vvaleedkhan'),('X','207','https://x.com/VValeedkhan'),('Threads','134','https://www.threads.com/@vvaleedkhan'),('TikTok','111','https://www.tiktok.com/@vvaleedkhan_'),('YouTube','67','https://www.youtube.com/@vvaleedkhan')]
def soc(): return '<ul class="cards soc">'+''.join('<li class="card"><a href="%s" rel="noopener"><span class="meta">%s</span><h3>%s</h3></a></li>'%(u,n,c) for n,c,u in SOC)+'</ul>'
def build_pages():
    tr=lambda n:[('/blog/','Blog'),n]
    about='<div class="head"><p class="eyebrow">About</p><h1>Hi, I\'m Waleed.</h1><p class="lede">This blog is where I share honest takes on technology, travel, food, culture and lifestyle: real experiences, useful guides, food spots worth the drive and places worth the trip. Just the things I wish someone had told me first.</p></div><article class="post"><h2>What I write about</h2><p>Five topics, one rule: it has to be useful or honest. Ideally both.</p><ul><li><a href="/blog/technology/"><b>Technology.</b></a> Apps and tools I actually use, simple how-to guides.</li><li><a href="/blog/travel/"><b>Travel.</b></a> Trips, places, hidden spots, airline and stay reviews.</li><li><a href="/blog/food-drink/"><b>Food.</b></a> Honest restaurant reviews: what to order and what to skip.</li><li><a href="/blog/guides/"><b>Guides.</b></a> How things work in the UAE and Pakistan: visas, IDs, bills.</li><li><a href="/blog/lifestyle/"><b>Lifestyle.</b></a> Everyday habits, cost of living, health and honest service reviews.</li></ul><h2>What you can expect</h2><ul><li><b>Real experience.</b> If I review it, I\'ve been there, eaten it or used it.</li><li><b>Honest opinions.</b> Good, bad or average, you\'ll hear what I really think.</li><li><b>Clear labels.</b> Sponsored or gifted content is always marked.</li><li><b>Kept up to date.</b> When things change, I update the post. Spot something old? <a href="/blog/contact/">Tell me</a>.</li></ul><h2>Follow along</h2><p>3,000+ people follow along across six platforms.</p>'+soc()+'<h2>Short bio</h2><p>For events, features and press. Feel free to copy it.</p><blockquote>Waleed Khan is a blogger and content creator who writes honest, experience-based posts about technology, travel, food, culture and lifestyle. On his blog and social channels, he shares practical guides, restaurant reviews and travel stories, always from real experience.</blockquote><h2>Let\'s talk</h2><p>Got a question, a story idea or a project in mind? <a href="/blog/work-with-me/">Work with me</a> or <a href="/blog/contact/">say hello</a>.</p></article>'
    page('/blog/about/','About the blog | Waleed Khan','Honest takes on technology, travel, food, culture and lifestyle from Waleed Khan.',crumbs(tr('About'))+about)
    def card2(t,items): return '<li class="card"><div class="cb"><h3>%s</h3><ul>%s</ul></div></li>'%(t,''.join('<li>%s</li>'%i for i in items))
    wwm='<div class="head"><p class="eyebrow">Work with me</p><h1>Tell your story to people who actually read, travel and buy.</h1><p class="lede">I write honest, useful stories about tech, business, culture and lifestyle, with a soft spot for life in the UAE and Pakistan, good food and getting from A to B. If your brand, destination or product fits that world, there are plenty of ways we can work together.</p></div><article class="post"><h2>Media kit at a glance</h2><p><b>3,000+ followers</b> across six platforms.</p>'+soc()+'<p><b>What I cover:</b> tech, business, culture, lifestyle, travel and food.<br><b>Formats:</b> blog posts, Instagram posts and reels, short videos on TikTok and YouTube, Facebook and X updates.</p><h2>What we can create together</h2><ul class="cards">'+''.join([card2('Sponsored stories',['Sponsored stories and reviews written by me','Stories and reviews written by me, always labelled as sponsored','Ad spots on the blog','Affiliate partnerships']),card2('Honest reviews',['Product and gadget reviews','Hotel and stay reviews','Restaurant, service and brand reviews']),card2('Trips and destinations',['Press trips and FAM trips','Destination campaigns with tourism boards','In-depth destination guides and itineraries','Hosted group trips and tours','Trip planning']),card2('Long-term partnerships',['Brand ambassadorships','Barter and exchange collaborations']),card2('Social media',['Sponsored posts and brand awareness campaigns','Instagram and account takeovers','Live coverage of trips and events','Social media management, strategy and analysis']),card2('Photo, video and words',['Travel and lifestyle photography','Photo licensing','Travel and brand videos','Freelance and travel writing','Copywriting and content for your channels']),card2('Giveaways',['Contests and giveaways on the blog and social media']),card2('Know-how',['Consulting','Courses, workshops and bootcamps','PR and marketing support']),card2('Something else?',['Custom projects on request. Tell me your idea and we\'ll shape it together.'])])+'</ul><h2>How it works</h2><ol><li><b>Say hello.</b> Tell me about your brand, your goal and your timeline.</li><li><b>We plan it.</b> I suggest the formats that fit, with clear deliverables and dates.</li><li><b>I create.</b> Posts, photos, videos or social content, made with care.</li><li><b>You get results.</b> I share the links and a short report once it\'s live.</li></ol><h2>My promise to readers, and to you</h2><p>I only work with brands and places I\'d genuinely recommend. Sponsored content is always clearly labelled, and my reviews stay honest. That trust is what makes a recommendation from me worth something.</p><h2>Terms for brands and sponsors</h2><p><em>Short and plain, so we both know where we stand. These are my working terms, not legal advice.</em></p><ol><li><b>I write it, you don\'t.</b> I don\'t publish posts written by brands. I write my own story, review or feature about your product, place or service, in my own words. You can send facts, photos and key points, and I\'ll check them.</li><li><b>Always labelled.</b> Every paid, gifted or sponsored piece says so clearly near the top. Paid links are marked "sponsored" and are never passed off as natural recommendations.</li><li><b>What I won\'t take.</b> No alcohol, casino or betting, crypto or trading schemes, CBD or drugs, tobacco or vapes, adult content, fake or copied goods, miracle health cures, or get-rich-quick offers. I also decline anything else illegal, misleading or unsafe for readers. No link insertions or paid edits in my older posts.</li><li><b>My opinion stays mine.</b> I choose the angle and the final wording. For reviews, I try the product first. You can correct factual mistakes before it goes live, but you can\'t change my opinion or ask for only good points. Reviews stay honest whether the product was free or paid for, and a paid post is never guaranteed to be positive.</li><li><b>Payment first.</b> Payment is due in full before I start writing. For bigger projects we can agree half before I start and half before it goes live, in writing. I confirm the amount and method by email before you pay.</li><li><b>Changes, cancellations and refunds.</b> One round of fact corrections is included. Large changes after approval may cost extra, agreed first. If you cancel before I start, you get a full refund. If you cancel after I\'ve started, the payment covers the work done so far. If I can\'t deliver, or decide I can\'t recommend your product honestly, I\'ll tell you and refund in full.</li><li><b>You answer for your claims.</b> You confirm that what you tell me about your product, prices and offers is true, and that you have the right to let me use any images, logos or materials you send. I check what I can, but the brand answers for its own claims.</li><li><b>How long it stays live.</b> Posts stay on the site for as long as the site exists, and I keep them accurate where I reasonably can. I may edit, update or remove a post if it becomes outdated or misleading. Removing a post doesn\'t by itself earn a refund of work already delivered.</li><li><b>Free items and trips.</b> Gifted products, stays or trips are disclosed in the post. Accepting them doesn\'t oblige me to publish or to give a good review. The brand pays for delivery, customs and travel, and we agree at the start whether I keep or return the product.</li><li><b>What I can\'t promise.</b> I can\'t promise sales, visitors or Google rankings. I can refuse or stop any job, and I may update a post later if the product changes.</li><li><b>My work is mine.</b> I own the text and photos. You need my permission to use them in your own ads.</li><li><b>In writing.</b> Everything is agreed by email before work starts.</li></ol><p><a href="/blog/contact/"><b>Let\'s work together &rarr;</b></a> or email <a href="mailto:blog@vvaleedkhan.com">blog@vvaleedkhan.com</a></p></article>'
    page('/blog/work-with-me/','Work with me | Waleed Khan','Sponsored posts, reviews, trips, social campaigns and more. Media kit and ways to work with Waleed Khan.',crumbs(tr('Work with me'))+wwm)
    contact='<div class="head"><p class="eyebrow">Contact</p><h1>Say hello</h1><p class="lede">A question, a correction, a story idea or a project. I read everything and reply as soon as I can.</p></div><article class="post"><h2>Email</h2><p><a href="mailto:blog@vvaleedkhan.com">blog@vvaleedkhan.com</a></p><p>For collaborations, include your brand, what you have in mind and your timeline. See <a href="/blog/work-with-me/">Work with me</a>.</p><h2>Social</h2>'+soc()+'<h2>Spotted a mistake?</h2><p>If a guide is out of date or something is wrong, email me with the post link and I\'ll fix it.</p></article>'
    page('/blog/contact/','Contact | Waleed Khan','Email Waleed Khan about collaborations, corrections and story ideas.',crumbs(tr('Contact'))+contact)
    for fn,path,title in [('terms-and-conditions.html','/terms/','Terms and conditions'),('disclaimer.html','/disclaimer/','Disclaimer')]:
        body=legacy(fn)
        body=_re.sub(r'<h1[^>]*>.*?</h1>','',body,flags=_re.S)
        page(path,title+' | Waleed Khan',title+' for vvaleedkhan.com/blog.',crumbs([('/blog/','Blog'),title])+'<div class="head"><p class="eyebrow">Legal</p><h1>%s</h1></div><article class="post">%s</article>'%(title,body))
    return ['/blog/about/','/blog/work-with-me/','/blog/contact/','/terms/','/disclaimer/']

def main():
    for d in ('blog','terms','disclaimer'):
        shutil.rmtree(os.path.join(OUT,d),ignore_errors=True)
    posts=load(); tags={}; ACTIVE.update(p['topic'] for p in posts)
    for p in posts:
        for t in p['tags']: tags.setdefault(t,[]).append(p)
    from collections import Counter
    for k in TOPICS:
        c=Counter(t for p in posts if p['topic']==k for t in p['tags']); TOPIC_TAGS[k]=[t for t,n in c.most_common(8)]
    md=markdown.Markdown(extensions=['extra','toc','sane_lists'])
    for p in posts:
        if p.get('html'): body=p['body']; words=len(re.findall(r'\w+',re.sub(r'<[^>]+>',' ',body)))
        else: md.reset(); body=smallsrc(answer_card(md.convert(p['body']))); body+=SCROLL_CREDIT if p['topic']=='travel' and '<div class="answer">' in body else ''; words=len(re.findall(r'\w+',p['body'])); mins=max(1,round(words/220))
        related=[q for q in posts if q is not p and q['topic']==p['topic']][:3]
        tg=''.join('<a class="tag" href="/blog/tags/%s/">%s</a>'%(t,E_(lbl(t))) for t in p['tags'])
        disc=''
        if p.get('sponsored'): disc='<p class="note">This post is sponsored.</p>'
        elif p.get('affiliate'): disc='<p class="note">This post contains affiliate links.</p>'
        if p.get('rating'): disc='<p class="myrating"><strong>My rating:</strong> %s/5 <span>for %s</span></p>'%(('%g'%p['rating']),E_(p['review_of']))+disc
        art=crumbs([('/blog/','Blog'),('/blog/%s/'%p['topic'],TOPICS[p['topic']][0]),p['title']])
        art+='<div class="head"><p class="eyebrow">%s</p><h1>%s</h1><p class="byline"><span>Published <time datetime="%s">%s</time></span><span>Updated <time datetime="%s">%s</time></span><span>%d min read</span></p></div>'%(E_(TOPICS[p['topic']][0]),nb(emph(p['title']) if p['topic']=='lifestyle' else E_(p['title'])),p['date'],fd(p['date']),p['updated'],fd(p['updated']),mins)
        body=place_ads(body,p['topic'])
        art+='<div class="postwrap"><aside class="sideads left"><div class="sideinner">%s</div></aside><aside class="sideads"><div class="sideinner">%s</div></aside><article class="post">%s%s%s</article></div>'%(adbox(p['topic'],'display','ad-side','side-left'),adbox(p['topic'],'display','ad-side','side-right'),disc,body,('<div class="tags" aria-label="Tags">%s</div>'%tg) if tg else '')
        art+=adbox(p['topic'],'multiplex','ad-multi','multiplex')
        if related: art+='<section class="more"><h2>More in %s</h2>%s</section>'%(E_(TOPICS[p['topic']][0]),listing(related))
        ld=json.dumps({"@context":"https://schema.org","@graph":[{"@type":"Article","headline":p['title'],"description":p['description'],"datePublished":p['date'],"dateModified":p['updated'],"author":{"@type":"Person","@id":BASE+"/#person","name":"Waleed Khan","url":BASE+"/about","sameAs":SAMEAS},"mainEntityOfPage":BASE+p['url'],"image":absimg(p['image'])},
          *([review_ld(p)] if p.get('rating') else []),
          {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(u,n) in enumerate([('/blog/','Blog'),('/blog/%s/'%p['topic'],TOPICS[p['topic']][0]),(p['url'],p['title'])])]}]},ensure_ascii=False)
        page(p['url'],p['title'],p['description'],art,ogtype='article',image=absimg(p['image'] or ('/assets/og/%s.png'%p['slug'] if os.path.exists(os.path.join(ROOT,'public','assets','og',p['slug']+'.png')) else '')),ld='<script type="application/ld+json">%s</script>'%ld)
    chips='<ul class="chips">'+''.join('<li><a href="/blog/%s/">%s</a></li>'%(k,v[0]) for k,v in tl())+'<li><a href="/blog/reviews/">Reviews</a></li></ul>'
    paginate('/blog/','Blog | Waleed Khan','Guides, travel, food, technology and lifestyle from Waleed Khan, based in the UAE.','',posts,['Blog'])
    paginate('/blog/archive/','All posts | Waleed Khan','Every post on the blog, newest first.','<p class="eyebrow">Archive</p><h1>All posts</h1>',posts,[('/blog/','Blog'),'All posts'])
    for k,(name,desc) in tl():
        ps=[p for p in posts if p['topic']==k]
        paginate('/blog/%s/'%k,name+' | Waleed Khan',desc,'<p class="eyebrow">Topic</p><h1>%s</h1>%s'%(name,'' if k=='guides' else '<p class="lede">%s</p>'%desc),ps,[('/blog/','Blog'),name])
    rv=[p for p in posts if p['type']=='review']
    paginate('/blog/reviews/','Reviews | Waleed Khan','Every restaurant, service and product review on the blog.','<p class="eyebrow">Collection</p><h1>Reviews</h1>',rv,[('/blog/','Blog'),'Reviews'])
    for t,ps in tags.items():
        nm=lbl(t)
        paginate('/blog/tags/%s/'%t,nm+' | Waleed Khan','Posts tagged %s.'%nm,'<p class="eyebrow">Tag</p><h1>%s</h1>'%E_(nm),ps,[('/blog/','Blog'),nm])
    # sitemap, feed, redirects
    urls=build_pages()+['/blog/','/blog/archive/']+['/blog/%s/'%k for k,_ in tl()]+['/blog/reviews/']+['/blog/tags/%s/'%t for t in tags]
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>%s%s</loc></url>\n'%(BASE,u) for u in urls)+''.join('  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n'%(BASE,p['url'],p['updated']) for p in posts)+'</urlset>\n'
    base=open(os.path.join(SITE,'sitemap.xml')).read(); base=re.sub(r'  <url><loc>https://vvaleedkhan.com/(blog/|terms/|disclaimer/)[^<]*</loc>.*?</url>\n','',base)
    ents=re.findall(r'  <url>.*?</url>\n',sm,re.S); write('/sitemap.xml',base.replace('</urlset>',''.join(ents)+'</urlset>'))
    items=''.join('<item><title>%s</title><link>%s%s</link><guid>%s%s</guid><pubDate>%s</pubDate><description>%s</description></item>'%(E_(p['title']),BASE,p['url'],BASE,p['url'],datetime.date.fromisoformat(p['date']).strftime('%a, %d %b %Y 09:00:00 +0400'),E_(p['description'])) for p in posts[:30])
    write('/blog/feed.xml','<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Waleed Khan: Blog</title><link>%s/blog/</link><description>Guides, travel, food, technology and lifestyle.</description>%s</channel></rss>'%(BASE,items))
    red=[(r,p['url']) for p in posts for r in p.get('redirect_from',[])]
    local=[(a,b) for a,b in red if a.startswith('/entrepreneurialism')]+[('/entrepreneurialism.html','/blog/business-finance/'),('/entrepreneurialism','/blog/business-finance/'),('/feed.xml','/blog/feed.xml'),('/entrepreneurialism/','/blog/business-finance/'),('/blog/tech-and-gadgets/','/blog/technology/'),('/about.html','/about')]
    local+=[('/blog/business/','/blog/business-finance/'),('/blog/business/page/2/','/blog/business-finance/page/2/')]+[('/blog/business/%s/'%p['slug'],p['url']) for p in posts if p['topic']=='business-finance' and p['slug']!='etisalat-money-review']
    local+=[('/blog/food-and-drink/','/blog/food-drink/')]+[('/blog/food-and-drink/%s/'%p['slug'],p['url']) for p in posts if p['topic']=='food-drink']
    # old blog.vvaleedkhan.com (Blogger) paths: absolute targets so they work from the blog. host too
    B='https://vvaleedkhan.com'
    # root-level old slugs use relative targets: Cloudflare counts absolute targets as 'dynamic' rules (limit 100)
    old=[(a,b if re.fullmatch(r'/[^/]+',a) else B+b) for a,b in red if not a.startswith('/entrepreneurialism')]
    old+=[(a.lower(),b) for a,b in old if a.lower()!=a]
    old+=[(p,B+t) for p,t in [('/p/about.html','/blog/about/'),('/p/contact.html','/blog/contact/'),('/p/work-with-me.html','/blog/work-with-me/'),('/p/privacy-policy.html','/privacy'),('/p/terms-and-conditions.html','/terms/'),('/p/disclaimer.html','/disclaimer/'),('/p/sitemap.html','/blog/archive/')]]
    seen=set(a for a,_ in local); local+=[x for x in old if x[0] not in seen and not seen.add(x[0])]
    local.append(('/blog/tech-and-gadgets/*','/blog/technology/:splat'))  # only wildcard rule: keep it last (Cloudflare counts every rule after a wildcard as dynamic, limit 100)
    open(os.path.join(OUT,'_redirects'),'w').write('\n'.join('%s %s 301'%x for x in local)+'\n')
    open(os.path.join(ROOT,'content','redirects.csv'),'w').write('\n'.join('%s,%s,301'%x for x in red)+'\n')
    # check internal links
    bad=0
    for root,_,fs in os.walk(os.path.join(OUT,'blog')):
        for f in fs:
            if f=='index.html':
                for h in re.findall(r'href="(/blog/[^"#]*)"',open(os.path.join(root,f),encoding='utf-8').read()):
                    if not os.path.exists(os.path.join(OUT,h.strip('/'),'index.html')) and not h.endswith('.xml') and not h.startswith(('/blog/about','/blog/contact')): bad+=1; print('BROKEN',h,'in',root)
    print(len(posts),'posts,',len(tags),'tags,',len(red),'redirects,',bad,'broken links')
main()
