/* Tests des pages légales et de l'acceptation des conditions générales (décision D-076).
   Usage : node outils/tester-pages-legales.js   (Playwright et Chromium déjà installés)
   Lance un petit serveur local sur le dossier du site, puis vérifie :
   - les 4 pages publiques s'affichent sans erreur et portent les 3 liens légaux en bas de page ;
   - tous les liens internes mènent à une page et à une ancre qui existent ;
   - les conditions générales ont un numéro de version, une date et un sommaire complet ;
   - le bon cadeau ne se commande qu'après la case cochée, et le SMS indique la version acceptée ;
   - le texte de confidentialité n'a pas changé.
   Sort avec le code 1 au premier échec. Signale (sans échouer) les mentions « à compléter » restantes. */
const http = require("http");
const fs = require("fs");
const path = require("path");
const { chromium } = require("playwright");

const RACINE = path.resolve(__dirname, "..");
const PAGES = ["/", "/en/", "/mentions-legales.html", "/conditions-generales.html"];
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".png": "image/png",
  ".jpg": "image/jpeg", ".webp": "image/webp", ".woff2": "font/woff2", ".xml": "application/xml", ".txt": "text/plain" };
const CONFIDENTIALITE = "Ce site ne dépose aucun cookie et ne contient ni formulaire, ni outil de mesure d’audience. Les polices de caractères sont hébergées sur le site lui-même. L’hébergeur peut enregistrer des données techniques de connexion, comme l’adresse IP, pour la sécurité de son service.";

let echecs = 0;
function ok(condition, message) {
  if (condition) { console.log("  ok  " + message); } else { echecs++; console.log("  ÉCHEC  " + message); }
}

function fichier(url) {
  let chemin = decodeURIComponent(url.split("?")[0].split("#")[0]);
  if (chemin.endsWith("/")) { chemin += "index.html"; }
  return path.join(RACINE, chemin);
}

