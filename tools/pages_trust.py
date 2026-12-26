# -*- coding: utf-8 -*-
"""Сторінки довіри (роботи, доставка й оплата, про нас, контакти, конфіденційність) трьома мовами
і українські посадкові: пара, родина, тварина. Викликається з build_pages.py.
Пишемо лише те, що справді є: без вигаданих відгуків, цифр, імен і гарантій."""
import re
import chrome
from i18n_privacy import PRIVACY

WORKS, SHIP, ABOUT, CONTACT, PRIV = chrome.WORKS, chrome.SHIP, chrome.ABOUT, chrome.CONTACT, chrome.PRIV
M = f'<a href="mailto:{chrome.MAIL}">{chrome.MAIL}</a>'
HOMEN = {"uk": "Головна", "en": "Home", "fr": "Accueil"}


def _zoom(img, w, h, big, bw, bh, alt, label):
    return (f'<a class="canvas" href="{big}" data-pswp-width="{bw}" data-pswp-height="{bh}"><img src="{img}" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
            f'<span class="zoom">{chrome.icon("zoom")}{label}</span></a>')


def _out(H, key, title, desc, name, body, ld=(), wide=False):
    p = H.u(key)
    crumbs = [(HOMEN[H.LANG], H.HOME[H.LANG]), (name, p)]
    inner = f'{H.crumbs_html(crumbs)}{body}'
    main = f'<main class="band"><div class="wrap">{inner}</div></main>' if wide else f'<main class="band"><article class="narrow">{inner}</article></main>'
    return H.page(p, title, desc, main, [*ld, H.crumbs_ld(crumbs)])


