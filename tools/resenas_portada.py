# -*- coding: utf-8 -*-
"""Reseñas reales de Google Business Profile para la portada (carrusel).

Fuente de verdad de las reseñas: el perfil de Google de Anteros Legal
(https://maps.app.goo.gl/CZPvUKYAx7fHDb2T6). El texto original está en español;
las traducciones (en, pt, fr, ht) son traducciones fieles del original.
Las reseñas de casos migratorios se publican con consentimiento de la persona.

Uso: lo llaman index.html (es) y tools/build_i18n.py (en/pt/fr/ht).
"""

ES, EN, PT, FR, HT = 'es', 'en', 'pt', 'fr', 'ht'

REVIEWS = [
    {
        'name': 'Arnaldo D. Santiago',
        'tag': {ES: 'Cliente', EN: 'Client', PT: 'Cliente', FR: 'Client', HT: 'Kliyan'},
        'text': {
            ES: 'Resolutivo y todo fue muy rápido.',
            EN: 'Decisive, and everything moved very fast.',
            PT: 'Resolutivo, e tudo foi muito rápido.',
            FR: 'Efficace, et tout a été très rapide.',
            HT: 'Efikas, epi tout bagay te ale trè vit.',
        },
    },
    {
        'name': 'María José Piñerúa',
        'tag': {ES: 'Caso migratorio', EN: 'Immigration case', PT: 'Caso migratório', FR: 'Dossier migratoire', HT: 'Dosye imigrasyon'},
        'text': {
            ES: 'José Manuel, de Anteros Legal, me acompañó en un trámite que se extendió casi dos años por demoras del Estado. Nunca soltó el caso, me explicó cada etapa y siempre respondió cuando tuve dudas. Hoy mi trámite migratorio ha finalizado satisfactoriamente, y se lo debo en buena parte a él. Lo recomiendo con confianza a cualquiera que necesite a alguien que de verdad se haga cargo.',
            EN: 'José Manuel, from Anteros Legal, stood by me through a process that dragged on for almost two years because of State delays. He never let go of the case, explained every stage to me and always answered when I had questions. Today my immigration process has been successfully completed, and I owe it in large part to him. I recommend him with confidence to anyone who needs someone who truly takes charge.',
            PT: 'José Manuel, da Anteros Legal, me acompanhou em um processo que se estendeu por quase dois anos por demoras do Estado. Nunca largou o caso, me explicou cada etapa e sempre respondeu quando tive dúvidas. Hoje meu processo migratório foi concluído com sucesso, e devo isso em boa parte a ele. Recomendo com confiança a qualquer pessoa que precise de alguém que realmente se encarregue.',
            FR: 'José Manuel, d’Anteros Legal, m’a accompagnée dans une démarche qui a duré près de deux ans à cause des lenteurs de l’État. Il n’a jamais lâché le dossier, m’a expliqué chaque étape et m’a toujours répondu quand j’avais des questions. Aujourd’hui, ma démarche migratoire a abouti avec succès, et je le lui dois en grande partie. Je le recommande en toute confiance à quiconque a besoin de quelqu’un qui prenne vraiment les choses en main.',
            HT: 'José Manuel, nan Anteros Legal, te akonpaye m nan yon pwosedi ki te dire prèske dezan akoz reta Leta. Li pa janm lage dosye a, li te eksplike m chak etap epi li te toujou reponn lè m te gen kesyon. Jodi a pwosedi imigrasyon mwen an fini avèk siksè, e se an gran pati gras a li. Mwen rekòmande l avèk konfyans bay nenpòt moun ki bezwen yon moun ki vrèman pran ka a an chaj.',
        },
    },
    {
        'name': 'Jesús Silva',
        'tag': {ES: 'Caso migratorio', EN: 'Immigration case', PT: 'Caso migratório', FR: 'Dossier migratoire', HT: 'Dosye imigrasyon'},
        'text': {
            ES: 'Estoy muy agradecido por los servicios legales de la firma. A pesar de las demoras propias del sistema de extranjería, siempre Jose ha estado presente. Recomendado 100%.',
            EN: 'I am very grateful for the firm’s legal services. Despite the delays inherent to the immigration system, Jose has always been there. Recommended 100%.',
            PT: 'Sou muito grato pelos serviços jurídicos do escritório. Apesar das demoras próprias do sistema de imigração, o Jose sempre esteve presente. Recomendado 100%.',
            FR: 'Je suis très reconnaissant envers le cabinet pour ses services juridiques. Malgré les lenteurs propres au système d’immigration, Jose a toujours été présent. Recommandé à 100 %.',
            HT: 'Mwen trè rekonesan pou sèvis legal kabinè a. Malgre reta ki nan sistèm imigrasyon an, Jose toujou la. Mwen rekòmande l 100%.',
        },
    },
    {
        'name': 'Zaideé Sequera',
        'tag': {ES: 'Caso migratorio', EN: 'Immigration case', PT: 'Caso migratório', FR: 'Dossier migratoire', HT: 'Dosye imigrasyon'},
        'text': {
            ES: 'Excelente, totalmente recomendado. José Manuel Simons ha llevado mi caso migratorio con un profesionalismo, compromiso y humanidad excepcionales. Desde el primer momento me ha explicado cada etapa con mucha claridad y transparencia, manteniéndome siempre al tanto de los avances y respondiendo con rapidez y estrategia ante cada desafío burocrático. Se nota que realmente se preocupa por sus clientes y busca las mejores soluciones legales sin rodeos. Estoy muy agradecida por su respaldo constante y su dedicación. ¡100% recomendado!',
            EN: 'Excellent, highly recommended. José Manuel Simons handled my immigration case with exceptional professionalism, commitment and humanity. From the very first moment he explained every stage to me with great clarity and transparency, keeping me informed of every development and responding quickly and strategically to each bureaucratic challenge. It is clear he truly cares about his clients and seeks the best legal solutions without beating around the bush. I am very grateful for his constant support and dedication. 100% recommended!',
            PT: 'Excelente, totalmente recomendado. José Manuel Simons conduziu o meu caso migratório com profissionalismo, compromisso e humanidade excepcionais. Desde o primeiro momento explicou-me cada etapa com muita clareza e transparência, mantendo-me sempre a par dos avanços e respondendo com rapidez e estratégia a cada desafio burocrático. Percebe-se que realmente se preocupa com os seus clientes e busca as melhores soluções jurídicas sem rodeios. Estou muito grata pelo seu apoio constante e dedicação. Recomendado 100%!',
            FR: 'Excellent, pleinement recommandé. José Manuel Simons a suivi mon dossier migratoire avec un professionnalisme, un engagement et une humanité exceptionnels. Dès le premier instant, il m’a expliqué chaque étape avec beaucoup de clarté et de transparence, me tenant toujours informée des avancées et répondant avec rapidité et stratégie à chaque obstacle administratif. On sent qu’il se soucie réellement de ses clients et qu’il cherche les meilleures solutions juridiques, sans détour. Je suis très reconnaissante de son soutien constant et de son dévouement. 100 % recommandé !',
            HT: 'Ekselan, mwen rekòmande l nèt. José Manuel Simons te okipe dosye imigrasyon mwen ak yon pwofesyonalis, yon angajman ak yon imanite ki pa ordinè. Depi premye moman an, li te eksplike m chak etap ak anpil klète ak transparans, li te toujou enfòme m sou pwogrè yo, epi li te reponn vit ak yon bon estrateji a chak defi administratif. Ou ka wè li reyèlman okipe kliyan li yo epi li chache pi bon solisyon legal yo san detou. Mwen trè rekonesan pou sipò konstan li ak devouman l. 100% rekòmande!',
        },
    },
    {
        'name': 'La Ofelia Restobar',
        'tag': {ES: 'Empresa cliente', EN: 'Business client', PT: 'Empresa cliente', FR: 'Entreprise cliente', HT: 'Antrepriz kliyan'},
        'text': {
            ES: 'Anteros fue parte principal de la confirmación de nuestra empresa y fundación. Un apoyo fundamental, muy agradecidos.',
            EN: 'Anteros was a key part of confirming our company and foundation. Fundamental support, and we are very grateful.',
            PT: 'A Anteros foi parte principal na confirmação da nossa empresa e fundação. Um apoio fundamental, muito gratos.',
            FR: 'Anteros a joué un rôle essentiel dans la confirmation de notre société et de notre fondation. Un soutien fondamental, nous sommes très reconnaissants.',
            HT: 'Anteros te yon gwo pati nan konfimasyon konpayi nou ak fondasyon nou an. Yon sipò fondamantal, nou trè rekonesan.',
        },
    },
]

