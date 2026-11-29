
(function(){
  const toggle=document.querySelector('.menu-toggle');
  const menu=document.getElementById('primary-menu');
  if(toggle && menu){
    toggle.addEventListener('click', ()=>{
      const open=menu.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true':'false');
    });
    menu.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{
      menu.classList.remove('open');
      toggle.setAttribute('aria-expanded','false');
      toggle.setAttribute('aria-label','Open navigation');
    }));
  }


  // Accessibility enhancements: dismiss menus predictably without altering navigation routes.
  if(toggle && menu){
    const closeMenu=(returnFocus=false)=>{
      if(!menu.classList.contains('open'))return;
      menu.classList.remove('open');
      toggle.setAttribute('aria-expanded','false');
      toggle.setAttribute('aria-label','Open navigation');
      if(returnFocus)toggle.focus();
    };
    toggle.addEventListener('click',()=>{
      toggle.setAttribute('aria-label',menu.classList.contains('open')?'Close navigation':'Open navigation');
    });
    document.addEventListener('keydown',event=>{
      if(event.key==='Escape' && menu.classList.contains('open')){
        event.preventDefault();closeMenu(true);
      }
    });
    document.addEventListener('pointerdown',event=>{
      if(menu.classList.contains('open')&&!menu.contains(event.target)&&!toggle.contains(event.target))closeMenu();
    });
    menu.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>closeMenu()));
    const desktop=window.matchMedia('(min-width:761px)');
    desktop.addEventListener?.('change',event=>{if(event.matches)closeMenu()});
  }

  const reveals=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    const observer=new IntersectionObserver((entries)=>{
      entries.forEach(entry=>{
        if(entry.isIntersecting){
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    },{threshold:.12});
    reveals.forEach(el=>observer.observe(el));
  }else{
    reveals.forEach(el=>el.classList.add('is-visible'));
  }
})();
