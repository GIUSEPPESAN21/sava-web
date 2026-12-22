/* SAVA Software · escenas que avanzan solas y animaciones (mejora progresiva).
   Corre dentro de un iframe invisible de Streamlit y actúa sobre la página principal.
   Si el navegador lo bloquea, la página se ve completa y los botones abren WhatsApp igual. */
(function(){
  var W = window.parent, D;
  try { D = W.document; if (!D || !D.body) return; } catch (e) { return; }
  if (D.documentElement.dataset.savaFx) return;
  D.documentElement.dataset.savaFx = '1';
  var reduce = W.matchMedia && W.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var root = D.documentElement;
  root.classList.add('js-on');
  if (!reduce) root.classList.add('js-anim');

  /* ---------- Aparición al bajar ---------- */
  var io = new W.IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); if (en.target.closest('.how')) count(en.target); }
    });
  }, {threshold: 0.08});

  function each(list, fn){ Array.prototype.forEach.call(list, fn); }

  /* ---------- Escenas: chip NFC, inventario, negocios y dudas avanzan solos mientras se ven ----------
     Tocar un botón muestra esa escena un rato y luego siguen; la pausa detiene o reanuda; el cursor o el foco sobre un botón esperan. */
  function show(box, i){
    each(box.querySelectorAll('[data-tab]'), function(b){
      var on = +b.dataset.tab === i; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on));
    });
    each(box.querySelectorAll('[data-panel]'), function(p){
      var on = +p.dataset.panel === i; p.classList.toggle('on', on);
    });
    box.savaI = i; box.dataset.step = i;
  }
  function run(box, extra){
    var go = box.savaSeen && !box.savaWait && !box.classList.contains('held') && !reduce, ms = extra || +box.dataset.auto;
    W.clearTimeout(box.savaNext); box.classList.remove('play');
    if (!go) return;
    box.style.setProperty('--dur', ms + 'ms'); void box.offsetWidth; box.classList.add('play');
    box.savaNext = W.setTimeout(function(){
      show(box, (box.savaI + 1) % box.querySelectorAll('[data-tab]').length); run(box);
    }, ms);
  }
  function hold(box, on){
    var b = box.querySelector('.pause');
    box.classList.toggle('held', on); if (!on) box.savaWait = false;
    if (b) b.setAttribute('aria-label', on ? b.dataset.play : b.dataset.pause);
    run(box);
  }
  var seen = new W.IntersectionObserver(function(entries){
    entries.forEach(function(en){
      var box = en.target.closest('[data-auto]');
      box.savaSeen = en.isIntersecting; run(box);
    });
  }, {threshold: 0.35});
  function film(box){
    if (box.dataset.ready) return;
    box.dataset.ready = '1'; box.savaI = 0; box.dataset.step = 0;
    if (reduce) return;
    var out = box.querySelector('.biz-out,.chat,.stage');
    each(out.querySelectorAll('.btn'), function(b){
      function wait(on){ return function(ev){ if (ev.pointerType === 'touch') return; box.savaWait = on; run(box); }; }
      b.addEventListener('pointerenter', wait(true)); b.addEventListener('pointerleave', wait(false));
      b.addEventListener('focus', function(){ if (b.matches(':focus-visible')) { box.savaWait = true; run(box); } });
      b.addEventListener('blur', wait(false));
    });
    seen.observe(box.querySelector('.biz-grid') || out);
  }

  /* ---------- Hoy / Con SAVA: alterna mientras se ve ---------- */
  function setSwap(sec, on){ sec.classList.toggle('yes', on); sec.querySelector('.switch').setAttribute('aria-checked', String(on)); }
  function swapNext(sec, ms){
    W.clearTimeout(sec.savaT);
    sec.savaT = W.setTimeout(function(){
      var on = !sec.classList.contains('yes'); setSwap(sec, on);
      if (!reduce) swapNext(sec, on ? 5525 : 3825);
    }, ms);
  }
  var swapIo = new W.IntersectionObserver(function(entries){
    entries.forEach(function(en){
      var sec = en.target.closest('.swap');
      if (en.isIntersecting) swapNext(sec, 2210); else { W.clearTimeout(sec.savaT); setSwap(sec, false); }
    });
  }, {threshold: 0.3});

  /* ---------- Las tres cifras cuentan al aparecer ---------- */
  function count(el){
    var b = el.querySelector('b'), n = b ? +b.textContent : 0, t0 = Date.now(); if (!n) return;
    (function step(){
      var k = Math.min(1, (Date.now() - t0) / 1100); b.textContent = Math.round(n * (1 - Math.pow(1 - k, 3)));
      if (k < 1) W.setTimeout(step, 33);
    })();
  }

  /* ---------- Cuenta regresiva hasta el cierre real de la promoción ---------- */
  function tick(){
    each(D.querySelectorAll('.clock'), function(c){
      var s = Math.floor((Date.parse(c.dataset.end) - Date.now()) / 1000);
      c.classList.toggle('go', s >= 0);
      if (!(s >= 0)) return;
      var v = {d: Math.floor(s / 86400), h: Math.floor(s / 3600) % 24, m: Math.floor(s / 60) % 60, s: s % 60};
      each(c.querySelectorAll('[data-u]'), function(b){ var x = v[b.dataset.u]; b.textContent = (x < 10 ? '0' : '') + x; });
    });
  }
  tick(); W.setInterval(tick, 1000);

  D.addEventListener('click', function(ev){
    if (!ev.target.closest) return;
    var b = ev.target.closest('[data-tab],.switch,.pause'); if (!b) return;
    var box = b.closest('[data-tabs]'), sec = b.closest('.swap');
    if (sec) { setSwap(sec, !sec.classList.contains('yes')); W.clearTimeout(sec.savaT); if (!reduce) swapNext(sec, 15000); }
    else if (b.dataset.tab) { show(box, +b.dataset.tab); if (box.classList.contains('held')) return; box.savaWait = false; run(box, 15000); }
    else hold(box, !box.classList.contains('held'));
  });

  function scan(){
    D.querySelectorAll('[data-reveal]:not([data-obs])').forEach(function(el){
      el.dataset.obs = '1'; if (reduce) el.classList.add('in'); else io.observe(el);
    });
    D.querySelectorAll('[data-auto]').forEach(film);
    D.querySelectorAll('.sw-grid:not([data-obs])').forEach(function(el){ el.dataset.obs = '1'; swapIo.observe(el); });
  }
  scan();
  new W.MutationObserver(function(){ scan(); }).observe(D.body, {childList: true, subtree: true});

  /* ---------- Menú del celular: se cierra al elegir ---------- */
  D.addEventListener('click', function(ev){
    var m = D.querySelector('.menu[open]');
    if (m && (!m.contains(ev.target) || ev.target.closest('.menu-box a'))) m.removeAttribute('open');
  });

  /* ---------- Barra superior y botón flotante (se esconde en la portada y en contacto) ---------- */
  function onScroll(){
    var hero = D.querySelector('.hero'), cta = D.querySelector('.cta-sec'), nav = D.querySelector('.nav');
    if (hero) {
      var b = hero.getBoundingClientRect();
      if (nav) nav.classList.toggle('scrolled', b.top < -20);
      root.classList.toggle('past-hero', b.top < -420);
    }
    if (cta) { var r = cta.getBoundingClientRect(); root.classList.toggle('at-cta', r.top < W.innerHeight * .8); }
  }
  D.addEventListener('scroll', onScroll, {capture: true, passive: true});
  onScroll();

  /* ---------- Ocultar el perfil del creador que pone Streamlit Community Cloud ----------
     Ese recuadro (avatar y enlace a share.streamlit.io/user/...) está en la página que envuelve
     a la app, no en la app. Como comparten dominio, se puede ocultar desde aquí.
     Si Streamlit cambia su página o lo bloquea, no pasa nada: solo vuelve a verse. */
  (function hideCreatorBadge(){
    var top;
    try { top = W.top; if (!top || top === W) return; var td = top.document; if (!td || !td.head) return; } catch (e) { return; }
    var td = top.document;
    var SEL = '[class*="profileContainer"],[class*="profilePreview"],[class*="viewerBadge"],' +
              '[data-testid*="appCreator"],[data-testid*="profile"],a[href*="share.streamlit.io/user/"],' +
              'a[href*="streamlit.io/cloud"],a[href*="share.streamlit.io/?utm"]';
    if (!td.getElementById('sava-hide-badge')) {
      var st = td.createElement('style'); st.id = 'sava-hide-badge';
      st.textContent = SEL + '{display:none!important;visibility:hidden!important;}';
      td.head.appendChild(st);
    }
    function sweep(){
      try {
        td.querySelectorAll('a[href*="share.streamlit.io/user/"]').forEach(function(a){
          var box = a; for (var i = 0; i < 3 && box.parentElement && box.parentElement !== td.body; i++) {
            var r = box.parentElement.getBoundingClientRect();
            if (r.width > 420 || r.height > 160) break;   /* no subir a contenedores grandes */
            box = box.parentElement;
          }
          box.style.setProperty('display', 'none', 'important');
        });
      } catch (e) {}
    }
    sweep();
    try { new top.MutationObserver(sweep).observe(td.body, {childList: true, subtree: true}); } catch (e) {}
  })();

  /* ---------- Seguridad: si algo queda oculto, mostrarlo ---------- */
  W.setTimeout(function(){
    D.querySelectorAll('[data-reveal]').forEach(function(el){
      var r = el.getBoundingClientRect();
      if (r.top < W.innerHeight) el.classList.add('in');
    });
  }, 3500);
})();
