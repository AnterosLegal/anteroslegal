# -*- coding: utf-8 -*-
"""Genera las portadas traducidas (en/, pt/, fr/, ht/) de anteroslegal.cl.

Toma el CSS y la analítica de index.html (la portada en español) para que
todas las versiones se vean igual, y los textos de tools/i18n_content.py.

Uso, desde la raíz del repo:  python3 tools/build_i18n.py
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from i18n_content import LANGS, NAMES, SHORT, LOCALE, T

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
CSS = re.search(r'<style>.*?</style>', src, flags=re.S).group(0)
ANALYTICS = src[src.index('<!-- Google tag (gtag.js) -->'):src.index('<!-- End Meta Pixel Code -->') + len('<!-- End Meta Pixel Code -->')]
WA_SVG = re.search(r'<a href="https://wa.me/56948920125" class="nav-wa"[^>]*>(<svg.*?</svg>)', src, flags=re.S).group(1)
FLOAT = re.search(r'<!-- WhatsApp Float -->.*?</a>', src, flags=re.S).group(0)

WA = 'https://wa.me/56948920125'
CAL = 'https://calendly.com/anteroslegal'
SV_LINKS = ['servicios/#tab-personas', 'servicios/#tab-personas', 'servicios/#denuncia-demora',
            'servicios/#tab-personas', 'servicios/#tab-venezuela', 'servicios/#tab-empresas']
PRESS = ['La Prensa Austral', 'Radio Polar', 'ITV Patagonia', 'Urgente.cl', 'Ovejero Noticias']


def url(l):
    return 'https://anteroslegal.cl/' + ('' if l == 'es' else l + '/')


def page(l):
    legal = ('<a href="privacidad/">{0}</a>\n      <a href="terminos/">{1}</a>' if l == 'en' else
             '<a href="../privacidad/" hreflang="es">{0}</a>\n      <a href="../terminos/" hreflang="es">{1}</a>'
             ).format(T[l]['privacy'], T[l]['terms'])
    t = T[l]
    alts = ''.join(f'<link rel="alternate" hreflang="{x}" href="{url(x)}">\n' for x in ['es'] + LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="https://anteroslegal.cl/">\n'
    switch = '\n'.join(
        f'      <a href="{"../" if x == "es" else "../" + x + "/"}" hreflang="{x}" lang="{x}"'
        + (' aria-current="page"' if x == l else '') + f'>{SHORT[x]}</a>'
        for x in ['es'] + LANGS)
    footer_langs = ' · '.join(
        f'<a href="{"../" if x == "es" else "../" + x + "/"}" lang="{x}">{NAMES[x]}</a>' for x in ['es'] + LANGS)
    stats = '\n'.join(f'      <div>\n        <div class="stat-num">{n}</div>\n        <div class="stat-label">{lab}</div>\n      </div>'
                      for n, lab in t['stats'])
    trust = '\n'.join(f'    <span class="trust-item">{x}</span>' for x in t['trust'])
    testis = '\n'.join(f'''    <div class="testimonio-card">
      <div class="testimonio-quote">"</div>
      <p class="testimonio-text">{q}</p>
      <div class="testimonio-author">
        <div>
          <div class="testimonio-name">{n}</div>
          <div class="testimonio-role">{r}</div>
        </div>
      </div>
    </div>''' for q, n, r in t['t'])
    press = '\n'.join(f'    <a href="prensa/">{p}</a>' for p in PRESS)
    about = '\n'.join(f'      <p>{p}</p>' for p in t['about_p'])
    cards = '\n'.join(f'''    <a class="servicio-card sv-card-link" href="{SV_LINKS[i]}">
      <div class="servicio-num">{i + 1:02d}</div>
      <h3>{h}</h3>
      <p>{d}</p>
      <span class="btn-contratar">{t["s_more"]}</span>
    </a>''' for i, (h, d) in enumerate(t['s']))
    faq = '\n'.join(f'    <details class="faq-item"><summary>{q}</summary><p>{a}</p></details>' for q, a in t['f'])

    return f'''<!DOCTYPE html>
<html lang="{l}">
<head>
{ANALYTICS}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t["title"]}</title>
<meta name="description" content="{t["description"]}">
<meta name="author" content="José Manuel Simons Domínguez">
<meta name="robots" content="index, follow, max-snippet:-1">
<link rel="canonical" href="{url(l)}">
{alts}<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["description"]}">
<meta property="og:url" content="{url(l)}">
<meta property="og:image" content="https://anteroslegal.cl/images/logo.jpg">
<meta property="og:locale" content="{LOCALE[l]}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
<!-- Generado por tools/build_i18n.py: editar tools/i18n_content.py, no este archivo -->
{CSS}
<style>
  .lang-note {{ margin-top: 1.6rem; font-size: 0.85rem; line-height: 1.6; color: #bdb6a8; max-width: 460px; }}
  .t-note {{ margin-top: 1.4rem; font-size: 0.8rem; color: var(--gris); }}
</style>
</head>
<body>

<nav id="navbar">
  <a href="./" class="nav-logo">
    <img src="../images/logonegro.jpg" alt="Anteros Legal" onerror="this.style.display='none'">
    <span class="nav-logo-text">Anteros Legal</span>
  </a>
  <ul class="nav-links">
    <li><a href="#firma">{t["nav_firm"]}</a></li>
    <li><a href="servicios/">{t["nav_services"]}</a></li>
    <li><a href="responsabilidad-social/">{t["nav_rs"]}</a></li>
    <li><a href="prensa/">{t["nav_press"]}</a></li>
    <li class="nav-wa-li"><a href="{WA}" class="nav-wa" target="_blank" rel="noopener">{WA_SVG}+56 9 4892 0125</a></li>
    <li><a href="#contacto" class="nav-cta">{t["nav_cta"]}</a></li>
  </ul>
  <button class="nav-mobile-btn" onclick="toggleMenu()" aria-label="{t["menu"]}">
    <span></span><span></span><span></span>
  </button>
</nav>

<section class="hero">
  <div class="hero-content">
    <div class="hero-eyebrow animate">{t["eyebrow"]}</div>
    <h1 class="animate delay-1">{t["h1"]}</h1>
    <p class="hero-desc animate delay-2">{t["hero"]}</p>
    <div class="hero-actions animate delay-3">
      <a href="{WA}" class="btn-primary" target="_blank" rel="noopener">{t["btn_talk"]}</a>
      <a href="#servicios" class="btn-secondary">{t["btn_services"]}</a>
    </div>
    <div class="lang-switch" role="navigation" aria-label="Language">
{switch}
    </div>
    <div class="hero-stats animate delay-3">
{stats}
    </div>
  </div>
  <div class="hero-image">
    <img src="../images/logo.jpg" alt="Anteros Legal">
    <div class="hero-image-overlay"></div>
    <div class="hero-badge">
      <div class="hero-badge-top">{t["badge_top"]}</div>
      <div class="hero-badge-main">{t["eyebrow"]}</div>
    </div>
  </div>
</section>

<div class="trust-bar">
  <span class="trust-bar-label">{t["trust_label"]}</span>
  <div class="trust-items">
{trust}
  </div>
</div>

<section id="testimonios">
  <div class="section-label">{t["t_label"]}</div>
  <h2>{t["t_h2"]}</h2>
  <div class="testimonios-grid">
{testis}
    <div class="case-study">
      <div>
        <div class="case-label">{t["case_label"]}</div>
        <h3>{t["case_h3"]}</h3>
        <p>{t["case_p"]}</p>
      </div>
      <div class="case-divider"></div>
      <div class="case-result">
        <div class="case-result-num">{t["case_num"]}</div>
        <div class="case-result-label">{t["case_unit"]}</div>
      </div>
    </div>
  </div>
  <p class="t-note">{t["t_note"]}</p>
</section>

<section class="press-band" aria-label="{t["press_label"]}">
  <div class="press-band-label">{t["press_label"]}</div>
  <div class="press-band-items">
{press}
  </div>
</section>

<section class="firma-section" id="firma">
  <div class="firma-grid">
    <div class="firma-image-wrap">
      <div class="firma-image-accent"></div>
      <img src="../images/sesion.jpg" alt="José Manuel Simons, Anteros Legal">
      <div class="firma-years">
        <div class="firma-years-num">13</div>
        <div class="firma-years-label">{t["stats"][0][1]}</div>
      </div>
    </div>
    <div class="firma-content">
      <div class="section-label">{t["about_label"]} · José Manuel Simons</div>
      <h2>{t["about_h2"]}</h2>
{about}
    </div>
  </div>
</section>

<section id="servicios">
  <div class="sv-intro">
    <div class="section-label">{t["s_label"]}</div>
    <h2>{t["s_h2"]}</h2>
    <p>{t["s_intro"]}</p>
    <div class="sv-consulta">
      <div><span class="sv-consulta-label">{t["s_consult"]}</span><span class="sv-consulta-precio">$60.000 <small>CLP</small></span></div>
      <a href="{CAL}" target="_blank" rel="noopener" class="btn-primary">{t["s_book"]}</a>
    </div>
  </div>
  <div class="sv-grid">
{cards}
  </div>
  <p class="sv-mas"><a href="servicios/" class="btn-secondary">{t["s_all"]}</a></p>
</section>

<section class="faq-section" id="preguntas">
  <div class="section-label">{t["f_label"]}</div>
  <h2>{t["f_h2"]}</h2>
  <div class="faq-lista">
{faq}
  </div>
</section>

<section id="contacto">
  <div class="section-label" style="color:var(--dorado)">{t["c_label"]}</div>
  <div class="contacto-grid">
    <div class="contacto-info">
      <h2 style="color:var(--marfil)">{t["c_h2"]}</h2>
      <p class="lang-note">{t["lang_note"]}</p>
    </div>
    <div class="contacto-metodos">
      <a href="{WA}" class="contacto-metodo" target="_blank" rel="noopener">
        <div class="contacto-metodo-icon">💬</div>
        <div class="contacto-metodo-text">
          <div class="contacto-metodo-label">{t["c_wa"]}</div>
          <div class="contacto-metodo-val">{t["c_wa_val"]}</div>
        </div>
      </a>
      <a href="{CAL}" class="contacto-metodo" target="_blank" rel="noopener">
        <div class="contacto-metodo-icon">📅</div>
        <div class="contacto-metodo-text">
          <div class="contacto-metodo-label">{t["c_cal"]}</div>
          <div class="contacto-metodo-val">{t["c_cal_val"]}</div>
        </div>
      </a>
      <a href="mailto:anteros.spa@gmail.com" class="contacto-metodo">
        <div class="contacto-metodo-icon">✉️</div>
        <div class="contacto-metodo-text">
          <div class="contacto-metodo-label">{t["c_mail"]}</div>
          <div class="contacto-metodo-val">anteros.spa@gmail.com</div>
        </div>
      </a>
      <div class="contacto-metodo">
        <div class="contacto-metodo-icon">📍</div>
        <div class="contacto-metodo-text">
          <div class="contacto-metodo-label">{t["c_office"]}</div>
          <div class="contacto-metodo-val">{t["c_office_val"]}</div>
        </div>
      </div>
    </div>
  </div>
</section>

<footer>
  <div class="footer-grid">
    <div class="footer-brand">
      <a href="./" style="display:inline-block;"><img src="../images/logo.jpg" alt="Anteros Legal"></a>
      <p>{t["footer_tag"]}</p>
    </div>
    <div class="footer-col">
      <h4>Anteros Legal</h4>
      <a href="#firma">{t["nav_firm"]}</a>
      <a href="servicios/">{t["nav_services"]}</a>
      <a href="responsabilidad-social/">{t["nav_rs"]}</a>
      <a href="prensa/">{t["nav_press"]}</a>
      <a href="#contacto">{t["c_label"]}</a>
    </div>
    <div class="footer-col">
      <h4>{t["c_label"]}</h4>
      <a href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
      <a href="{CAL}" target="_blank" rel="noopener">Calendly</a>
      <a href="mailto:anteros.spa@gmail.com">anteros.spa@gmail.com</a>
    </div>
  </div>
  <div class="footer-bottom">
    <span>© 2026 Anteros Legal. {t["rights"]}</span>
    <span class="footer-langs">{footer_langs}</span>
    <div class="footer-legal">
      {legal}
    </div>
  </div>
</footer>

{FLOAT}

<script>
  window.addEventListener('scroll', () => {{
    document.getElementById('navbar').classList.toggle('scrolled', window.scrollY > 50);
  }});
  function toggleMenu() {{
    const links = document.querySelector('.nav-links');
    links.style.display = links.style.display === 'flex' ? 'none' : 'flex';
    if (links.style.display === 'flex') {{
      links.style.cssText = 'display:flex;flex-direction:column;position:fixed;top:72px;left:0;right:0;background:var(--blanco);padding:2rem;gap:1.5rem;border-bottom:1px solid var(--gris-claro);z-index:99;';
    }}
  }}
  const observer = new IntersectionObserver((entries) => {{
    entries.forEach(e => {{ if (e.isIntersecting) e.target.classList.add('in'); }});
  }}, {{ threshold: 0.1 }});
  document.querySelectorAll('.animate').forEach(el => observer.observe(el));
</script>
</body>
</html>
'''


for l in LANGS:
    os.makedirs(os.path.join(ROOT, l), exist_ok=True)
    with open(os.path.join(ROOT, l, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page(l))
    print('ok', l)
