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
HOY = '2026-12-20'
HOY_TXT = '20 de diciembre de 2026'
EXP = '../expediente/'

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
  extra=None,
  datos=dict(
   label='Datos de Magallanes · Expediente Migratorio 2026',
   h2='Lo que muestran los datos oficiales de Magallanes',
   dek=('Cifras que obtuvimos por Ley de Transparencia y con bases públicas del INE y del Poder Judicial. '
        'Sirven para saber qué esperar de tu trámite en la región.'),
   cards=[
    ('+132%', 'creció la población nacida en el extranjero en Punta Arenas entre los censos 2017 y 2024. '
              'Hoy son 7.991 personas: el 72,7% de los inmigrantes de la región.', 'INE, Censo 2017–2024'),
    ('51 de 295', 'expulsiones administrativas cumplidas en Magallanes entre 2022 y noviembre de 2026, '
                  'frente a 295 decretadas entre 2022 y junio de 2026.', 'SERMIG y PDI'),
    ('18,2%', 'de las residencias definitivas resueltas en Magallanes en 2026 fueron rechazadas: '
              'cuarta alza seguida desde 2,4%.', 'SERMIG'),
    ('28 → 4', 'cartas de nacionalización otorgadas en Magallanes: 28 en 2021 y 4 en 2025.', 'SERMIG'),
    ('0 de 158', 'recursos de protección migratorios acogidos por la Corte de Apelaciones de Punta Arenas '
                 'desde 2024, en 158 fallos de fondo.', 'Poder Judicial en Números, cálculo propio'),
    ('20%', 'de las actuaciones de la Dirección del Trabajo con trabajadores extranjeros en Magallanes son '
            'por licencias médicas que el empleador no recibió. En el país, 9%.', 'Dirección del Trabajo, 2025'),
   ],
   pie=('Fuente: <a href="../expediente/#magallanes">Expediente Migratorio 2026</a>, con respuestas oficiales '
        'de organismos del Estado. Ahí están las series completas y los documentos de cada cifra.'),
  ),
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
   ('¿Cuántas expulsiones se cumplen en Magallanes?',
    'Pocas. Entre 2022 y junio de 2026 se decretaron 295 expulsiones administrativas en la región, y entre 2022 y '
    'noviembre de 2026 se cumplieron 51, según el SERMIG y la PDI. Que no se cumplan no anula el decreto: si tienes '
    'uno, sigue vigente y conviene revisarlo. Los datos están en el <a href="../expediente/#magallanes">Expediente Migratorio 2026</a>.'),
   ('Mi cédula venció y mi residencia está en trámite. ¿La Municipalidad de Punta Arenas me da beneficios?',
    'Según su respuesta al Expediente Migratorio 2026, la Municipalidad de Punta Arenas exige cédula vigente para sus '
    'beneficios sociales y no acepta el comprobante de residencia en trámite. Aun así, la cédula mantiene su vigencia '
    'mientras tengas el certificado de residencia en trámite vigente (artículo 43 de la Ley 21.325): te ayudamos a acreditarlo.'),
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
  datos=dict(
   label='Datos de la Región Metropolitana · Expediente Migratorio 2026',
   h2='Lo que muestran los datos oficiales de Santiago',
   dek=('Cifras que obtuvimos por Ley de Transparencia y con bases públicas del INE. '
        'Sirven para saber qué esperar de tu trámite en la región.'),
   cards=[
    ('964.835', 'personas nacidas en el extranjero viven en la Región Metropolitana: el 60% de la población '
                'inmigrante del país, y casi el doble que en 2017 (+98%).', 'INE, Censo 2024'),
    ('+57%', 'creció la población inmigrante de la comuna de Santiago entre 2017 y 2024, hasta 176.956 personas. '
             'San Miguel creció 401% y Lampa, 359%.', 'INE, Censo 2017–2024'),
    ('58%', 'de las expulsiones cumplidas en Chile entre enero y noviembre de 2026 fueron en la Región '
            'Metropolitana: 1.365 de 2.343. En todo 2025 fueron 623.', 'PDI'),
    ('66%', 'de las personas que atendió la Municipalidad de Santiago en 2024 estaba en situación migratoria '
            'irregular. El 75% eran mujeres.', 'Municipalidad de Santiago'),
    ('2.253', 'atenciones del Programa Migrantes de San Miguel en 2025 (724 en 2022), a cargo de una sola '
              'persona. Ese municipio acepta el certificado de residencia en trámite cuando la cédula venció.',
     'Municipalidad de San Miguel'),
    ('263.158', 'solicitudes de residencia pendientes en todo Chile al cierre de 2025. El 26,7% de las '
                'definitivas en trámite son de menores de edad.', 'SERMIG, Reporte 5'),
   ],
   pie=('Fuente: <a href="../expediente/#regiones">Expediente Migratorio 2026</a>, con respuestas oficiales '
        'de organismos del Estado. Ahí está la ficha de la Región Metropolitana y la de cada comuna consultada.'),
  ),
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
   ('¿Cuántas personas migrantes viven en Santiago y la Región Metropolitana?',
    'Según el Censo 2024, 964.835 personas nacidas en el extranjero viven en la Región Metropolitana, el 60% del total '
    'del país. En la comuna de Santiago son 176.956. Más datos por comuna en el '
    '<a href="../expediente/#ciudades">Expediente Migratorio 2026</a>.'),
   ('Mi cédula venció. ¿Los municipios de Santiago me atienden igual?',
    'Depende del municipio. San Miguel informó que acepta el certificado de residencia en trámite cuando la cédula '
    'venció; Estación Central informó que solo orienta y no entrega beneficios. La cédula mantiene su vigencia mientras '
    'tengas el certificado de residencia en trámite vigente (artículo 43 de la Ley 21.325).'),
  ],
 ),
 dict(
  slug='venezuela',
  ciudad='Venezuela',
  autor_rol='abogado en Venezuela y fundador de Anteros Legal',
  title='Trámites en Venezuela desde Chile y asesoría para venezolanos en Chile · Anteros Legal',
  desc=('Poderes, divorcios, herencias, documentos y filiación para familias LGBTIQ+ en Venezuela sin viajar; '
        'el estado de los derechos LGBTIQ+ en Venezuela en 2026, y residencias y nacionalización para venezolanos en Chile.'),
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
  extra=None,
  secciones=[dict(
   id='lgbtiq',
   label='Derechos LGBTIQ+ en Venezuela · diciembre de 2026',
   h2='Dónde están hoy los derechos LGBTIQ+ en Venezuela',
   html=(
    '<p class="lead"><strong>En Venezuela no hay matrimonio igualitario, ni unión civil, ni una ley o un procedimiento '
    'para reconocer la identidad de género de las personas trans.</strong> Sí está reconocida la protección '
    'constitucional contra la discriminación por orientación sexual (2008) y la filiación de hijas e hijos de dos '
    'madres o dos padres (2016), y desde 2023 ya no es delito la homosexualidad en la Fuerza Armada. Las demás '
    'demandas siguen sin sentencia en la Sala Constitucional del Tribunal Supremo de Justicia, varias desde hace '
    'más de diez años.</p>'
    '<div class="tabla"><table><thead><tr><th>Tema</th><th>Situación</th><th>Qué se hizo y en qué va</th></tr></thead><tbody>'
    '<tr><td>No discriminación por orientación sexual</td><td><span class="st si">Reconocida · 2008</span></td>'
    '<td>Sentencia 190 de la Sala Constitucional, que interpretó el artículo 21 de la Constitución a pedido de la '
    'asociación Unión Afirmativa. No hay un procedimiento para denunciar la discriminación.</td></tr>'
    '<tr><td>Hijas e hijos de dos madres o dos padres</td><td><span class="st si">Reconocidos · 2016</span></td>'
    '<td>Sentencia 1187 de la Sala Constitucional, del 15 de diciembre de 2016, en el amparo que patrocinó José Manuel '
    'Simons. La aclaratoria solicitada sobre otras configuraciones familiares sigue sin respuesta.</td></tr>'
    '<tr><td>Homosexualidad en la Fuerza Armada</td><td><span class="st si">Despenalizada · 2023</span></td>'
    '<td>José Manuel Simons redactó con Venezuela Igualitaria la acción de nulidad del artículo 565 del Código Orgánico '
    'de Justicia Militar (2016). La Sala Constitucional anuló esa norma en marzo de 2023 (sentencia 128), a solicitud de '
    'la Defensoría del Pueblo.</td></tr>'
    '<tr><td>Matrimonio igualitario</td><td><span class="st no">No existe</span></td>'
    '<td>El Proyecto de Ley de Matrimonio Civil Igualitario, co-redactado por José Manuel Simons, se presentó por '
    'iniciativa popular el 31 de enero de 2014, con 47 organizaciones y más de 21.000 firmas. La Asamblea Nacional '
    'nunca lo discutió. La acción por omisión legislativa (2016) está en etapa de sentencia desde 2017.</td></tr>'
    '<tr><td>Artículo 44 del Código Civil (matrimonio solo entre un hombre y una mujer)</td><td><span class="st no">Vigente</span></td>'
    '<td>La acción de nulidad presentada en enero de 2015 está sin sentencia desde 2016.</td></tr>'
    '<tr><td>Identidad de género de las personas trans</td><td><span class="st no">Sin ley ni procedimiento</span></td>'
    '<td>Acción constitucional presentada el 6 de abril de 2017 por Divas de Venezuela y Venezuela Igualitaria, con '
    'José Manuel Simons en la dirección jurídica. Está en etapa de sentencia desde 2017.</td></tr>'
    '<tr><td>Ley contra la discriminación</td><td><span class="st no">Sin ley integral</span></td>'
    '<td>El 13 de mayo de 2026 se presentó ante la Asamblea Nacional un anteproyecto de Ley Orgánica contra toda Forma '
    'de Discriminación.</td></tr>'
    '</tbody></table></div>'
    '<p>En 2019 José Manuel Simons llevó a la Comisión Interamericana de Derechos Humanos una petición contra Venezuela '
    'por el retardo procesal en cinco de estas causas. El 29 de octubre de 2026, organizaciones LGBTIQ+ se reunieron en '
    'el Tribunal Supremo con la magistrada ponente para pedir sentencia; según Venezuela Igualitaria, no hubo '
    'compromisos concretos.</p>'
    '<p><strong>Si tu hija o hijo nació en Chile o en otro país con dos madres o dos padres</strong>, puede inscribirse '
    'como venezolano con la sentencia 1187/2016 como base. Lo explicamos en '
    '<a href="../columnas/doble-maternidad-paternidad-venezuela/">esta guía</a> y en '
    '<a href="../columnas/derechos-lgbtiq-venezuela-2026/">el balance completo de 2026</a>.</p>'
    '<p class="fuentes">Fuentes: sentencias 190/2008, 1187/2016 y 128/2023 de la Sala Constitucional del TSJ '
    '(<a href="https://accesoalajusticia.org/nulidad-unico-aparte-articulo-565-cojm-tipificaba-delito-relaciones-sexuales-adultos-del-mismo-sexo-alguno-participantes-sea-miembro-de-la-fuerza-armada/" target="_blank" rel="noopener">ficha de la sentencia 128/2023</a>); '
    '<a href="https://www.venezuelaigualitaria.org/2026/10/organizaciones-lgbtiq-exigen-al-tsj.html" target="_blank" rel="noopener">Venezuela Igualitaria, 30 de octubre de 2026</a> y '
    '<a href="https://www.venezuelaigualitaria.org/2026/05/que-esta-en-juego-claves-de-la-reunion.html" target="_blank" rel="noopener">29 de mayo de 2026</a>; '
    'informes de José Manuel Simons a la CIDH sobre los derechos LGBTI en Venezuela (2017, 2018 y 2020).</p>'
   ),
  )],
  datos=dict(
   label='Venezolanos en Chile · Expediente Migratorio 2026',
   h2='Lo que muestran los datos oficiales sobre venezolanos en Chile',
   dek='Respuestas de transparencia y fallos que explican por qué tantos trámites de venezolanos terminan en tribunales.',
   cards=[
    ('2,4%', 'de las 111.899 visas de Responsabilidad Democrática pedidas entre 2020 y 2021 fueron otorgadas: 2.711. '
             'Se denegaron 105.270.', 'Cancillería, Sistema de Atención Consular'),
    ('7.012', 'expulsiones administrativas decretadas a personas venezolanas en 2020 y 2021. La PDI ejecutó 97 en 2020 '
              'y 260 entre enero y noviembre de 2021, sumando administrativas y judiciales.', 'SERMIG y PDI'),
    ('53', 'personas venezolanas expulsadas el 6 de junio de 2021, 34 de ellas en un fin de semana, con las Cortes '
           'cerradas. Los tribunales anularon después muchas de esas órdenes, casi siempre cuando la persona ya había sido deportada.',
     'Human Rights Watch, julio de 2021'),
   ],
   pie=('Fuente: <a href="../expediente/#antes">Expediente Migratorio 2026, «Antes de 2026»</a>, y '
        '<a href="https://www.hrw.org/es/news/2021/07/28/chile-sentencias-protegen-los-derechos-de-venezolanos-deportados" '
        'target="_blank" rel="noopener">Human Rights Watch</a>.'),
  ),
  faq=[
   ('¿Puedo hacer un trámite en Venezuela sin viajar?',
    'En muchos casos sí: con un poder apostillado desde Chile, documentos apostillados y un abogado colaborador en '
    'Caracas que hace las gestiones presenciales. No garantizamos resultados ni plazos de las oficinas venezolanas.'),
   ('¿Cómo salgo de Chile si mi pasaporte venezolano está vencido?',
    'Con el Documento de Viaje de la Cancillería venezolana, solo con destino a Venezuela, reconocido por la Resolución '
    'Exenta N° 559 de 2026. Antes de viajar conviene revisar si tienes una expulsión o un trámite pendiente. Detalles en '
    '<a href="../columnas/salvoconducto-salir-de-chile/">esta guía</a>.'),
   ('Mi hija o hijo tiene dos madres o dos padres. ¿Puede ser venezolano?',
    'Sí. La sentencia 1187/2016 de la Sala Constitucional, que patrocinó José Manuel Simons, reconoció a un niño como '
    'hijo de sus dos madres. Con ese precedente se pide la inscripción en el Registro Civil venezolano. Lo explicamos en '
    '<a href="../columnas/doble-maternidad-paternidad-venezuela/">esta guía</a>.'),
   ('¿Hay matrimonio igualitario en Venezuela?',
    'No. El artículo 44 del Código Civil limita el matrimonio a un hombre y una mujer, y no existe unión civil. El proyecto '
    'de ley presentado por iniciativa popular en 2014 nunca se discutió, y las demandas ante la Sala Constitucional '
    '(2015 y 2016) siguen sin sentencia. En Chile, en cambio, el matrimonio igualitario rige desde 2022 (Ley 21.400).'),
   ('¿Una persona trans puede cambiar su sexo en la cédula venezolana?',
    'No. Venezuela no tiene una ley ni un procedimiento de reconocimiento de la identidad de género. La acción presentada '
    'en 2017 por Divas de Venezuela y Venezuela Igualitaria ante la Sala Constitucional sigue en etapa de sentencia.'),
   ('¿Es delito la homosexualidad en Venezuela?',
    'No. La última norma que la castigaba, el artículo 565 del Código Orgánico de Justicia Militar, aplicable a militares, '
    'fue anulada por la Sala Constitucional en marzo de 2023.'),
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
         'about': {'@id': f'{SITE}/#firma'},
         'author': {'@id': f'{SITE}/#fundador'},
         'isBasedOn': {'@type': 'Report', 'name': 'Expediente Migratorio 2026', 'url': f'{SITE}/expediente/',
                       'author': {'@id': f'{SITE}/#fundador'}}},
        {'@type': 'Person', '@id': f'{SITE}/#fundador', 'name': 'José Manuel Simons Domínguez',
         'jobTitle': 'Fundador de Anteros Legal', 'url': f'{SITE}/la-firma/',
         'sameAs': ['https://www.linkedin.com/in/josemanuelsimons/']},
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
  .byline{margin-top:1.6rem;font-size:0.82rem;color:var(--gris);}
  .byline a{color:var(--negro);text-decoration:underline;text-decoration-color:var(--dorado);text-underline-offset:3px;}
  .dek{max-width:720px;color:var(--gris);margin:-1.2rem 0 2rem;}
  .datos{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:2rem 3rem;}
  .dato{border-top:2px solid var(--dorado);padding-top:0.9rem;}
  .dato b{display:block;font-family:'Cormorant Garamond',serif;font-size:2.4rem;font-weight:500;line-height:1.05;margin-bottom:0.4rem;}
  .dato p{font-size:0.92rem;color:var(--negro);}
  .dato small{display:block;margin-top:0.5rem;font-size:0.72rem;letter-spacing:0.08em;text-transform:uppercase;color:var(--gris);}
  .pie{margin-top:2rem;font-size:0.85rem;color:var(--gris);max-width:760px;}
  .pie a,.sec a{color:var(--negro);text-decoration:underline;text-decoration-color:var(--dorado);text-underline-offset:3px;}
  .sec{max-width:980px;}
  .sec p{margin-bottom:1rem;}
  .sec .lead{font-size:1.08rem;max-width:820px;}
  .tabla{overflow-x:auto;margin:1.8rem 0;}
  .tabla table{width:100%;border-collapse:collapse;font-size:0.9rem;min-width:640px;}
  .tabla th{text-align:left;font-size:0.7rem;letter-spacing:0.12em;text-transform:uppercase;color:var(--gris);font-weight:500;padding:0.6rem 0.8rem;border-bottom:1px solid var(--negro);}
  .tabla td{vertical-align:top;padding:0.8rem;border-bottom:1px solid var(--gris-claro);}
  .tabla td:first-child{font-weight:500;width:26%;}
  .st{display:inline-block;font-size:0.72rem;letter-spacing:0.06em;padding:0.2rem 0.5rem;border-radius:2px;white-space:nowrap;}
  .st.si{background:#e7efe3;color:#2f5a22;}
  .st.no{background:#f3e3df;color:#7a2a1d;}
  .fuentes{font-size:0.8rem;color:var(--gris);}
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
    datos = ''
    if c.get('datos'):
        dd = c['datos']
        cards = ''.join(f'<div class="dato"><b>{e(n)}</b><p>{e(t)}</p><small>{e(f)}</small></div>'
                        for n, t, f in dd['cards'])
        datos = (f'<section class="alt" id="datos">\n  <p class="label">{e(dd["label"])}</p>\n'
                 f'  <h2>{e(dd["h2"])}</h2>\n  <p class="dek">{e(dd["dek"])}</p>\n'
                 f'  <div class="datos">{cards}</div>\n  <p class="pie">{dd["pie"]}</p>\n</section>\n')
    secciones = ''
    for sc in c.get('secciones', []):
        secciones += (f'<section id="{sc["id"]}">\n  <p class="label">{e(sc["label"])}</p>\n'
                      f'  <h2>{e(sc["h2"])}</h2>\n  <div class="sec">{sc["html"]}</div>\n</section>\n')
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
  <p class="byline">Actualizado el {HOY_TXT} · Por <a href="../la-firma/">José Manuel Simons Domínguez</a>, {e(c.get('autor_rol', 'fundador de Anteros Legal y autor del Expediente Migratorio 2026'))}</p>
</header>
{bloques}{secciones}{datos}{extra}<section>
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
