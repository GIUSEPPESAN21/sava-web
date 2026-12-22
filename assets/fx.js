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

  /* ---------- Escenas: negocios, productos y dudas avanzan solos mientras se ven ----------
     Tocar un botón deja esa escena quieta; la pausa detiene o reanuda; el cursor encima o el foco esperan. */
  function setText(el, t){ if (el) el.textContent = t; }
  function kick(el, cls){ el.classList.remove(cls); void el.offsetWidth; el.classList.add(cls); }

  function later(box, fn, ms){ if (reduce) fn(); else box.savaT.push(W.setTimeout(fn, ms)); }
  function clear(box){ (box.savaT || []).forEach(function(t){ W.clearTimeout(t); }); box.savaT = []; }

  /* Un día de ventas: baja el inventario y sale el aviso */
  function sellOne(box, li, T){
    var em = li.querySelector('em'), d = li.dataset, n = Math.max(0, +em.textContent - 1), al = box.querySelector('.alert');
    em.textContent = n; kick(em, 'pop'); kick(li.querySelector('.sell-b'), 'press');
    li.querySelector('i').style.setProperty('--w', (100 * n / +d.n) + '%');
    if (n > +d.min) return;
    li.classList.add('low');
    setText(al.querySelector('b'), T.alert.replace('{n}', n).replace('{p}', d.p));
    setText(al.querySelector('span'), T.alert_sub.replace('{o}', d.o));
    kick(al, 'hot');
  }
  function scene(box, p){
    var s = p.querySelector('[data-sell]'), nfc = p.querySelector('.v-nfc');
    if (s) {
      var T = JSON.parse(s.dataset.sell), rows = s.querySelectorAll('li'), al = s.querySelector('.alert');
      each(rows, function(li){ setText(li.querySelector('em'), li.dataset.n); li.classList.remove('low'); li.querySelector('i').style.setProperty('--w', '100%'); });
      al.classList.remove('hot'); setText(al.querySelector('b'), T.ok); setText(al.querySelector('span'), T.ok_sub);
      [0, 2, 0, 1, 0, 0].forEach(function(r, k){ later(box, function(){ sellOne(s, rows[r], T); }, 900 + k * 620); });
    }
    if (nfc) {
      var tag = nfc.querySelector('.v-tag'), copy = nfc.querySelector('.v-copy');
      nfc.classList.remove('open'); copy.classList.remove('ok'); setText(copy, copy.dataset.copy);
      later(box, function(){ kick(tag, 'press'); nfc.classList.add('open'); }, 1100);
      later(box, function(){ setText(copy, copy.dataset.done); copy.classList.add('ok'); }, 3200);
    }
  }
  function show(box, i){
    clear(box);
    each(box.querySelectorAll('[data-tab]'), function(b){
      var on = +b.dataset.tab === i; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on));
    });
    each(box.querySelectorAll('[data-panel]'), function(p){
      var on = +p.dataset.panel === i; p.classList.toggle('on', on); if (on) scene(box, p);
    });
    box.savaI = i;
  }
  function run(box, again){
    var go = box.savaSeen && !box.savaWait && !box.classList.contains('held') && !reduce;
    W.clearTimeout(box.savaNext); box.classList.remove('play');
    if (!go) return;
    if (again) show(box, box.savaI);
    void box.offsetWidth; box.classList.add('play');
    box.savaNext = W.setTimeout(function(){
      show(box, (box.savaI + 1) % box.querySelectorAll('[data-tab]').length); run(box);
    }, +box.dataset.auto);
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
      box.savaSeen = en.isIntersecting; run(box, en.isIntersecting);
    });
  }, {threshold: 0.35});
  function film(box){
    if (box.dataset.ready) return;
    box.dataset.ready = '1'; box.savaI = 0; box.savaT = [];
    box.style.setProperty('--dur', box.dataset.auto + 'ms');
    if (reduce) { each(box.querySelectorAll('[data-panel]'), function(p){ scene(box, p); }); return; }
    function wait(on){ return function(ev){ if (ev.pointerType === 'touch') return; box.savaWait = on; run(box); }; }
    var out = box.querySelector('.biz-out,.stage,.chat');
    out.addEventListener('pointerenter', wait(true)); out.addEventListener('pointerleave', wait(false));
    out.addEventListener('focusin', function(ev){ if (ev.target.matches('a:focus-visible')) { box.savaWait = true; run(box); } });
    out.addEventListener('focusout', wait(false));
    seen.observe(out.matches('.biz-out') ? box.querySelector('.biz-grid') : out);
  }

  /* ---------- Hoy / Con SAVA: cambia sola al llegar y se reinicia al salir ---------- */
  function setSwap(sec, on){ sec.classList.toggle('yes', on); sec.querySelector('.switch').setAttribute('aria-checked', String(on)); }
  var swapIo = new W.IntersectionObserver(function(entries){
    entries.forEach(function(en){
      var sec = en.target.closest('.swap'); W.clearTimeout(sec.savaT);
      if (en.isIntersecting) sec.savaT = W.setTimeout(function(){ setSwap(sec, true); }, 1500); else setSwap(sec, false);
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
    if (sec) { W.clearTimeout(sec.savaT); setSwap(sec, !sec.classList.contains('yes')); }
    else if (b.dataset.tab) { hold(box, true); show(box, +b.dataset.tab); }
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