T = {
 "uk": dict(
  works=dict(t="Роботи: портрети з сумних фото — Кислі пички", d="Справжні портрети, намальовані з сумних фото: картина фарбами, робота пастеллю і реакція людини. Роздивись мазки крупним планом.", n="Роботи",
    h="Роботи", lead="Тут лише справжні картини. Натисни на будь-яку, щоб роздивитися мазки. Нові додаємо тоді, коли погодились і замовник, і людина на портреті, тому їх поки небагато.",
    z="Роздивитись",
    a=("Селфі з-під ковдри", "Прийшло фото: окуляри, чокер, погляд «не чіпайте мене». Окуляри стали жовтими й зайняли півобличчя, волосся пофіолетовіло, а чокер почав капати.", "Портрет фарбами на полотні: жовті окуляри, фіолетове волосся"),
    b=("Аня та її гора", "Пастель на полотні. Гора велика й чорна, але хто на ній головний, видно одразу. Поруч на столі палітра, якою працював художник.", "Пастель на полотні: дівчина і її гора, на столі художника"),
    c=("Полотно й рука для масштабу", "Так портрет виглядає в кімнаті, при звичайній лампі, без студійного світла й обробки.", "Рука художника поруч із портретом фарбами на полотні"),
    e=("Та сама реакція", "Людина побачила свій портрет по відеозв'язку. Заради цього все й робиться.", "Людина сміється, побачивши свій портрет"),
    cta="Маєш фото, яке проситься на полотно?"),
  ship=dict(t="Доставка й оплата — Кислі пички", d="Як оплатити портрет, скільки він їде Новою поштою, коли художник береться до роботи і що робити, якщо з посилкою щось не так.", n="Доставка й оплата",
    b="""<h1>Доставка й оплата</h1>
  <p>Коротко: на сайті нічого не платиш. Спершу пишемо тобі на email, узгоджуємо сюжет і суму, потім оплата, потім фарби.</p>
  <h2>Як проходить замовлення</h2>
  <ol>
    <li><b>Надсилаєш форму</b> з фото й кількома словами про людину. На пошту приходить лист із номером замовлення.</li>
    <li><b>Ми пишемо</b> і узгоджуємо деталі та оплату. Якщо фото не підходить, скажемо одразу.</li>
    <li><b>Художник малює</b> 3–5 днів після оплати. Терміново за 48 годин: +666 ₴.</li>
    <li><b>Картина їде до тебе</b> Новою поштою. Напишемо, коли відправили.</li>
  </ol>
  <h2>Скільки коштує</h2>
  {PRICES}
  <p>Олія, акрил і пастель коштують однаково, підрамник уже в ціні. Кількість людей на портреті на ціну не впливає.</p>
  <h2>Доставка</h2>
  <p>По Україні: Нова пошта, зазвичай 1–3 дні, за тарифом перевізника. Вкажи у формі місто й відділення. За кордон теж надсилаємо, вартість рахуємо під твою адресу й називаємо до оплати.</p>
  <p>Якщо це сюрприз, вкажи себе отримувачем. Людині на фото ми не пишемо й не телефонуємо.</p>
  <h2>Якщо щось не так</h2>
  <p>Відкрий посилку у відділенні й роздивись картину. Пошкодилась дорогою або приїхав не той розмір? Склади акт із працівником Нової пошти, сфотографуй і напиши нам у відповідь на лист із замовленням або на {MAIL}. Додай номер замовлення, він починається з KP.</p>
  <h2>Дані картки</h2>
  <p>Номер картки ми не бачимо і не зберігаємо, його обробляє платіжний сервіс. Ніколи не надсилай нам повний номер картки, термін дії чи CVV, навіть якщо хтось просить від нашого імені.</p>"""),
  about=dict(t="Про нас: хто такі Кислі пички", d="Кислі пички перетворюють сумні фото на смішні портрети фарбами на полотні. Як працюємо, з чого малюємо і чого ніколи не робимо.", n="Про нас",
    b="""<h1>Хто такі Кислі пички</h1>
  <p>У кожного в телефоні є фото, на якому він кислий, як лимон. Зазвичай його видаляють. Ми просимо надіслати його нам, бо з нього виходить найкращий портрет.</p>
  <p>Художник дивиться на фото й малює картину фарбами на полотні. Не копію, а персонажа: з твоїми окулярами, твоїми надутими губами і тією хмаринкою, яка весь день ходить за тобою. Дивишся на себе збоку, і вже не так кисло.</p>
  {FIG}
  <h2>Як ми працюємо</h2>
  <ul>
    <li><b>Малюємо руками.</b> Олія, акрил або пастель на полотні з дерев'яним підрамником. Без друку, планшета і нейромереж.</li>
    <li><b>Сміємося з обставин.</b> Окуляри, ковдра, гора посуду: так. Вага, шкіра, ніс, вік: ні, навіть якщо попросити.</li>
    <li><b>Питаємо, чого не чіпати.</b> У формі є поле для тем, з яких зараз не до жартів.</li>
    <li><b>Не показуємо без згоди.</b> На сайті лише ті роботи, на які погодилися.</li>
  </ul>
  <h2>Коротко</h2>
  <dl class="facts">
    <dt>Ціна</dt><dd>від 1700 до 4111 ₴, залежить від розміру</dd>
    <dt>Термін</dt><dd>3–5 днів, терміново 48 годин</dd>
    <dt>Доставка</dt><dd>Нова пошта по Україні, за кордон за запитом</dd>
    <dt>Мови</dt><dd>українська, англійська, французька</dd>
    <dt>Пошта</dt><dd>{MAIL}</dd>
  </dl>
  <p>Далі можна подивитися <a href="/roboty/">роботи</a> або прочитати, <a href="/dostavka-i-oplata/">як проходить замовлення</a>.</p>""",
    fig=("Рука художника поруч із портретом фарбами на полотні", "Роздивитись")),
  contact=dict(t="Контакти — Кислі пички", d="Як зв'язатися з Кислими пичками: питання до замовлення, статус портрета, видалення фото. Пиши на kyslipychki@gmail.com.", n="Контакти",
    b="""<h1>Контакти</h1>
  <p>Найпростіше написати на пошту. Відповідає людина, а не бот.</p>
  <p><a class="bigmail" href="mailto:kyslipychki@gmail.com">{ICON}kyslipychki@gmail.com</a></p>
  <h2>З чим писати</h2>
  <ul>
    <li><b>Ще не замовляєш.</b> Надішли фото й запитай, чи підійде, який розмір узяти, чи встигнемо до дати.</li>
    <li><b>Уже замовлено.</b> Просто відповідай на лист-підтвердження або вкажи номер замовлення, він починається з KP.</li>
    <li><b>Ти на портреті</b> і хочеш, щоб ми видалили твоє фото. Напиши, видалимо.</li>
    <li><b>Хочеш показати реакцію.</b> Відео й фото теж сюди. Опублікуємо, лише якщо людина в кадрі не проти.</li>
  </ul>
  {CTA}"""),
  priv=dict(t="Політика конфіденційності — Кислі пички", d="Що відбувається з твоїм фото й контактами: хто їх бачить, скільки зберігаємо, як попросити видалити.", n="Конфіденційність")),
 "en": dict(
  works=dict(t="Our Work: Portraits Painted from Sad Photos — Sour Mugs", d="Real portraits painted from sad photos: a painting on canvas, a pastel piece and the reaction. Zoom in and look at the brushstrokes.", n="Our work",
    h="Our work", lead="Only real paintings here. Tap any of them to look at the brushstrokes. We add new ones when both the customer and the person in the portrait agree, so there are only a few for now.",
    z="Look closer",
    a=("A selfie from under the blanket", "The photo we got: glasses, a choker, a \"leave me alone\" look. The glasses turned yellow and took over half the face, the hair went purple and the choker started dripping.", "Portrait on canvas: yellow glasses, purple hair"),
    b=("Anya and her mountain", "Pastel on canvas. The mountain is big and black, yet you can tell at once who is in charge. Next to it on the desk is the artist's palette.", "Pastel on canvas: a girl and her mountain, on the artist's desk"),
    c=("The canvas, with a hand for scale", "This is how the portrait looks in a room, under an ordinary lamp, with no studio light or retouching.", "The artist's hand next to a portrait painted on canvas"),
    e=("The reaction", "Seeing the portrait for the first time on a video call. This is what it's all for.", "Laughing after seeing the portrait"),
    cta="Got a photo that belongs on canvas?"),
  ship=dict(t="Shipping and Payment — Sour Mugs", d="How to pay for a portrait, how long shipping from Ukraine takes, when the artist starts painting and what to do if something goes wrong.", n="Shipping & payment",
    b="""<h1>Shipping and payment</h1>
  <p>In short: you don't pay on the site. First we email you to agree on the idea and the total, then you pay, then the paint comes out.</p>
  <h2>How an order works</h2>
  <ol>
    <li><b>You send the form</b> with a photo and a few words about the person. You get an email with your order number.</li>
    <li><b>We write back</b> with the shipping cost for your address and the payment details. If the photo won't work, we say so right away.</li>
    <li><b>The artist paints</b> for 3–5 days after payment, or within 48 hours with the rush option.</li>
    <li><b>The painting travels to you</b> with Nova Post. We email you when it ships.</li>
  </ol>
  <h2>Prices</h2>
  {PRICES}
  <p>Oil, acrylic and pastel cost the same, and the stretcher frame is included. The number of people in the portrait doesn't change the price.</p>
  <h2>Shipping</h2>
  <p>We ship from Ukraine with Nova Post and its partners. It usually takes 5–10 days to Europe and the UK and 10–14 days to North America. You see the exact cost before you pay. Import VAT or duties may apply in your country.</p>
  <h2>If something goes wrong</h2>
  <p>Unpack the painting as soon as it arrives. If it was damaged on the way or it's the wrong size, take photos of the painting and the packaging and reply to your order email, or write to {MAIL}. Include the order number, it starts with KP.</p>
  <h2>Card details</h2>
  <p>We never see or store card numbers, the payment provider handles them. Never send us your full card number, expiry date or CVV, even if someone asks in our name.</p>"""),
  about=dict(t="About Us — Sour Mugs", d="Sour Mugs turns sad photos into funny portraits painted on canvas. How we work, what we paint with and what we never do.", n="About us",
    b="""<h1>Who are Sour Mugs</h1>
  <p>Everyone has a photo on their phone where they look as sour as a lemon. Most people delete it. We ask you to send it to us, because it makes the best portrait.</p>
  <p>An artist looks at the photo and paints a picture on canvas. Not a copy but a character, with your glasses, your pout and the little cloud that followed you around all day. You see yourself from the outside, and it's not so sour any more.</p>
  {FIG}
  <h2>How we work</h2>
  <ul>
    <li><b>By hand.</b> Oil, acrylic or pastel on canvas over a wooden frame. No printing, no tablet, no AI.</li>
    <li><b>The situation is funny, not the person.</b> Glasses, a blanket, a mountain of dishes: yes. Weight, skin, nose, age: no, even if you ask.</li>
    <li><b>We ask what is off-limits.</b> The form has a place for the topics that aren't funny right now.</li>
    <li><b>Nothing goes public without consent.</b> The site shows only the work people agreed to share.</li>
  </ul>
  <h2>At a glance</h2>
  <dl class="facts">
    <dt>Based in</dt><dd>Ukraine, shipping worldwide</dd>
    <dt>Painting time</dt><dd>3–5 days, 48 hours with rush</dd>
    <dt>Languages</dt><dd>Ukrainian, English, French</dd>
    <dt>Email</dt><dd>{MAIL}</dd>
  </dl>
  <p>Next, see <a href="/en/our-work/">our work</a> or read <a href="/en/shipping-and-payment/">how an order works</a>.</p>""",
    fig=("The artist's hand next to a portrait painted on canvas", "Look closer")),
  contact=dict(t="Contact — Sour Mugs", d="How to reach Sour Mugs: questions before ordering, the status of your portrait, deleting a photo. Write to kyslipychki@gmail.com.", n="Contact",
    b="""<h1>Contact</h1>
  <p>Email is the easiest way. A person answers, not a bot.</p>
  <p><a class="bigmail" href="mailto:kyslipychki@gmail.com">{ICON}kyslipychki@gmail.com</a></p>
  <h2>What to write about</h2>
  <ul>
    <li><b>You haven't ordered yet.</b> Send the photo and ask if it works, which size to choose or whether we can make your date.</li>
    <li><b>You've already ordered.</b> Reply to the confirmation email or include your order number, it starts with KP.</li>
    <li><b>You are in a portrait</b> and want us to delete your photo. Write to us and we'll delete it.</li>
    <li><b>You want to share the reaction.</b> Send videos and photos here too. We publish them only if the person in them is fine with it.</li>
  </ul>
  {CTA}"""),
  priv=dict(t="Privacy Policy — Sour Mugs", d="What happens to your photo and contact details: who sees them, how long we keep them and how to have them deleted.", n="Privacy")),
 "fr": dict(
  works=dict(t="Nos tableaux : portraits d'après photos tristes — Mines Boudeuses", d="De vrais portraits peints d'après des photos tristes : une peinture sur toile, un pastel et la réaction. Zoomez pour voir les coups de pinceau.", n="Nos tableaux",
    h="Nos tableaux", lead="Ici, uniquement de vrais tableaux. Touchez-en un pour voir les coups de pinceau. Nous en ajoutons quand le client et la personne représentée sont d'accord, il y en a donc encore peu.",
    z="Voir de près",
    a=("Un selfie sous la couette", "La photo reçue : des lunettes, un ras-de-cou, un regard « laissez-moi tranquille ». Les lunettes sont devenues jaunes et énormes, les cheveux violets, et le ras-de-cou s'est mis à couler.", "Portrait sur toile : lunettes jaunes, cheveux violets"),
    b=("Anya et sa montagne", "Pastel sur toile. La montagne est grande et noire, mais on voit tout de suite qui commande. À côté, sur la table, la palette de l'artiste.", "Pastel sur toile : une jeune femme et sa montagne, sur la table de l'artiste"),
    c=("La toile, avec une main pour l'échelle", "Voilà le portrait dans une pièce, sous une lampe ordinaire, sans lumière de studio ni retouche.", "La main de l'artiste à côté d'un portrait peint sur toile"),
    e=("La réaction", "La découverte du portrait en appel vidéo. C'est pour ça que nous le faisons.", "Fou rire en découvrant le portrait"),
    cta="Vous avez une photo qui mérite une toile ?"),
  ship=dict(t="Livraison et paiement — Mines Boudeuses", d="Comment payer un portrait, combien de temps prend la livraison depuis l'Ukraine, quand l'artiste commence et que faire en cas de problème.", n="Livraison et paiement",
    b="""<h1>Livraison et paiement</h1>
  <p>En bref : vous ne payez rien sur le site. Nous vous écrivons d'abord pour convenir de l'idée et du total, puis vous payez, puis l'artiste sort les couleurs.</p>
  <h2>Le déroulement d'une commande</h2>
  <ol>
    <li><b>Vous envoyez le formulaire</b> avec une photo et quelques mots sur la personne. Vous recevez un e-mail avec le numéro de commande.</li>
    <li><b>Nous vous répondons</b> avec le prix de la livraison pour votre adresse et les modalités de paiement. Si la photo ne convient pas, nous le disons tout de suite.</li>
    <li><b>L'artiste peint</b> en 3 à 5 jours après le paiement, ou en 48 heures en express.</li>
    <li><b>Le tableau part chez vous</b> avec Nova Post. Nous vous écrivons à l'expédition.</li>
  </ol>
  <h2>Prix</h2>
  {PRICES}
  <p>Huile, acrylique et pastel sont au même prix, châssis compris. Le nombre de personnes sur le portrait ne change pas le prix.</p>
  <h2>Livraison</h2>
  <p>Nous expédions depuis l'Ukraine avec Nova Post et ses partenaires. Comptez en général 5 à 10 jours vers l'Europe et 10 à 14 jours vers l'Amérique du Nord. Vous connaissez le prix exact avant de payer. Selon le pays, une TVA à l'import ou des droits de douane peuvent s'appliquer.</p>
  <h2>En cas de problème</h2>
  <p>Déballez le tableau dès son arrivée. S'il a été abîmé pendant le transport ou si la taille n'est pas la bonne, prenez en photo le tableau et l'emballage, puis répondez à l'e-mail de commande ou écrivez à {MAIL}. Indiquez le numéro de commande, il commence par KP.</p>
  <h2>Données de carte</h2>
  <p>Nous ne voyons ni ne conservons les numéros de carte, gérés par le prestataire de paiement. Ne nous envoyez jamais le numéro complet, la date d'expiration ou le CVV, même si quelqu'un le demande en notre nom.</p>"""),
  about=dict(t="À propos — Mines Boudeuses", d="Mines Boudeuses transforme les photos tristes en portraits drôles peints sur toile. Notre façon de travailler, nos matériaux et ce que nous ne faisons jamais.", n="À propos",
    b="""<h1>Qui sont les Mines Boudeuses</h1>
  <p>Tout le monde a dans son téléphone une photo où il fait la tête. D'habitude, on la supprime. Nous vous demandons de nous l'envoyer, car c'est elle qui donne le meilleur portrait.</p>
  <p>Un artiste regarde la photo et peint un tableau sur toile. Pas une copie, un personnage : avec vos lunettes, votre moue et le petit nuage qui vous a suivi toute la journée. On se voit de l'extérieur, et on boude déjà moins.</p>
  {FIG}
  <h2>Comment nous travaillons</h2>
  <ul>
    <li><b>À la main.</b> Huile, acrylique ou pastel sur toile, châssis en bois. Pas d'impression, pas de tablette, pas d'IA.</li>
    <li><b>C'est la situation qui est drôle, pas la personne.</b> Les lunettes, la couette, la pile de vaisselle : oui. Le poids, la peau, le nez, l'âge : non, même sur demande.</li>
    <li><b>Nous demandons les sujets à éviter.</b> Un champ du formulaire est prévu pour ça.</li>
    <li><b>Rien n'est publié sans accord.</b> Le site montre seulement les tableaux que les gens ont accepté de partager.</li>
  </ul>
  <h2>En bref</h2>
  <dl class="facts">
    <dt>Où</dt><dd>en Ukraine, livraison dans le monde entier</dd>
    <dt>Délai</dt><dd>3 à 5 jours, 48 heures en express</dd>
    <dt>Langues</dt><dd>ukrainien, anglais, français</dd>
    <dt>E-mail</dt><dd>{MAIL}</dd>
  </dl>
  <p>Voyez maintenant <a href="/fr/nos-tableaux/">nos tableaux</a> ou <a href="/fr/livraison-et-paiement/">le déroulement d'une commande</a>.</p>""",
    fig=("La main de l'artiste à côté d'un portrait peint sur toile", "Voir de près")),
  contact=dict(t="Contact — Mines Boudeuses", d="Joindre Mines Boudeuses : une question avant de commander, le suivi du portrait, la suppression d'une photo. Écrivez à kyslipychki@gmail.com.", n="Contact",
    b="""<h1>Contact</h1>
  <p>Le plus simple est d'écrire un e-mail. C'est une personne qui répond, pas un robot.</p>
  <p><a class="bigmail" href="mailto:kyslipychki@gmail.com">{ICON}kyslipychki@gmail.com</a></p>
  <h2>À quel sujet</h2>
  <ul>
    <li><b>Avant de commander.</b> Envoyez la photo et demandez si elle convient, quelle taille choisir ou si nous pouvons tenir votre date.</li>
    <li><b>Commande en cours.</b> Répondez à l'e-mail de confirmation ou indiquez le numéro de commande, il commence par KP.</li>
    <li><b>Vous êtes sur un portrait</b> et voulez que nous supprimions votre photo. Écrivez-nous, nous la supprimerons.</li>
    <li><b>Vous voulez partager la réaction.</b> Les vidéos et photos arrivent ici aussi. Nous ne les publions que si la personne filmée est d'accord.</li>
  </ul>
  {CTA}"""),
  priv=dict(t="Politique de confidentialité — Mines Boudeuses", d="Ce que deviennent votre photo et vos coordonnées : qui les voit, combien de temps nous les gardons et comment les faire supprimer.", n="Confidentialité")),
}


