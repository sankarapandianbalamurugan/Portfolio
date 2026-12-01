/* Portfolio motion and private-API chatbot. No third-party dependencies and no API credentials client-side. */
(() => {
  'use strict';
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const sceneCards = [...document.querySelectorAll('.portfolio-motion-card')];
  sceneCards.forEach(card => {
    const button = card.querySelector('.portfolio-scene-button');
    if (!button) return;
    button.addEventListener('click', () => {
      const enabled = !card.classList.contains('is-engaged');
      card.classList.toggle('is-engaged', enabled);
      button.setAttribute('aria-pressed', String(enabled));
    });
    card.addEventListener('pointerleave', () => {
      card.classList.remove('is-engaged'); button.setAttribute('aria-pressed','false');
      card.style.setProperty('--cursor-x','0px');card.style.setProperty('--cursor-y','0px');
    });
    card.addEventListener('pointermove', event => {
      if (reduced.matches || event.pointerType !== 'mouse') return;
      const b=card.getBoundingClientRect();
      card.style.setProperty('--cursor-x', `${Math.max(-24,Math.min(24,event.clientX-b.left-b.width/2))}px`);
      card.style.setProperty('--cursor-y', `${Math.max(-24,Math.min(24,event.clientY-b.top-b.height/2))}px`);
    },{passive:true});
  });

})();
