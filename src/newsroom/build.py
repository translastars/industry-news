import os,json,html,shutil,datetime,urllib.parse
from pathlib import Path
src=Path(__file__).resolve().parent
out=Path(os.environ.get('NEWSROOM_OUT',(src.parents[1] if src.name=='newsroom' else src.parent)/'docs/pilot'))
base=os.environ.get('NEWSROOM_BASE','https://translastars.github.io/industry-news/pilot/').rstrip('/')+'/'
preview=os.environ.get('NEWSROOM_PUBLISHED')!='1'
stories=json.loads((src/'stories.json').read_text())
archive_base='https://translastars.github.io/industry-news/editorial/'
archive=[
{'title':'TranslaStars Awards 2026: Phrase and Trados Studio lead the community vote','slug':'translastars-awards-2026-results','image':'awards-2026-news-cover.png','category':'Industry & Business','kind':'Company news','date':'2026-12-26','author':'Alfonso González Bartolessis','dek':'More than 300 category ballots from 30 countries.','summary_terms':["More than 300 category ballots","30 countries"],'alt':'Illustrative award trophy'},
{'title':'What 9,346 job ads tell us about the language industry in 2026','slug':'translastats-2026-language-industry-jobs-report','image':'translastats-2026-news-cover.png','category':'Jobs & Market Intelligence','kind':'Research','date':'2026-12-26','author':'Alfonso González Bartolessis','dek':'A year-end report based on advertisements captured from July to December.','summary_terms':["year-end report","July to December"],'alt':'Researchers reviewing charts'},
{'title':'Why Europe still needs translation infrastructure in the AI era','slug':'europe-translation-infrastructure-ai','image':'europe-translation-infrastructure-cover-v2.jpg','category':'AI & Technology','kind':'Analysis','date':'2026-12-24','author':'Alfonso González Bartolessis','dek':'Reliable multilingual operations depend on far more than choosing a language model.','summary_terms':["multilingual operations","language model"],'alt':'Language professionals in the European quarter'}
]
cats=['AI & Technology','Jobs & Market Intelligence','Industry & Business','Languages & Culture','Education & Careers']
E=lambda v:html.escape(str(v),quote=True)
U=lambda v:urllib.parse.quote(v,safe='')
def date(s):return datetime.date.fromisoformat(s).strftime('%d %B %Y').lstrip('0')
# Editorial emphasis is phrase-level, never whole paragraphs. Longer matches win
# so a repeated or overlapping phrase cannot produce nested strong tags.
emphasis=[
 'TranslaStats','9,346 distinct advertisements','Communication appeared in 2,077','AI in 1,179','attention to detail in 883','terminology in 868','Automation appeared in 214','keyword mentions','AI literacy','language quality','stakeholder communication','process design','multilingual workflow','1,590 advertisements','17% of this dataset','7,734 as onsite and 22 as hybrid','captured advertisements, not hires','deduplicated by title, employer and location',
 'UK public-service interpreters','Ministry of Justice language services framework','more than 335 signatories','47 spoken and signed languages','short-notice cancellations','economic viability','appropriately qualified linguists','operational risks','did not organise or independently verify','government response',
 'Lokono First Words','early 2027','105 core words','16 chapters','vocabulary game, alphabet charts, teaching materials and workbooks','minority and endangered languages','Community involvement','localisation professionals','community priorities','other Indigenous languages',
 'legal-language services','CDT/2026/OP/0008 (LEG26-SCEN)','29 January 2027','full post-editing','light post-editing','CATE27 translation technology procurement','legal linguistic revision','subject-matter expertise','4 January 2027','895806-2026','Funding and Tenders Portal',
 'LocIn AI','CAT Tools List','228 tools','command-line workflow','i18next-based string extraction','project glossaries','source-code context','MIT-licensed CLI','placeholders, missing keys and interface layout issues','right-to-left rendering','native-language review','200 strings and 200 translations','US$10 per month','separately purchased credits','software delivery and testing','not a hands-on test'
]
def highlight(p,terms=None,limit=None):
 import re
 pattern=re.compile('|'.join(re.escape(k) for k in sorted(terms if terms is not None else emphasis,key=len,reverse=True)),re.IGNORECASE)
 parts=[]; pos=0
 for i,match in enumerate(pattern.finditer(p)):
  if limit is not None and i>=limit:break
  parts.extend([E(p[pos:match.start()]),'<strong>'+E(match.group())+'</strong>']);pos=match.end()
 parts.append(E(p[pos:]));return ''.join(parts)
