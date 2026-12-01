/* Desktop single-image reveal via CSS. Tablet and mobile use one accessible dialog. */
(() => {
 const rows = [...document.querySelectorAll('#expertise .expertise-preserved-card')];
 if (!rows.length) return;
 const compact = () => matchMedia('(max-width: 1099px), (hover: none), (pointer: coarse)').matches;
 const dialog = document.createElement('dialog');
 dialog.className = 'expertise-preview-dialog';
 dialog.setAttribute('aria-label','Expertise illustration preview');
 dialog.innerHTML = '<div class="expertise-dialog-head"><span class="expertise-dialog-title"></span><button type="button" class="expertise-dialog-close" aria-label="Close preview">×</button></div><img alt="" loading="eager">';
 document.body.append(dialog);
 const title = dialog.querySelector('.expertise-dialog-title');
 const image = dialog.querySelector('img');
 const close = dialog.querySelector('.expertise-dialog-close');
 let openedBy = null;
 function dismiss(){ if (dialog.open) dialog.close(); }
 close.addEventListener('click', dismiss);
 dialog.addEventListener('click', e => {if (e.target === dialog) dismiss();});
 dialog.addEventListener('close', () => { rows.forEach(r=>r.setAttribute('aria-expanded','false')); openedBy?.focus({preventScroll:true}); openedBy=null;});
 rows.forEach(row => {
   row.addEventListener('click', () => {if (!compact()) return; show(row);});
   row.addEventListener('keydown', e => {
     if (!compact()) return;
     if (e.key === 'Enter' || e.key === ' ') {e.preventDefault();show(row);}
   });
 });
 function show(row){
   const source = row.querySelector('.expertise-zoom-image');
   if (!source) return;
   openedBy=row;title.textContent=row.querySelector('h3')?.textContent?.trim()||'Preview';
   image.src=source.currentSrc||source.src;
   image.alt=title.textContent+' visual illustration';
   rows.forEach(r => r.setAttribute('aria-expanded',r===row?'true':'false'));
   if (!dialog.open) dialog.showModal();
 }
 window.addEventListener('resize',()=>{if(!compact())dismiss();},{passive:true});
})();
