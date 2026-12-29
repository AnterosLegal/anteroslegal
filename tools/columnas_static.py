# -*- coding: utf-8 -*-
"""Genera una página propia por columna: columnas/<slug>/ y en/columnas/<slug>/.

  python3 tools/columnas_static.py

Lee el arreglo `columns` de columnas.html y de en/columnas.html (ya traducido
por i18n_pages.py), copia sus estilos, barra superior, CTA y pie, y escribe una
página estática por columna, con título, descripción, canonical, hreflang,
Open Graph y JSON-LD propios. Correr después de `i18n_pages.py build columnas`.
"""
import html, json, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://anteroslegal.cl/'

# Fecha de publicación de cada columna (la de su primer commit).
DATES = {
    'derechos-lgbtiq-venezuela-2026': '2026-12-20',
    'trabajador-extranjero-despido-renuncia': '2026-12-18',
    'protecciones-migratorias-en-cifras': '2026-12-11',
    'regularizacion-derecho-o-privilegio': '2026-11-26',
    'paradoja-del-migrante': '2026-11-26',
    'ninez-migrante-haitiana': '2026-11-26',
    '2048-no-llega-en-2048': '2026-11-26',
    'salvoconducto-salir-de-chile': '2026-11-26',
    'doble-maternidad-paternidad-venezuela': '2026-11-26',
    'esperar-en-una-fila-ilegal': '2026-12-03',
    'consulado-movil-venezuela-chile': '2026-12-06',
    'tramite-sermig-mas-de-seis-meses': '2026-12-06',
    'cedula-vencida-residencia-en-tramite': '2026-12-06',
    'residencia-definitiva-cuando-postular': '2026-12-06',
    'nacionalizacion-chile-requisitos': '2026-12-06',
    'perder-residencia-estampado-ratificacion': '2026-12-06',
}
DEFAULT_DATE = '2026-12-06'

LANGS = {
    'es': dict(src='columnas.html', base='columnas/', locale='es_CL', inlang='es-CL',
               role='Fundador de Anteros Legal', sub='Consultora Boutique · Migración & Empresas',
               share='Compartir esta columna', copy='🔗 Copiar enlace', copied='✓ Enlace copiado',
               back='Todas las columnas', more='Otras columnas', read='Leer', home='Inicio',
               cols='Columnas', toast='Enlace copiado al portapapeles'),
    'en': dict(src='en/columnas.html', base='en/columnas/', locale='en_US', inlang='en',
               role='Founder of Anteros Legal', sub='Boutique Consultancy · Migration & Business',
               share='Share this column', copy='🔗 Copy link', copied='✓ Link copied',
               back='All columns', more='More columns', read='Read', home='Home',
               cols='Columns', toast='Link copied to clipboard'),
}


# Última actualización, si difiere de la publicación.
MODIFIED = {
    'consulado-movil-venezuela-chile': '2026-12-20',
}


def columns_from(page):
    t = open(os.path.join(ROOT, page), encoding='utf-8').read()
    i = t.index('const columns = [')
    j = t.index('\n];', i) + 3
    js = t[i:j] + '\nprocess.stdout.write(JSON.stringify(columns));'
    out = subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout
    return t, json.loads(out)


def between(t, a, b):
    i = t.index(a)
    return t[i:t.index(b, i) + len(b)]


def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s)).strip()


def prefix_rel(fragment, pre):
    """Antepone `pre` a los href/src relativos de un fragmento copiado."""
    def fix(m):
        attr, q, url = m.group(1), m.group(2), m.group(3)
        if re.match(r'^(https?:|mailto:|tel:|#|/|data:)', url):
            return m.group(0)
        if url in ('', './'):
            url = ''
        return f'{attr}={q}{pre}{url}{q}'
    return re.sub(r'\b(href|src)=(["\'])([^"\']*)\2', fix, fragment)


def body_links(body, depth_pre):
    """Los enlaces internos #slug apuntan a la página propia de esa columna, y los
    relativos a otras páginas del sitio (como los que deja i18n_pages en /en/) se
    corrigen para la profundidad de la página propia."""
    body = prefix_rel(body, depth_pre)
    return re.sub(r'href="#([a-z0-9-]+)"', lambda m: f'href="../{m.group(1)}/"', body)


