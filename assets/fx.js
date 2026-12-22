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

  /* ---------- Arma tu mensaje: las respuestas escriben el texto de WhatsApp ---------- */
  function quiz(box){
    if (box.dataset.ready) return;
    var C; try { C = JSON.parse(box.dataset.quiz); } catch (e) { return; }
    box.dataset.ready = '1';
    var pick = {}, bubble = box.querySelector('.bubble'), send = box.querySelector('.quiz-send');
    function render(){
      var parts = [C.hello];
      if (pick.biz) parts.push(C.p_biz.replace('{biz}', pick.biz).replace('{city}', pick.city ? C.p_biz_city.replace('{city}', pick.city) : ''));
      else if (pick.city) parts.push(C.p_city.replace('{city}', pick.city));
      if (pick.need) parts.push(C.p_need.replace('{need}', pick.need));
      if (pick.day) parts.push(C.p_day.replace('{day}', pick.day));
      var msg = parts.join(' ');
      bubble.textContent = msg;
      send.href = 'https://wa.me/' + C.wa + '?text=' + encodeURIComponent(msg);
    }
    box.addEventListener('click', function(ev){
      var b = ev.target.closest('.opt'); if (!b) return;
      var k = b.dataset.k, on = pick[k] === b.dataset.v;
      if (on) delete pick[k]; else pick[k] = b.dataset.v;
      box.querySelectorAll('.opt[data-k="' + k + '"]').forEach(function(o){
        o.setAttribute('aria-pressed', String(!on && o === b));
      });
      render();
    });
    render();
  }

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
