(()=>{
  const links=[...document.querySelectorAll('.nav-links a:not(.nav-resume)')];
  if(!links.length)return;
  const page=(location.pathname.split('/').pop()||'index.html').toLowerCase();
  function update(){
    const hash=location.hash;
    let current=page==='index.html'?'index.html':page==='about.html'?'about.html':'work.html';
    if(hash==='#experience' && (page==='about.html'||page==='index.html'))current='#experience';
    if(hash==='#contact')current='#contact';
    links.forEach(a=>{
      const href=a.getAttribute('href')||'';
      const active=href===current || (current==='#experience'&&href.endsWith('#experience')) || (current==='#contact'&&href==='#contact');
      if(active)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
    });
  }
  addEventListener('hashchange',update);update();
})();