def build(lang, cols_by_lang):
    L = LANGS[lang]
    t, cols = cols_by_lang[lang]
    pre = '../../'                          # columnas/<slug>/ → raíz del idioma
    style = between(t, '<style>', '</style>')
    style = re.sub(r'\.article-head h2(?=[\s{,:])', '.article-head h1,.article-head h2', style)
    head_i18n = re.search(r'<!-- i18n:head -->.*?<!-- /i18n:head -->', t, re.S).group(0)
    lang_css = re.search(r'<style>\.lang-mini.*?</style>', head_i18n, re.S).group(0)
    fonts = between(t, '<link rel="preconnect" href="https://fonts.googleapis.com">', 'display=swap" rel="stylesheet">') \
        if 'display=swap" rel="stylesheet">' in t else ''
    topbar = between(t, '<div class="topbar">', '</nav>\n</div>')
    topbar = re.sub(r'<!-- i18n:switch -->.*?<!-- /i18n:switch -->', '%%SWITCH%%', topbar, flags=re.S)
    topbar = topbar.replace('<a href="#" class="active">', f'<a href="{pre}columnas.html" class="active">')
    topbar = prefix_rel(topbar, pre).replace(f'href="{pre}{pre}', f'href="{pre}')
    cta = between(t, '<section class="cta">', '</section>')
    # Línea de cierre comercial de cada columna (se edita en columnas.html).
    cierre = between(t, '<p class="cierre">', '</p>')
    footer = prefix_rel(between(t, '<footer>', '</footer>'), pre)
    romans = ['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII','XIII','XIV','XV','XVI','XVII','XVIII','XIX','XX']
    written = []
    for idx, c in enumerate(cols):
        slug = c['slug']
        url = SITE + L['base'] + slug + '/'
        url_es = SITE + 'columnas/' + slug + '/'
        url_en = SITE + 'en/columnas/' + slug + '/'
        date = DATES.get(slug, DEFAULT_DATE)
        desc = strip_tags(c.get('seoDesc') or c['dek'])
        title = strip_tags(c['title'])
        # seoTitle: título para buscadores (pestaña y Open Graph) si el titular es largo.
        head_title = strip_tags(c['seoTitle']) if c.get('seoTitle') else f'{title} · Anteros Legal'
        og_title = strip_tags(c.get('seoTitle') or c['title'])
        modified = MODIFIED.get(slug, date)
        switch = ('<div class="lang-mini" role="navigation" aria-label="Idioma / Language">'
                  f'<a href="{"./" if lang == "es" else "../../../columnas/" + slug + "/"}" hreflang="es" lang="es"'
                  f'{" aria-current=\"page\"" if lang == "es" else ""}>ES</a>'
                  f'<a href="{"../../en/columnas/" + slug + "/" if lang == "es" else "./"}" hreflang="en" lang="en"'
                  f'{" aria-current=\"page\"" if lang == "en" else ""}>EN</a></div>')
        ld = {
            '@context': 'https://schema.org',
            '@graph': [
                {'@type': 'Article', 'headline': title, 'description': desc, 'url': url,
                 'mainEntityOfPage': url, 'datePublished': date, 'dateModified': modified,
                 'inLanguage': L['inlang'], 'image': SITE + 'images/logo.jpg',
                 'author': {'@type': 'Person', 'name': 'José Manuel Simons Domínguez',
                            'url': SITE + 'la-firma/'},
                 'publisher': {'@type': 'LegalService', 'name': 'Anteros Legal', 'url': SITE,
                               'telephone': '+56948920125',
                               'logo': {'@type': 'ImageObject', 'url': SITE + 'images/logo.jpg'}}},
                {'@type': 'BreadcrumbList', 'itemListElement': [
                    {'@type': 'ListItem', 'position': 1, 'name': 'Anteros Legal',
                     'item': SITE + ('' if lang == 'es' else 'en/')},
                    {'@type': 'ListItem', 'position': 2, 'name': L['cols'],
                     'item': SITE + ('columnas.html' if lang == 'es' else 'en/columnas.html')},
                    {'@type': 'ListItem', 'position': 3, 'name': title, 'item': url}]},
            ]}
        related = ''
        if c.get('related'):
            r = c['related']
            img = r['img'] if re.match(r'^https?:', r['img']) else pre + ('' if lang == 'es' else '../') + r['img']
            related = (f'<aside class="related"><div class="kicker">{r["kicker"]}</div>'
                       f'<a class="rel-card" href="{r["href"]}" target="_blank" rel="noopener">'
                       f'<div class="thumb"><img src="{img}" alt="{html.escape(r["alt"])}" onerror="this.remove()">'
                       f'<span class="play">▶ {r["cta"]}</span></div>'
                       f'<div class="txt"><h4>{r["title"]}</h4><p>{r["text"]}</p></div></a></aside>')
        others = ''.join(
            f'<li><a href="../{o["slug"]}/"><span class="tag">{o["tag"]}</span>{o["title"]}</a></li>'
            for o in cols if o['slug'] != slug)
        page = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(head_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="es" href="{url_es}">
<link rel="alternate" hreflang="en" href="{url_en}">
<link rel="alternate" hreflang="x-default" href="{url_es}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html.escape(og_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}images/logo.jpg">
<meta property="og:locale" content="{L['locale']}">
<meta property="og:site_name" content="Anteros Legal">
<meta property="article:published_time" content="{date}">
<meta property="article:author" content="José Manuel Simons Domínguez">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
{fonts}
{style}
{lang_css}
<style>
  #articleView{{display:block}}
  .back{{text-decoration:none;display:inline-flex}}
  .more-cols{{max-width:760px;margin:10px auto 70px;padding:0 4px}}
  .more-cols h2{{font-family:var(--serif);font-size:1.35rem;color:var(--navy);margin-bottom:14px}}
  .more-cols ul{{list-style:none;padding:0;margin:0;border-top:1px solid var(--line)}}
  .more-cols li{{border-bottom:1px solid var(--line)}}
  .more-cols a{{display:flex;gap:12px;align-items:baseline;padding:13px 0;color:var(--navy);text-decoration:none;font-family:var(--serif);font-size:1.05rem}}
  .more-cols a:hover{{color:var(--sepia-deep)}}
  .more-cols .tag{{flex:0 0 auto;font-family:"DM Sans",sans-serif;font-size:.58rem;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-soft);min-width:150px}}
  @media(max-width:640px){{.more-cols a{{flex-direction:column;gap:4px}}}}
