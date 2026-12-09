# -*- coding: utf-8 -*-
"""Actualiza las cifras vivas del Expediente desde el registro interno.

  python3 tools/expediente_sync.py /ruta/a/publico.json

publico.json lo genera `expediente.py publico` en el registro interno (fuera de
este repo, porque el registro tiene folios). Trae solo lo publicable: total de
respuestas y de organismos, fecha de corte y las esperas sin respuesta.

Qué cambia en expediente/index.html:
  · «N respuestas de M organismos» (descripciones), «M ya respondieron» (bajada),
    los KPI de respuestas y organismos, y el «ANT.» de la ficha.
  · Los días de espera de cada tarjeta de «Lo que el Estado aún no responde» y
    la nota «Días corridos de espera al …».
Las traducciones al inglés se actualizan solas en tools/i18n/expediente.en.json
(mismos textos con las cifras nuevas), y luego se regenera /en/expediente/.

No toca el relato: hallazgos, tablas de respuestas nuevas y metodología se
editan a mano. Si una espera ya no está en publico.json (llegó la respuesta),
el script lo avisa y no borra la tarjeta: eso lo decide quien edita.
"""
import html, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = os.path.join(ROOT, 'expediente', 'index.html')
EN = os.path.join(ROOT, 'tools', 'i18n', 'expediente.en.json')
MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto',
         'septiembre', 'octubre', 'noviembre', 'diciembre']
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August',
          'September', 'October', 'November', 'December']
FOLIO = r'\b[A-Z]{2}\d{3}T\d{7}\b'


def es_to_en_date(s):
    m = re.fullmatch(r'(\d{1,2}) de (\w+) de (\d{4})', s)
    return f'{m.group(1)} {MONTHS[MESES.index(m.group(2))]} {m.group(3)}' if m else s


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    pub = json.load(open(sys.argv[1], encoding='utf-8'))
    if re.search(FOLIO, json.dumps(pub)):
        sys.exit('publico.json trae folios: no se publica. Regenéralo con expediente.py publico.')
    page = open(PAGE, encoding='utf-8').read()

    m = re.search(r'(\d+) respuestas de (\d+) organismos', page)
    if not m:
        sys.exit('No encontré «N respuestas de M organismos» en la página.')
    oR, oO = int(m.group(1)), int(m.group(2))
    nR, nO = pub['respuestas'], pub['organismos']
    md = re.search(r'Días corridos de espera al (\d{1,2} de \w+ de \d{4})', page)
    oD, nD = (md.group(1) if md else None), pub['corte_texto']

    def f_es(t):
        if (oR, oO) != (nR, nO):
            t = t.replace(f'{oR} respuestas de {oO} organismos', f'{nR} respuestas de {nO} organismos')
            t = t.replace(f'<b>{oR}</b><span>respuestas leídas', f'<b>{nR}</b><span>respuestas leídas')
            t = t.replace(f'<b>{oO}</b><span>organismos con respuesta', f'<b>{nO}</b><span>organismos con respuesta')
            t = re.sub(rf'\by {oO} ya respondieron', f'y {nO} ya respondieron', t)
            t = re.sub(rf'(^|>){oR} respuestas a solicitudes', rf'\g<1>{nR} respuestas a solicitudes', t)
        if oD and oD != nD:
            t = t.replace(f'Días corridos de espera al {oD}', f'Días corridos de espera al {nD}')
        return t

    def f_en(t):
        t = re.sub(rf'\b{oR}\b', '\x00R', t)
        t = re.sub(rf'\b{oO}\b', '\x00O', t)
        t = t.replace('\x00R', str(nR)).replace('\x00O', str(nO))
        if oD:
            t = t.replace(es_to_en_date(oD), es_to_en_date(nD))
        return t

    new = f_es(page)

    # días de espera por tarjeta
    hechos = []
    vistos = set()
    for e in pub['esperas']:
        quien = html.escape(e['quien'], quote=False)
        pat = re.compile(r'(<div class="wait"><b class="num">)(\d+)(</b><p class="who">' + re.escape(quien) + '</p>)')
        mm = pat.search(new)
        if not mm:
            hechos.append(f'Falta en la página la espera «{e["quien"]}» ({e["dias"]} días): agrégala a mano.')
            continue
        vistos.add(quien)
        if int(mm.group(2)) != e['dias']:
            new = pat.sub(rf'\g<1>{e["dias"]}\g<3>', new, count=1)
            hechos.append(f'{e["quien"]}: {mm.group(2)} → {e["dias"]} días')
    for q in re.findall(r'<div class="wait"><b class="num">\d+</b><p class="who">([^<]+)</p>', new):
        if q not in vistos:
            hechos.append(f'La tarjeta «{html.unescape(q)}» ya no está en el registro como espera: '
                          '¿llegó la respuesta? Quítala o actualízala a mano.')

    if new == page:
        print('Sin cambios: la página ya está al día.')
        for h in hechos:
            print('·', h)
        return

    open(PAGE, 'w', encoding='utf-8').write(new)

    en = json.load(open(EN, encoding='utf-8'))
    agregadas = 0
    for k, v in list(en.items()):
        k2 = f_es(k)
        if k2 != k and k2 not in en:
            en[k2] = f_en(v)
            agregadas += 1
    json.dump(en, open(EN, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'i18n_pages.py'), 'build'],
                       cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    sm = os.path.join(ROOT, 'sitemap.xml')
    s = open(sm, encoding='utf-8').read()
    for loc in ('https://anteroslegal.cl/expediente/', 'https://anteroslegal.cl/en/expediente/'):
        s = re.sub(r'(<loc>' + re.escape(loc) + r'</loc><lastmod>)[^<]+', r'\g<1>' + pub['corte'], s)
    open(sm, 'w', encoding='utf-8').write(s)

    print(f'Cifras: {oR} → {nR} respuestas · {oO} → {nO} organismos · corte {nD}')
    for h in hechos:
        print('·', h)
    print(f'{agregadas} traducciones al inglés actualizadas. Revisa con: python3 tools/check_site.py')


if __name__ == '__main__':
    main()
