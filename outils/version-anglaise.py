"""Construit en/index.html (version anglaise) à partir de index.html.

Usage : python3 outils/version-anglaise.py
Chaque texte français doit être trouvé tel quel dans index.html : si un texte change
en français, mettre à jour sa traduction ici, puis relancer le script.
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CID = "https://maps.google.com/?cid=7879985521520299105"

SOINS = [
    dict(cle="huiles", nom="Warm organic essential oil massage", photo=("huiles-mains", 640, 840, 1179, "The practitioner’s hands massaging a client’s back", "bas"),
         lignes=[("30&nbsp;min", "€40"), ("60&nbsp;min", "€70"), ("Pack of 5&nbsp;×&nbsp;60&nbsp;min", "€300")],
         histoire="Scented oils have accompanied massage since Antiquity, from Egypt to Greece. The word “aromatherapy” was coined in France in the 1930s by the chemist René-Maurice Gattefossé. Here, the organic oils are warmed before the treatment: their warmth envelops the whole body.",
         bienfaits=["Helps release everyday tension", "A warmth that relaxes deeply", "Nourished, delicately scented skin", "A draining effect"],
         apres_bienfaits_html=[
             "<h4>Subscription</h4>",
             "<p>A pack of 5 one-hour massages: €300 instead of €350, i.e. €1 per minute. Call Sandy or Sandra.</p>",
         ],
    ),
    dict(cle="cranien", nom="Sérénita head massage", lignes=[("20&nbsp;min", "€30")],
         histoire="Head massage comes from an Indian family tradition, passed down through the generations. It became known in the West in the late 20th century as “champissage”. Fingers work over the scalp, the neck and the shoulders.",
         bienfaits=["Calms a busy mind", "Relaxes the neck and shoulders", "A short, restorative break"]),
    dict(cle="visage", nom="Sérénita facial", detail="with Chilean rosehip oil", lignes=[("20&nbsp;min", "€30")],
         histoire="Rosehip grows wild in the Andes. In Chile, its seeds are pressed to make a precious oil, known for caring for the skin. The treatment pairs it with slow movements across the whole face.",
         bienfaits=["Relaxes the features and the jaw", "Nourished, supple skin", "Twenty minutes of complete calm"]),
    dict(cle="reflexologie", nom="Sérénita foot and hand reflexology", photo=("reflexologie", 640, 676, 1004, "Two hands pressing the sole of a foot during a reflexology session"),
         lignes=[("20&nbsp;min", "€30")],
         titre="How it works",
         histoire_html=[
             "<p>Each foot has around 7,000 nerve endings. Touch, pressure, movement and stimulation of the soles can, in particular, influence:</p>",
             '<ul class="fiche-liste">',
             "  <li>the sense of bodily safety;</li>",
             "  <li>relaxation and reduced muscle tension;</li>",
             "  <li>postural adjustments and balance;</li>",
             "  <li>the regulation of alertness and relaxation.</li>",
             "</ul>",
             "<p>So the foot is not simply something to stand on: it is a true interface. The treatment uses gentle pressure on the feet and hands.</p>",
         ],
         bienfaits=["Deep relaxation, from head to toe", "Lighter feet and hands", "Twenty minutes to refocus"]),
    dict(cle="dos", nom="Back and neck massage", photo=("dos-cervicales", 640, 800, 813, "Massage of the neck and shoulders of a client lying down"),
         lignes=[("40&nbsp;min", "€50")],
         titre="Its spirit",
         histoire_html=[
             "<p>Gentleness and strength in the service of release.</p>",
             "<p>When the back twists, the breath is lost, and the body compensates. Between the vertebrae, hidden tensions lock themselves in and build up…</p>",
             "<p>So we come. Gently, but with strength. We listen, we feel, we ground ourselves. And we release.</p>",
             "<p>Each pressure opens up space. Each movement brings the connective tissue back to life. Little by little, the body unfolds, the spine breathes and the soul finds peace.</p>",
             "<p>It is more than a massage: it is an inner release.</p>",
         ],
         bienfaits=["Targets the tensest areas", "Helps loosen the neck and shoulders", "A feeling of lightness as you leave"],
         note="This treatment does not replace medical care."),
    dict(cle="recuperation", nom="Sports recovery massage", detail="after exercise, can be mixed with cupping",
         photo=("recuperation-etirement", 640, 837, 1179, "Stretching the leg of a client lying down during the massage", "haut"),
         lignes=[("60&nbsp;min", "€80"), ("Pack of 5&nbsp;×&nbsp;60&nbsp;min", "€300")],
         titre="How it works",
         histoire_html=[
             "<p>During exercise, muscles contract relentlessly; afterwards, they often stay tight and stiff. Deep pressure, kneading and stretching help the muscle fibres relax, loosen the tissues and calm the nervous system: the body switches into recovery mode.</p>",
             "<p>For athletes of all levels, after an intense session, a competition or a long outing.</p>",
         ],
         apres_html=[
             "<h4>Its products</h4>",
             '<ul class="fiche-liste">',
             "  <li>Warming balm made with beeswax and essential oils of camphor, peppermint, clove and wintergreen;</li>",
             "  <li>Organic green and white clay, with essential oils of camphor, peppermint, clove and wintergreen.</li>",
             "</ul>",
             "<h4>Mixed with cupping</h4>",
             "<p>On request, we combine the massage with cupping: placed on the tightest areas (back, thighs, calves), the cups create a gentle suction that deepens the feeling of release, then pressure, kneading and stretching take over. Just mention it when you book.</p>",
         ],
         bienfaits=["Relaxed muscles after exercise", "A feeling of regained suppleness", "A body ready for the next session"],
         apres_bienfaits_html=[
             "<h4>Subscription</h4>",
             "<p>A pack of 5 one-hour massages: €300 instead of €400, i.e. €1 per minute. Call Sandy or Sandra.</p>",
             "<h4>For your events</h4>",
             "<p>Club, gym, race or tournament: we come to massage your athletes on site, indoors or on the beach.</p>",
         ],
         note="This treatment does not replace medical care. If you are injured, ask a health professional first. Essential oils are not recommended during pregnancy and breastfeeding, for children, or in case of epilepsy, asthma, aspirin allergy or anticoagulant treatment: let us know and we will adapt the treatment. Cupping can leave round marks for a few days."),
    dict(cle="prenatal", nom="Sérénita pregnancy and postnatal", lignes=[("60&nbsp;min", "€80")],
         histoire="In many cultures, pregnant women and new mothers receive massages to see them through this unique time. This treatment carries on that tradition: a suitable set-up, gentle movements and time for yourself.",
         bienfaits=["Eases the feeling of heavy legs and a loaded back", "A calm moment during pregnancy", "After the birth, reconnect with your body"],
         note="During pregnancy, talk to your midwife or doctor before your appointment."),
    dict(cle="enfant", appel="sandra", nom="Sandra’s signature massage", detail="for children", lignes=[("40&nbsp;min", "€50")],
         titre="Its spirit",
         histoire_html=[
             "<p>A gentle, enveloping and reassuring massage, designed especially for children: simply taking the time to settle, to breathe and to be carried by the softness of the movements.</p>",
             "<p>Because caring for yourself and your emotions is something you learn from a very young age. It is not about asking the child to open up, but about helping them feel safe enough to simply be.</p>",
         ],
         bienfaits=["A moment of gentleness, just for them", "Settle, breathe and be carried along", "Feel safe enough to simply be"]),
    dict(cle="monde", nom="Massages of the world", detail="Intuitive, energy-based treatment", lignes=[("75&nbsp;min", "€90")],
         photo=("monde-cabine", 640, 850, 1080, "A client being massaged in the Sérénita treatment room, in front of the windows open onto the sea"),
         histoire="Hawaiian lomi-lomi, Indian abhyanga, Swedish massage: every continent has its own way of touch. This intuitive, energy-based treatment draws on them and adapts to what your body expresses that day.",
         bienfaits=["A journey for the senses, without leaving Gruissan", "A treatment tuned to how you feel that day", "Deep relaxation of body and mind"]),
    dict(cle="quatre_mains", nom="Sérénita four-hand massage", detail="with Sandy and Sandra", photo=("quatre-mains", 640, 628, 1088, "Sandy and Sandra massaging a client together, with four hands"),
         lignes=[("45&nbsp;min", "€120")],
         histoire="Two companions, mirrored movements: with four hands, the body no longer knows which hand to follow and finally surrenders. Sandy and Sandra synchronise their movements so that they become one.",
         bienfaits=["Relaxation that comes faster", "A fully enveloping sensation", "A rare experience, to try at least once"]),
    dict(cle="duo", nom="Sérénita Duo", detail="with Sandy and Sandra", lignes=[("60&nbsp;min", "€140")],
         histoire="The duo is enjoyed by two, side by side: each person receives their own massage at the same time. A shared moment, as a couple, with friends or with family.",
         bienfaits=["Share a true moment of relaxation", "A lovely gift idea for two", "Each with their own massage, at the same pace"]),
    dict(cle="ventouses", nom="Cupping", detail="Chinese medicine", photo=("ventouses", 640, 800, 1152, "Glass cups placed on the upper back and neck of a client"),
         lignes=[("45&nbsp;min", "€60")],
         histoire="Cupping is one of the oldest known practices: traces of it are found in ancient Egypt and in ancient China, where animal horns, then bamboo, were used. Placed on the skin, the cups create a gentle suction.",
         apres_html=["<p>Cupping can also be combined with the sports recovery massage.</p>"],
         bienfaits=["A feeling of release in tense areas", "An ancestral technique, revisited", "An invigorating treatment, unlike a classic massage"],
         note="Cupping can leave round marks for a few days."),
    dict(cle="skin_soul", appel="sandy", nom="“Skin &amp; Soul” by Sandy", detail="therapeutic massage and transgenerational release", lignes=[("2&nbsp;h&nbsp;30 to 3&nbsp;h", "€150")],
         histoire_html=[
             "<p>“Skin &amp; Soul”, from the skin to the soul: Sandy’s signature treatment. The therapeutic massage and the transgenerational release are complementary and inseparable: they form a single treatment, lasting 2&nbsp;h&nbsp;30 to 3&nbsp;h.</p>",
             "<p>We inherit the history and the wounds of our ancestors. The release session is the fruit of Sandy’s experience and her own research, after the things left unsaid about her father and her maternal grandmother. It helps release and heal the maternal and paternal lines, for women and men alike.</p>",
         ],
         apres_html=[
             "<h4>Its philosophy</h4>",
             "<p>Caring for the human being as a whole:</p>",
             '<ul class="fiche-liste">',
             "  <li><strong>The body</strong>: the physical being, its sensations and its relationship to the world.</li>",
             "  <li><strong>Energy</strong>: the vital dimension and the forces that run through existence.</li>",
             "  <li><strong>The ancestors</strong>: lineage, memory and the bond between generations.</li>",
             "  <li><strong>The collective</strong>: family, community and belonging.</li>",
             "  <li><strong>Spirituality</strong>: our relationship to the sacred, to our origins and to what lies beyond the visible.</li>",
             "</ul>",
         ],
         bienfaits=["The physical body untied, the energy body renewed and the emotional body freed", "Rise above and embrace your family history with humility",
                    "Let go of what does not belong to you", "Discover your story through your first name", "Know your life’s mission", "A time of sharing, a unique experience"],
         apres_bienfaits_html=[
             "<h4>How a session unfolds</h4>",
             "<p>Before working with the body, words need to be set free, creating a space for release and deconstruction. A playful, deep and interactive time to put into words what holds you back or drives you, and to regain clarity.</p>",
         ],
         note="This treatment does not replace medical care."),
]


FICHE_SIZES = "(min-width: 640px) 32rem, 92vw"


def photo_html(nom, w1, h1, w2, alt, cadre=None):
    return [
        '              <figure class="fiche-photo%s">' % (" cadre-" + cadre if cadre else ""),
        '                <picture>',
        '                  <source type="image/webp" srcset="img/%s-%d.webp %dw, img/%s-%d.webp %dw" sizes="%s">' % (nom, w1, w1, nom, w2, w2, FICHE_SIZES),
        '                  <img src="img/%s-%d.jpg" srcset="img/%s-%d.jpg %dw, img/%s-%d.jpg %dw" sizes="%s"' % (nom, w1, nom, w1, w1, nom, w2, w2, FICHE_SIZES),
        '                       width="%d" height="%d" loading="lazy" alt="%s">' % (w1, h1, alt),
        '                </picture>',
        '              </figure>',
    ]


def soin_html(soin):
    out = ['          <li class="soin"%s>' % (' data-appel="%s"' % soin["appel"] if soin.get("appel") else ""),
           '            <h4><button class="soin-bouton" type="button" data-fiche="%s" aria-haspopup="dialog">'
           '<span class="soin-nom">%s</span><span class="soin-plus" aria-hidden="true"></span></button></h4>' % (soin["cle"], soin["nom"])]
    if soin.get("detail"):
        out.append('            <p class="detail">%s</p>' % soin["detail"])
    for duree, prix in soin["lignes"]:
        if duree:
            out.append('            <p class="ligne"><span>%s</span><span class="points" aria-hidden="true"></span>'
                       '<span class="prix">%s</span></p>' % (duree, prix))
        else:
            out.append('            <p class="ligne ligne-seule"><span class="prix">%s</span></p>' % prix)
    out.append('            <div class="fiche" id="fiche-%s">' % soin["cle"])
    if soin.get("photo"):
        out.extend(photo_html(*soin["photo"]))
    out.append('              <h4>%s</h4>' % soin.get("titre", "Its story"))
    if soin.get("histoire_html"):
        out.extend('              ' + ligne for ligne in soin["histoire_html"])
    else:
        out.append('              <p>%s</p>' % soin["histoire"])
    if soin.get("apres_html"):
        out.extend('              ' + ligne for ligne in soin["apres_html"])
    out.append('              <h4>Its benefits</h4>')
    out.append('              <ul class="fiche-bienfaits">')
    out.extend('                <li>%s</li>' % b for b in soin["bienfaits"])
    out.append('              </ul>')
    if soin.get("apres_bienfaits_html"):
        out.extend('              ' + ligne for ligne in soin["apres_bienfaits_html"])
    if soin.get("note"):
        out.append('              <p class="fiche-note">%s</p>' % soin["note"])
    out.append('            </div>')
    out.append('          </li>')
    return "\n".join(out) + "\n"


FAQ = [
    ("How do I book?", 'By phone, 7 days a week: Sandy on <a href="tel:+33677797272">+33 6 77 79 72 72</a> or Sandra on <a href="tel:+33646586847">+33 6 46 58 68 47</a>.'),
    ("Where is the treatment room?", 'Inside the Sunrise Beach Hôtel, 1 avenue des Courlis, Gruissan, facing Plage des Chalets. <a href="%s" target="_blank" rel="noopener">Get directions</a>.' % CID),
    ("What happens during a session?", "Each massage is adapted to your needs, your pain and how you feel. You talk it through with Sandy or Sandra before you begin."),
    ("What if I need to cancel?", "Please let us know at least 24&nbsp;hours in advance, by phone or text message. The rules for late arrivals and cancellations are in the <a href=\"../conditions-generales.html#annulation\" hreflang=\"fr\">general terms and conditions</a> (in French)."),
    ("Can I have a massage while pregnant?", "Yes, that is what the Sérénita pregnancy and postnatal treatment (60&nbsp;min, €80) is for. Talk to your midwife or doctor before your appointment."),
    ("Are the massages suitable for children?", "Yes. Sérénita massages young and old alike, from babies to adults, including people with disabilities. Sandra also offers a massage designed for children (40&nbsp;min, €50)."),
    ("Can I give a massage as a gift?", 'Yes, with a <a href="#offrir">gift voucher</a> valid for 1&nbsp;year, ordered from Sandy or Sandra by text message or phone, and paid by cash or cheque at the salon, or by Wero transfer. The voucher is sent to you by text message or e-mail.'),
    ("How much does a massage cost?", 'From €30 for a 20-minute treatment to €150 for the complete “Skin &amp; Soul” treatment. All prices are on <a href="#tarifs">the treatment menu</a>.'),
    ("Is there a subscription?", "Yes, for the warm essential oil massage and the sports recovery massage: a pack of 5 one-hour massages costs €300, i.e. €1 per minute (instead of €350 for the warm oil massage and €400 for sports recovery). Call Sandy or Sandra."),
    ("Are these medical treatments?", "No. They are well-being treatments: they do not replace medical advice or treatment."),
]

# (texte français exact, traduction) — appliqués dans cet ordre
PAIRES = [
    ('<html lang="fr">', '<html lang="en">'),
    ("<title>Sérénita Gruissan – Massages et soins thérapeutiques avec Sandy et Sandra</title>",
     "<title>Sérénita Gruissan – Massages and therapeutic treatments with Sandy and Sandra</title>"),
    ('content="Massages et soins thérapeutiques à Gruissan avec Sandy et Sandra, 7 jours sur 7, dans leur espace soins du Sunrise Beach Hôtel, plage des Chalets. Massages aux huiles chaudes bio, visage, crânien, dos et cervicales, prénatal et postnatal, massages du monde, 4 mains, duo, ventouses, récupération sportive, Skin &amp; Soul, soin transgénérationnel. Réservation par téléphone."',
     'content="Massages and therapeutic treatments in Gruissan with Sandy and Sandra, 7 days a week, in their treatment room at the Sunrise Beach Hôtel, Plage des Chalets. Warm organic oil massage, facial, head, back and neck, pregnancy and postnatal, massages of the world, four-hand, duo, cupping, sports recovery, Skin &amp; Soul, transgenerational session. Booking by phone."'),
    ('<link rel="canonical" href="https://sandycrazyconcept.fr/">', '<link rel="canonical" href="https://sandycrazyconcept.fr/en/">'),
    ('<meta property="og:url" content="https://sandycrazyconcept.fr/">', '<meta property="og:url" content="https://sandycrazyconcept.fr/en/">'),
    ('<meta property="og:locale" content="fr_FR">', '<meta property="og:locale" content="en_GB">'),
    ('content="Sérénita Gruissan – Massages et soins thérapeutiques"', 'content="Sérénita Gruissan – Massages and therapeutic treatments"'),
    ('content="Sandy et Sandra vous accueillent 7 jours sur 7 au Sunrise Beach Hôtel, à Gruissan."',
     'content="Sandy and Sandra welcome you 7 days a week at the Sunrise Beach Hôtel in Gruissan."'),
    ('"description": "Massages et soins thérapeutiques avec Sandy et Sandra, dans leur espace soins du Sunrise Beach Hôtel, à Gruissan."',
     '"description": "Massages and therapeutic treatments with Sandy and Sandra, in their treatment room at the Sunrise Beach Hôtel, Gruissan."'),
    ("Aller au contenu", "Skip to content"),
    ('aria-label="Sérénita Gruissan, retour en haut de la page"', 'aria-label="Sérénita Gruissan, back to top"'),
    ('aria-label="Menu principal"', 'aria-label="Main menu"'),
    ('<li><a href="#tarifs">Soins et tarifs</a></li>', '<li><a href="#tarifs">Treatments &amp; prices</a></li>'),
    ('<li><a href="#offrir">Bons cadeaux</a></li>', '<li><a href="#offrir">Gift vouchers</a></li>'),
    ('<li><a href="#lieu">Le lieu</a></li>', '<li><a href="#lieu">The place</a></li>'),
    ('<li><a href="#questions">Questions</a></li>', '<li><a href="#questions">FAQ</a></li>'),
    ('<a class="langue" href="en/" hreflang="en" lang="en" aria-label="English version">EN</a>',
     '<a class="langue" href="../" hreflang="fr" lang="fr" aria-label="Version française">FR</a>'),
    ('<a class="bouton bouton-plein" href="#contact">Prendre rendez-vous</a>', '<a class="bouton bouton-plein" href="#contact">Book now</a>'),
    ('aria-label="Sandy : découvrir son histoire"', 'aria-label="Sandy: discover her story"'),
    ('<span class="decouvrir">Son histoire</span>', '<span class="decouvrir">Her story</span>'),
    ('aria-label="Sandra : découvrir son histoire"', 'aria-label="Sandra: discover her story"'),
    ("Massages &amp; soins thérapeutiques à Gruissan</h1>", "Massages &amp; therapeutic treatments in Gruissan</h1>"),
    ("Revenir à soi par le corps, le toucher et la présence, par des mains expertes qui écoutent là où les mots ne suffisent plus.",
     "Come back to yourself through the body, touch and presence, with expert hands that listen where words are no longer enough."),
    ('aria-label="Appeler pour prendre rendez-vous"', 'aria-label="Call to book"'),
    ('<span class="numero">06 77 79 72 72</span>', '<span class="numero">+33 6 77 79 72 72</span>'),
    ('<span class="numero">06 46 58 68 47</span>', '<span class="numero">+33 6 46 58 68 47</span>'),
    ("7 jours sur 7, au Sunrise Beach Hôtel, plage des Chalets", "7 days a week, at the Sunrise Beach Hôtel, Plage des Chalets"),
    ("5/5 sur Google, 26&nbsp;avis", "5/5 on Google, 26&nbsp;reviews"),
    (" (ouvre Google Maps)", " (opens Google Maps)"),
    ('alt="Ailes dorées sculptées sur un mur végétal"', 'alt="Golden carved wings on a plant wall"'),
    (">Notre approche</h2>", ">Our approach</h2>"),
    ("Chaque geste est une réponse. Votre corps parle, il est temps de l’écouter.", "Every gesture is an answer. Your body is speaking; it is time to listen."),
    ("«&#8239;Nous prenons soin de l’être dans sa globalité&#8239;: corps physique, corps émotionnel et corps énergétique.&#8239;»",
     "“We care for the whole person: physical body, emotional body and energy body.”"),
    ('alt="Une accompagnante Sérénita masse le dos d’un enfant allongé"', 'alt="A Sérénita companion massages the back of a child lying down"'),
    (">Des soins pour tous</h2>", ">Treatments for everyone</h2>"),
    ('alt="Une main tient doucement celle d’une personne âgée"', 'alt="A hand gently holding an older person’s hand"'),
    ('<li><a href="#sport">Sport</a></li>', '<li><a href="#sport">Sport</a></li>'),
    ('<h3 class="carte-categorie">Détente</h3>', '<h3 class="carte-categorie">Relaxation</h3>'),
    ('<h3 class="carte-categorie">Duo et quatre mains</h3>', '<h3 class="carte-categorie">Duo and four hands</h3>'),
    ('<h3 class="carte-categorie">Soins ciblés</h3>', '<h3 class="carte-categorie">Targeted treatments</h3>'),
    ('<h3 class="carte-categorie">Maman et enfant</h3>', '<h3 class="carte-categorie">Mother and child</h3>'),
    ('<h3 class="carte-categorie">Soins express</h3>', '<h3 class="carte-categorie">Express treatments</h3>'),
    ('<h3 class="carte-categorie">Soin signature</h3>', '<h3 class="carte-categorie">Signature treatment</h3>'),
    ('<p class="carte-accroche">Tout le corps, pour se détendre.</p>', '<p class="carte-accroche">The whole body, to unwind.</p>'),
    ('<p class="carte-accroche">À deux côte à côte, ou deux accompagnantes pour vous.</p>', '<p class="carte-accroche">Side by side for two, or two practitioners just for you.</p>'),
    ('<p class="carte-accroche">Le dos, les muscles, la récupération après l’effort.</p>', '<p class="carte-accroche">Back, muscles and recovery after exercise.</p>'),
    ('<p class="carte-accroche">Pendant la grossesse, après la naissance, et pour les enfants.</p>', '<p class="carte-accroche">During pregnancy, after birth, and for children.</p>'),
    ('<p class="carte-accroche">20&nbsp;minutes, pour une vraie pause.</p>', '<p class="carte-accroche">20&nbsp;minutes for a real break.</p>'),
    ('<p class="carte-accroche">Notre soin le plus complet.</p>', '<p class="carte-accroche">Our most complete treatment.</p>'),
    ('<optgroup label="Détente">', '<optgroup label="Relaxation">'),
    ('<optgroup label="Duo et quatre mains">', '<optgroup label="Duo and four hands">'),
    ('<optgroup label="Soins ciblés">', '<optgroup label="Targeted treatments">'),
    ('<optgroup label="Maman et enfant">', '<optgroup label="Mother and child">'),
    ('<optgroup label="Soins express">', '<optgroup label="Express treatments">'),
    ('<optgroup label="Soin signature">', '<optgroup label="Signature treatment">'),
    ('>Sun Mouv’ Sérénita Sport</h2>', '>Sun Mouv’ Sérénita Sport</h2>'),
    ("L’hiver au Sunrise&nbsp;: des séances de sport ludiques et adaptées à tous les publics.", "Winter at the Sunrise: fun workouts suited to everyone."),
    ("<li><strong>Mardi, jeudi et samedi</strong> matin</li>", "<li><strong>Tuesday, Thursday and Saturday</strong> mornings</li>"),
    ("<li><strong>Fitness et Pilates</strong>, avec des coachs diplômés d’État</li>", "<li><strong>Fitness and Pilates</strong>, with state-certified coaches</li>"),
    ('<li><strong>Renseignements&nbsp;:</strong> Valérie, <a href="tel:+33608002254">06&nbsp;08&nbsp;00&nbsp;22&nbsp;54</a></li>', '<li><strong>Information:</strong> Valérie, <a href="tel:+33608002254">+33&nbsp;6&nbsp;08&nbsp;00&nbsp;22&nbsp;54</a></li>'),
    ('alt="Séance Sun Mouv’ sur la terrasse du Sunrise : mini-trampoline, ballon, élastique et gainage au soleil"', 'alt="Sun Mouv’ session on the Sunrise terrace: mini-trampoline, gym ball, resistance band and core work in the sun"'),
    ('alt="Séance Sun Mouv’ sur la terrasse du Sunrise : gainage sur ballon, saut, mini-trampolines et tapis au sol"', 'alt="Sun Mouv’ session on the Sunrise terrace: plank on a gym ball, jump, mini-trampolines and floor mats"'),
    ('<a class="bouton bouton-plein" href="tel:+33608002254">Appeler Valérie</a>', '<a class="bouton bouton-plein" href="tel:+33608002254">Call Valérie</a>'),
    ('<h3 class="sport-suite">Coaching et événements</h3>', '<h3 class="sport-suite">Coaching and events</h3>'),
    ("Sérénita, c’est aussi des séances de coaching personnalisées ou collectives, avec du matériel et des exercices adaptés.", "Sérénita also offers personal or group coaching sessions, with suitable equipment and exercises."),
    ('alt="Équilibre sur la tête sur un banc d’inversion, sur la plage"', 'alt="Headstand on an inversion bench, on the beach"'),
    ('alt="Étirement devant la vitrine « Massage », à côté d’un mini-trampoline"', 'alt="Stretching in front of the “Massage” shop window, next to a mini trampoline"'),
    ('alt="Silhouette d’une danseuse face au soleil, en danse primitive"', 'alt="Silhouette of a dancer facing the sun, in primitive dance"'),
    ("<h3>Coaching personnalisé</h3><p>Des séances pour vous seul(e).</p>", "<h3>Personal coaching</h3><p>One-to-one sessions.</p>"),
    ("<h3>Collectif</h3><p>Groupes, entreprises, séminaires, événementiels.</p>", "<h3>Group</h3><p>Groups, companies, seminars, events.</p>"),
    ("<h3>Danse primitive</h3><p>En solo ou en groupe.</p>", "<h3>Primitive dance</h3><p>Solo or in a group.</p>"),
    ("<h3>Récupération sportive</h3><p>Pour vos événements, nous venons masser vos sportifs en salle de sport ou sur la plage.</p>",
     "<h3>Sports recovery</h3><p>For your events, we come to massage your athletes at the gym or on the beach.</p>"),
    ('alt="Cours collectifs sur la plage en 2017, avec mini-trampolines et ballons de gym face à la mer"',
     'alt="Group classes on the beach in 2017, with mini trampolines and gym balls facing the sea"'),
    ('alt="Affiche de la 6e journée Sport Santé de la Ligue contre l’obésité, le 27 août 2017 à Sète, et photos des cours sur la plage"',
     'alt="Poster for the 6th Sport and Health Day of the French anti-obesity league, 27 August 2017 in Sète, with photos of the beach classes"'),
    ("En 2017&nbsp;: les cours collectifs sur la plage, et la participation de Sandy à la 6<sup>e</sup>&nbsp;journée Sport Santé de la Ligue contre l’obésité, à Sète.",
     "In 2017: group classes on the beach, and Sandy’s participation in the 6th Sport and Health Day of the Ligue contre l’obésité (the French anti-obesity league), in Sète."),
    ("Sandy est coach diplômée d’État, spécialisée en Pilates, sophrologie et posturologie.", "Sandy is a state-certified coach, specialising in Pilates, sophrology and posturology."),
    ("Le bien-être n’a pas d’âge, ni de différence. Des massages et des soins pour tous, à chaque étape de la vie.",
     "Well-being has no age and makes no distinction. Massages and treatments for everyone, at every stage of life."),
    ("<li>Nourrissons</li>", "<li>Babies</li>"),
    ("<li>Enfants</li>", "<li>Children</li>"),
    ("<li>Femmes enceintes</li>", "<li>Pregnant women</li>"),
    ("<li>Adultes</li>", "<li>Adults</li>"),
    ("<li>Personnes en situation de handicap</li>", "<li>People with disabilities</li>"),
    ("<li>Personnes malades ou en accompagnement de fin de vie</li>", "<li>People who are ill or receiving end-of-life care</li>"),
    ('class="titre-centre">Soins et tarifs</h2>', 'class="titre-centre">Treatments &amp; prices</h2>'),
    ("Choisissez un soin pour découvrir son histoire et ses bienfaits.", "Choose a treatment to discover its story and its benefits."),
    ("Sur rendez-vous&nbsp;: appelez Sandy ou Sandra.</p>", "By appointment: call Sandy or Sandra.</p>"),
    ("Nos soins sont des soins de bien-être&nbsp;: ils ne remplacent pas un avis ou un traitement médical.",
     "Our treatments are well-being treatments: they do not replace medical advice or treatment."),
    ('<h3 id="fiche-titre">Soin</h3>', '<h3 id="fiche-titre">Treatment</h3>'),
    ('aria-label="Fermer la fiche"', 'aria-label="Close"'),
    ("Appeler Sandy", "Call Sandy"),
    ("Appeler Sandra", "Call Sandra"),
    # Bon cadeau : la carte reste en français (comme le bon remis au client) ; seuls les choix sont traduits
    ("<label for=\"bon-soin\">Adapter le bon au soin choisi</label>", "<label for=\"bon-soin\">Adapt the voucher to the chosen treatment</label>"),
    ('<option value="huiles-30">Massage aux huiles essentielles chaudes bio — 30 min</option>', '<option value="huiles-30">Warm organic essential oil massage — 30 min</option>'),
    ('<option value="huiles-60">Massage aux huiles essentielles chaudes bio — 60 min</option>', '<option value="huiles-60">Warm organic essential oil massage — 60 min</option>'),
    ('<option value="cranien">Crânien Sérénita — 20 min</option>', '<option value="cranien">Sérénita head massage — 20 min</option>'),
    ('<option value="visage">Visage Sérénita — 20 min</option>', '<option value="visage">Sérénita facial — 20 min</option>'),
    ('<option value="reflexologie">Réflexologie plantaire et palmaire Sérénita — 20 min</option>', '<option value="reflexologie">Sérénita foot and hand reflexology — 20 min</option>'),
    ('<option value="dos">Massage du dos et cervicales — 40 min</option>', '<option value="dos">Back and neck massage — 40 min</option>'),
    ('<option value="recuperation">Massage récupération sportive — 60 min</option>', '<option value="recuperation">Sports recovery massage — 60 min</option>'),
    ('<option value="prenatal">Sérénita prénatal et postnatal — 60 min</option>', '<option value="prenatal">Sérénita pregnancy and postnatal — 60 min</option>'),
    ('<option value="monde">Massages du monde — 75 min</option>', '<option value="monde">Massages of the world — 75 min</option>'),
    ('<option value="quatre_mains">Sérénita 4 mains — 45 min</option>', '<option value="quatre_mains">Sérénita four-hand massage — 45 min</option>'),
    ('<option value="duo" selected>Duo Sérénita — 60 min</option>', '<option value="duo" selected>Sérénita Duo — 60 min</option>'),
    ('<option value="ventouses">Ventouses — 45 min</option>', '<option value="ventouses">Cupping — 45 min</option>'),
    ('<option value="skin_soul">«&#8239;Skin &amp; Soul&#8239;» massage thérapeutique et dépouillement — 2 h 30 à 3 h</option>', '<option value="skin_soul">“Skin &amp; Soul” therapeutic massage and release — 2 h 30 to 3 h</option>'),
    ('<option value="enfant">Massage signature Sandra pour enfant — 40 min</option>', '<option value="enfant">Sandra’s signature massage for children — 40 min</option>'),
    ("<label for=\"bon-style\">Style du massage en duo</label>", "<label for=\"bon-style\">Duo massage style</label>"),
    ('<option value="monde" selected>Massage du monde</option>', '<option value="monde" selected>Massages of the world</option>'),
    ('<option value="huiles">Huiles essentielles chaudes bio</option>', '<option value="huiles">Warm organic essential oils</option>'),
    ('<legend>Choisissez l’occasion</legend>', '<legend>Choose the occasion</legend>'),
    ('<span>Toutes occasions</span>', '<span>Any occasion</span>'),
    ('<span>Noël</span>', '<span>Christmas</span>'),
    ('<span>Saint-Valentin</span>', '<span>Valentine’s Day</span>'),
    ('<span>Anniversaire</span>', '<span>Birthday</span>'),
    ('<span>Fête des Mères</span>', '<span>Mother’s Day</span>'),
    ('<span>Fête des Pères</span>', '<span>Father’s Day</span>'),
    ('Votre message sur le bon <span class="facultatif">(facultatif)</span>', 'Your message on the voucher <span class="facultatif">(optional)</span>'),
    ('placeholder="Ex.&nbsp;: Joyeux Noël Maman, prends soin de toi&nbsp;!"', 'placeholder="E.g. Merry Christmas Mum, take good care of yourself!"'),
    ("Il s’affiche sur l’aperçu et sera écrit sur votre bon.", "It appears on the preview and will be written on your voucher."),
    ('<legend>Choisissez votre accompagnante</legend>', '<legend>Choose who gives the massage</legend>'),
    ('Votre e-mail pour recevoir le bon <span class="facultatif">(facultatif)</span>', 'Your e-mail to receive the voucher <span class="facultatif">(optional)</span>'),
    ('placeholder="vous@exemple.fr"', 'placeholder="you@example.com"'),
    ('<span>J’accepte les <a href="conditions-generales.html#bons" target="_blank">conditions générales</a> (version&nbsp;1.0), dont la validité du bon&nbsp;: 1&nbsp;an.</span>',
     '<span>I accept the <a href="../conditions-generales.html#bons" target="_blank" hreflang="fr">general terms and conditions</a> (in French, version&nbsp;1.0), including the voucher’s validity: 1&nbsp;year.</span>'),
    ("Cochez d’abord la case pour accepter les conditions générales.", "First tick the box to accept the general terms and conditions."),
    (">Commander à Sandy par SMS</a>", ">Order from Sandy by text message</a>"),
    ("Le SMS reprend votre bon&nbsp;: Sandy vous dit comment régler, puis vous l’envoie. Sur ordinateur, appelez le 06&nbsp;77&nbsp;79&nbsp;72&nbsp;72. Rien n’est enregistré sur ce site.",
     "The text message contains your voucher: Sandy tells you how to pay, then sends it to you. On a computer, call +33&nbsp;6&nbsp;77&nbsp;79&nbsp;72&nbsp;72. Nothing is stored on this site."),
    ("Aperçu du bon&nbsp;: Duo Sérénita — 60 min, Massage du monde.", "Voucher preview: Sérénita Duo — 60 min, Massages of the world."),
    (">Offrir un massage</h2>", ">Give a massage</h2>"),
    ("Un anniversaire, une future maman, un merci&nbsp;: offrez le soin de votre choix avec un bon cadeau Sérénita.",
     "A birthday, a mum-to-be, a thank-you: give the treatment of your choice with a Sérénita gift voucher."),
    ('<li>Choisissez le soin à offrir dans <a href="#tarifs">la carte</a>, l’occasion et votre accompagnante.</li>', '<li>Choose the treatment from <a href="#tarifs">the menu</a>, the occasion and who gives the massage.</li>'),
    ("<li>Commandez le bon par SMS ou appelez-la.</li>", "<li>Order the voucher by text message, or call her.</li>"),
    ("<p>Le bon est valable 1&nbsp;an. Réglez en espèces ou par chèque au salon, ou par virement Wero&nbsp;: le bon vous est envoyé par message ou par e-mail, avec le numéro de votre accompagnante pour prendre rendez-vous.</p>",
     "<p>The voucher is valid for 1&nbsp;year. Pay by cash or cheque at the salon, or by Wero transfer: the voucher is sent to you by text message or e-mail, with Sandy’s or Sandra’s number to book your appointment.</p>"),
    ("Sandy et Sandra vous reçoivent pour un massage en solo, en duo ou à quatre mains.", "Sandy and Sandra welcome you for a solo, duo or four-hand massage."),
    ('alt="Sandy et Sandra, de dos, en tenue Sérénita, pendant un massage à quatre mains"',
     'alt="Sandy and Sandra, seen from behind in Sérénita tops, during a four-hand massage"'),
    ('<span class="parcours-quand">À 16&nbsp;ans</span>', '<span class="parcours-quand">At 16</span>'),
    ("Opérée d’une hernie discale (L5-S1), elle vit avec un handicap. Elle y gagne une connaissance profonde du corps.",
     "After surgery for a herniated disc (L5-S1), she lives with a disability. It gives her a deep knowledge of the body."),
    ('<span class="parcours-quand">Au laboratoire</span>', '<span class="parcours-quand">In the laboratory</span>'),
    ("Salariée du laboratoire le plus ancien en prescription de phytothérapie et d’aromathérapie, elle suit des formations scientifiques très poussées sur le corps humain et l’ensemble de ses systèmes.",
     "Employed by the oldest laboratory in prescription herbal medicine and aromatherapy, she completes advanced scientific training on the human body and all of its systems."),
    ('<span class="parcours-quand">À la naissance</span>', '<span class="parcours-quand">At birth</span>'),
    ("Elle naît en siège&nbsp;: déjà, elle ne voulait pas venir au monde.", "She is born breech: already, she did not want to come into the world."),
    ('<span class="parcours-quand">À 40&nbsp;ans</span>', '<span class="parcours-quand">At 40</span>'),
    ("Elle apprend que son père n’est pas son père biologique, et qu’un non-dit entoure aussi sa grand-mère maternelle. Ces découvertes la poussent à étudier le transgénérationnel&nbsp;: les ancêtres et l’accueil de leur histoire, mais aussi la symbolique transgénérationnelle du prénom choisi, qui a lui aussi son histoire. C’est le sens de son soin de dépouillement et de réalignement&nbsp;: libérer les lignées maternelle et paternelle, chez la femme comme chez l’homme.",
     "She learns that her father is not her biological father, and that her maternal grandmother is also surrounded by things left unsaid. These discoveries lead her to study transgenerational work: the ancestors and embracing their history, but also the transgenerational symbolism of the first name chosen, which has its own history too. This is the meaning of her release and realignment session: freeing the maternal and paternal lines, for women and men alike."),
    ('<span class="parcours-quand">À 42&nbsp;ans</span>', '<span class="parcours-quand">At 42</span>'),
    ("Alors que son quatrième enfant n’a que 8&nbsp;mois, elle obtient son diplôme d’État d’éducatrice sportive avec l’EMSAT et se forme au Pilates avec le Studio Pilates Narbonne. Elle se forme aussi aux massages et à la santé intégrative avec le centre ADNR Formation, et à la posturologie statique et dynamique avec Philippe Arnau.",
     "While her fourth child is only 8&nbsp;months old, she earns her state diploma as a sports instructor with EMSAT and trains in Pilates with Studio Pilates Narbonne. She also trains in massage and integrative health with the ADNR Formation centre, and in static and dynamic posturology with Philippe Arnau."),
    ('<span class="parcours-quand">À 46&nbsp;ans</span>', '<span class="parcours-quand">At 46</span>'),
    ("Elle entre chez les sapeurs-pompiers volontaires&nbsp;!", "She joins the volunteer firefighters!"),
    ('<span class="parcours-quand">Aujourd’hui</span>', '<span class="parcours-quand">Today</span>'),
    ("Maman de quatre enfants, mamita, sapeur-pompier volontaire et coach sportive diplômée d’État, Sandy a été brisée dans tous ses corps, mais elle en tire une expertise juste et humble.",
     "Mother of four, “mamita”, volunteer firefighter and state-certified sports coach, Sandy has been broken in all her bodies, but she draws from it a fair and humble expertise."),
    ('<span class="parcours-quand">Au cœur de sa vie</span>', '<span class="parcours-quand">At the heart of her life</span>'),
    ("La spiritualité tient une place essentielle dans sa vie&nbsp;: le rapport au sacré, aux origines et à ce qui dépasse le visible.",
     "Spirituality holds an essential place in her life: her relationship to the sacred, to her origins and to what lies beyond the visible."),
    ('alt="Palmiers au coucher du soleil, reflétés dans l’eau"', 'alt="Palm trees at sunset, reflected in the water"'),
    ("«&#8239;Tout est possible&#8239;: il suffit de vouloir et de se donner le pouvoir. La foi&#8239;! La confiance en soi&#8239;!&#8239;»",
     "“Anything is possible: you just have to want it and give yourself the power. Faith! Self-confidence!”"),
    ("Son soin signature&nbsp;: «&#8239;Skin &amp; Soul&#8239;», massage thérapeutique et dépouillement transgénérationnel.", "Her signature treatment: “Skin &amp; Soul”, therapeutic massage and transgenerational release."),
    ("«&#8239;Tu es la personne la plus importante de ta vie.&#8239;»", "“You are the most important person in your life.”"),
    ("Pendant 22&nbsp;ans, Sandra a accompagné les enfants et leurs parents en tant qu’accompagnatrice parentale. Des années riches de rencontres, d’écoute et de partage, qui lui ont appris à observer, à comprendre les émotions et à accueillir chacun avec bienveillance et intuition.",
     "For 22&nbsp;years, Sandra supported children and their parents as a parenting support worker. Years full of encounters, listening and sharing, which taught her to observe, to understand emotions and to welcome everyone with kindness and intuition."),
    ("Au fil de son expérience, elle a compris combien il était important de prendre soin des parents aussi. Dans un quotidien où tout va vite, où l’on doit sans cesse avancer, on oublie souvent de s’accorder du temps, de souffler et de penser à soi.",
     "Over the years, she realised how important it was to care for the parents too. In a daily life where everything moves fast and we always have to keep going, we often forget to take time, to breathe and to think of ourselves."),
    ("Son propre parcours lui a également appris l’importance de cette écoute du corps. Ses douleurs physiques, les difficultés et les épreuves l’ont amenée à comprendre combien elles pouvaient prendre de place dans nos vies. Elle a appris à transformer ces expériences en force.",
     "Her own journey also taught her the importance of listening to the body. Physical pain, hardships and trials led her to understand how much room they can take up in our lives. She learned to turn these experiences into strength."),
    ("Aujourd’hui, elle a envie de mettre cette force, cette sensibilité et toute la belle énergie que la vie lui a transmise au service des autres. À travers ses massages, elle souhaite offrir bien plus qu’un soin&nbsp;: un moment d’écoute par le toucher, de douceur et de réconfort. Accompagner chacun à se reconnecter à son corps, à relâcher ses tensions et à retrouver un peu de légèreté.",
     "Today, she wants to put this strength, this sensitivity and all the beautiful energy life has given her at the service of others. Through her massages, she wishes to offer much more than a treatment: a moment of listening through touch, of gentleness and comfort. Helping everyone reconnect with their body, release their tension and find a little lightness again."),
    ("Elle tient à remercier Sandy, qui l’a formée, lui a donné confiance et l’élan pour entreprendre cette nouvelle voie. Une amitié de cœur à sœur.",
     "She wishes to thank Sandy, who trained her and gave her the confidence and the impetus to take this new path. A heart-to-heart friendship, like sisters."),
    ('alt="Sandy et Sandra main dans la main dans un fauteuil en forme de cœur, au bord de la mer"', 'alt="Sandy and Sandra holding hands in a heart-shaped wicker seat, by the sea"'),
    ('alt="Sandra masse le dos d’une cliente dans une cabane en bambou"', 'alt="Sandra massaging a client’s back in a bamboo hut"'),
    ('<p class="philosophie">Prendre soin des autres commence par prendre soin de soi. C’est notre philosophie chez Sérénita.</p>',
     '<p class="philosophie">Caring for others begins with caring for yourself. That is our philosophy at Sérénita.</p>'),
    ("Ses massages signature&nbsp;: le massage pour enfant et la récupération sportive, qu’elle adore pratiquer.", "Her signature massages: the children’s massage and sports recovery, which she loves to give."),
    ('<h2 id="titre-avis">Avis clients</h2>', '<h2 id="titre-avis">Customer reviews</h2>'),
    ('<span class="note-nombre">26 avis sur Google</span>', '<span class="note-nombre">26 reviews on Google</span>'),
    ("Vous êtes venus nous voir&nbsp;? Votre avis aide d’autres personnes à nous trouver.", "Have you visited us? Your review helps others find us."),
    (">Lire les avis</a>", ">Read the reviews</a>"),
    (">Donner votre avis</a>", ">Leave a review</a>"),
    ('alt="L’espace soins Sérénita : la table de massage face aux fenêtres ouvertes sur la mer"', 'alt="The Sérénita treatment room: the massage table facing windows that open onto the sea"'),
    ('<h2 id="titre-lieu">Le lieu</h2>', '<h2 id="titre-lieu">The place</h2>'),
    ("«&#8239;Entre ciel et terre face à la mer, bercé par l’énergie de la Méditerranée.&#8239;»",
     "“Between sky and earth, facing the sea, cradled by the energy of the Mediterranean.”"),
    ("Notre espace soins se trouve à l’intérieur du Sunrise Beach Hôtel, face à la plage des Chalets.",
     "Our treatment room is inside the Sunrise Beach Hôtel, facing Plage des Chalets."),
    ('rel="noopener">Itinéraire</a>', 'rel="noopener">Directions</a>'),
    ('alt="Sunrise Beach Hôtel – ouvrir le site de l’hôtel"', 'alt="Sunrise Beach Hôtel – open the hotel’s website"'),
    ('<h2 id="titre-questions">Questions fréquentes</h2>', '<h2 id="titre-questions">Frequently asked questions</h2>'),
    ('<h2 id="titre-contact">Prendre rendez-vous</h2>', '<h2 id="titre-contact">Book an appointment</h2>'),
    ("Sur rendez-vous, 7&nbsp;jours sur&nbsp;7. Appelez Sandy ou Sandra.", "By appointment, 7&nbsp;days a week. Call Sandy or Sandra."),
    ("Suivez Sérénita sur Instagram&nbsp;: @serenita_gruissan", "Follow Sérénita on Instagram: @serenita_gruissan"),
    ('alt="QR code du site sandycrazyconcept.fr"', 'alt="QR code for the sandycrazyconcept.fr website"'),
    ('alt="Sandy masse le dos d’une cliente dans sa salle de massage"', 'alt="Sandy massaging a client’s back in her massage room"'),
    ("Scannez ce code avec l’appareil photo de votre téléphone pour garder le site à portée de main.", "Scan this code with your phone’s camera to keep the website at hand."),
    ("<p>Sérénita Gruissan, massages et soins thérapeutiques</p>", "<p>Sérénita Gruissan, massages and therapeutic treatments</p>"),
    ('<p class="liens-legaux"><a href="mentions-legales.html">Mentions légales</a> · <a href="conditions-generales.html">Conditions générales</a> · <a href="mentions-legales.html#confidentialite">Confidentialité</a></p>',
     '<p class="liens-legaux"><a href="../mentions-legales.html" hreflang="fr">Legal notice</a> · <a href="../conditions-generales.html" hreflang="fr">Terms and conditions</a> · <a href="../mentions-legales.html#confidentialite" hreflang="fr">Privacy</a> (in French)</p>'),
    ('<nav class="barre-appel" aria-label="Appeler">', '<nav class="barre-appel" aria-label="Call">'),
]

CHEMINS = [
    ('href="favicon.png"', 'href="../favicon.png"'),
    ('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"'),
    ('href="fonts/', 'href="../fonts/'),
    ('href="css/', 'href="../css/'),
    ('src="js/', 'src="../js/'),
    ('src="img/', 'src="../img/'),
    ('srcset="img/', 'srcset="../img/'),
    (', img/', ', ../img/'),
]


def main():
    fr = (RACINE / "index.html").read_text(encoding="utf-8")
    en = fr

    # Carte des soins, rangée par catégories comme la carte française (une liste par catégorie)
    debut = en.index('<div class="carte">')
    fin = en.index('        <p class="rappel">', debut)
    ordre = re.findall(r'data-fiche="([^"]+)"', en[debut:fin])
    par_cle = {s["cle"]: s for s in SOINS}
    if sorted(ordre) != sorted(par_cle):
        print("Soins différents entre la carte française et SOINS :", sorted(set(ordre) ^ set(par_cle)))
        sys.exit(1)
    pos = debut
    while True:
        # début de ligne exact (8 espaces) : les listes des fiches, plus indentées, ne doivent pas compter
        a = en.find('\n        <ul class="soins">\n', pos, fin)
        if a < 0:
            break
        a += len('\n        <ul class="soins">\n')
        b = en.index('\n        </ul>\n', a) + 1
        cles = re.findall(r'data-fiche="([^"]+)"', en[a:b])
        neuf = "".join(soin_html(par_cle[c]) for c in cles)
        en = en[:a] + neuf + en[b:]
        fin += len(neuf) - (b - a)
        pos = a + len(neuf)

    # Questions fréquentes
    a = en.index('<div class="faq">\n')
    b = en.index('        </div>\n      </div>\n    </section>', a)
    items = "\n".join('          <details>\n            <summary>%s</summary>\n            <p>%s</p>\n          </details>' % qr for qr in FAQ)
    en = en[:a] + '<div class="faq">\n' + items + "\n" + en[b:]

    manquants = []
    for avant, apres in PAIRES:
        if avant not in en:
            manquants.append(avant[:90])
            continue
        en = en.replace(avant, apres)
    for avant, apres in CHEMINS:
        en = en.replace(avant, apres)

    if manquants:
        print("Textes français introuvables (traduction à mettre à jour) :")
        for m in manquants:
            print("  -", m)
        sys.exit(1)

    # Contrôle : reste-t-il du français visible ?
    texte = re.sub(r"<script.*?</script>|<[^>]+>", " ", en, flags=re.S)
    suspects = re.findall(r"\b(?:les|des|vous|votre|avec|pour|dans|sur|une|est|sont|nous|soin|soins)\b", texte)
    if suspects:
        print("Mots français restants :", sorted(set(suspects)))

    (RACINE / "en").mkdir(exist_ok=True)
    (RACINE / "en" / "index.html").write_text(en, encoding="utf-8")
    print("en/index.html écrit")


if __name__ == "__main__":
    main()
