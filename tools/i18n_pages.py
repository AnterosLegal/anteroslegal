# -*- coding: utf-8 -*-
"""Traducción por segmentos de las páginas internas de anteroslegal.cl.

  python3 tools/i18n_pages.py extract   # textos en español -> tools/i18n/<pagina>.es.json
  python3 tools/i18n_pages.py build     # genera /<idioma>/<pagina>/index.html

Las traducciones viven en tools/i18n/<pagina>.<idioma>.json como
{"texto en español": "traducción"}. Si un texto cambia en la página en
español, `extract` lo muestra como pendiente y `build` lo deja en español
hasta que se traduzca. Las páginas en español no se tocan salvo para
agregar el selector de idioma y los hreflang (idempotente).
"""
import html, json, os, posixpath, re, sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, urlunsplit, parse_qsl, quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'tools', 'i18n')
SITE = 'https://anteroslegal.cl'
LANGS = ['en', 'pt', 'fr', 'ht']
ALL = ['es'] + LANGS
SHORT = {'es': 'ES', 'en': 'EN', 'pt': 'PT', 'fr': 'FR', 'ht': 'KREYÒL'}
NAMES = {'es': 'Español', 'en': 'English', 'pt': 'Português', 'fr': 'Français', 'ht': 'Kreyòl'}
# página: (archivo en español, ruta pública, idiomas a los que se traduce)
PAGES = {
    'servicios': ('servicios/index.html', '/servicios/', LANGS),
    'consulta': ('consulta/index.html', '/consulta/', LANGS),
    'responsabilidad-social': ('responsabilidad-social/index.html', '/responsabilidad-social/', LANGS),
    'prensa': ('prensa/index.html', '/prensa/', LANGS),
    'la-firma': ('la-firma/index.html', '/la-firma/', ['en']),
    'expediente': ('expediente/index.html', '/expediente/', ['en']),
    'barometro': ('barometro/index.html', '/barometro/', ['en']),
    'barometro-reporte': ('barometro/reporte/index.html', '/barometro/reporte/', ['en']),
    'privacidad': ('privacidad/index.html', '/privacidad/', ['en']),
    'terminos': ('terminos/index.html', '/terminos/', ['en']),
    'migratorio': ('migratorio.html', '/migratorio.html', ['en']),
    'columnas': ('columnas.html', '/columnas.html', ['en']),
}
SITE_LANGS = {'en': LANGS, 'pt': LANGS, 'fr': LANGS, 'ht': LANGS}


def translated(lang):
    """Rutas públicas que existen en ese idioma (la portada siempre)."""
    return {'/'} | {u for f, u, ls in PAGES.values() if lang in ls}


def langs_of(page):
    return ['es'] + PAGES[page][2]


def out_url(lang, page):
    u = PAGES[page][1]
    return u if lang == 'es' else f'/{lang}{u}'


def out_file(lang, page):
    return os.path.join(ROOT, out_url(lang, page).lstrip('/') + ('index.html' if out_url(lang, page).endswith('/') else ''))


INLINE = {'a', 'strong', 'em', 'b', 'i', 'span', 'small', 'br', 'sup', 'sub', 'code', 'abbr', 'u', 's', 'mark', 'cite', 'q'}
VOID = {'br', 'img', 'input', 'meta', 'link', 'hr', 'source', 'wbr', 'area', 'base', 'col', 'embed', 'param', 'track'}
SKIP = {'script', 'style', 'svg', 'noscript', 'textarea'}
ATTRS = {'alt', 'title', 'aria-label', 'placeholder'}
LETTERS = re.compile(r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]{2,}')


def src_path(page):
    return os.path.join(ROOT, PAGES[page][0])


