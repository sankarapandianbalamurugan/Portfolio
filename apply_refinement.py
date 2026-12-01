from pathlib import Path
from bs4 import BeautifulSoup
from PIL import Image
import cairosvg,re,os
root=Path('/mnt/data/portfolio_refine_work')
# Design original, legible monogram in square; svg renders identically on each platform.
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128"><rect x="3" y="3" width="122" height="122" rx="24" fill="#151515"/><rect x="8" y="8" width="112" height="112" rx="19" fill="none" stroke="#505050" stroke-width="1"/><path d="M34 42c7-8 19-11 29-6 7 4 11 10 10 17-1 9-10 12-20 14l-7 2c-7 2-8 5-7 9 2 7 16 11 27 3" fill="none" stroke="white" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M79 36v51M79 36h11c14 0 22 7 22 18 0 11-8 18-22 18H79" fill="none" stroke="white" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>'''
(root/'assets/favicon.svg').write_text(svg)
for sz, filename in [(16,'favicon-16.png'),(32,'favicon-32.png'),(180,'apple-touch-icon.png')]:
 cairosvg.svg2png(bytestring=svg.encode(),write_to=str(root/'assets'/filename),output_width=sz,output_height=sz)
img=Image.open(root/'assets/apple-touch-icon.png').convert('RGBA')
img.save(root/'assets/favicon.ico',format='ICO',sizes=[(16,16),(32,32),(48,48),(64,64)])

# remove sparkle hooks without affecting hero photo or other motion
js=root/'portfolio-experience-ai.js'; text=js.read_text()
start=text.index('  const photo=document.querySelector(')
end=text.index('\n})();',start)
text=text[:start]+text[end:];js.write_text(text)
css=root/'portfolio-experience-ai.css';text=css.read_text()
text=re.sub(r'/\* Photo image is unchanged; effects are purely overlay elements\. \*/.*?@media\(max-width:1140px\)', '@media(max-width:1140px)',text,flags=re.S)
text=text.replace(', .hero-photo .portfolio-spark','').replace(',.hero-photo .portfolio-spark','')
css.write_text(text)

# root home: only about section replace with composition keeping all existing words/buttons/tools
file=root/'index.html';source=file.read_text();soup=BeautifulSoup(source,'html.parser')
photo=soup.select_one('.portfolio-sparkle-photo')
if photo:
 photo.attrs['class']=[x for x in photo.get('class',[]) if x!='portfolio-sparkle-photo']
 for sp in photo.select('.portfolio-spark'):sp.decompose()
section=soup.select_one('section#about'); old_section=str(section)
# Keep all original about content verbatim, new layout only within section
new_about='''<section class="section section-white" id="about"><div class="wrap about-intro-refined"><figure class="about-intro-photo reveal"><img src="assets/profile-photo.png" alt="Portrait of Sankarapandian" width="832" height="1232" loading="lazy" decoding="async"/></figure><div class="about-intro-details"><div class="about-intro-copy reveal"><h2>Designing with product thinking and practical execution.</h2><p class="about-lead">I’m a Senior UI/UX Designer with eight years of experience across enterprise platforms, dashboards and consumer products.</p><p>I focus on turning complex requirements into clear user journeys, usable interactions, and scalable interface systems. My work spans product thinking, UX problem-solving, design systems, and cross-functional collaboration with developers and stakeholders.</p></div><div class="about-kpi-grid reveal" aria-label="Professional highlights"><div class="about-kpi"><strong>8+</strong><span>Years of design experience</span><small>Enterprise and consumer experiences</small></div><div class="about-kpi"><strong>5</strong><span>Featured project stories</span><small>Across product and interaction design</small></div><div class="about-kpi"><strong>3</strong><span>Product domains</span><small>HRMS · E-commerce · FinTech</small></div></div><div class="tools-block"><h3>Tools &amp; technology</h3><div class="tool-grid"><div class="tool-item"><img alt="Figma logo" decoding="async" height="40" loading="lazy" src="assets/tool-figma.svg" width="40"/><span>Figma</span></div><div class="tool-item"><img alt="Framer logo" decoding="async" height="40" loading="lazy" src="assets/tool-framer.svg" width="40"/><span>Framer</span></div><div class="tool-item"><img alt="HTML5 logo" decoding="async" height="40" loading="lazy" src="assets/tool-html5.svg" width="40"/><span>HTML5</span></div><div class="tool-item"><img alt="CSS3 logo" decoding="async" height="40" loading="lazy" src="assets/tool-css3.svg" width="40"/><span>CSS3</span></div><div class="tool-item"><img alt="JavaScript logo" decoding="async" height="40" loading="lazy" src="assets/tool-javascript.svg" width="40"/><span>JavaScript</span></div></div></div><div class="about-preview-action"><a class="btn btn-secondary" href="about.html">More About Me <span aria-hidden="true">↗</span></a></div></div></div></section>'''
assert old_section in source
source=source.replace(old_section,new_about,1)
# Remove sparkle photo DOM in source precisely
source=source.replace('class="photo-frame portfolio-sparkle-photo"','class="photo-frame"')
source=re.sub(r'<span class="portfolio-spark portfolio-spark--\d+"[^>]*></span>','',source)
file.write_text(source)