LABELS = {
    ES: {'more': 'Leer completa', 'less': 'Ver menos', 'src': 'Ver todas las reseñas en Google ↗', 'prev': 'Reseña anterior', 'next': 'Reseña siguiente',
         'aria': 'Reseñas de clientes en Google', 'stars': '5 de 5 estrellas', 'dot': 'Reseña'},
    EN: {'note': 'Reviews written in Spanish on Google; translated.', 'more': 'Read more', 'less': 'Show less', 'src': 'Read all reviews on Google ↗', 'prev': 'Previous review', 'next': 'Next review',
         'aria': 'Client reviews on Google', 'stars': '5 out of 5 stars', 'dot': 'Review'},
    PT: {'note': 'Avaliações escritas em espanhol no Google; traduzidas.', 'more': 'Ler completa', 'less': 'Ver menos', 'src': 'Ver todas as avaliações no Google ↗', 'prev': 'Avaliação anterior', 'next': 'Próxima avaliação',
         'aria': 'Avaliações de clientes no Google', 'stars': '5 de 5 estrelas', 'dot': 'Avaliação'},
    FR: {'note': 'Avis rédigés en espagnol sur Google ; traduits.', 'more': 'Lire la suite', 'less': 'Voir moins', 'src': 'Voir tous les avis sur Google ↗', 'prev': 'Avis précédent', 'next': 'Avis suivant',
         'aria': 'Avis clients sur Google', 'stars': '5 étoiles sur 5', 'dot': 'Avis'},
    HT: {'note': 'Avi yo ekri an panyòl sou Google; nou tradui yo.', 'more': 'Li tout', 'less': 'Wè mwens', 'src': 'Gade tout avi yo sou Google ↗', 'prev': 'Avi anvan an', 'next': 'Avi apre a',
         'aria': 'Avi kliyan sou Google', 'stars': '5 sou 5 zetwal', 'dot': 'Avi'},
}

