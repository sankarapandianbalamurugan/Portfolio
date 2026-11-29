/* Video-style screen walkthrough, using original screenshots. No simulated in-app interactions.
   Controls operate only their own component and never modify existing case-study sliders. */
(() => {
  'use strict';
  const DURATION = 4100;
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const blocks = Array.from(document.querySelectorAll('[data-prototype-walkthrough]'));
  blocks.forEach((root) => {
    let frames;
    try { frames = JSON.parse(root.getAttribute('data-prototype-slides')); } catch { return; }
    if (!Array.isArray(frames) || frames.length < 2) return;
    const currentImage = root.querySelector('.prototype-walkthrough__image--current');
    const nextImage = root.querySelector('.prototype-walkthrough__image--next');
    const title = root.querySelector('.prototype-walkthrough__screen-title');
    const text = root.querySelector('.prototype-walkthrough__description');
    const count = root.querySelector('.prototype-walkthrough__counter');
    const progressButtons = Array.from(root.querySelectorAll('[data-prototype-index]'));
    const toggle = root.querySelector('[data-prototype-action="toggle"]');
    const prev = root.querySelector('[data-prototype-action="prev"]');
    const next = root.querySelector('[data-prototype-action="next"]');
    if (![currentImage,nextImage,title,text,count,toggle,prev,next].every(Boolean)) return;
    let index = 0, elapsed = 0, lastTick = 0, raf = 0, inView = false;
    let playing = !reducedMotion.matches, manualPause = false;
    let revealTimer = 0;
    function syncControl() {
      toggle.textContent = playing ? 'Ⅱ' : '▶';
      toggle.setAttribute('aria-label', playing ? 'Pause walkthrough' : 'Play walkthrough');
      toggle.setAttribute('aria-pressed',String(!playing));
    }
    function show(i, userInitiated = false) {
      index = (i + frames.length) % frames.length;
      elapsed = 0;
      const frame = frames[index];
      window.clearTimeout(revealTimer);
      nextImage.classList.remove('prototype-walkthrough__image--current');
      nextImage.setAttribute('src',frame.src);
      nextImage.setAttribute('alt',frame.title);
      if (reducedMotion.matches) {
        currentImage.src = frame.src;
        currentImage.alt = frame.title;
      } else {
        nextImage.getBoundingClientRect();
        nextImage.classList.add('prototype-walkthrough__image--current');
        currentImage.classList.remove('prototype-walkthrough__image--current');
        revealTimer = window.setTimeout(() => {
          currentImage.src = frame.src;
          currentImage.alt = frame.title;
          currentImage.classList.add('prototype-walkthrough__image--current');
          nextImage.classList.remove('prototype-walkthrough__image--current');
        }, 560);
      }
      title.textContent = frame.title;
      text.textContent = frame.description;
      count.textContent = `${String(index+1).padStart(2,'0')} / ${String(frames.length).padStart(2,'0')}`;
      progressButtons.forEach((btn,j) => {
        btn.classList.toggle('is-current',j===index);
        btn.classList.toggle('is-complete',j<index);
        btn.setAttribute('aria-current',j===index?'step':'false');
        btn.style.setProperty('--prototype-progress',j===index?'0%':j<index?'100%':'0%');
      });
      if (userInitiated) {
        const live = root.querySelector('.prototype-walkthrough__counter');
        live.setAttribute('aria-live','polite');
        window.setTimeout(() => live.setAttribute('aria-live','off'),300);
      }
    }
    function tick(ts){
      raf = requestAnimationFrame(tick);
      if (!lastTick) {lastTick = ts;return;}
      const delta = Math.min(100,ts-lastTick); lastTick = ts;
      if (!playing || !inView || document.hidden || reducedMotion.matches) return;
      elapsed += delta;
      if (elapsed >= DURATION) {show(index+1); return;}
      progressButtons[index]?.style.setProperty('--prototype-progress',`${(elapsed/DURATION)*100}%`);
    }
    prev.addEventListener('click',()=>show(index-1,true));
    next.addEventListener('click',()=>show(index+1,true));
    progressButtons.forEach((btn,i)=>btn.addEventListener('click',()=>show(i,true)));
    toggle.addEventListener('click',()=>{playing=!playing;manualPause=!playing;syncControl();});
    root.addEventListener('keydown',(e)=>{
      if (!root.contains(document.activeElement) || !root.querySelector('.prototype-walkthrough__footer')?.contains(document.activeElement)) return;
      if (e.key==='ArrowRight'){e.preventDefault();show(index+1,true)}
      if (e.key==='ArrowLeft'){e.preventDefault();show(index-1,true)}
    });
    if ('IntersectionObserver' in window) {
      const ob = new IntersectionObserver(entries=>{inView=entries[0].isIntersecting},{threshold:.25});ob.observe(root);
    } else inView=true;
    reducedMotion.addEventListener?.('change',e=>{
      if(e.matches)playing=false;
      else if(!manualPause)playing=true;
      syncControl();
    });
    syncControl();
    raf=requestAnimationFrame(tick);
    window.addEventListener('pagehide',()=>{cancelAnimationFrame(raf);clearTimeout(revealTimer)},{once:true});
  });
})();
