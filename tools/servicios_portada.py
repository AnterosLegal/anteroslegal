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
SKIP = re.compile(r'^\s*(:root|\*|html|body|nav|\.nav|\.hero|footer|\.footer|\.proceso|\.pasos|\.paso|\.cta|\.btn-dark|\.label)\b')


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


def block(lang='es'):
    """HTML de las pestañas, con rutas ajustadas a la portada del idioma."""
    s = open(_src(lang), encoding='utf-8').read()
    html = s[s.index('<!-- TABS -->') + len('<!-- TABS -->'):s.index('<!-- PROCESO -->')].strip()
    html = re.sub(r'(\b(?:href|src)=")([^"]*)(")', lambda m: m.group(1) + _rel(m.group(2), lang) + m.group(3), html)
    return html


def _prefix(css):
    out, i = [], 0
    while i < len(css):
        j = css.find('{', i)
        if j < 0:
            break
        sel = css[i:j].strip()
        if sel.startswith('@media'):
            depth, k = 1, j + 1
            while depth:
                depth += {'{': 1, '}': -1}.get(css[k], 0)
                k += 1
            out.append(sel + '{' + _prefix(css[j + 1:k - 1]) + '}')
            i = k
            continue
        k = css.index('}', j)
        body = css[j:k + 1]
        if sel and not sel.startswith('@') and not SKIP.match(sel):
            sels = ','.join('#servicios ' + x.strip() for x in sel.split(','))
            out.append(sels + body)
        i = k + 1
    return '\n'.join(out)


def css():
    s = open(_src('es'), encoding='utf-8').read()
    style = re.search(r'<style>(.*?)</style>', s, flags=re.S).group(1)
    style = re.sub(r'/\*.*?\*/', '', style, flags=re.S)
    return _prefix(style)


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
