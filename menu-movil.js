/* Menú para celular, común a las páginas internas de anteroslegal.cl.
   Se carga con <script src="…/menu-movil.js" defer> y arma un botón (☰) dentro del <nav>
   de la página y un panel a pantalla completa con las secciones del sitio en el idioma de la
   página. En escritorio no cambia nada. */
(function () {
  var s = document.currentScript;
  if (!s) return;
  var raiz = s.src.replace(/menu-movil\.js.*$/, '');
  var lang = (document.documentElement.lang || 'es').slice(0, 2).toLowerCase();
  var T = {
    es: { abrir: 'Abrir menú', cerrar: 'Cerrar menú', menu: 'Menú', cita: 'Agenda tu cita online · $30.000',
          items: ['Inicio', 'La Firma', 'Servicios y precios', 'Trámites en Venezuela', 'Expediente Migratorio', 'Columnas', 'Responsabilidad Social', 'Prensa'] },
    en: { abrir: 'Open menu', cerrar: 'Close menu', menu: 'Menu', cita: 'Book an online appointment · CLP 30,000',
          items: ['Home', 'The Firm', 'Services and prices', 'Procedures in Venezuela', 'Immigration Dossier', 'Columns', 'Social Responsibility', 'Press'] },
    pt: { abrir: 'Abrir menu', cerrar: 'Fechar menu', menu: 'Menu', cita: 'Agende sua consulta online · CLP 30.000',
          items: ['Início', 'A Firma', 'Serviços e preços', 'Trâmites na Venezuela', 'Expediente Migratório', 'Colunas', 'Responsabilidade Social', 'Imprensa'] },
    fr: { abrir: 'Ouvrir le menu', cerrar: 'Fermer le menu', menu: 'Menu', cita: 'Rendez-vous en ligne · 30 000 CLP',
          items: ['Accueil', 'Le cabinet', 'Services et prix', 'Démarches au Venezuela', 'Dossier migratoire', 'Chroniques', 'Responsabilité sociale', 'Presse'] },
    ht: { abrir: 'Louvri meni an', cerrar: 'Fèmen meni an', menu: 'Meni', cita: 'Randevou sou entènèt · 30 000 CLP',
          items: ['Akèy', 'Konpayi an', 'Sèvis ak pri', 'Demach nan Venezyela', 'Dosye imigrasyon', 'Kwonik', 'Responsablite sosyal', 'Laprès'] }
  };
  var t = T[lang] || T.es;
  if (!T[lang]) lang = 'es';
  // Ruta de cada sección y en qué idiomas existe (si no existe, va a la versión en español).
  var R = [['', 'es en pt fr ht'], ['la-firma/', 'es en'], ['servicios/', 'es en pt fr ht'], ['venezuela/', 'es'],
           ['expediente/', 'es en'], ['columnas.html', 'es en'], ['responsabilidad-social/', 'es en pt fr ht'], ['prensa/', 'es en pt fr ht']];
  function url(ruta, langs) {
    var l = (lang !== 'es' && langs.split(' ').indexOf(lang) > -1) ? lang + '/' : '';
    return raiz + l + ruta;
  }

  var nav = null;
  var navs = document.querySelectorAll('nav');
  for (var i = 0; i < navs.length; i++) { if (navs[i].getBoundingClientRect().top < 160) { nav = navs[i]; break; } }

  var css = document.createElement('style');
  css.textContent =
    '.mm-btn{display:none;align-items:center;justify-content:center;flex-direction:column;gap:5px;width:44px;height:44px;flex:0 0 44px;margin-left:.4rem;padding:0 11px;background:none;border:1px solid rgba(10,10,10,.14);border-radius:8px;cursor:pointer;color:inherit}' +
    '.mm-btn span{display:block;width:100%;height:1.5px;background:currentColor}' +
    '.mm-btn.mm-flota{position:fixed;top:10px;right:12px;z-index:1500;background:#fafaf7;color:#0a0a0a}' +
    '.mm-panel{position:fixed;inset:0;z-index:3000;background:#fafaf7;color:#0a0a0a;display:flex;flex-direction:column;overflow-y:auto;font-family:"DM Sans","IBM Plex Sans",system-ui,sans-serif;padding:0 6% calc(1.5rem + env(safe-area-inset-bottom))}' +
    '.mm-panel[hidden]{display:none}' +
    '.mm-top{display:flex;align-items:center;justify-content:space-between;min-height:68px;border-bottom:1px solid #e6e1d6}' +
    '.mm-marca{font-family:"Cormorant Garamond",Georgia,serif;font-size:1.25rem;font-weight:600;color:#0a0a0a;text-decoration:none}' +
    '.mm-cerrar{width:44px;height:44px;border:1px solid #e6e1d6;border-radius:8px;background:none;font-size:1.6rem;line-height:1;cursor:pointer;color:#0a0a0a}' +
    '.mm-lista{list-style:none;margin:.6rem 0 0;padding:0}' +
    '.mm-lista a{display:flex;align-items:center;min-height:52px;border-bottom:1px solid #e6e1d6;color:#0a0a0a;text-decoration:none;font-size:1.05rem}' +
    '.mm-lista a[aria-current]{color:#8a6f2d;font-weight:600}' +
    '.mm-acciones{display:flex;flex-direction:column;gap:.6rem;margin-top:1.4rem}' +
    '.mm-acciones a{display:flex;align-items:center;justify-content:center;text-align:center;min-height:50px;border-radius:999px;text-decoration:none;font-weight:500;font-size:.95rem;padding:0 1rem}' +
    '.mm-cita{background:#b8963e;color:#0a0a0a}.mm-wa{background:#0a0a0a;color:#f5f0e8}' +
    '@media(max-width:900px){.mm-btn{display:inline-flex;order:3}' +
    '.mm{display:flex!important;align-items:center;flex-wrap:nowrap!important;gap:.5rem;min-width:0}' +
    '.mm>:not(.mm-keep){display:none!important}.mm>.lang-mini{margin-left:auto}' +
    '.mm>.mm-marca-pag{margin-right:auto;min-width:0}.mm-padre{flex-wrap:nowrap!important}}';
  document.head.appendChild(css);

  var btn = document.createElement('button');
  btn.type = 'button';
  btn.className = 'mm-btn mm-keep';
  btn.setAttribute('aria-label', t.abrir);
  btn.setAttribute('aria-expanded', 'false');
  btn.setAttribute('aria-controls', 'mm-panel');
  btn.innerHTML = '<span></span><span></span><span></span>';
  var barra = nav;
  if (!barra) {
    // Páginas sin <nav> (landing): el botón va en la barra superior, junto al selector de idioma.
    barra = document.querySelector('.topbar .wrap, header .wrap, header');
    var lm = document.querySelector('body > .lang-mini');
    if (barra && lm) { lm.removeAttribute('style'); barra.appendChild(lm); }
  }
  if (barra) {
    barra.classList.add('mm');
    for (var j = 0; j < barra.children.length; j++) {
      var c = barra.children[j];
      if (c.matches('.lang-mini')) c.classList.add('mm-keep');
      else if (c.matches('.nav-logo,.nav-brand,[class*="logo"],[class*="brand"]') || c.querySelector('img')) c.classList.add('mm-keep', 'mm-marca-pag');
    }
    var padre = barra.parentElement;
    if (padre && padre.querySelector(':scope > [class*="brand"], :scope > [class*="logo"]')) padre.classList.add('mm-padre');
    barra.appendChild(btn);
  } else {
    btn.classList.add('mm-flota');
    document.body.appendChild(btn);
  }

  var aqui = location.pathname.replace(/index\.html$/, '');
  var lis = R.map(function (r, n) {
    var u = url(r[0], r[1]);
    var p = u.replace(/^[a-z]+:\/\/[^/]*/, '').replace(/index\.html$/, '');
    var actual = p === aqui ? ' aria-current="page"' : '';
    return '<li><a href="' + u + '"' + actual + '>' + t.items[n] + '</a></li>';
  }).join('');
  var panel = document.createElement('div');
  panel.className = 'mm-panel';
  panel.id = 'mm-panel';
  panel.hidden = true;
  panel.setAttribute('role', 'dialog');
  panel.setAttribute('aria-modal', 'true');
  panel.setAttribute('aria-label', t.menu);
  panel.innerHTML =
    '<div class="mm-top"><a class="mm-marca" href="' + url('', 'es en pt fr ht') + '">Anteros Legal</a>' +
    '<button type="button" class="mm-cerrar" aria-label="' + t.cerrar + '">×</button></div>' +
    '<ul class="mm-lista">' + lis + '</ul>' +
    '<div class="mm-acciones"><a class="mm-cita" href="https://calendly.com/anteroslegal" target="_blank" rel="noopener">' + t.cita + '</a>' +
    '<a class="mm-wa" href="https://wa.me/56948920125" target="_blank" rel="noopener">WhatsApp +56 9 4892 0125</a></div>';
  document.body.appendChild(panel);

  var cerrarBtn = panel.querySelector('.mm-cerrar');
  function abrir() {
    panel.hidden = false;
    btn.setAttribute('aria-expanded', 'true');
    document.documentElement.style.overflow = 'hidden';
    cerrarBtn.focus();
  }
  function cerrar() {
    if (panel.hidden) return;
    panel.hidden = true;
    btn.setAttribute('aria-expanded', 'false');
    document.documentElement.style.overflow = '';
    btn.focus();
  }
  btn.addEventListener('click', abrir);
  cerrarBtn.addEventListener('click', cerrar);
  panel.addEventListener('click', function (e) { if (e.target.closest('a')) cerrar(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') cerrar(); });
  window.addEventListener('resize', function () { if (window.innerWidth > 900) cerrar(); });
})();
