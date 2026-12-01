from pathlib import Path
from bs4 import BeautifulSoup
import re
root=Path(__file__).parent
resume_icon='<svg class="resume-download-icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m-4-4 4 4 4-4M5 17v3h14v-3"/></svg>'
for f in sorted(root.glob('*.html')):
 s=f.read_text()
 # amend only visible resume link labels, preserving all other content
 def resume(m):
  op,inside=m.groups()
  if 'Resume' not in inside or 'Download' not in inside: return m.group(0)
  inside=re.sub(r'Download\s+Resume','Resume',inside)
  # Replace decorative download spans if present, avoid duplicate icon
  inside=re.sub(r'<span\s+aria-hidden="true"\s*>\s*[↓⇩]\s*</span>','',inside)
  if 'resume-download-icon' not in inside: inside=resume_icon+inside
  if 'aria-label=' not in op: op=op[:-1]+' aria-label="Download resume">'
  return op+inside+'</a>'
 s=re.sub(r'(<a\b[^>]*\bdownload(?:="[^"]*")?[^>]*>)(.*?)</a>',resume,s,flags=re.S)
 if 'portfolio-finish.css' not in s:
  s=s.replace('</head>','<link href="portfolio-finish.css" rel="stylesheet"/></head>',1)
 if f.name in ('index.html','about.html'):
  soup=BeautifulSoup(s,'html.parser')
  for timeline in soup.select('.experience-progress-timeline'):
   entries=timeline.find_all('article',recursive=False)
   if len(entries)>=3:
    for a in entries:a.extract()
    for a in reversed(entries):timeline.append(a)
  if f.name=='index.html':
   hero=soup.select_one('#top .hero-copy')
   old=hero.select_one('a.btn')
   if old:old.decompose()
   actions=soup.new_tag('div',attrs={'class':'hero-actions'})
   primary=soup.new_tag('a',href='#work',attrs={'class':'btn btn-primary'});primary.string='See My Work'
   mail=soup.new_tag('a',href='mailto:sankarapandianbalamurugan@gmail.com',attrs={'class':'btn btn-secondary'});mail.string='Email Me'
   actions.extend([primary,mail]); hero.append(actions)
   # keep all About supporting material; remove only redundant introduction
   lead=soup.select_one('#about .about-lead')
   if lead:lead.decompose()
   labels={'work':'Selected Work','expertise':'Expertise','about':'About','experience':'Experience','contact':'Contact'}
   for ident,label in labels.items():
    sec=soup.find(id=ident)
    if not sec:continue
    heading=sec.find('h2')
    if not heading:continue
    if not sec.select_one('.portfolio-section-tag'):
     tag=soup.new_tag('p',attrs={'class':'portfolio-section-tag'});tag.string=label
     heading.insert_before(tag)
   # project arrow separately so it can translate without affecting text
   for p in soup.select('.project-view'):
    p.string=re.sub(r'\s*[↗→]\s*$','',p.get_text(' ',strip=True))
    arr=soup.new_tag('span',attrs={'class':'project-view-arrow','aria-hidden':'true'});arr.string='↗';p.append(arr)
  else:
   # Avoid numbered eyebrow on experience
   eye=soup.select_one('#experience .section-head .eyebrow')
   if eye:eye.string='EXPERIENCE'
  s=str(soup)
 f.write_text(s)
print('HTML updated')
