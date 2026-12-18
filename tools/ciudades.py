# -*- coding: utf-8 -*-
"""Genera las páginas por ciudad: /punta-arenas/, /santiago/ y /venezuela/.

  python3 tools/ciudades.py

El contenido vive en CIUDADES (abajo). Cada página lleva su JSON-LD
(WebPage, LegalService con areaServed, FAQPage y BreadcrumbList), para que
los buscadores y los asistentes de IA entiendan dónde y en qué atendemos.

Reglas: sin dirección ni horarios de Santiago; sin precios; José Manuel solo
aparece como «abogado en Venezuela».
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://anteroslegal.cl'
WA = 'https://api.whatsapp.com/message/J5RDLFI23SHDI1?autoload=1&app_absent=0'
CAL = 'https://calendly.com/anteroslegal'
HOY = '2026-12-18'

FIRMA_NOTA = ('Lo que requiere firma de abogado habilitado en Chile lo patrocina un '
              'abogado de nuestra red de colaboradores.')

CIUDADES = [
 dict(
  slug='punta-arenas',
  ciudad='Punta Arenas',
  title='Asesoría migratoria, laboral y para empresas en Punta Arenas · Anteros Legal',
  desc=('Anteros Legal tiene su sede en Punta Arenas: residencias, nacionalización, trámites '
        'detenidos en el SERMIG, defensa ante expulsión, asesoría laboral, constitución de empresas y fondos SERCOTEC en Magallanes.'),
  eyebrow='Sede · Región de Magallanes',
  h1='Asesoría migratoria y para empresas <em>en Punta Arenas</em>',
  intro=('Anteros Legal tiene su sede en Punta Arenas. Atendemos en persona, con hora, a migrantes, '
         'familias, emprendedores y empresas de Magallanes, y por videollamada al resto de la región: '
         'Puerto Natales, Porvenir y Puerto Williams.'),
  area=[{'@type': 'City', 'name': 'Punta Arenas'},
        {'@type': 'AdministrativeArea', 'name': 'Región de Magallanes y de la Antártica Chilena'}],
  bloques=[
   ('Personas y familias', [
     ('Residencia temporal y definitiva', 'Revisamos tu caso, armamos el expediente y presentamos la solicitud completa.'),
     ('Nacionalización', 'Te decimos desde cuándo puedes pedirla y preparamos la solicitud sin errores.'),
     ('Trámite detenido en el SERMIG', 'Si tu solicitud lleva más de seis meses sin respuesta, exigimos que la autoridad resuelva.'),
     ('Defensa ante expulsión', 'Los plazos corren desde la notificación: escríbenos el mismo día.'),
     ('Reunificación familiar', 'Expediente para que tu familia se reúna contigo en Chile.'),
   ]),
   ('Emprendedores y empresas', [
     ('Constitución de empresas', 'Tu SpA o EIRL bien constituida desde el primer día.'),
     ('Patentes y permisos', 'Patente municipal, inicio de actividades y permisos para abrir en Punta Arenas.'),
     ('Fondos SERCOTEC', 'Revisamos si calificas y te acompañamos en la postulación, de la idea al formulario.'),
     ('Trabajadores extranjeros', 'Diagnóstico Express de tu dotación extranjera, contratos y visas de trabajo.'),
     ('Estudios de títulos', 'Revisión de inmuebles antes de comprar o arrendar.'),
   ]),
   ('Trabajo y derechos laborales', [
     ('Despido injustificado', 'Tienes 60 días hábiles desde el despido para reclamar. Revisamos la carta y lo que te deben.'),
     ('¿Te hicieron firmar la renuncia?', 'Sin ratificación ante ministro de fe no vale como renuncia. Vemos si corresponde reclamar.'),
     ('Finiquito y cotizaciones impagas', 'Reclamo ante la Inspección del Trabajo y cobro de AFP, salud y seguro de cesantía.'),
     ('Acoso laboral y Ley Karin', 'Denuncia con resguardo de tu situación migratoria.'),
     ('Demanda laboral', 'Si llega a juicio, la patrocina un abogado laboral habilitado en Chile de nuestra red.'),
   ]),
  ],
  extra=('Datos de Magallanes',
         'En el <a href="../expediente/#magallanes">Expediente Migratorio 2026</a> publicamos la serie de '
         'residencias, nacionalizaciones y expulsiones de la región, obtenida por Ley de Transparencia.'),
  faq=[
   ('¿Dónde atienden en Punta Arenas?',
    'En persona y con hora. El lugar se confirma al agendar por WhatsApp (+56 9 4892 0125) o por Calendly.'),
   ('¿Atienden a personas de Puerto Natales, Porvenir o Puerto Williams?',
    'Sí. Atendemos por videollamada y WhatsApp a toda la Región de Magallanes, y en persona cuando viajas a Punta Arenas.'),
   ('Mi trámite en el SERMIG lleva más de seis meses. ¿Qué hago?',
    'La ley fija seis meses para resolver. Desde noviembre de 2026 la Corte Suprema ya no acoge recursos de protección '
    'por la sola demora, así que el primer paso es la denuncia ante la autoridad del artículo 64 de la Ley 19.880. '
    'Lo explicamos en <a href="../columnas/tramite-sermig-mas-de-seis-meses/">esta guía</a>.'),
   ('¿Ayudan a postular a los fondos de SERCOTEC en Magallanes?',
    'Sí. Revisamos si cumples los requisitos de cada concurso, ordenamos los documentos y te acompañamos en la postulación.'),
   ('¿Ofrecen asesoría laboral o abogado laboral en Punta Arenas?',
    'Sí. Revisamos despidos, renuncias, finiquitos y cotizaciones impagas, y te acompañamos ante la Inspección del Trabajo. '
    'Si el caso llega a juicio, lo patrocina un abogado laboral habilitado en Chile de nuestra red. Detalle en '
    '<a href="../servicios/#laboral">servicios laborales</a>.'),
   ('Mi visa venció. ¿Puedo reclamar contra mi empleador?',
    'Sí. Tus derechos laborales no dependen de tu situación migratoria: el sueldo, las cotizaciones y la indemnización se deben igual. '
    'Conviene ordenar la visa al mismo tiempo, y te ayudamos con ambas cosas.'),
   ('¿Cómo sé si tengo una orden de expulsión?',
    'Revisamos tu situación migratoria y te decimos si hay un procedimiento o una orden en tu contra, y qué plazos corren. '
    'Si ya te notificaron, escríbenos el mismo día por WhatsApp.'),
   ('Mi empresa quiere contratar a una persona extranjera. ¿Por dónde parto?',
    'Por el Diagnóstico Express: una sesión de 30 a 45 minutos y un informe escrito en 48 horas hábiles con lo que hay que ordenar.'),
  ],
 ),
 dict(
  slug='santiago',
  ciudad='Santiago',
  title='Asesoría migratoria y laboral en Santiago · Anteros Legal',
  desc=('Residencia temporal y definitiva, nacionalización, cédula vencida, trámites detenidos en el SERMIG y '
        'defensa ante expulsión y asesoría laboral en Santiago y la Región Metropolitana. Atención presencial con hora y por videollamada.'),
  eyebrow='Región Metropolitana',
  h1='Asesoría migratoria <em>en Santiago</em>',
  intro=('Atendemos a personas migrantes, familias y empresas de Santiago y la Región Metropolitana en persona, '
         'con hora, y por videollamada. La mayoría de las personas que acompañamos vive en Santiago.'),
  area=[{'@type': 'City', 'name': 'Santiago'},
        {'@type': 'AdministrativeArea', 'name': 'Región Metropolitana de Santiago'}],
  bloques=[
   ('Trámites migratorios', [
     ('Residencia temporal y prórrogas', 'Solicitud completa y bien presentada desde el inicio.'),
     ('Residencia definitiva', 'Te decimos cuándo postular y preparamos los documentos.'),
     ('Nacionalización', 'Por la vía general de cinco años o por la de dos años por vínculos con chilenos.'),
     ('Trámite detenido en el SERMIG', 'Más de seis meses sin respuesta: exigimos que la autoridad resuelva.'),
     ('Cédula vencida con residencia en trámite', 'Qué documento la mantiene vigente y qué hacer si te la rechazan.'),
     ('Defensa ante expulsión', 'Los plazos corren desde la notificación: escríbenos el mismo día.'),
   ]),
   ('Trabajo y derechos laborales', [
     ('Despido injustificado', 'Tienes 60 días hábiles desde el despido para reclamar. Revisamos la carta y lo que te deben.'),
     ('¿Te hicieron firmar la renuncia?', 'Sin ratificación ante ministro de fe no vale como renuncia. Vemos si corresponde reclamar.'),
     ('Finiquito y cotizaciones impagas', 'Reclamo ante la Inspección del Trabajo y cobro de AFP, salud y seguro de cesantía.'),
     ('Acoso laboral y Ley Karin', 'Denuncia con resguardo de tu situación migratoria.'),
     ('Demanda laboral', 'Si llega a juicio, la patrocina un abogado laboral habilitado en Chile de nuestra red.'),
   ]),
   ('Empresas', [
     ('Visa sujeta a contrato', 'Contratos y visas para tu equipo extranjero.'),
     ('Compliance migratorio', 'Diagnóstico Express de tu dotación extranjera, con informe en 48 horas hábiles.'),
     ('Constitución de empresas', 'Tu SpA o EIRL bien constituida desde el primer día.'),
   ]),
  ],
  extra=None,
  faq=[
   ('¿Atienden en persona en Santiago?',
    'Sí, con hora. El día, la hora y el lugar se confirman al agendar por WhatsApp (+56 9 4892 0125) o por Calendly.'),
   ('¿Puedo hacer todo el trámite sin ir a una oficina?',
    'Sí. La mayoría de los trámites ante el SERMIG se hace en línea, y te acompañamos por videollamada y WhatsApp en cada paso.'),
   ('Mi cédula venció y mi residencia está en trámite. ¿Sigue vigente?',
    'Según el artículo 43 de la Ley 21.325, la cédula mantiene su vigencia mientras tengas el certificado de residencia '
    'en trámite vigente. Lo explicamos en <a href="../columnas/cedula-vencida-residencia-en-tramite/">esta guía</a>.'),
   ('¿Cuándo puedo pedir la nacionalización chilena?',
    'Por regla general, cinco años después del estampado de la residencia temporal que originó tu definitiva, o dos años '
    'por vínculos con chilenos (artículo 85 de la Ley 21.325). Detalles en <a href="../columnas/nacionalizacion-chile-requisitos/">esta guía</a>.'),
   ('¿Ofrecen asesoría laboral o abogado laboral en Santiago?',
    'Sí. Revisamos despidos, renuncias, finiquitos y cotizaciones impagas, y te acompañamos ante la Inspección del Trabajo. '
    'Si el caso llega a juicio, lo patrocina un abogado laboral habilitado en Chile de nuestra red. Detalle en '
    '<a href="../servicios/#laboral">servicios laborales</a>.'),
   ('Mi visa venció. ¿Puedo reclamar contra mi empleador?',
    'Sí. Tus derechos laborales no dependen de tu situación migratoria: el sueldo, las cotizaciones y la indemnización se deben igual. '
    'Conviene ordenar la visa al mismo tiempo, y te ayudamos con ambas cosas.'),
   ('¿Cómo sé si tengo una orden de expulsión?',
    'Revisamos tu situación migratoria y te decimos si hay un procedimiento o una orden en tu contra, y qué plazos corren. '
    'Si ya te notificaron, escríbenos el mismo día por WhatsApp.'),
   ('Recibí una orden de expulsión. ¿Qué hago?',
    'Escríbenos de inmediato por WhatsApp: los plazos para reclamar corren desde la notificación.'),
  ],
 ),
 dict(
  slug='venezuela',
  ciudad='Venezuela',
  title='Trámites en Venezuela desde Chile y asesoría para venezolanos en Chile · Anteros Legal',
  desc=('Poderes, divorcios, herencias, documentos y filiación para familias LGBTI en Venezuela sin viajar, y '
        'residencias, nacionalización y salvoconducto para venezolanos en Chile.'),
  eyebrow='Venezuela y venezolanos en Chile',
  h1='Tus trámites en Venezuela, <em>sin viajar</em>',
  intro=('José Manuel Simons, abogado en Venezuela, lleva desde Chile trámites de derecho venezolano, con un abogado '
         'colaborador en Caracas para las gestiones presenciales. Y acompaña a venezolanas y venezolanos en sus '
         'trámites migratorios en Chile.'),
  area=[{'@type': 'Country', 'name': 'Venezuela'}, {'@type': 'City', 'name': 'Caracas'},
        {'@type': 'Country', 'name': 'Chile'}],
  bloques=[
   ('En Venezuela, desde Chile', [
     ('Filiación para familias LGBTI', 'Hijas e hijos de dos madres o dos padres, reconocidos como venezolanos.'),
     ('Poderes para Venezuela', 'Redacción y apostilla para que alguien actúe por ti allá.'),
     ('Divorcios y herencias', 'Trámites en Venezuela sin que tengas que viajar.'),
     ('Documentos y registros', 'Partidas, actas y registros ante las oficinas venezolanas.'),
   ]),
   ('Venezolanos en Chile', [
     ('Regularización y residencias', 'Residencia temporal, definitiva y sus prórrogas.'),
     ('Nacionalización chilena', 'Te decimos desde cuándo puedes pedirla.'),
     ('Salir de Chile sin pasaporte vigente', 'Documento de viaje para volver a Venezuela.'),
     ('Trámite detenido en el SERMIG', 'Más de seis meses sin respuesta: exigimos que la autoridad resuelva.'),
   ]),
  ],
  extra=('Experiencia',
         'José Manuel Simons promovió y ganó la sentencia 1187/2016 de la Sala Constitucional del Tribunal Supremo '
         'de Justicia, que reconoció a un niño como hijo de sus dos madres.'),
  faq=[
   ('¿Puedo hacer un trámite en Venezuela sin viajar?',
    'En muchos casos sí: con un poder apostillado desde Chile, documentos apostillados y un abogado colaborador en '
    'Caracas que hace las gestiones presenciales. No garantizamos resultados ni plazos de las oficinas venezolanas.'),
   ('¿Cómo salgo de Chile si mi pasaporte venezolano está vencido?',
    'Con el Documento de Viaje de la Cancillería venezolana, solo con destino a Venezuela, reconocido por la Resolución '
    'Exenta N° 559 de 2026. Antes de viajar conviene revisar si tienes una expulsión o un trámite pendiente. Detalles en '
    '<a href="../columnas/salvoconducto-salir-de-chile/">esta guía</a>.'),
   ('Mi hija o hijo tiene dos madres o dos padres. ¿Puede ser venezolano?',
    'Sí. La sentencia 1187/2016 abrió ese camino. Lo explicamos en '
    '<a href="../columnas/doble-maternidad-paternidad-venezuela/">esta guía</a>.'),
   ('¿Atienden a venezolanos en todo Chile?',
    'Sí. En persona en Punta Arenas y en Santiago, con hora, y por videollamada en todo Chile.'),
  ],
 ),
]


def ld(c):
    url = f'{SITE}/{c["slug"]}/'
    import re
    strip = lambda t: re.sub(r'<[^>]+>', '', t)
    graph = [
        {'@type': 'WebPage', '@id': url + '#pagina', 'url': url, 'name': strip(c['title']),
         'description': c['desc'], 'inLanguage': 'es-CL', 'dateModified': HOY,
         'about': {'@id': f'{SITE}/#firma'}},
        {'@type': ['LegalService', 'ProfessionalService'], '@id': f'{SITE}/#firma', 'name': 'Anteros Legal',
         'url': f'{SITE}/', 'telephone': '+56948920125', 'image': f'{SITE}/images/logo.jpg',
         'areaServed': c['area'],
         'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': f'Servicios en {c["ciudad"]}',
             'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'description': d,
                                 'areaServed': c['area'][0]}} for _, items in c['bloques'] for n, d in items]}},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q,
            'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in c['faq']]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Anteros Legal', 'item': f'{SITE}/'},
            {'@type': 'ListItem', 'position': 2, 'name': c['ciudad'], 'item': url}]},
    ]
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=1)


CSS = """
  :root{--negro:#0a0a0a;--marfil:#f5f0e8;--dorado:#b8963e;--gris:#5a5a5a;--gris-claro:#e8e4dc;--blanco:#fafaf7;}
  *,*::before,*::after{box-sizing:border-box;margin:0;padding:0;}
  body{font-family:'DM Sans',sans-serif;background:var(--blanco);color:var(--negro);overflow-x:hidden;line-height:1.6;}
  nav{position:fixed;top:0;left:0;right:0;z-index:100;display:flex;align-items:center;justify-content:space-between;padding:1.2rem 4%;background:rgba(250,250,247,0.95);backdrop-filter:blur(12px);border-bottom:1px solid rgba(184,150,62,0.15);}
  .nav-logo{display:flex;align-items:center;gap:0.7rem;text-decoration:none;color:var(--negro);}
  .nav-logo img{height:38px;}
  .nav-logo-text{font-family:'Cormorant Garamond',serif;font-size:1.3rem;font-weight:600;letter-spacing:0.05em;}
  .nav-links{display:flex;gap:2.5rem;list-style:none;align-items:center;}
  .nav-links a{text-decoration:none;color:var(--gris);font-size:0.85rem;letter-spacing:0.08em;text-transform:uppercase;}
  .nav-links a:hover{color:var(--dorado);}
  .nav-cta{background:var(--negro);color:var(--marfil)!important;padding:0.6rem 1.4rem;border-radius:2px;font-size:0.78rem!important;}
  header.hero{padding:9rem 7% 4rem;background:var(--marfil);}
  .eyebrow{display:flex;align-items:center;gap:0.8rem;font-size:0.72rem;letter-spacing:0.2em;text-transform:uppercase;color:var(--dorado);font-weight:500;margin-bottom:1.5rem;}
  .eyebrow::before{content:'';width:40px;height:1px;background:var(--dorado);}
  h1{font-family:'Cormorant Garamond',serif;font-size:clamp(2.4rem,5vw,4rem);font-weight:300;line-height:1.08;max-width:900px;}
  h1 em{font-style:italic;color:var(--dorado);}
  .intro{margin-top:1.4rem;font-size:1.05rem;color:var(--gris);max-width:680px;}
  .ctas{display:flex;gap:1rem;flex-wrap:wrap;margin-top:2rem;}
  .btn{display:inline-flex;align-items:center;padding:0.9rem 1.8rem;text-decoration:none;font-size:0.82rem;letter-spacing:0.1em;text-transform:uppercase;font-weight:500;border-radius:2px;border:1px solid var(--negro);}
  .btn-dark{background:var(--negro);color:var(--marfil);}
  .btn-line{color:var(--negro);}
  section{padding:4.5rem 7%;}
  .label{font-size:0.68rem;letter-spacing:0.25em;text-transform:uppercase;color:var(--dorado);font-weight:500;margin-bottom:0.8rem;}
  h2{font-family:'Cormorant Garamond',serif;font-size:clamp(1.8rem,3vw,2.4rem);font-weight:400;margin-bottom:2rem;}
  .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:2rem 3rem;}
  .item{border-top:1px solid var(--negro);padding-top:1rem;}
  .item h3{font-family:'Cormorant Garamond',serif;font-size:1.35rem;font-weight:600;margin-bottom:0.3rem;}
  .item p{font-size:0.92rem;color:var(--gris);}
  .nota{margin-top:2rem;font-size:0.85rem;color:var(--gris);}
  .alt{background:var(--marfil);}
  .faq{max-width:820px;}
  .faq h3{font-family:'Cormorant Garamond',serif;font-size:1.35rem;font-weight:600;margin:2rem 0 0.4rem;}
  .faq p{color:var(--gris);}
  a.in{color:var(--negro);text-decoration:underline;text-decoration-color:var(--dorado);text-underline-offset:3px;}
  .faq a,.extra a{color:var(--negro);text-decoration:underline;text-decoration-color:var(--dorado);text-underline-offset:3px;}
  .otras{display:flex;gap:1.5rem;flex-wrap:wrap;margin-top:1rem;}
  .otras a{color:var(--marfil);text-decoration:underline;text-decoration-color:var(--dorado);text-underline-offset:3px;}
  .cta-section{background:var(--negro);color:var(--marfil);}
  .cta-section h2{color:var(--marfil);margin-bottom:0.6rem;}
  .cta-section p{color:#bbb;margin-bottom:1.6rem;}
  .cta-section .btn{border-color:var(--marfil);}
  .cta-section .btn-dark{background:var(--marfil);color:var(--negro);}
  .cta-section .btn-line{color:var(--marfil);}
  footer{background:#060606;color:#777;padding:2rem 7%;font-size:0.78rem;display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;}
  footer a{color:#999;text-decoration:none;}
  @media(max-width:900px){.nav-links{display:none;}section{padding:3.5rem 5%;}header.hero{padding:7.5rem 5% 3rem;}}
"""


def page(c):
    e = html.escape
    bloques = ''
    for i, (tit, items) in enumerate(c['bloques']):
        cards = ''.join(f'<div class="item"><h3>{e(n)}</h3><p>{e(d)}</p></div>' for n, d in items)
        bloques += (f'<section{" class=\"alt\"" if i % 2 else ""}>\n  <p class="label">Servicios</p>\n'
                    f'  <h2>{e(tit)}</h2>\n  <div class="grid">{cards}</div>\n'
                    + (f'  <p class="nota">{FIRMA_NOTA}</p>\n' if i == len(c['bloques']) - 1 else '') + '</section>\n')
    extra = ''
    if c['extra']:
        extra = (f'<section class="extra">\n  <p class="label">{e(c["extra"][0])}</p>\n'
                 f'  <p style="max-width:760px;font-size:1.05rem">{c["extra"][1]}</p>\n</section>\n')
    faq = ''.join(f'<h3>{e(q)}</h3><p>{a}</p>' for q, a in c['faq'])
    otras = ' '.join(f'<a href="../{o["slug"]}/">{e(o["ciudad"])}</a>' for o in CIUDADES if o is not c)
    url = f'{SITE}/{c["slug"]}/'
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-1Z9K5XKKYJ"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-1Z9K5XKKYJ');</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(c['title'])}</title>
<meta name="description" content="{e(c['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/logo.jpg">
<meta property="og:locale" content="es_CL">
<meta property="og:site_name" content="Anteros Legal">
<script type="application/ld+json">
{ld(c)}
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=DM+Sans:wght@300;400;500&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<nav>
  <a href="../" class="nav-logo"><img src="../images/logonegro.jpg" alt="Anteros Legal"><span class="nav-logo-text">Anteros Legal</span></a>
  <ul class="nav-links">
    <li><a href="../">Inicio</a></li>
    <li><a href="../servicios/">Servicios</a></li>
    <li><a href="../la-firma/">La Firma</a></li>
    <li><a href="../expediente/">Expediente</a></li>
    <li><a href="{CAL}" class="nav-cta" target="_blank" rel="noopener">Agendar consulta</a></li>
  </ul>
</nav>
<header class="hero">
  <p class="eyebrow">{e(c['eyebrow'])}</p>
  <h1>{c['h1']}</h1>
  <p class="intro">{e(c['intro'])}</p>
  <div class="ctas"><a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Escribir por WhatsApp</a><a class="btn btn-line" href="{CAL}" target="_blank" rel="noopener">Agendar consulta</a></div>
</header>
{bloques}{extra}<section class="alt">
  <p class="label">Preguntas frecuentes</p>
  <h2>Lo que más nos preguntan en {e(c['ciudad'])}</h2>
  <div class="faq">{faq}</div>
</section>
<section class="cta-section">
  <h2>Cuéntanos tu caso</h2>
  <p>Te respondemos por WhatsApp y te decimos qué camino tomar. WhatsApp +56 9 4892 0125.</p>
  <div class="ctas" style="margin-top:0"><a class="btn btn-dark" href="{WA}" target="_blank" rel="noopener">Escribir por WhatsApp</a><a class="btn btn-line" href="{CAL}" target="_blank" rel="noopener">Agendar consulta</a></div>
  <p style="margin:2rem 0 0;font-size:0.85rem">También atendemos en: <span class="otras">{otras}</span></p>
</section>
<footer><span>© 2026 Anteros Legal · Punta Arenas · Santiago · Caracas</span><span><a href="../servicios/">Servicios</a> · <a href="../privacidad/">Privacidad</a></span></footer>
</body>
</html>
"""


if __name__ == '__main__':
    for c in CIUDADES:
        d = os.path.join(ROOT, c['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w').write(page(c))
        print('ok', c['slug'])