def build(lang, H):
    H.LANG = lang
    t, out = T[lang], []
    w = t["works"]
    row = lambda pic, c: f'<section class="work"><div>{pic}</div><div><h2>{c[0]}</h2><p>{c[1]}</p></div></section>'
    pics = [_zoom("/after.jpg", 900, 1261, "/after.jpg", 900, 1261, w["a"][2], w["z"]),
            _zoom("/assets/works/pastel.jpg", 720, 804, "/assets/works/pastel-zoom.jpg", 1300, 1733, w["b"][2], w["z"]),
            _zoom("/hands.jpg", 900, 1200, "/assets/works/hand-zoom.jpg", 1500, 2000, w["c"][2], w["z"]),
            _zoom("/laugh.jpg", 640, 777, "/laugh.jpg", 640, 777, w["e"][2], w["z"])]
    out.append(_out(H, WORKS, w["t"], w["d"], w["n"], f'<h1>{w["h"]}</h1><p>{w["lead"]}</p>' + "".join(row(p, w[k]) for p, k in zip(pics, "abce"))
                    + f'<div style="height:40px"></div>{H.cta(w["cta"])}',
                    [{"@type": "ImageGallery", "name": w["h"], "url": H.SITE + H.u(WORKS), "image": [H.SITE + x for x in ("/after.jpg", "/assets/works/pastel-zoom.jpg", "/assets/works/hand-zoom.jpg")]}], wide=True))
    s = t["ship"]
    out.append(_out(H, SHIP, s["t"], s["d"], s["n"], s["b"].replace("{PRICES}", H.price_cards()).replace("{MAIL}", M) + H.cta()))
    a = t["about"]
    fig = f'<div style="max-width:460px;margin:32px 0">{_zoom("/hands.jpg", 900, 1200, "/assets/works/hand-zoom.jpg", 1500, 2000, *a["fig"])}</div>'
    out.append(_out(H, ABOUT, a["t"], a["d"], a["n"], a["b"].replace("{FIG}", fig).replace("{MAIL}", M) + H.cta(), [{"@type": "AboutPage", "url": H.SITE + H.u(ABOUT), "about": {"@id": H.SITE + "/#org"}}]))
    c = t["contact"]
    out.append(_out(H, CONTACT, c["t"], c["d"], c["n"], c["b"].replace("{ICON}", chrome.icon("mail")).replace("{CTA}", H.cta()), [{"@type": "ContactPage", "url": H.SITE + H.u(CONTACT), "about": {"@id": H.SITE + "/#org"}}]))
    v = t["priv"]
    txt = re.sub(r'<div class="pptop"><h2 id="ppT">(.*?)</h2>.*?</div>', r"<h1>\1</h1>", PRIVACY[lang], count=1, flags=re.S)
    txt = txt.replace("<h3>", "<h2 style=\"font:800 21px/1.3 Nunito,sans-serif;margin:34px 0 8px\">").replace("</h3>", "</h2>")
    out.append(_out(H, PRIV, v["t"], v["d"], v["n"], txt))
    if lang == "uk":
        out += landings(H)
    return out