class Seg(HTMLParser):
    """Finds translatable spans: runs of text + inline tags between block boundaries."""

    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.text = text
        self.lines = [0]
        for m in re.finditer('\n', text):
            self.lines.append(m.end())
        self.segs = []      # (start, end)
        self.attrs = []     # (start, end) of attribute values
        self.run = []       # list of (start, end, kind, tag) tokens
        self.skip = 0

    def off(self):
        l, c = self.getpos()
        return self.lines[l - 1] + c

    def flush(self):
        run, self.run = self.run, []
        if not any(k == 'text' and LETTERS.search(self.text[a:b]) for a, b, k, _ in run):
            return
        # trim tokens at both ends that carry no text (whitespace, stray tags)
        while run and not (run[0][2] == 'text' and self.text[run[0][0]:run[0][1]].strip()) and run[0][2] != 'open':
            run.pop(0)
        while run and not (run[-1][2] == 'text' and self.text[run[-1][0]:run[-1][1]].strip()) and run[-1][2] != 'close':
            run.pop()
        stack, ok = [], True
        for a, b, k, t in run:
            if k == 'open' and t not in VOID:
                stack.append(t)
            elif k == 'close':
                if stack and stack[-1] == t:
                    stack.pop()
                else:
                    ok = False
        if ok and not stack and run:
            a, b = run[0][0], run[-1][1]
            raw = self.text[a:b]
            lead = len(raw) - len(raw.lstrip())
            trail = len(raw) - len(raw.rstrip())
            self.segs.append((a + lead, b - trail))
        else:
            for a, b, k, _ in run:
                if k == 'text' and LETTERS.search(self.text[a:b]):
                    raw = self.text[a:b]
                    lead = len(raw) - len(raw.lstrip())
                    trail = len(raw) - len(raw.rstrip())
                    self.segs.append((a + lead, b - trail))

    def handle_starttag(self, tag, attrs):
        start = self.off()
        end = start + len(self.get_starttag_text())
        if self.skip:
            if tag in SKIP:
                self.skip += 1
            return
        raw = self.get_starttag_text()
        for name, val in attrs:
            if val and (name in ATTRS or (tag == 'meta' and name == 'content' and
                        re.search(r'name="description"|property="og:(title|description)"', raw))):
                if LETTERS.search(val):
                    m = re.search(r'\s' + re.escape(name) + r'\s*=\s*"([^"]*)"', raw)
                    if m:
                        self.attrs.append((start + m.start(1), start + m.end(1)))
        if tag in SKIP:
            self.flush()
            self.skip = 1
            return
        if tag in INLINE:
            self.run.append((start, end, 'open', tag))
        else:
            self.flush()

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if not self.skip and tag in INLINE and self.run and self.run[-1][3] == tag and self.run[-1][2] == 'open':
            self.run[-1] = (self.run[-1][0], self.run[-1][1], 'void', tag)

    def handle_endtag(self, tag):
        start = self.off()
        end = self.text.index('>', start) + 1
        if self.skip:
            if tag in SKIP:
                self.skip -= 1
            return
        if tag in INLINE:
            self.run.append((start, end, 'close', tag))
        else:
            self.flush()

    def handle_data(self, data):
        if self.skip:
            return
        start = self.off()
        self.run.append((start, start + len(data), 'text', None))

    def handle_entityref(self, name):
        if not self.skip:
            s = self.off()
            self.run.append((s, s + len(name) + 2, 'text', None))

    def handle_charref(self, name):
        if not self.skip:
            s = self.off()
            self.run.append((s, s + len(name) + 3, 'text', None))

    def close(self):
        super().close()
        self.flush()


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def wa_texts(text):
    """Prefilled WhatsApp messages: (start, end, decoded) for each ?text= value."""
    out = []
    for m in re.finditer(r'https://wa\.me/\d+\?text=([^"&]+)', text):
        from urllib.parse import unquote
        out.append((m.start(1), m.end(1), unquote(m.group(1))))
    return out


JS_SKIP = re.compile(r'use strict|font-family|=>|\$\{|^https?:|^[#.][\w-]|[\w-]+:[^;]*;|^(input|select|textarea|button|div|span|li|a|p|ul|ol|section)\b[\s,.#\[]|anteroslegal\.cl$')


def js_strings(code):
    out=[];i=0;n=len(code)
    while i<n:
        c=code[i]
        if code.startswith('//',i):
            j=code.find('\n',i); i=n if j<0 else j; continue
        if code.startswith('/*',i):
            j=code.find('*/',i+2); i=n if j<0 else j+2; continue
        if c in '"\'`':
            q=c;j=i+1
            while j<n and code[j]!=q:
                if code[j]=='\\': j+=2; continue
                if q=='`' and code.startswith('${',j):
                    d=1;j+=2
                    while j<n and d: d+= (code[j]=='{')-(code[j]=='}'); j+=1
                    continue
                j+=1
            out.append((i+1,j,q)); i=j+1; continue
        i+=1
    return out


