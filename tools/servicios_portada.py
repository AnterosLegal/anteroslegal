# -*- coding: utf-8 -*-
"""Copia el bloque de pestañas de servicios/ a la portada.

La portada muestra el mismo bloque que https://anteroslegal.cl/servicios/
(Chile, Venezuela, LATAM, Empresas, Planes Mensuales y Recursos Digitales).
La fuente es siempre servicios/index.html: no edites el bloque en index.html.

Uso, desde la raíz del repo, después de editar servicios/ y correr
`python3 tools/i18n_pages.py build`:

    python3 tools/servicios_portada.py      # actualiza index.html (es)
    python3 tools/build_i18n.py             # portadas en/pt/fr/ht (usa block())
"""
import os, posixpath, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INI, FIN = '<!-- SERVICIOS:INICIO -->', '<!-- SERVICIOS:FIN -->'
CSS_INI, CSS_FIN = '/* SERVICIOS-CSS:INICIO */', '/* SERVICIOS-CSS:FIN */'



def _src(lang):
    sub = '' if lang == 'es' else lang + '/'
    return os.path.join(ROOT, sub + 'servicios', 'index.html')


def _rel(url, lang):
    """Una ruta relativa vista desde <lang>/servicios/ pasa a verse desde <lang>/."""
    if re.match(r'^(https?:|mailto:|tel:|#|data:|javascript:)', url) or url.startswith('/'):
        return url
    base = ('' if lang == 'es' else lang + '/') + 'servicios/'
    abs_ = posixpath.normpath(posixpath.join(base, url))
    home = '' if lang == 'es' else lang + '/'
    rel = posixpath.relpath(abs_, home or '.')
    if url.endswith('/') and not rel.endswith('/'):
        rel += '/'
    return rel


MAS = {'es': 'Ver todos los servicios y precios', 'en': 'See all services and prices',
       'pt': 'Ver todos os serviços e preços', 'fr': 'Voir tous les services et les prix',
       'ht': 'Gade tout sèvis yo ak pri yo'}

TOKEN = re.compile(
    r'<div class="panel-intro"[^>]*>\s*<h2>(?P<h>.*?)</h2>\s*<p>(?P<p>.*?)</p>'
    r'|<div class="recursos-head">\s*<h3>(?P<rh>.*?)</h3>\s*<p>(?P<rp>.*?)</p>'
    r'|<div class="asesor-header">.*?<h2>(?P<ah>.*?)</h2>\s*<p>(?P<ap>.*?)</p>'
    r'|<div class="servicio-card"[^>]*>.*?<h3>(?P<sc>.*?)</h3>'
    r'|<h3 class="producto-titulo">(?P<pt>.*?)</h3>'
    r'|<div class="plan-nombre">(?P<pl>.*?)</div>.*?<div class="plan-desc">(?P<pd>.*?)</div>'
    r'|<p class="vz-nota">(?P<vz>.*?)</p>', re.S)


def _tabs(lang):
    s = open(_src(lang), encoding='utf-8').read()
    return s[s.index('<!-- TABS -->') + len('<!-- TABS -->'):s.index('<!-- PROCESO -->')]


def _compacto(html, lang):
    """Versión corta de las pestañas: el nombre de cada servicio y un enlace a la página."""
    nav = re.search(r'<div class="tabs-nav">.*?</div>', html, re.S).group(0)
    out = ['<div class="tabs-section svh">', '  ' + nav]
    for pn in re.split(r'(?=<div class="tab-panel)', html)[1:]:
        m = re.match(r'<div class="tab-panel( active)?" id="tab-(\w+)">', pn)
        activo, key = m.group(1) or '', m.group(2)
        destino = f'servicios/#tab-{key}'
        grupos, nota = [], ''
        for t in TOKEN.finditer(pn):
            g = t.groupdict()
            if g['h'] or g['rh'] or g['ah']:
                grupos.append([g['h'] or g['rh'] or g['ah'], g['p'] or g['rp'] or g['ap'], []])
            elif g['vz']:
                nota = g['vz']
            elif grupos:
                item = f'<b>{g["pl"]}</b><span>{g["pd"]}</span>' if g['pl'] else (g['sc'] or g['pt'])
                grupos[-1][2].append(item)
        out.append(f'  <div class="tab-panel{activo}" id="tab-{key}">')
        out.append(f'    <div class="svh-grupos svh-n{len(grupos)}">')
        for h, p, items in grupos:
            lis = ''.join(f'<li><a href="{destino}">{i}</a></li>' for i in items)
            out.append(f'      <div class="svh-grupo"><h3>{h}</h3><p>{p}</p><ul>{lis}</ul></div>')
        out.append('    </div>')
        if nota:
            out.append(f'    <p class="svh-nota">{nota}</p>')
        out.append(f'    <a class="svh-mas" href="{destino}">{MAS[lang]} →</a>')
        out.append('  </div>')
    out.append('</div>')
    return '\n'.join(out)