# ------------------------------------------------ пара, родина, тварина
def _land(H, path, name, title, desc, h1, lead, fig, body, faq):
    crumbs = [("Головна", "/"), (name, path)]
    b = f"""<header class="hero band"><div class="wrap grid">
  <div>
    {H.crumbs_html(crumbs)}
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <div class="ctas"><a class="btn" href="/#order">Замовити портрет</a><a class="btn ghost" href="/roboty/">Подивитись роботи</a></div>
  </div>
  <figure><img src="{fig[0]}" alt="{fig[1]}" width="{fig[2]}" height="{fig[3]}" fetchpriority="high"><figcaption>{fig[4]}</figcaption></figure>
</div></header>
<main class="band"><article class="narrow">{body}
  <h2>Питання</h2>
  {H.faq_html(faq)}
</article></main>
{H.more_links(path)}"""
    return H.page(path, title, desc, b, [H.offer_ld(name + " по фото на полотні", desc, path), H.faq_ld(faq), H.crumbs_ld(crumbs)])


AFTER = ("/after.jpg", "Приклад нашого живопису: портрет фарбами на полотні", 900, 1261, "так ми малюємо")
PAST = ("/assets/works/pastel.jpg", "Приклад нашої роботи: пастель на полотні", 720, 804, "а це пастель")
Q_EX = ("Чи є такі приклади на сайті?", "Поки ні. Ми показуємо лише роботи, на які є згода, і зараз це {A}. Стиль і техніка ті самі: живі мазки, впізнавані деталі, трохи перебільшення.")
Q_PR = ("Чи дорожче, якщо на портреті більше ніж одна людина?", "Ні. 1700 ₴ за 20×20 см, 2666 ₴ за 30×40 см, 4111 ₴ за 50×70 см. Ціна залежить лише від розміру.")