POST = {
    ('expediente', 'en'): [
        ('toLocaleString("es-CL"', 'toLocaleString("en-US"'),
        ('fmt(r.g,1).replace(".",",")', 'fmt(r.g,1)'),
        ('".º de 16"', '" of 16"'),
        ('"Metropolitana"', '"Metropolitan"'),
        ('["Denuncias",0],["Fiscalizaciones",1]', '["Complaints",0],["Inspections",1]'),
        ('["Reclamos",3]', '["Claims",3]'),
        ('"Respondió"', '"Answered"'), ('"Cero"', '"None"'), ('"Parcial"', '"Partial"'),
        ('"Pendiente"', '"Pending"'), ('"Municipios"', '"Municipalities"'),
        ('" inmigrantes): "', '" immigrants): "'), ('" inmigrantes"', '" immigrants"'),
        ('" inmigrantes)"', '" immigrants)"'),
        ('"Finiquitos"', '"Severance"'), ('"Renuncias"', '"Resignations"'), ('"Constancias"', '"Records"'),
        ('"Copiado"', '"Copied"'), ('"Enviando…"', '"Sending…"'),
        ('["+100 a +149%",2],["+150 a +199%",3],["+200 a +249%",4]', '["+100 to +149%",2],["+150 to +199%",3],["+200 to +249%",4]'),
        ('Las Condes: +0,2%', 'Las Condes: +0.2%'),
    ],
    ('columnas', 'en'): [
        ('>Leer la columna <', '>Read the column <'),
        ('<span>Fundador de Anteros Legal</span>', '<span>Founder of Anteros Legal</span>'),
        ('<strong>Fundador de Anteros Legal</strong>', '<strong>Founder of Anteros Legal</strong>'),
        ('>Compartir esta columna<', '>Share this column<'),
        ('Consultora Boutique · Migración & Empresas', 'Boutique firm · Immigration & Business'),
        ('🔗 Copiar enlace</button>', '🔗 Copy link</button>'),
        ('<span>¿Tu trámite lleva más de seis meses? <strong>Lo revisamos en una cita online por $30.000.</strong></span>',
         '<span>Has your immigration application been pending for more than six months? <strong>We review it in an online appointment for CLP 30,000.</strong></span>'),
        ('href="servicios/#precios">Ver precios</a>', 'href="https://anteroslegal.cl/en/servicios/#precios">See prices</a>'),
    ],
}

JS_KEEP = {'Región ', 'Región: '}  # prefijos de una palabra que se concatenan con datos


def script_spans(text):
    """Textos visibles dentro de scripts en línea: (inicio, fin, 'js' + comilla)."""
    out = []
    for m in re.finditer(r'<script(?![^>]*\ssrc=)([^>]*)>(.*?)</script>', text, flags=re.S):
        base = m.start(2)
        for a, b, q in js_strings(m.group(2)):
            t = m.group(2)[a:b]
            prose = q == '`' and t.lstrip().startswith('<') and len(t) > 200 and '${' not in t  # cuerpos HTML de columnas
            if t in JS_KEEP or prose or ' ' in t.strip() and LETTERS.search(t) and not JS_SKIP.search(t) and len(re.findall(r'[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]', t)) > 3:
                out.append((base + a, base + b, 'js' + q))
    return out


def js_escape(t, q):
    if q == '`':
        return t.replace('`', '\\`').replace('${', '\\${')
    return t.replace('\\', '\\\\').replace(q, '\\' + q).replace('\n', '\\n')


def spans(text):
    p = Seg(text)
    p.feed(text)
    p.close()
    out = [(a, b, 'html') for a, b in p.segs] + [(a, b, 'attr') for a, b in p.attrs]
    title = re.search(r'<title>(.*?)</title>', text, flags=re.S)
    if title:
        out.append((title.start(1), title.end(1), 'html'))
    out += [(a, b, 'wa') for a, b, _ in wa_texts(text)]
    out += script_spans(text)
    out = sorted(set(out))
    # drop spans nested in others
    res = []
    for s in out:
        if res and s[0] < res[-1][1]:
            continue
        res.append(s)
    return res


def key_of(text, a, b, kind):
    if kind.startswith('js'):
        return text[a:b]
    if kind == 'wa':
        from urllib.parse import unquote
        return unquote(text[a:b])
    return norm(text[a:b])


def strip_switcher(text):
    text = re.sub(r'\n*<!-- i18n:switch -->.*?<!-- /i18n:switch -->', '', text, flags=re.S)
    text = re.sub(r'\n*<!-- i18n:head -->.*?<!-- /i18n:head -->', '', text, flags=re.S)
    return text


