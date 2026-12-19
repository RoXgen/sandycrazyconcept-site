/* Sérénita Gruissan — aperçu du bon cadeau.
   Le soin choisi (et, pour le duo, le style du massage) s'inscrit sur la carte du bon,
   comme sur le bon remis au client ; l'occasion (Noël, Saint-Valentin…) change l'image de la carte
   (Noël proposé d'office du 15 novembre au 25 décembre, Saint-Valentin du 20 janvier au 14 février) ;
   le message de la personne qui offre s'écrit sur l'aperçu ; le bon porte le numéro de la seule
   accompagnante choisie (Sandy et Sandra encaissent chacune pour leur compte), imposée pour les soins
   signature. « Commander » ouvre un SMS prérempli vers elle (soin, occasion, message, e-mail du client),
   une fois cochée la case d'acceptation des conditions générales : le SMS indique la version acceptée
   (sa date d'envoi fait foi de la date d'acceptation ; rien n'est enregistré sur le site).
   Sans JavaScript, la carte montre le duo « Massage du monde », toutes occasions, avec le numéro de Sandy.
   Aucun cookie, aucun appel externe : rien n'est envoyé ni enregistré par le site. */
(function () {
  "use strict";

  var choix = document.querySelector(".bon-choix");
  var carte = document.querySelector(".bon-carte");
  if (!choix || !carte) { return; }

  var soin = document.getElementById("bon-soin");
  var style = document.getElementById("bon-style");
  var occasions = document.querySelector(".bon-occasions");
  var radios = occasions ? occasions.querySelectorAll('input[name="bon-occasion"]') : [];
  var champMessage = document.getElementById("bon-message");
  var image = carte.querySelector("img");
  var source = carte.querySelector("source");
  var dossier = image.getAttribute("src").replace(/[^\/]*$/, "");
  // Une image par occasion : img/bon-cadeau-<occasion>-768|1536.webp|jpg (toutes occasions : img/bon-cadeau-…)
  var OCCASIONS = ["noel", "anniversaire", "saint-valentin", "fete-des-meres", "fete-des-peres"];
  var blocStyle = choix.querySelector(".bon-choix-style");
  var format = carte.querySelector(".bon-format");
  var nom = carte.querySelector(".bon-style");
  var message = carte.querySelector(".bon-message");
  var resume = choix.querySelector(".bon-resume");
  var anglais = document.documentElement.lang === "en";
  var choixAccompagnante = choix.querySelectorAll('input[name="bon-accompagnante"]');
  var aideAccompagnante = choix.querySelector(".bon-aide-accompagnante");
  var champEmail = document.getElementById("bon-email");
  var commander = document.getElementById("bon-commander");
  var aideCommande = choix.querySelector(".bon-aide-commande");
  var tel = carte.querySelector(".bon-tel");
  var accepte = document.getElementById("bon-accepte");
  var aideAccepte = document.getElementById("bon-aide-accepte");

  // Version des conditions générales acceptée en commandant : à changer avec celle de conditions-generales.html.
  var VERSION_CG = "1.0 du 19/12/2026";

  // Chacune à son compte : le bon porte le numéro de celle qui le vend.
  var ACCOMPAGNANTES = {
    sandy: { nom: "Sandy", tel: "+33677797272", affiche: "06\u00a077\u00a079\u00a072\u00a072", international: "+33\u00a06\u00a077\u00a079\u00a072\u00a072" },
    sandra: { nom: "Sandra", tel: "+33646586847", affiche: "06\u00a046\u00a058\u00a068\u00a047", international: "+33\u00a06\u00a046\u00a058\u00a068\u00a047" }
  };
  // Soins signature : une seule accompagnante possible.
  var SIGNATURES = { skin_soul: "sandy", enfant: "sandra" };

  // Textes du bon, toujours en français comme le bon imprimé : [ligne du format, nom ou style du soin]
  var BONS = {
    "huiles-30": ["Massage de 30 minutes", "Huiles essentielles chaudes bio"],
    "huiles-60": ["Massage d’une heure", "Huiles essentielles chaudes bio"],
    cranien: ["Soin de 20 minutes", "Crânien Sérénita"],
    visage: ["Soin de 20 minutes", "Visage Sérénita"],
    reflexologie: ["Soin de 20 minutes", "Réflexologie plantaire et palmaire"],
    dos: ["Massage de 40 minutes", "Dos et cervicales"],
    recuperation: ["Massage d’une heure", "Récupération sportive"],
    prenatal: ["Massage d’une heure", "Prénatal et postnatal"],
    monde: ["Massage de 75 minutes", "Massage du monde"],
    quatre_mains: ["Massage de 45 minutes", "À quatre mains"],
    duo: ["Massage en duo d’une heure", null],
    ventouses: ["Soin de 45 minutes", "Ventouses"],
    skin_soul: ["Massage soin signature", "Skin & Soul"], // sans durée sur le bon (demande de Sandy, 14/12)
    enfant: ["Massage enfant de 40 minutes", "Signature Sandra"]
  };
  var STYLES = { monde: "Massage du monde", huiles: "Huiles essentielles chaudes bio" };

  // Réduit la taille du texte s'il dépasse la largeur prévue sur la carte.
  function ajuster(el) {
    el.style.setProperty("--ajuste", "1");
    var largeur = el.clientWidth;
    var besoin = el.scrollWidth;
    if (largeur && besoin > largeur) {
      el.style.setProperty("--ajuste", String(Math.max(0.55, (largeur / besoin) * 0.97)));
    }
  }

  // Le message (écrit plus gros depuis le 14/12) tient sur deux lignes au plus et ne descend jamais
  // sur les numéros du bas : on réduit la taille jusqu'à ce qu'il rentre.
  function ajusterMessage() {
    if (!message) { return; }
    var facteur = 1;
    message.style.setProperty("--ajuste", "1");
    var taille = parseFloat(getComputedStyle(message).fontSize) || 1;
    // hauteur des lignes (offsetHeight) : les jambages de l'écriture peuvent dépasser un peu, comme avant
    var place = tel ? tel.offsetTop - message.offsetTop - 1 : Infinity;
    while (facteur > 0.55 && (message.offsetHeight > taille * facteur * 2 + 2 || message.offsetHeight > place)) {
      facteur -= 0.02;
      message.style.setProperty("--ajuste", String(facteur));
    }
  }

  function dessiner() {
    var cle = soin.value;
    var def = BONS[cle] || BONS.duo;
    var duo = cle === "duo";
    blocStyle.hidden = !duo;
    format.textContent = def[0];
    nom.textContent = "“" + (duo ? STYLES[style.value] : def[1]) + "”";
    ajuster(format);
    ajuster(nom);
    ajusterMessage();
  }

  function occasionChoisie() {
    for (var i = 0; i < radios.length; i++) {
      if (radios[i].checked) { return radios[i]; }
    }
    return null;
  }

  function poserImage() {
    var choisie = occasionChoisie();
    var cle = choisie ? choisie.value : "";
    var base = dossier + (OCCASIONS.indexOf(cle) >= 0 ? "bon-cadeau-" + cle : "bon-cadeau");
    if (source) { source.srcset = base + "-768.webp 768w, " + base + "-1536.webp 1536w"; }
    image.srcset = base + "-768.jpg 768w, " + base + "-1536.jpg 1536w";
    image.src = base + "-768.jpg";
  }

  function annoncer() {
    var texte = soin.options[soin.selectedIndex].text;
    if (soin.value === "duo") { texte += ", " + style.options[style.selectedIndex].text; }
    var choisie = occasionChoisie();
    if (choisie && OCCASIONS.indexOf(choisie.value) >= 0) {
      texte += ", " + choisie.parentNode.textContent.trim();
    }
    texte += ", " + ACCOMPAGNANTES[accompagnanteChoisie()].nom;
    resume.textContent = (anglais ? "Voucher preview: " : "Aperçu du bon : ") + texte + ".";
  }

  function ecrireMessage() {
    if (!message || !champMessage) { return; }
    message.textContent = champMessage.value.replace(/\s+/g, " ").trim();
    ajusterMessage();
  }

  // Occasion du moment, proposée à l'ouverture de la page.
  function occasionDuMoment(date) {
    var mois = date.getMonth() + 1;
    var jour = date.getDate();
    if ((mois === 11 && jour >= 15) || (mois === 12 && jour <= 25)) { return "noel"; }
    if ((mois === 1 && jour >= 20) || (mois === 2 && jour <= 14)) { return "saint-valentin"; }
    return "classique";
  }

  function accompagnanteChoisie() {
    for (var i = 0; i < choixAccompagnante.length; i++) {
      if (choixAccompagnante[i].checked) { return choixAccompagnante[i].value; }
    }
    return "sandy";
  }

  // Soin signature : l'autre accompagnante est grisée.
  function imposerAccompagnante() {
    var imposee = SIGNATURES[soin.value] || null;
    for (var i = 0; i < choixAccompagnante.length; i++) {
      var r = choixAccompagnante[i];
      r.disabled = !!imposee && r.value !== imposee;
      if (imposee) { r.checked = r.value === imposee; }
    }
    if (aideAccompagnante) {
      aideAccompagnante.hidden = !imposee;
      if (imposee) {
        aideAccompagnante.textContent = anglais
          ? ACCOMPAGNANTES[imposee].nom + "’s signature treatment."
          : "Soin signature de " + ACCOMPAGNANTES[imposee].nom + ".";
      }
    }
  }

  function texteSms(a) {
    var soinTexte = soin.options[soin.selectedIndex].text;
    if (soin.value === "duo") { soinTexte += " (" + style.options[style.selectedIndex].text + ")"; }
    var choisie = occasionChoisie();
    var occasionTexte = choisie && OCCASIONS.indexOf(choisie.value) >= 0 ? choisie.parentNode.textContent.trim() : "";
    var mot = champMessage ? champMessage.value.replace(/\s+/g, " ").trim() : "";
    var email = champEmail ? champEmail.value.trim() : "";
    var lignes = anglais
      ? ["Hello " + a.nom + ", I would like to order a Sérénita gift voucher:", "- Treatment: " + soinTexte]
      : ["Bonjour " + a.nom + ", je souhaite commander un bon cadeau Sérénita :", "- Soin : " + soinTexte];
    if (occasionTexte) { lignes.push((anglais ? "- Occasion: " : "- Occasion : ") + occasionTexte); }
    if (mot) { lignes.push((anglais ? "- Message on the voucher: “" : "- Message sur le bon : « ") + mot + (anglais ? "”" : " »")); }
    if (email) { lignes.push((anglais ? "- My e-mail to receive the voucher: " : "- Mon e-mail pour recevoir le bon : ") + email); }
    lignes.push(anglais
      ? "I accept the Sérénita general terms and conditions, version " + VERSION_CG + " (gift voucher valid for 1 year)."
      : "J’accepte les conditions générales de Sérénita, version " + VERSION_CG + " (bon valable 1 an).");
    lignes.push(anglais ? "How can I pay (cash, cheque or Wero)? Thank you!" : "Comment puis-je régler (espèces, chèque ou Wero) ? Merci !");
    return lignes.join("\n");
  }

  // Numéro sur le bon et SMS de commande : ceux de l'accompagnante choisie.
  function accompagnante() {
    var a = ACCOMPAGNANTES[accompagnanteChoisie()];
    if (tel) { tel.textContent = "Rendez-vous\u00a0: " + a.nom + " " + a.affiche; }
    if (commander) {
      commander.textContent = anglais ? "Order from " + a.nom + " by text message" : "Commander à " + a.nom + " par SMS";
      var sms = "sms:" + a.tel + "?&body=" + encodeURIComponent(texteSms(a));
      // Tant que la case n'est pas cochée, le bouton n'ouvre pas le SMS.
      if (!accepte || accepte.checked) {
        commander.href = sms;
        commander.removeAttribute("aria-disabled");
      } else {
        commander.removeAttribute("href");
        commander.setAttribute("aria-disabled", "true");
        commander.setAttribute("role", "link");
        commander.setAttribute("tabindex", "0");
      }
    }
    if (aideCommande) {
      aideCommande.textContent = anglais
        ? "The text message contains your voucher: " + a.nom + " tells you how to pay, then sends it to you. On a computer, call " + a.international + ". Nothing is stored on this site."
        : "Le SMS reprend votre bon\u00a0: " + a.nom + " vous dit comment régler, puis vous l’envoie. Sur ordinateur, appelez le " + a.affiche + ". Rien n’est enregistré sur ce site.";
    }
  }

  function changer() {
    imposerAccompagnante();
    dessiner();
    annoncer();
    accompagnante();
  }

  choix.hidden = false;
  if (occasions) {
    occasions.hidden = false;
    var actuelle = occasionChoisie();
    if (!actuelle || actuelle.value === "classique") {
      var saison = occasionDuMoment(new Date());
      for (var i = 0; i < radios.length; i++) { radios[i].checked = radios[i].value === saison; }
    }
    for (var j = 0; j < radios.length; j++) {
      radios[j].addEventListener("change", function () { poserImage(); annoncer(); accompagnante(); });
    }
    poserImage();
  }
  soin.addEventListener("change", changer);
  style.addEventListener("change", changer);
  if (champMessage) { champMessage.addEventListener("input", function () { ecrireMessage(); accompagnante(); }); }
  if (champEmail) { champEmail.addEventListener("input", accompagnante); }
  if (accepte) {
    accepte.addEventListener("change", function () {
      if (accepte.checked && aideAccepte) { aideAccepte.hidden = true; }
      accompagnante();
    });
  }
  if (commander) {
    var refuser = function (e) {
      if (accepte && !accepte.checked) {
        e.preventDefault();
        if (aideAccepte) { aideAccepte.hidden = false; }
        accepte.focus();
      }
    };
    commander.addEventListener("click", refuser);
    commander.addEventListener("keydown", function (e) { if (e.key === "Enter") { refuser(e); } });
  }
  for (var k = 0; k < choixAccompagnante.length; k++) {
    choixAccompagnante[k].addEventListener("change", function () { annoncer(); accompagnante(); });
  }
  imposerAccompagnante();
  dessiner();
  ecrireMessage();
  annoncer();
  accompagnante();
  if (document.fonts && document.fonts.ready) { document.fonts.ready.then(function () { dessiner(); }); }
  if ("ResizeObserver" in window) {
    new ResizeObserver(function () { ajuster(format); ajuster(nom); ajusterMessage(); }).observe(carte);
  }
})();
