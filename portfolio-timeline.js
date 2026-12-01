/* Accessible, lightweight scroll progress for existing experience entries. */
(()=>{'use strict';const timelines=[...document.querySelectorAll('.experience-progress-timeline')];if(!timelines.length)return;
 const reduced=window.matchMedia('(prefers-reduced-motion: reduce)');
 if(reduced.matches){timelines.forEach(t=>{t.style.setProperty('--timeline-fill','1');t.querySelectorAll('.timeline-item').forEach(i=>i.classList.add('is-timeline-active','is-timeline-seen'));});return;}
 const io='IntersectionObserver' in window?new IntersectionObserver(entries=>{entries.forEach(e=>{if(e.isIntersecting)e.target.classList.add('is-timeline-seen');});},{threshold:.10,rootMargin:'0px 0px -8% 0px'}):null;
 timelines.forEach(t=>{t.classList.add('is-enhanced');t.querySelectorAll('.timeline-item').forEach(i=>{if(io)io.observe(i);else i.classList.add('is-timeline-seen');});});
 let ticking=false;function update(){ticking=false;const marker=window.innerHeight*.58;
 timelines.forEach(t=>{const r=t.getBoundingClientRect();const progress=Math.max(0,Math.min(1,(marker-r.top)/Math.max(1,r.height)));t.style.setProperty('--timeline-fill',progress.toFixed(3));t.querySelectorAll('.timeline-item').forEach(i=>{const ir=i.getBoundingClientRect();i.classList.toggle('is-timeline-active',ir.top+40<=marker);});});}
 function onScroll(){if(!ticking){ticking=true;requestAnimationFrame(update);}}window.addEventListener('scroll',onScroll,{passive:true});window.addEventListener('resize',onScroll,{passive:true});update();
})();