def landings(H):
    ex = (Q_EX[0], Q_EX[1].replace("{A}", 'портрети однієї людини на сторінці <a href="/roboty/">«Роботи»</a>'))
    out = []
    out.append(_land(H, "/portret-pary-po-foto/", "Портрет пари", "Портрет пари по фото на полотні: від 1700 ₴ — Кислі пички",
        "Смішний портрет пари по фото, намальований фарбами на полотні. На річницю, весілля чи просто так. Від 1700 ₴, 3–5 днів, доставка по Україні.",
        "Портрет пари по фото, де ви обоє кислі", "Гарних фото удвох у вас і так вистачає. Надішли те, де ви не виспалися, заблукали або щойно зібрали шафу. Художник намалює вас фарбами на полотні.", AFTER, f"""
  <h2>Чому саме невдале фото</h2>
  <p>На гарному фото пара схожа на будь-яку іншу пару. А на тому, де один жує, а другий дивиться з докором, ви справжні. За рік смішно буде саме воно.</p>
  <h2>Які фото підходять</h2>
  <ul>
    <li><b>Одне спільне</b>, де видно обидва обличчя.</li>
    <li><b>Два окремі</b>, якщо спільного кислого немає. Додай одне у форму, а друге надішли у відповідь на лист-підтвердження.</li>
    <li><b>Скриншот відеодзвінка</b>, якщо ви на відстані. Якість не така важлива, як вираз облич.</li>
  </ul>
  <h2>Що написати художнику</h2>
  <p>Розкажи, хто з вас що завжди забуває, про що ви сперечаєтесь удесяте і яка дрібниця смішить тільки вас двох. З цього і складеться сюжет. Напиши й те, чого чіпати не треба.</p>
  <h2>Який розмір узяти</h2>
  {H.price_cards()}
  <p>Для двох радимо 30×40 або 50×70 см. На 20×20 обличчя вийдуть маленькими.</p>
  {H.cta("Знайди фото, яке ви обоє хотіли видалити.")}
  <h2>На яку дату</h2>
  <p>Річниця, весілля друзів, новосілля. До 14 лютого в нас є окрема добірка: <a href="/blog/podarunok-na-14-liutoho/">подарунки з гумором</a>. Закладай 8 днів разом із доставкою.</p>
""", [Q_PR, ("Можна замовити потай від половинки?", "Так. Листуємося тільки з тобою, картина теж приїде на твоє ім'я."), ex]))
    out.append(_land(H, "/simeinyi-portret-po-foto/", "Сімейний портрет", "Сімейний портрет по фото на полотні: від 1700 ₴ — Кислі пички",
        "Сімейний портрет по фото, намальований фарбами на полотні: смішний, теплий, з характером кожного. Від 1700 ₴, 3–5 днів, доставка по Україні.",
        "Сімейний портрет по фото без «усі посміхнулись»", "На кожному сімейному фото хтось моргнув, хтось плаче, а хтось уже хоче їсти. Не перезнімай. Художник намалює вас саме такими, фарбами на полотні.", PAST, f"""
  <h2>Сімейне фото, яке не вдалося, вдалося найкраще</h2>
  <p>Тато дивиться не туди, малий тікає з кадру, бабуся командує. Це і є родина. На картині кожен лишається собою, а смішним стає те, що відбувається навколо.</p>
  <h2>Скільки людей поміститься</h2>
  {H.price_cards()}
  <p>Двоє або троє добре почуваються на 30×40 см. Для більшої компанії бери 50×70 см: там вистачить місця і людям, і коту, і підгорілому пирогу.</p>
  <h2>Яке фото надіслати</h2>
  <ul>
    <li>Обличчя видно хоча б приблизно. Темне й розмите фото художнику важче прочитати.</li>
    <li>Якщо всіх разом немає, зберемо з кількох фото. Одне додай у форму, решту надішли у відповідь на лист.</li>
    <li>Фото дітей надсилають лише батьки або законні представники. Так записано в нашій <a href="/konfidentsiinist/">політиці</a>.</li>
  </ul>
  {H.cta("Те фото з останнього дня народження ще є?")}
  <h2>Кому подарувати</h2>
  <p>Батькам на річницю, бабусі з дідусем, родині, що переїхала. Якщо в них справді є все, глянь ще й <a href="/blog/shcho-podaruvaty-liudyni-v-yakoi-vse-ye/">цю добірку</a>.</p>
""", [Q_PR, ("Чи можна додати тварину?", "Так, напиши про неї в коментарі до замовлення і надішли фото."), ex]))
    out.append(_land(H, "/portret-tvaryny-po-foto/", "Портрет тварини", "Портрет кота чи собаки по фото на полотні — Кислі пички",
        "Портрет тварини по фото, намальований фарбами на полотні: ображений кіт, винний собака, сувора папуга. Від 1700 ₴, доставка по Україні.",
        "Портрет кота чи собаки по фото", "Ніхто не вміє ображатися так, як кіт, і робити винні очі так, як собака. Надішли фото, художник намалює цей вираз фарбами на полотні.", AFTER, f"""
  <h2>Яке фото шукати в телефоні</h2>
  <ul>
    <li><b>З характером.</b> Кіт після ванни, собака біля з'їденого капця, папуга, яка все бачила.</li>
    <li><b>Морда видно.</b> Найкраще на рівні очей, а не згори.</li>
    <li><b>Окрас зрозумілий.</b> Якщо фото темне, додай ще одне при денному світлі у відповідь на лист.</li>
  </ul>
  <h2>Що розповісти про тварину</h2>
  <p>Як звати, на що ображається, що вкрала останнім. Улюблена миска, ворог-пилосос, місце, куди не можна, але можна. З таких дрібниць складається сюжет картини.</p>
  <h2>Розміри й ціни</h2>
  {H.price_cards()}
  <p>Для однієї морди вистачить 20×20 або 30×40 см. Якщо хочеш цілу сцену, наприклад кота на тлі розгромленої ялинки, бери 50×70 см.</p>
  {H.cta("Обличчя «мене не годували» вже є в галереї?")}
  <h2>Разом із людиною</h2>
  <p>Можна намалювати тебе й тварину на одному полотні. Часто в обох однаковий вираз. Якщо хочеться лише себе, є <a href="/portret-dlia-sebe/">портрет для себе</a>.</p>
""", [("Скільки коштує портрет тварини?", "Стільки ж, скільки портрет людини: 1700 ₴ за 20×20 см, 2666 ₴ за 30×40 см, 4111 ₴ за 50×70 см."), ("Скільки чекати?", "3–5 днів на малювання і 1–3 дні доставки. Терміново за 48 годин: +666 ₴."), ex]))
    return out