def head(title,dek,img,url,article=None):
 meta='<meta name="robots" content="noindex,nofollow">' if preview else f'<link rel="canonical" href="{E(url)}">'
 schema=''
 author_meta=f'<meta name="author" content="{E(article["author"])}"><meta property="article:author" content="{E(article["author"])}">' if article else ''
 if article:
  j={'@context':'https://schema.org','@type':'NewsArticle','headline':title,'description':dek,'datePublished':article['date'],'author':{'@type':'Person','name':article['author']},'publisher':{'@type':'Organization','name':'TranslaStars','logo':{'@type':'ImageObject','url':base+'assets/logo.webp'}},'image':img,'mainEntityOfPage':url,'inLanguage':'en'}
  schema='<script type="application/ld+json">'+json.dumps(j,ensure_ascii=False).replace('<','\\u003c')+'</script>'
 return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{E(dek)}"><title>{E(title)} | TranslaStars News</title>{meta}<meta property="og:type" content="{"article" if article else "website"}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(dek)}"><meta property="og:image" content="{E(img)}"><meta property="og:url" content="{E(url)}"><meta property="og:site_name" content="TranslaStars News"><meta name="twitter:card" content="summary_large_image">{author_meta}{schema}<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="{"../" if article else ""}newsroom.css?v=20261229-montserrat"></head>'
def header(rel=''):
 links=''.join(f'<a href="{rel}index.html?topic={U(c)}">{E(c)}</a>' for c in cats)
 return f'<header><div class="top"><div class="shell"><span>Tuesday, 29 December 2026</span><span>Language, localisation &amp; AI</span><a href="https://www.translastars.com/">TranslaStars</a></div></div><div class="masthead"><div class="shell"><a class="brand" href="{rel}index.html" aria-label="TranslaStars News homepage"><img src="{rel}assets/logo.webp" alt="TranslaStars"><span>NEWS</span></a><div class="tagline">The global language industry, in focus.</div></div></div><nav class="nav" aria-label="News sections"><div class="shell"><a href="{rel}index.html">Latest</a>{links}<a href="{rel}index.html#archive">Archive</a></div></nav></header>'
def footer():return '<footer class="foot"><div class="shell"><small>© 2026 TranslaStars News · Editorial images are illustrative.</small><a href="https://www.translastars.com/">Visit TranslaStars</a></div></footer>'
def card(s,cls='card',arch=False):
 url=archive_base+s['slug']+'.html' if arch else 'stories/'+s['slug']+'.html'
 im=archive_base+s['image'] if arch else 'assets/'+s['image']
 cls+= ' portrait' if s['image']=='interpreters.jpg' else ''
 return f'<article class="{cls}" data-cat="{E(s["category"]+((" | Education & Careers") if s["slug"]=="what-language-employers-are-looking-for-2027" else ""))}" data-search="{E((s["title"]+" "+s["dek"]+" "+s["author"]).lower())}"><a href="{E(url)}"><img loading="lazy" src="{E(im)}" alt="{E(s["alt"])}"></a><div class="hero-text"><div class="kicker">{E(s["category"])} · {E(s["kind"])}</div><h2 class="title"><a href="{E(url)}">{E(s["title"])}</a></h2><p class="dek">{highlight(s["dek"],s.get("summary_terms") or emphasis,3)}</p><div class="meta">{E(s["author"])} · {date(s["date"])}</div></div></article>'