def extract():
    os.makedirs(DIR, exist_ok=True)
    for page in PAGES:
        text = strip_switcher(open(src_path(page), encoding='utf-8').read())
        keys = []
        for a, b, k in spans(text):
            kk = key_of(text, a, b, k)
            if kk not in keys:
                keys.append(kk)
        json.dump(keys, open(os.path.join(DIR, f'{page}.es.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        miss = {}
        for l in PAGES[page][2]:
            f = os.path.join(DIR, f'{page}.{l}.json')
            tr = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
            miss[l] = sum(1 for k in keys if k not in tr)
        print(f'{page}: {len(keys)} textos · pendientes {miss}')


def page_url(lang, page):
    return SITE + out_url(lang, page)


def rel(target, here):
    """Ruta relativa desde la página `here` (ruta pública) hasta `target`."""
    base = here if here.endswith('/') else posixpath.dirname(here) + '/'
    r = posixpath.relpath(target, base)
    if target.endswith('/') and not r.endswith('/'):
        r += '/'
    return './' if r in ('./', './/') else r


def rel_link(url, lang, page):
    """Reescribe un enlace de la página en español para que funcione desde su versión traducida."""
    if not url or url.startswith(('#', 'mailto:', 'tel:', 'data:', 'javascript:')):
        return url
    absu = urljoin(SITE + PAGES[page][1], url)
    sp = urlsplit(absu)
    if sp.netloc != 'anteroslegal.cl':
        return url
    path = sp.path or '/'
    target = (f'/{lang}' + path) if path in translated(lang) else path
    return urlunsplit(('', '', rel(target, out_url(lang, page)), sp.query, sp.fragment))


def switcher(lang, page):
    here = out_url(lang, page)
    links = []
    for l in langs_of(page):
        cur = ' aria-current="page"' if l == lang else ''
        links.append(f'<a href="{rel(out_url(l, page), here)}" hreflang="{l}" lang="{l}"{cur}>{SHORT[l]}</a>')
    return ('\n<!-- i18n:switch --><div class="lang-mini" role="navigation" aria-label="Idioma / Language">'
            + ''.join(links) + '</div><!-- /i18n:switch -->')


HEAD_CSS = ('<style>.lang-mini{display:flex;gap:.25rem;align-items:center;flex-wrap:wrap}'
            '.lang-mini a{font-family:"DM Sans","IBM Plex Sans",sans-serif;font-size:.66rem;letter-spacing:.1em;'
            'text-decoration:none;color:#5a5a5a;border:1px solid #e0dccf;padding:.3rem .45rem;border-radius:2px;line-height:1;'
            'text-transform:none;background:transparent}'
            '.lang-mini a:hover{border-color:#b8963e;color:#0a0a0a}'
            '.lang-mini a[aria-current="page"]{background:#0a0a0a;color:#f5f0e8;border-color:#0a0a0a}'
            '@media(max-width:900px){.lang-mini{order:2}.lang-mini a{padding:.28rem .35rem;font-size:.6rem}}</style>')


def head_block(lang, page):
    alts = ''.join(f'<link rel="alternate" hreflang="{l}" href="{page_url(l, page)}">' for l in langs_of(page))
    alts += f'<link rel="alternate" hreflang="x-default" href="{page_url("es", page)}">'
    return f'\n<!-- i18n:head -->{alts}{HEAD_CSS}<!-- /i18n:head -->'


def add_chrome(text, lang, page):
    text = strip_switcher(text)
    text = text.replace('</head>', head_block(lang, page) + '\n</head>', 1)
    if '</nav>' in text:
        i = text.index('</nav>')
        text = text[:i] + switcher(lang, page) + '\n' + text[i:]
    else:
        m = re.search(r'<body[^>]*>', text)
        sw = switcher(lang, page).replace('class="lang-mini"', 'class="lang-mini" style="position:fixed;top:12px;right:12px;z-index:9999;background:#fff;padding:4px;border-radius:3px"')
        text = text[:m.end()] + sw + text[m.end():]
    return text


def build():
    report = []
    for page in PAGES:
        src = strip_switcher(open(src_path(page), encoding='utf-8').read())
        # Spanish source: switcher + hreflang only
        open(src_path(page), 'w', encoding='utf-8').write(add_chrome(src, 'es', page))
        for l in PAGES[page][2]:
            f = os.path.join(DIR, f'{page}.{l}.json')
            tr = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
            out, last, missing = [], 0, 0
            for a, b, k in spans(src):
                kk = key_of(src, a, b, k)
                out.append(src[last:a])
                t = tr.get(kk)
                if t is None:
                    missing += 1
                    out.append(src[a:b])
                elif k == 'attr':
                    out.append(html.escape(html.unescape(t), quote=True))
                elif k == 'wa':
                    out.append(quote(t, safe=''))
                elif k.startswith('js'):
                    out.append(t if t == kk else js_escape(t, k[2]))
                else:
                    out.append(t)
                last = b
            out.append(src[last:])
            t = ''.join(out)
            t = re.sub(r'<html lang="es"', f'<html lang="{l}"', t, count=1)
            t = re.sub(r'(\s(?:href|src|action)=")([^"]*)(")', lambda m: m.group(1) + rel_link(m.group(2), l, page) + m.group(3), t)
            t = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + page_url(l, page), t)
            t = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + page_url(l, page), t)
            for a, b in POST.get((page, l), []):  # textos dentro de plantillas JS con ${…}
                t = t.replace(a, b)
            t = add_chrome(t, l, page)
            os.makedirs(os.path.dirname(out_file(l, page)), exist_ok=True)
            open(out_file(l, page), 'w', encoding='utf-8').write(t)
            report.append(f'{l}/{page}: {missing} sin traducir')
    print('\n'.join(report))


if __name__ == '__main__':
    {'extract': extract, 'build': build}[sys.argv[1]]()