</style>
</head>
<body>

{topbar.replace('%%SWITCH%%', switch)}

<main id="articleView" class="wrap">
  <a class="back" href="{pre}columnas.html"><span class="arrow">←</span> {L['back']}</a>
  <article class="article active">
    <div class="article-head">
      <span class="tag">№ {romans[idx]} · {c['tag']}</span>
      <h1>{c['title']}</h1>
      <div class="meta">
        <a class="by" href="{pre}la-firma/" style="color:inherit;text-decoration:none">José Manuel Simons</a>
        <span class="dot"></span>
        <span>{L['role']}</span>
        <span class="dot"></span>
        <time datetime="{date}">{date[8:10]}-{date[5:7]}-{date[0:4]}</time>
      </div>
      <div class="share-row">
        <span class="lbl">{L['share']}</span>
        <button class="copy-link" onclick="copyLink(this)">{L['copy']}</button>
      </div>
    </div>
    <div class="article-body">
      <p class="lede">{c['lede']}</p>
      {body_links(c['body'], pre)}
      <div class="signoff">
        José Manuel Simons
        <strong>{L['role']}</strong>
        <span class="role">{L['sub']}</span>
      </div>
      {cierre}
    </div>
    {related}
    {'<div class="src-note">' + body_links(c['sourceNote'], pre) + '</div>' if c.get('sourceNote') else ''}
  </article>
</main>

<nav class="more-cols" aria-label="{L['more']}">
  <h2>{L['more']}</h2>
  <ul>{others}</ul>
</nav>

{cta}

{footer}

<div class="toast" id="toast">{L['toast']}</div>
<script>
function copyLink(btn){{
  const url=location.origin+location.pathname;
  const done=()=>{{btn.classList.add('done');btn.textContent={json.dumps(L['copied'])};
    const t=document.getElementById('toast');t.classList.add('show');
    setTimeout(()=>{{t.classList.remove('show');btn.classList.remove('done');btn.textContent={json.dumps(L['copy'])};}},2200);}};
  if(navigator.clipboard&&navigator.clipboard.writeText){{navigator.clipboard.writeText(url).then(done).catch(done);}}else{{done();}}
}}
</script>
<script src="{'../../' if L['base'].count('/') <= 1 else '../../../'}menu-movil.js" defer></script>
</body>
</html>
'''
        d = os.path.join(ROOT, L['base'], slug)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page)
        written.append(L['base'] + slug + '/')
    return written


if __name__ == '__main__':
    data = {lang: columns_from(L['src']) for lang, L in LANGS.items()}
    for lang in LANGS:
        for w in build(lang, data):
            print(w)