js='''<script>(()=>{const box=document.querySelector("#search"),main=document.querySelector("main"),topic=new URLSearchParams(location.search).get("topic"),status=document.querySelector("#filter-status"),cards=[...document.querySelectorAll(".all-grid article")];if(!box)return;function update(){const q=box.value.toLowerCase().trim();main.classList.toggle("filtered",Boolean(q||topic));let n=0;for(const c of cards){const ok=(!q||c.dataset.search.includes(q))&&(!topic||c.dataset.cat.split(" | ").includes(topic));c.hidden=!ok;if(ok)n++}status.textContent=(topic?topic+" · ":"")+n+" "+(n===1?"story":"stories");document.querySelector("#no-results").hidden=n!==0;}box.addEventListener("input",update);update()})();</script>'''
lead=stories[0];side=[stories[1],stories[4]];rest=[stories[2],stories[3]]
badge='<div class="badge">Editorial pilot · 5 new draft stories for review. Existing public website remains unchanged.</div>' if preview else ''
home=head('The language industry, in focus','Original reporting, analysis and market intelligence from TranslaStars News.',base+'assets/jobs.jpg',base)+f'<body>{header()}<main class="shell"><div class="edition"><div><h1>Today’s edition</h1><p>Original reporting, analysis &amp; market intelligence</p></div><label class="search"><span class="filter-status">Search</span><input id="search" type="search" placeholder="Find a story" aria-label="Search stories"></label></div>{badge}<section class="hero" aria-label="Top stories">{card(lead,"lead")}<div class="side">{"".join(card(s,"small") for s in side)}</div></section><section class="latest"><div class="section-title"><h2>More from today’s edition</h2><span>Reporting &amp; context</span></div><div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">{"".join(card(s) for s in rest)}</div></section><section class="archive" id="archive"><div class="section-title"><h2>From the archive</h2><span>Previously published original stories</span></div><div class="grid">{"".join(card(s,arch=True) for s in archive)}</div></section><section class="all-grid" aria-label="Search results"><div class="section-title"><h2 id="filter-status">Stories</h2><a href="index.html">Clear filters</a></div><div class="grid">{"".join(card(s) for s in stories)}{"".join(card(s,arch=True) for s in archive)}</div><p id="no-results" class="no-results" hidden>No matching stories yet.</p></section></main>{footer()}{js}</body></html>'
(out/'stories').mkdir(parents=True,exist_ok=True)
(out/'index.html').write_text(home)
shutil.copyfile(src/'newsroom.css',out/'newsroom.css')
for s in stories:
 url=base+'stories/'+s['slug']+'.html'
 def share(suffix=''):
  return f'<div class="share" aria-label="Share this story"><button type="button" id="copy-link{suffix}">Copy link</button><button type="button" id="native-share{suffix}" hidden>Share</button><a target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url={U(url)}">LinkedIn</a><a target="_blank" rel="noopener" href="https://twitter.com/intent/tweet?url={U(url)}&amp;text={U(s["title"])}">X</a><a target="_blank" rel="noopener" href="https://wa.me/?text={U(s["title"]+" "+url)}">WhatsApp</a><span id="share-status{suffix}" role="status"></span></div>'
 body=''.join((f'<h2>{E(h)}</h2>' if h else '')+f'<p>{highlight(p)}</p>' for h,p in s['body'])
 sources=''.join(f'<li><a href="{E(link)}" target="_blank" rel="noopener">{E(label)}</a></li>' for label,link in s['sources'])
 art_badge='<p class="badge">Draft editorial pilot · for review before publication on the main news page.</p>' if preview else ''
 article=head(s['title'],s['dek'],base+'assets/'+s['image'],url,s)+f'<body>{header("../")}<main class="story"><div class="kicker">{E(s["category"])} · {E(s["kind"])}</div><h1>{E(s["title"])}</h1><p class="dek">{highlight(s["dek"],s.get("summary_terms") or emphasis,3)}</p><p class="meta">{E(s["author"])} · {date(s["date"])} · {max(2, sum(len(p.split()) for h,p in s["body"])//180+1)} min read</p>{art_badge}{share()}<div class="cover"><img src="../assets/{E(s["image"])}" alt="{E(s["alt"])}"></div><p class="caption">AI-generated editorial illustration by TranslaStars News; not a photograph of the reported event.</p><div class="body">{body}</div><section class="sources"><h2>Sources &amp; further reading</h2><ul>{sources}</ul></section>{share("-bottom")}<p><a href="../index.html">Back to today’s edition</a></p></main>{footer()}'
 article+='''<script>for(const suffix of ["","-bottom"]){let b=document.getElementById("copy-link"+suffix),m=document.getElementById("share-status"+suffix),s=document.getElementById("native-share"+suffix);b.addEventListener("click",async()=>{try{await navigator.clipboard.writeText(location.href);m.textContent="Link copied."}catch(e){window.prompt("Copy this link",location.href)}});if(navigator.share){s.hidden=false;s.onclick=()=>navigator.share({title:document.title,url:location.href}).catch(()=>{})}}</script></body></html>'''
 (out/'stories'/f'{s["slug"]}.html').write_text(article)
print('Generated',len(stories),'pilot stories and archive links')