const serveur = http.createServer((req, res) => {
  const f = fichier(req.url);
  if (!f.startsWith(RACINE) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end("introuvable"); return; }
  res.writeHead(200, { "Content-Type": TYPES[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});

async function main() {
  await new Promise((r) => serveur.listen(0, "127.0.0.1", r));
  const base = "http://127.0.0.1:" + serveur.address().port;
  const navigateur = await chromium.launch();
  const page = await navigateur.newPage();
  const erreurs = [];
  page.on("pageerror", (e) => erreurs.push(e.message));
  page.on("console", (m) => { if (m.type() === "error") { erreurs.push(m.text()); } });

  // 1. Pages, liens du bas de page, liens internes
  for (const adresse of PAGES) {
    console.log("Page " + adresse);
    erreurs.length = 0;
    const reponse = await page.goto(base + adresse, { waitUntil: "load" });
    ok(reponse.status() === 200, "s'affiche (HTTP 200)");
    ok((await page.locator("h1").count()) >= 1, "a un titre h1");
    const pied = await page.$$eval("footer.pied .liens-legaux a", (as) => as.map((a) => [a.textContent.trim(), a.getAttribute("href")]));
    const cibles = pied.map((p) => p[1].replace(/^\.\.\//, ""));
    ok(cibles.includes("mentions-legales.html") && cibles.includes("conditions-generales.html") && cibles.includes("mentions-legales.html#confidentialite"),
      "bas de page : Mentions légales, Conditions générales, Confidentialité");
    const liens = await page.$$eval("a[href]", (as) => as.map((a) => a.href));
    for (const lien of new Set(liens)) {
      if (!lien.startsWith(base)) { continue; }
      const [sansAncre, ancre] = lien.slice(base.length).split("#");
      const f = fichier(sansAncre || adresse);
      if (!fs.existsSync(f)) { ok(false, "lien interne vers un fichier existant : " + lien); continue; }
      if (ancre && f.endsWith(".html")) {
        const html = fs.readFileSync(f, "utf8");
        if (!new RegExp('id="' + ancre + '"').test(html)) { ok(false, "ancre #" + ancre + " présente dans " + path.relative(RACINE, f)); }
      }
    }
    ok(erreurs.length === 0, "aucune erreur JavaScript" + (erreurs.length ? " : " + erreurs.join(" | ") : ""));
  }

  // 2. Conditions générales : version, date, sommaire
  console.log("Conditions générales");
  await page.goto(base + "/conditions-generales.html");
  const version = await page.getAttribute("#version-cg", "data-version");
  const date = await page.getAttribute("#version-cg", "data-date");
  ok(/^\d+\.\d+$/.test(version || "") && /^\d{2}\/\d{2}\/\d{4}$/.test(date || ""), "numéro de version et date en tête (" + version + " du " + date + ")");
  const sommaire = await page.$$eval(".sommaire a", (as) => as.map((a) => a.getAttribute("href").slice(1)));
  const sections = await page.$$eval("main section[id]", (s) => s.map((x) => x.id));
  ok(sommaire.length === sections.length && sommaire.every((id, i) => id === sections[i]), "le sommaire reprend toutes les parties, dans l'ordre (" + sections.length + ")");
  const bonJs = fs.readFileSync(path.join(RACINE, "js/bon.js"), "utf8");
  ok(bonJs.includes('var VERSION_CG = "' + version + " du " + date + '"'), "js/bon.js indique la même version que la page");
  for (const f of ["index.html", "en/index.html"]) {
    ok(fs.readFileSync(path.join(RACINE, f), "utf8").includes("version&nbsp;" + version), f + " : la case d'acceptation indique la version " + version);
  }
  for (const mot of ["sans but médical ni thérapeutique", "valable 1&nbsp;an", "24&nbsp;heures", "PlaniGen", "médiateur", "14&nbsp;jours", "droit français"]) {
    ok(fs.readFileSync(path.join(RACINE, "conditions-generales.html"), "utf8").includes(mot), "contient « " + mot.replace(/&nbsp;/g, " ") + " »");
  }

  // 3. Mentions légales : texte de confidentialité inchangé
  console.log("Mentions légales");
  await page.goto(base + "/mentions-legales.html");
  ok((await page.textContent("#confidentialite + p")).replace(/\s+/g, " ").trim() === CONFIDENTIALITE, "texte de confidentialité inchangé, sous l'ancre #confidentialite");
  for (const titre of ["Éditeur du site", "Directrice de la publication", "Hébergement", "Médiation de la consommation"]) {
    ok((await page.locator("h2", { hasText: titre }).count()) === 1, "rubrique « " + titre + " »");
  }

  // 4. Bon cadeau : case obligatoire, version dans le SMS (français et anglais)
  for (const [adresse, attendu] of [["/", "J’accepte les conditions générales de Sérénita, version "], ["/en/", "I accept the Sérénita general terms and conditions, version "]]) {
    console.log("Bon cadeau " + adresse);
    await page.goto(base + adresse + "#offrir");
    const commander = page.locator("#bon-commander");
    const caseCg = page.locator("#bon-accepte");
    ok(!(await caseCg.isChecked()), "case d'acceptation non cochée au départ");
    ok((await commander.getAttribute("href")) === null && (await commander.getAttribute("aria-disabled")) === "true", "bouton de commande inactif tant que la case n'est pas cochée");
    await commander.click({ force: true }); // un vrai clic, même sur un bouton marqué inactif
    ok(page.url().startsWith(base) && await page.locator("#bon-aide-accepte").isVisible(), "un clic sans la case affiche le rappel et n'ouvre pas le SMS");
    await page.fill("#bon-email", "test@exemple.fr");
    await caseCg.check();
    const href = await commander.getAttribute("href");
    const corps = href ? decodeURIComponent(href.split("body=")[1] || "") : "";
    ok(href && href.startsWith("sms:+33"), "case cochée : le bouton ouvre le SMS");
    ok(corps.includes(attendu + version + " du " + date), "le SMS indique la version acceptée et sa date");
    ok(!(await page.locator("#bon-aide-accepte").isVisible()), "le rappel disparaît une fois la case cochée");
    await page.check('input[name="bon-accompagnante"][value="sandra"]');
    ok(((await commander.getAttribute("href")) || "").startsWith("sms:+33646586847"), "le SMS suit l'accompagnante choisie");
    await caseCg.uncheck();
    ok((await commander.getAttribute("href")) === null, "case décochée : le bouton redevient inactif");
  }

  await navigateur.close();
  serveur.close();

  // 5. Informations encore à fournir (avertissement seulement)
  const restants = ["mentions-legales.html", "conditions-generales.html"].map((f) =>
    [f, (fs.readFileSync(path.join(RACINE, f), "utf8").match(/class="a-completer"/g) || []).length]);
  console.log("\nÀ compléter avant publication (voir docs/a-valider.md) : " + restants.map((r) => r[0] + " " + r[1]).join(", "));
  console.log(echecs ? "\n" + echecs + " échec(s)" : "\nTous les tests passent");
  process.exit(echecs ? 1 : 0);
}

main().catch((e) => { console.error(e); serveur.close(); process.exit(1); });
