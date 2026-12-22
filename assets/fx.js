/* SAVA Software · animaciones y mensaje de WhatsApp (mejora progresiva).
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
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    });
  }, {threshold: 0.08});

  function each(list, fn){ Array.prototype.forEach.call(list, fn); }

  /* ---------- Botones que cambian un panel (negocio, productos, planes y dudas) ---------- */
  function openTab(btn){
    var box = btn.closest('[data-tabs]'), i = btn.dataset.tab;
    each(box.querySelectorAll('[data-tab]'), function(b){
      var on = b === btn; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on));
    });
    each(box.querySelectorAll('[data-panel]'), function(p){ p.classList.toggle('on', p.dataset.panel === i); });
    if (box.dataset.tabs === 'biz') { var q = D.querySelector('[data-quiz]'); if (q && q.savaBiz) q.savaBiz(+i); }
  }

  /* ---------- Vende algo: baja el inventario y sale el aviso ---------- */
  function sell(btn){
    var li = btn.closest('li'), box = btn.closest('[data-sell]'), em = li.querySelector('em'), d = li.dataset;
    var n = Math.max(0, +em.textContent - 1), T = JSON.parse(box.dataset.sell);
    em.textContent = n; em.classList.remove('pop'); void em.offsetWidth; em.classList.add('pop');
    li.querySelector('i').style.setProperty('--w', (100 * n / +d.n) + '%');
    btn.disabled = n === 0;
    if (n > +d.min) return;
    li.classList.add('low');
    var al = box.querySelector('.alert');
    al.querySelector('b').textContent = T.alert.replace('{n}', n).replace('{p}', d.p);
    al.querySelector('span').textContent = T.alert_sub.replace('{o}', d.o);
    al.classList.remove('hot'); void al.offsetWidth; al.classList.add('hot');
  }

  /* ---------- Arma tu mensaje: una pregunta a la vez; las respuestas escriben el WhatsApp ---------- */
  function quiz(box){
    if (box.dataset.ready) return;
    var C; try { C = JSON.parse(box.dataset.quiz); } catch (e) { return; }
    box.dataset.ready = '1';
    var pick = {}, cur = 0, bubble = box.querySelector('.bubble'), send = box.querySelector('.quiz-send');
    var steps = box.querySelectorAll('.q'), back = box.querySelector('.q-back'), last = steps.length - 1;
    function render(){
      var parts = [C.hello];
      if (pick.biz) parts.push(C.p_biz.replace('{biz}', pick.biz).replace('{city}', pick.city ? C.p_biz_city.replace('{city}', pick.city) : ''));
      else if (pick.city) parts.push(C.p_city.replace('{city}', pick.city));
      if (pick.need) parts.push(C.p_need.replace('{need}', pick.need));
      if (pick.day) parts.push(C.p_day.replace('{day}', pick.day));
      var msg = parts.join(' ');
      bubble.textContent = msg;
      send.href = 'https://wa.me/' + C.wa + '?text=' + encodeURIComponent(msg);
      each(steps, function(s, i){ s.classList.toggle('cur', i === cur); });
      box.style.setProperty('--p', Math.max(.04, cur / last));
      back.classList.toggle('show', cur > 0);
      box.classList.toggle('full', cur === last);
    }
    function set(btn){
      pick[btn.dataset.k] = btn.dataset.v;
      each(btn.parentNode.children, function(o){ o.setAttribute('aria-pressed', String(o === btn)); });
    }
    box.savaBiz = function(i){ set(steps[0].querySelectorAll('.opt')[i]); if (cur === 0) cur = 1; render(); };
    box.addEventListener('click', function(ev){
      var b = ev.target.closest('.opt');
      if (b) {
        set(b); cur = Math.min(last, cur + 1); render();
        if (ev.detail === 0) { var next = steps[cur].querySelector('.opt') || send; next.focus(); }  /* con teclado, el foco sigue */
      } else if (ev.target.closest('.q-back')) { cur = Math.max(0, cur - 1); render(); }
    });
    render();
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
    var b = ev.target.closest('[data-tab],.sell-b,.switch,.v-tag,.v-copy'); if (!b) return;
    if (b.dataset.tab) openTab(b);
    else if (b.matches('.sell-b')) sell(b);
    else if (b.matches('.switch')) b.setAttribute('aria-checked', String(b.closest('.swap').classList.toggle('yes')));
    else if (b.matches('.v-tag')) b.closest('.v-nfc').classList.toggle('open');
    else { b.textContent = b.dataset.done; b.classList.add('ok'); }
  });

  function scan(){
    D.querySelectorAll('[data-reveal]:not([data-obs])').forEach(function(el){
      el.dataset.obs = '1'; if (reduce) el.classList.add('in'); else io.observe(el);
    });
    D.querySelectorAll('[data-quiz]').forEach(quiz);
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