GBP_URL = 'https://maps.app.goo.gl/CZPvUKYAx7fHDb2T6'

SCRIPT = """<script>
(function () {
  document.querySelectorAll('.rev').forEach(function (root) {
    var track = root.querySelector('.rev-track');
    var cards = Array.prototype.slice.call(track.children);
    var dots = root.querySelector('.rev-dots');
    var prev = root.querySelector('.rev-prev');
    var next = root.querySelector('.rev-next');
    var label = root.getAttribute('data-dot') || '';
    function step() {
      return cards.length > 1 ? cards[1].offsetLeft - cards[0].offsetLeft : track.clientWidth;
    }
    cards.forEach(function (card, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', label + ' ' + (i + 1) + ' / ' + cards.length);
      b.addEventListener('click', function () {
        track.scrollTo({ left: i * step(), behavior: 'smooth' });
      });
      dots.appendChild(b);
    });
    function update() {
      var max = track.scrollWidth - track.clientWidth;
      var idx = Math.min(Math.max(Math.round(track.scrollLeft / step()), 0), cards.length - 1);
      Array.prototype.forEach.call(dots.children, function (d, j) {
        d.setAttribute('aria-current', j === idx ? 'true' : 'false');
      });
      prev.disabled = track.scrollLeft <= 2;
      next.disabled = track.scrollLeft >= max - 2;
    }
    prev.addEventListener('click', function () { track.scrollBy({ left: -step(), behavior: 'smooth' }); });
    next.addEventListener('click', function () { track.scrollBy({ left: step(), behavior: 'smooth' }); });
    track.addEventListener('scroll', function () { window.requestAnimationFrame(update); }, { passive: true });
    window.addEventListener('resize', update);
    update();
  });
  document.querySelectorAll('.rev-more').forEach(function (b) {
    var more = b.textContent, less = b.getAttribute('data-less');
    b.setAttribute('aria-expanded', 'false');
    b.addEventListener('click', function () {
      var open = b.previousElementSibling.classList.toggle('rev-open');
      b.textContent = open ? less : more;
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
})();
</script>"""


def block(lang):
    """Bloque HTML del carrusel de reseñas en el idioma indicado (sin el grid del caso)."""
    L = LABELS[lang]
    cards = '\n'.join(
        f'''      <article class="rev-card">
        <div class="rev-stars" role="img" aria-label="{L['stars']}">★★★★★</div>
        <p class="rev-text{' rev-clamp' if len(r['text'][lang]) > 240 else ''}">“{r['text'][lang]}”</p>{f'<button type="button" class="rev-more" data-less="{L["less"]}">{L["more"]}</button>' if len(r['text'][lang]) > 240 else ''}
        <div class="rev-meta"><span class="rev-name">{r['name']}</span><span class="rev-tag">{r['tag'][lang]}</span></div>
      </article>'''
        for r in REVIEWS
    )
    return f'''<div class="rev" data-dot="{L['dot']}" role="region" aria-roledescription="carrusel" aria-label="{L['aria']}">
  <div class="rev-head">
    <a class="rev-source" href="{GBP_URL}" target="_blank" rel="noopener">{L['src']}</a>
    <div class="rev-nav">
      <button type="button" class="rev-prev" aria-label="{L['prev']}">←</button>
      <button type="button" class="rev-next" aria-label="{L['next']}">→</button>
    </div>
  </div>
  <div class="rev-track" tabindex="0">
{cards}
  </div>
  <div class="rev-dots"></div>
{f'<p class="rev-note">{L["note"]}</p>' if 'note' in L else ''}
</div>
{SCRIPT}'''