def block(lang='es'):
    """Pestañas compactas para la portada del idioma, con rutas ajustadas a la portada."""
    html = _tabs(lang)
    html = re.sub(r'(\b(?:href|src)=")([^"]*)(")', lambda m: m.group(1) + _rel(m.group(2), lang) + m.group(3), html)
    html = html.replace('href="servicios/servicios/', 'href="servicios/')
    return _compacto(html, lang)


HOME_CSS = """
#servicios .svh .tabs-nav{display:flex;flex-wrap:wrap;gap:.4rem;padding:0 7%;margin-bottom:1.6rem}
#servicios .svh .tab-btn{background:none;border:1px solid var(--gris-claro);border-radius:999px;cursor:pointer;padding:.55rem 1.1rem;font-family:'DM Sans',sans-serif;font-size:.8rem;color:var(--gris);text-transform:none;letter-spacing:.02em;margin:0;transition:all .2s}
#servicios .svh .tab-btn:hover{border-color:var(--dorado);color:var(--negro)}
#servicios .svh .tab-btn.active{background:var(--negro);border-color:var(--negro);color:var(--marfil)}
#servicios .svh .tab-panel{display:none;padding:0 7%}
#servicios .svh .tab-panel.active{display:block;background:none}
#servicios .svh-grupos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem}
#servicios .svh-n1 .svh-grupo{grid-column:1/-1}
#servicios .svh-n1 .svh-grupo ul{columns:3;column-gap:2rem}
#servicios .svh-grupo{background:#fff;border:1px solid var(--gris-claro);border-radius:10px;padding:1.4rem 1.5rem}
#servicios .svh-grupo h3{font-family:'Cormorant Garamond',serif;font-size:1.35rem;font-weight:500;line-height:1.2;margin-bottom:.35rem}
#servicios .svh-grupo h3 em{font-style:italic;color:var(--dorado)}
#servicios .svh-grupo>p{font-size:.82rem;color:var(--gris);line-height:1.55;margin-bottom:.8rem}
#servicios .svh-grupo ul{list-style:none;margin:0;padding:0}
#servicios .svh-grupo li{break-inside:avoid}
#servicios .svh-grupo li a{display:block;padding:.5rem 0;border-top:1px solid var(--gris-claro);color:var(--negro);text-decoration:none;font-size:.88rem;line-height:1.4}
#servicios .svh-grupo li a:hover{color:var(--dorado)}
#servicios .svh-grupo li a b{display:block;font-weight:500}
#servicios .svh-grupo li a span{display:block;font-size:.78rem;color:var(--gris)}
#servicios .svh-nota{font-size:.8rem;color:var(--gris);margin-top:1rem;max-width:760px}
#servicios .svh-mas{display:inline-flex;align-items:center;margin-top:1.4rem;background:var(--negro);color:var(--marfil);text-decoration:none;font-size:.82rem;font-weight:500;padding:.8rem 1.4rem;border-radius:999px}
#servicios .svh-mas:hover{background:var(--dorado);color:var(--negro)}
@media(max-width:900px){#servicios .svh-grupos{grid-template-columns:1fr}#servicios .svh-n1 .svh-grupo ul{columns:1}#servicios .svh .tabs-nav,#servicios .svh .tab-panel{padding:0 5%}}
"""


def css():
    return HOME_CSS.strip()


SCRIPT = ('<script>function switchTab(t,b){document.querySelectorAll("#servicios .tab-panel").forEach(function(p){p.classList.remove("active")});'
          'document.querySelectorAll("#servicios .tab-btn").forEach(function(x){x.classList.remove("active")});'
          'document.getElementById("tab-"+t).classList.add("active");b.classList.add("active");}</script>')


def apply(page_html, lang='es'):
    """Reemplaza el bloque y su CSS en el HTML de una portada."""
    a, b = page_html.index(INI) + len(INI), page_html.index(FIN)
    page_html = page_html[:a] + '\n' + block(lang) + '\n' + SCRIPT + '\n' + page_html[b:]
    a, b = page_html.index(CSS_INI) + len(CSS_INI), page_html.index(CSS_FIN)
    return page_html[:a] + '\n' + css() + '\n' + page_html[b:]


if __name__ == '__main__':
    p = os.path.join(ROOT, 'index.html')
    t = open(p, encoding='utf-8').read()
    open(p, 'w', encoding='utf-8').write(apply(t, 'es'))
    print('index.html: bloque de servicios actualizado desde servicios/index.html')