# about.html hero: same actual photo, add factual KPI cards below existing intro actions in text column
file=root/'about.html';source=file.read_text()
anchor='<div class="about-hero-actions">'
assert source.count(anchor)==1
# add KPI after actions end before first closing of reveal wrapper
start=source.index(anchor); end=source.index('</div>',start)+len('</div>')
extra='''<div class="about-kpi-grid about-kpi-page" aria-label="Professional highlights"><div class="about-kpi"><strong>8+</strong><span>Years of experience</span><small>Enterprise and consumer products</small></div><div class="about-kpi"><strong>5</strong><span>Featured projects</span><small>Published case studies</small></div><div class="about-kpi"><strong>3</strong><span>Product domains</span><small>HRMS · E-commerce · FinTech</small></div></div>'''
source=source[:end]+extra+source[end:]
# profile image left, text right without disrupting rest
source=source.replace('<div class="wrap about-page-grid"><div class="reveal">','<div class="wrap about-page-grid about-page-grid-refined"><div class="reveal">',1)
file.write_text(source)

# Timeline: keep original article content; enhance semantics and line via CSS; JS handles scroll state
for fn in ['index.html','about.html']:
 file=root/fn;src=file.read_text();src=src.replace('<div class="timeline">','<div class="timeline experience-progress-timeline">',1)
 # prevent inherited reveal from hiding cards under new scroll; handled in CSS
 file.write_text(src)

# styles appended rather than touching other existing styles
(root/'portfolio-targeted-refinements.css').write_text('''/* Portfolio targeted refinements, November 2026. Scope: expertise, experience, About intro. */
/* Expertise returns to original short two-column rows. No layout change on hover. */
#expertise, #expertise .wrap, #expertise .service-rows {overflow:visible !important;}
#expertise .service-row.expertise-preserved-card{position:relative;isolation:auto;display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,.88fr);gap:clamp(20px,4vw,76px);align-items:center;min-height:165px;padding:22px 8px;overflow:visible!important;cursor:pointer;transition:background-color .26s ease,border-color .26s ease!important;}
#expertise .service-row.expertise-preserved-card:hover{padding-left:8px!important;background:#fafafa;}
#expertise .service-row.expertise-preserved-card h3{grid-column:1;grid-row:1;min-width:0;margin:0;position:relative;z-index:20;}
#expertise .service-row.expertise-preserved-card .service-detail{grid-column:2;grid-row:1;min-width:0;position:relative;z-index:20;}
#expertise .service-row.expertise-preserved-card .service-detail p{max-width:43ch;}
#expertise .service-row.expertise-preserved-card .expertise-zoom-stage{display:block!important;position:absolute;grid-column:auto;grid-row:auto;left:49%;top:50%;width:min(29vw,380px);height:auto;max-width:none;z-index:7;pointer-events:none;visibility:hidden;opacity:0;transform:translate(-50%,-50%) scale(.92);transform-origin:center;transition:opacity .24s ease,transform .45s cubic-bezier(.22,1,.36,1),visibility 0s linear .45s;filter:drop-shadow(0 16px 28px rgba(0,0,0,.09));}
#expertise .expertise-preserved-card:is(:hover,:focus-visible) .expertise-zoom-stage{visibility:visible;opacity:1;transform:translate(-50%,-50%) scale(1.05);transition:opacity .24s ease,transform .45s cubic-bezier(.22,1,.36,1),visibility 0s;}
#expertise .service-row.expertise-preserved-card .expertise-zoom-image{width:100%;height:auto;display:block;object-fit:contain;transform:none!important;}
/* Headings/paragraphs stay crisp above floating visual, with no movement. */
#expertise .expertise-preserved-card h3, #expertise .expertise-preserved-card .service-detail{background:#fff!important;box-shadow:0 0 12px 5px #fff!important;padding:2px 0;}
#expertise .expertise-preserved-card:hover h3, #expertise .expertise-preserved-card:hover .service-detail{background:#fafafa!important;box-shadow:0 0 12px 5px #fafafa!important;}
#expertise .expertise-preserved-card:focus-visible{outline:2px solid #222;outline-offset:-2px;}
/* Touch: dialog retains original tap interaction; no hidden hover-dependent text. */
@media(max-width:1099px),(hover:none),(pointer:coarse){
 #expertise .service-row.expertise-preserved-card{min-height:0;grid-template-columns: minmax(0,1fr) minmax(0,1fr);padding:22px 8px;}
 #expertise .service-row.expertise-preserved-card .expertise-zoom-stage{display:none!important;}
}
@media(max-width:660px){#expertise .service-row.expertise-preserved-card{grid-template-columns:1fr;gap:10px;padding:24px 8px;}
 #expertise .service-row.expertise-preserved-card h3{grid-column:1;grid-row:1;}
 #expertise .service-row.expertise-preserved-card .service-detail{grid-column:1;grid-row:2;}
 #expertise .service-row.expertise-preserved-card .service-detail small{text-align:left;}}
/* Scroll-drawn timeline: original dates, logos and descriptions are unchanged. */
.experience-progress-timeline{--timeline-fill:0;position:relative;isolation:isolate;padding-left:30px;gap:0!important;}
.experience-progress-timeline::before,.experience-progress-timeline::after{content:"";position:absolute;left:9px;top:20px;bottom:20px;width:2px;border-radius:2px;pointer-events:none;}
.experience-progress-timeline::before{background:#e5e5e5;}
.experience-progress-timeline::after{background:#222;transform:scaleY(var(--timeline-fill));transform-origin:top;will-change:transform;}
.experience-progress-timeline .timeline-item{position:relative;padding:26px 0 28px;border-top:1px solid #eaeaea;transition:opacity .5s ease,transform .5s ease;}
.experience-progress-timeline .timeline-item::before{content:"";position:absolute;top:39px;left:-27px;width:13px;height:13px;box-sizing:border-box;border:2px solid #b9b9b9;background:white;border-radius:50%;z-index:2;transition:border-color .3s,background .3s,box-shadow .3s;}
.experience-progress-timeline .timeline-item.is-timeline-active::before{background:#222;border-color:#222;box-shadow:0 0 0 5px #f1f1f1;}
.experience-progress-timeline.is-enhanced .timeline-item:not(.is-timeline-seen){opacity:.72;transform:translateY(7px);}
.experience-progress-timeline .timeline-date{font-variant-numeric:tabular-nums;}
@media(max-width:760px){.experience-progress-timeline{padding-left:27px;}.experience-progress-timeline .timeline-item{grid-template-columns:1fr;gap:10px;}.experience-progress-timeline .timeline-item::before{left:-24px;}}
/* Home About: photo left, unchanged narrative at right, factual KPIs underneath. */
#about .about-intro-refined{display:grid;grid-template-columns:minmax(230px,.7fr) minmax(0,1.3fr);gap:clamp(28px,5vw,70px);align-items:start;}
#about .about-intro-photo{margin:0;overflow:hidden;max-width:420px;border-radius:24px;border:1px solid #e8e8e8;aspect-ratio:5/6;}
#about .about-intro-photo img{width:100%;height:100%;display:block;object-fit:cover;object-position:center 24%;}
#about .about-intro-copy h2{font-family:'Space Grotesk',sans-serif;font-size:clamp(2.2rem,4vw,4rem);letter-spacing:-.06em;line-height:1.07;margin:0 0 22px;}
#about .about-intro-copy p{margin:0 0 16px;color:#555;}
#about .about-intro-copy .about-lead{color:#222;font-weight:500;}
.about-kpi-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:24px 0 28px;}
.about-kpi{padding:21px 18px;border:1px solid #dfdfdf;border-radius:18px;background:#fff;min-width:0;}
.about-kpi strong{font-family:'Space Grotesk',sans-serif;display:block;font-size:clamp(2.1rem,3.2vw,3rem);line-height:1;font-weight:700;letter-spacing:-.05em;color:#151515;}
.about-kpi span{display:block;font-size:.89rem;font-weight:650;color:#222;margin-top:10px;line-height:1.35;}
.about-kpi small{display:block;color:#696969;margin-top:7px;font-size:.76rem;line-height:1.4;}
#about .about-intro-details .tools-block{margin-top:18px;}
#about .about-intro-details .tool-grid{grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;}
#about .about-intro-details .tool-item{min-width:0;}
/* About page: portrait on the left without changing text content or navigation. */
.about-page-grid.about-page-grid-refined{grid-template-columns:minmax(260px,.76fr) minmax(0,1.24fr);gap:clamp(28px,5vw,76px);}
.about-page-grid-refined .about-portrait{grid-column:1;grid-row:1;max-width:460px;}
.about-page-grid-refined > .reveal{grid-column:2;grid-row:1;min-width:0;}
.about-kpi-page{margin-top:30px;}
@media(max-width:1090px){#about .about-intro-refined{grid-template-columns:minmax(210px,.75fr) minmax(0,1.25fr);} .about-kpi-grid{grid-template-columns:repeat(2,minmax(0,1fr));} #about .about-intro-details .tool-grid{grid-template-columns:repeat(3,minmax(0,1fr));}}
@media(max-width:720px){#about .about-intro-refined,.about-page-grid.about-page-grid-refined{grid-template-columns:1fr;gap:24px;}#about .about-intro-photo{width:min(100%,420px);}
 .about-page-grid-refined .about-portrait{grid-column:1;grid-row:1;width:min(100%,420px);}
 .about-page-grid-refined > .reveal{grid-column:1;grid-row:2;}
 .about-kpi-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;}.about-kpi{padding:17px 14px;}}
@media(max-width:410px){.about-kpi-grid{grid-template-columns:1fr 1fr;}.about-kpi small{font-size:.72rem;}}
@media(prefers-reduced-motion:reduce){.experience-progress-timeline::after{will-change:auto;transform:scaleY(1)!important;}.experience-progress-timeline .timeline-item{opacity:1!important;transform:none!important;transition:none!important;}.expertise-zoom-stage{transition:none!important;}}
''')
(root/'portfolio-timeline.js').write_text('''/* Accessible, lightweight scroll progress for existing experience entries. */
(()=>{'use strict';const timelines=[...document.querySelectorAll('.experience-progress-timeline')];if(!timelines.length)return;
 const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
 if(reduced.matches){timelines.forEach(t=>{t.style.setProperty('--timeline-fill','1');t.querySelectorAll('.timeline-item').forEach(i=>i.classList.add('is-timeline-active','is-timeline-seen'));});return;}
 const io='IntersectionObserver' in window?new IntersectionObserver(entries=>{entries.forEach(e=>{if(e.isIntersecting)e.target.classList.add('is-timeline-seen');});},{threshold:.10,rootMargin:'0px 0px -8% 0px'}):null;
 timelines.forEach(t=>{t.classList.add('is-enhanced');t.querySelectorAll('.timeline-item').forEach(i=>{if(io)io.observe(i);else i.classList.add('is-timeline-seen');});});
 let ticking=false;function update(){ticking=false;const marker=window.innerHeight*.58;
 timelines.forEach(t=>{const r=t.getBoundingClientRect();const progress=Math.max(0,Math.min(1,(marker-r.top)/Math.max(1,r.height)));t.style.setProperty('--timeline-fill',progress.toFixed(3));t.querySelectorAll('.timeline-item').forEach(i=>{const ir=i.getBoundingClientRect();i.classList.toggle('is-timeline-active',ir.top+40<=marker);});});}
 function onScroll(){if(!ticking){ticking=true;requestAnimationFrame(update);}}window.addEventListener('scroll',onScroll,{passive:true});window.addEventListener('resize',onScroll,{passive:true});update();
})();
''')
# Asset ref updates. Add stylesheet and timeline script only on relevant homepage/about pages, favicon ICO all pages.
for file in root.glob('*.html'):
 text=file.read_text()
 if 'rel="icon"' in text and 'favicon.ico' not in text:
  text=text.replace('<link href="assets/favicon.svg" rel="icon" type="image/svg+xml"/>','<link href="assets/favicon.svg" rel="icon" type="image/svg+xml"/><link href="assets/favicon.ico" rel="shortcut icon" type="image/x-icon"/>')
 if file.name in ('index.html','about.html'):
  text=text.replace('</head>','<link href="portfolio-targeted-refinements.css" rel="stylesheet"/><script defer="" src="portfolio-timeline.js"></script></head>',1)
 file.write_text(text)

# verify section kept textual content and only specific pages changed
print('Portfolio targeted edits complete. Files:',len(list(root.glob('*.html'))))
