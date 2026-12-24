/* ARABLE — l'app. Legge window.ARABLE (dati.js, generato da tools/build.py) e salva i progressi
   nel localStorage di questo browser. Nessuna libreria: HTML, CSS e questo file. */
(() => {
"use strict";
document.documentElement.classList.add("js");

const A = window.ARABLE;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const hasAr = (s) => /[\u0600-\u06FF]/.test(String(s));
const DAY = 864e5;

/* ------------------------------------------------------------------ indici */
const EX = new Map(A.esercizi.map((e) => [e.id, e]));
const WORD = new Map(A.parole.map((w) => [w.id, w]));
const CAP = new Map(A.capitoli.map((c) => [c.n, c]));
const ART = A.articoli;
const ARTI = new Map(ART.map((a, i) => [a.id, i]));
const MOD = new Map(A.moduli.map((m) => [m.id, m]));
const LETTERE = A.lettere.filter((l) => !l.segno);
const SEGNI = A.lettere.filter((l) => l.segno);
let CAPS_ES = [], TOT_VIDEO = 0;   // dipendono dalla versione: vedi applyVer()
const TIPI = { lettere: "Lettere", leggi: "Leggi", suoni: "Suoni", significato: "Significato", traduci: "Traduci", scrivi: "Scrivi", ascolto: "Ascolto", ordina: "In ordine", coniuga: "Coniuga", confronto: "MSA → libanese", grammatica: "Grammatica", risposta: "Botta e risposta", dialogo: "Dialoghi" };
const LIV = { 1: "Facile", 2: "Medio", 3: "Difficile", 4: "Boss" };
const byCap = {};
for (const e of A.esercizi) (byCap[e.cap] ||= []).push(e);

/* ------------------------------------------------------------------ dove gira */
const ARTIFACT = !!window.claude || /claude\.ai|claudeusercontent|anthropic/.test(location.hostname);
const LOCAL_HTTP = location.protocol.startsWith("http") && !ARTIFACT;
let MEDIA = {};

/* ------------------------------------------------------------------ salvataggio */
const KEY = "arable.v1";
const defaults = () => ({ es: {}, parole: {}, video: {}, letti: {}, giorni: [], daily: {}, prove: [], prova: null, theme: null, filtri: null, corso: null, fcTema: "", fcRev: false });
let S = defaults();
try { S = Object.assign(defaults(), JSON.parse(localStorage.getItem(KEY) || "null") || {}); } catch (e) { /* niente */ }
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* storage pieno o vietato */ } }

/* ------------------------------------------------------------------ le due versioni: Libanle (il libanese) e MSArable (l'arabo standard)
   Ogni capitolo è di una versione o di tutte e due (l'alfabeto). Esercizi, lezioni, moduli del corso, sfida del giorno
   e prova seguono il capitolo. Le parole hanno le due forme: MSArable mostra quella standard. */
const VERS = {
  leb: { nome: "Libanle", lingua: "il libanese di Beirut", colore: "#da291c", seme: "arable-" },
  msa: { nome: "MSArable", lingua: "l'arabo standard", colore: "#007a3d", seme: "msarable-" },
};
if (!VERS[S.ver]) S.ver = "leb";
if (S.filtri && !S.filtriV) S.filtriV = { leb: S.filtri };   // i filtri salvati prima della divisione erano del libanese
const capOk = (n) => { const c = CAP.get(n); return !!c && (c.v === "tutti" || c.v === S.ver); };
const temaOk = (k) => { const t = A.temi[k]; return !!t && (S.ver === "msa" ? t.capm != null : t.cap != null); };
let CAPV = [], ESV = [], ARTV = [], WORDS = [], MODV = [];
function applyVer() {
  CAPV = A.capitoli.filter((c) => capOk(c.n));
  const caps = new Set(CAPV.map((c) => c.n));
  ESV = A.esercizi.filter((e) => caps.has(e.cap));
  CAPS_ES = CAPV.map((c) => c.n).filter((n) => (byCap[n] || []).length);
  ARTV = ART.filter((a) => caps.has(a.cap));
  WORDS = A.parole.filter((w) => temaOk(w.tema) && (S.ver === "leb" ? !w.solo : w.mp));
  MODV = A.moduli.filter((m) => m.v === "tutti" || m.v === S.ver);
  TOT_VIDEO = MODV.reduce((n, m) => n + m.video.length, 0);
  document.documentElement.dataset.ver = S.ver;
  const tc = document.querySelector('meta[name="theme-color"]'); if (tc) tc.content = VERS[S.ver].colore;
  document.title = VERS[S.ver].nome.toUpperCase() + " · ARABLE";
  $$("#verSw button").forEach((b) => { const on = b.dataset.ver === S.ver; b.classList.toggle("on", on); b.setAttribute("aria-pressed", String(on)); });
  const fn = $("#footName"); if (fn) fn.textContent = VERS[S.ver].nome;
}
/* la parola nella lingua della versione, con l'altra forma accanto */
const wv = (w) => S.ver === "msa"
  ? { ar: w.msa, tr: w.msatr, alt: [w.msatr], altro: !w.solo && w.ar !== w.msa ? { ar: w.ar, tr: w.alt.join(" / "), nome: "In libanese" } : null }
  : { ar: w.ar, tr: w.tr, alt: w.alt, altro: w.msa ? { ar: w.msa, tr: w.msatr, nome: "In arabo standard" } : null };
const pk = (w) => (S.ver === "msa" ? "m" : "") + w.id;   // le flashcard delle due versioni hanno scatole diverse

const dk = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
function addDay() { const t = dk(); if (!S.giorni.includes(t)) { S.giorni.push(t); S.giorni.sort(); } }
function streak() {
  const set = new Set(S.giorni); let n = 0; const d = new Date();
  if (!set.has(dk(d))) d.setDate(d.getDate() - 1);
  while (set.has(dk(d))) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
function bestStreak() {
  let best = 0, run = 0, prev = null;
  for (const g of S.giorni) { const t = new Date(g + "T12:00").getTime(); run = prev && Math.round((t - prev) / DAY) === 1 ? run + 1 : 1; best = Math.max(best, run); prev = t; }
  return best;
}
function mark(id, ok) {
  const r = S.es[id] || { n: 0 };
  r.n++; r.last = ok ? 1 : 0; if (ok) r.ok = 1; r.t = Date.now();
  S.es[id] = r; addDay(); save();
}
const solved = (id) => !!(S.es[id] && S.es[id].ok);
const toReview = (id) => !!(S.es[id] && S.es[id].last === 0);
function knownWords() {
  const hit = {};
  for (const e of ESV) if (e.parola && solved(e.id)) hit[e.parola] = (hit[e.parola] || 0) + 1;
  let n = 0;
  for (const w of WORDS) { const p = S.parole[pk(w)]; if ((p && p.b >= 3) || (hit[w.id] || 0) >= 2) n++; }
  return n;
}

/* ------------------------------------------------------------------ caso con un seme (la sfida del giorno è uguale per tutti) */
function hash(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function shuffle(arr, r = Math.random) { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

/* ------------------------------------------------------------------ voce */
let voice = null;
function pickVoice() {
  if (!("speechSynthesis" in window)) return;
  const vs = speechSynthesis.getVoices();
  voice = vs.find((v) => /^ar[-_]LB/i.test(v.lang)) || vs.find((v) => /^ar[-_](SY|JO|PS)/i.test(v.lang)) || vs.find((v) => /^ar/i.test(v.lang)) || null;
}
if ("speechSynthesis" in window) { pickVoice(); speechSynthesis.addEventListener("voiceschanged", pickVoice); }
const IOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
const TOUCH = matchMedia("(hover: none) and (pointer: coarse)").matches;
// il browser dentro l'app Claude non ha la sintesi vocale: ogni frase «finisce» subito, senza suono
const APP_CLAUDE = /\bClaude\/\d/.test(navigator.userAgent);
const SITO = "rickpic.github.io/arable";
/* ok: almeno una frase è partita davvero; muta: il browser finge di parlare ma non parla */
const TTS = { ok: false, muta: false, avvisoT: 0, vive: [] };
function consiglioVoce() {
  if (APP_CLAUDE) return `Il browser dell'app Claude non legge ad alta voce. Apri Arable in Safari o in Chrome: ${SITO}`;
  if (!voice) return IOS ? "Non trovo una voce araba: aggiungila da Impostazioni › Accessibilità › Contenuti letti › Voci › Arabo." : "Non trovo una voce araba: su Mac aggiungila da Impostazioni di Sistema › Accessibilità › Contenuti letti › Voce di sistema › Gestisci voci › Arabo.";
  return `Questo browser non fa partire la voce. Prova Arable in Safari o in Chrome: ${SITO}`;
}
function avvisoVoce() {
  if (Date.now() - TTS.avvisoT < 15000) return;
  TTS.avvisoT = Date.now(); toast(consiglioVoce(), 8000);
}
/* una frase con la sua sentinella: se finisce in un lampo senza mai partire, il browser non ha parlato */
function utt(t, rate) {
  const u = new SpeechSynthesisUtterance(t);
  u.lang = voice ? voice.lang : "ar-SA"; if (voice) u.voice = voice; u.rate = rate;
  const t0 = performance.now(); let partita = false;
  u.addEventListener("start", () => { partita = true; TTS.ok = true; TTS.muta = false; });
  u.addEventListener("end", () => { if (!partita && !u.annullata && !TTS.ok && performance.now() - t0 < 150) { TTS.muta = true; avvisoVoce(); } });
  u.addEventListener("error", (e) => {
    // interrotta da noi, o bloccata perché nessuno ha ancora toccato la pagina: non è un guasto
    if (u.annullata || TTS.ok || /interrupted|canceled|not-allowed/.test(e.error)) return;
    TTS.muta = true; avvisoVoce();
  });
  // Chrome perde gli eventi delle frasi che il garbage collector si porta via: le teniamo
  TTS.vive.push(u); if (TTS.vive.length > 40) TTS.vive.splice(0, TTS.vive.length - 40);
  return u;
}
function zitto() { if (!("speechSynthesis" in window)) return; TTS.vive.forEach((u) => (u.annullata = true)); speechSynthesis.cancel(); }
/* su iPhone la voce parte solo dopo un tocco vero (non uno scorrimento): al primo si «sblocca» con una frase muta */
if (IOS && "speechSynthesis" in window) {
  const sblocca = () => { const u = new SpeechSynthesisUtterance(" "); u.volume = 0; speechSynthesis.speak(u); pickVoice(); };
  addEventListener("click", sblocca, { once: true, capture: true });
}
let warnedVoice = false;
function speak(text, rate = 0.82) {
  if (!text) return;
  if (!("speechSynthesis" in window)) { toast(`Questo browser non sa leggere ad alta voce. Prova Safari o Chrome: ${SITO}`, 8000); return; }
  if (!voice) pickVoice();
  if (!voice && !warnedVoice && !APP_CLAUDE) { warnedVoice = true; toast(consiglioVoce(), 8000); }
  // il tasto del silenzioso spegne anche la voce di Safari: lo diciamo una volta
  if (IOS && voice && !localStorage.getItem("arable.silenzioso")) { localStorage.setItem("arable.silenzioso", "1"); toast("Se non senti niente, togli il silenzioso (il tasto sul lato dell'iPhone) e alza il volume.", 7000); }
  if (speechSynthesis.speaking || speechSynthesis.pending) zitto();
  if (speechSynthesis.paused) speechSynthesis.resume();
  for (const t of Array.isArray(text) ? text : [text]) speechSynthesis.speak(utt(t, rate));
}

/* una parola alla volta, con la fine segnalata: serve per leggere l'alfabeto in fila */
function speakOne(text, rate = 0.8) {
  return new Promise((res) => {
    if (!("speechSynthesis" in window)) return res();
    const u = utt(text, rate);
    const t = setTimeout(res, 2600);
    u.addEventListener("end", () => { clearTimeout(t); res(); });
    u.addEventListener("error", () => { clearTimeout(t); res(); });
    speechSynthesis.speak(u);
  });
}
const vocali = (l) => (l.id === "alif" ? ["أَ", "إِ", "أُ"] : [l.l + "\u064E", l.l + "\u0650", l.l + "\u064F"]);
// le sillabe si leggono in arabo standard (come le legge la voce): qa, non 2a
const vocTr = (l) => { const c = l.id === "alif" ? "" : l.tr.split(/[ /]/)[0]; return [c + "a", c + "i", c + "u"]; };

/* ------------------------------------------------------------------ icone e pezzi */
const ICO = {
  say: '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/></svg>',
  play: '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9.5"/><path d="m10 8 6 4-6 4z" fill="currentColor"/></svg>',
};
/* il testo arabo dentro una frase italiana va isolato, se no punti e parentesi saltano dalla parte sbagliata */
const arWrap = (t) => esc(t).replace(/[\u0600-\u06FF][\u0600-\u06FF\u064B-\u0652\s،؟]*[\u0600-\u06FF؟]|[\u0600-\u06FF]/g, (m) => `<span class="ar">${m}</span>`);
const sayBtn = (t, big) => `<button class="say${big ? " big" : ""}" data-say="${esc(t)}" aria-label="Ascolta" title="Ascolta">${ICO.say}</button>`;
const chipLiv = (l) => `<span class="chip lv${l}">${LIV[l]}</span>`;
const arTr = (cell) => {
  const s = String(cell);
  if (s.includes(" · ")) { const [a, b] = s.split(" · "); if (hasAr(a)) return `<span class="ar">${esc(a)}</span> <span class="tr">${esc(b)}</span>`; }
  return hasAr(s) ? `<span class="ar">${esc(s)}</span>` : esc(s);
};

/* il cedro della bandiera: livelli di rami che si allargano verso il basso, con le punte che salgono, e il tronco */
function cedarPaths(fill = "currentColor") {
  // sette palchi di rami, larghi e piatti come quelli del cedro: la punta di ogni palco sale, il bordo sotto pende a festoni
  const cx = 150, tiers = [[0, 46, 28], [22, 80, 54], [50, 114, 78], [82, 150, 100], [114, 188, 120], [148, 226, 136], [184, 264, 148]];
  const f = (n) => n.toFixed(1);
  let d = "";
  for (const [top, bot, w] of tiers) {
    const h = bot - top, tipY = bot - h * 0.5, inner = w * 0.8, n = Math.max(2, Math.round((2 * inner) / 30));
    d += `M${f(cx)} ${f(top)}Q${f(cx + w * 0.42)} ${f(top + h * 0.3)} ${f(cx + w)} ${f(tipY)}Q${f(cx + w * 0.95)} ${f(bot - h * 0.12)} ${f(cx + inner)} ${f(bot - 4)}`;
    for (let k = 1; k <= n; k++) {
      const x0 = cx + inner - ((k - 1) * 2 * inner) / n, x1 = cx + inner - (k * 2 * inner) / n;
      d += `Q${f((x0 + x1) / 2)} ${f(bot + 8)} ${f(x1)} ${f(bot - 4)}`;
    }
    d += `Q${f(cx - w * 0.95)} ${f(bot - h * 0.12)} ${f(cx - w)} ${f(tipY)}Q${f(cx - w * 0.42)} ${f(top + h * 0.3)} ${f(cx)} ${f(top)}Z`;
  }
  d += "M138 256L162 256L165 318Q169 332 184 340L116 340Q131 332 135 318Z";
  return `<path fill="${fill}" d="${d}"/>`;
}
const cedarSvg = (fill, label) => `<svg viewBox="0 0 300 340" preserveAspectRatio="xMidYMax meet" ${label ? `role="img" aria-label="${label}"` : 'aria-hidden="true"'}>${cedarPaths(fill)}</svg>`;

/* ------------------------------------------------------------------ avvisi e finestre */
let toastT;
function toast(msg, ms = 3200) { const t = $("#toast"); t.textContent = msg; t.classList.remove("hidden"); clearTimeout(toastT); toastT = setTimeout(() => t.classList.add("hidden"), ms); }
let lastFocus = null;
function openModal(id) { lastFocus = document.activeElement; const m = $("#" + id); m.classList.remove("hidden"); const b = $("button", m); if (b) b.focus(); }
function closeModals() { $$(".modal").forEach((m) => m.classList.add("hidden")); if (lastFocus && lastFocus.focus) lastFocus.focus(); }
$$(".modal").forEach((m) => m.addEventListener("click", (ev) => { if (ev.target === m || ev.target.closest("[data-close]")) closeModals(); }));

async function copy(text) {
  try { await navigator.clipboard.writeText(text); return true; }
  catch (e) {
    const ta = document.createElement("textarea"); ta.value = text; document.body.appendChild(ta); ta.select();
    let ok = false; try { ok = document.execCommand("copy"); } catch (x) { ok = false; }
    ta.remove(); return ok;
  }
}

/* ------------------------------------------------------------------ comparsa degli elementi */
const io = "IntersectionObserver" in window ? new IntersectionObserver((es) => es.forEach((x) => { if (x.isIntersecting) { x.target.classList.add("in"); io.unobserve(x.target); } }), { rootMargin: "0px 0px -6% 0px" }) : null;
function observeRv(root = document) { $$(".rv:not(.in)", root).forEach((el) => (io ? io.observe(el) : el.classList.add("in"))); }

/* ------------------------------------------------------------------ tema */
function applyTheme() { if (S.theme) document.documentElement.dataset.theme = S.theme; else delete document.documentElement.dataset.theme; }
applyTheme();
$("#btnTheme").addEventListener("click", () => { S.theme = document.documentElement.dataset.theme === "dark" ? "light" : "dark"; applyTheme(); save(); });

/* ------------------------------------------------------------------ router: #oggi, #impara-<id>, #allenamento, #es-<id>, #corso-<m>, #parole, #prova */
let view = "oggi";
let sess = null; // {kind: list|daily|prova, ids, i}
const VIEWS = { oggi: "vOggi", impara: "vImpara", allenamento: "vAllenamento", es: "vEs", corso: "vCorso", parole: "vParole", prova: "vProva" };
function go(h) { if (location.hash === "#" + h) route(); else location.hash = h; }
function route() {
  const h = decodeURIComponent(location.hash.slice(1)) || "oggi";
  const cut = h.indexOf("-");
  let v = cut < 0 ? h : h.slice(0, cut);
  const arg = cut < 0 ? "" : h.slice(cut + 1);
  if (!VIEWS[v]) v = "oggi";
  if (v !== "es") stopTimer();
  const changed = v !== view;
  view = v;
  document.body.dataset.view = v;
  for (const [k, id] of Object.entries(VIEWS)) $("#" + id).classList.toggle("hidden", k !== v);
  const tab = v === "es" ? (sess && sess.kind === "prova" ? "prova" : sess && sess.kind === "daily" ? "oggi" : "allenamento") : v;
  $$("#tabs button").forEach((b) => { b.classList.toggle("on", b.dataset.go === tab); b.setAttribute("aria-current", b.dataset.go === tab ? "page" : "false"); });
  if (v === "oggi") renderOggi();
  else if (v === "impara") renderImpara(arg);
  else if (v === "allenamento") renderList();
  else if (v === "es") renderEs(arg);
  else if (v === "corso") renderCorso(arg);
  else if (v === "parole") renderParole();
  else if (v === "prova") renderProva();
  if (changed || v === "es" || v === "impara") window.scrollTo(0, 0);
  observeRv();
}
window.addEventListener("hashchange", route);
$$("#tabs button").forEach((b) => b.addEventListener("click", () => go(b.dataset.go)));
$("#logoBtn").addEventListener("click", () => go("oggi"));
function statoVoce() {
  if (!("speechSynthesis" in window)) return `Questo browser non sa leggere ad alta voce: il ▶ resta muto. Apri Arable in Safari o in Chrome: ${SITO}`;
  if (TTS.muta || (APP_CLAUDE && !TTS.ok)) return consiglioVoce();
  if (!voice) return consiglioVoce();
  const base = `Voce araba di questo browser: ${voice.name} (${voice.lang}). Legge con l'accento dell'arabo standard: per il suono del libanese ascolta i video del Corso.`;
  if (TTS.ok) return `${base} La voce funziona: se non senti niente, alza il volume${IOS ? " e togli il silenzioso (il tasto sul lato dell'iPhone)" : ""}.`;
  return base;
}
$("#btnHelp").addEventListener("click", () => { $("#voiceInfo").textContent = statoVoce(); openModal("help"); });
$("#voiceTest").addEventListener("click", () => {
  speak("مرحبا، أهلا وسهلا");
  $("#voiceInfo").textContent = "Ascolta…";
  setTimeout(() => { $("#voiceInfo").textContent = statoVoce(); }, 1200);
});

/* ================================================================== OGGI */
const EPOCH = new Date(2026, 0, 1);
const dailyNo = () => Math.floor((new Date(dk() + "T12:00") - EPOCH) / DAY) + 1;
const ORDINE_SFIDA = {
  leb: ["significato", "ascolto", "leggi", "traduci", "suoni", "coniuga", "lettere", "confronto", "scrivi", "ordina"],
  msa: ["significato", "ascolto", "leggi", "traduci", "grammatica", "coniuga", "lettere", "confronto", "scrivi", "ordina"],
};
function dailyIds(key = dk()) {
  const r = rng(hash(VERS[S.ver].seme + key));
  const ids = [];
  for (const t of ORDINE_SFIDA[S.ver]) {
    const pool = ESV.filter((e) => e.tipo === t && e.liv <= 2);
    if (pool.length) ids.push(pool[Math.floor(r() * pool.length)].id);
  }
  return shuffle(ids, r);
}
function dailyState() { const k = (S.ver === "msa" ? "m" : "") + dk(); return S.daily[k] || (S.daily[k] = { r: [] }); }

function greeting() {
  const h = new Date().getHours(), m = S.ver === "msa";
  if (h >= 5 && h < 12) return m ? ["صَباحُ الخَيْر", "Ṣabāḥ al-khayr."] : ["صباح الخير", "Saba7 el-khayr."];
  if (h >= 12 && h < 18) return m ? ["مَرْحَبًا", "Marḥaban."] : ["مرحبا", "Mar7aba."];
  return m ? ["مَساءُ الخَيْر", "Masāʾ al-khayr."] : ["مسا الخير", "Masa el-khayr."];
}
const GIORNI = ["domenica", "lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato"];
const MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"];
function nextArticle() { return ARTV.find((a) => !S.letti[a.id]) || ARTV[0]; }
function anyProgress() { return Object.keys(S.es).length > 0 || Object.keys(S.letti).length > 0; }

function renderOggi() {
  const [ga, gl] = greeting();
  $("#greetAr").textContent = ga;
  $("#greet").textContent = gl;
  const d = new Date();
  const fatti = S.ver === "msa" ? A.fattiMsa : A.fatti;
  const fatto = fatti[dailyNo() % fatti.length];
  const nuovo = !anyProgress();
  $("#homeDate").textContent = nuovo
    ? (S.ver === "msa"
      ? "MSArable ti insegna l'arabo standard, quello dei libri, dei giornali e dei telegiornali, uguale dal Marocco all'Iraq. Comincia dall'alfabeto o prova la sfida di oggi."
      : "Libanle ti insegna il libanese, l'arabo che si parla a Beirut, la variante più semplice e più parlata del Levante. Comincia dall'alfabeto o prova la sfida di oggi.")
    : `${GIORNI[d.getDay()][0].toUpperCase() + GIORNI[d.getDay()].slice(1)} ${d.getDate()} ${MESI[d.getMonth()]}. ${fatto}`;
  const ds = dailyState(); const ids = dailyIds();
  const art = nextArticle();
  const hero = $("#btnHero"), sec = $("#btnStart");
  if (nuovo) { hero.textContent = "Comincia dall'alfabeto"; hero.onclick = () => go("impara-scrittura"); sec.textContent = "Prova la sfida di oggi"; sec.onclick = startDaily; }
  else {
    hero.textContent = ds.r.length >= ids.length ? "Continua ad allenarti" : ds.r.length ? "Finisci la sfida di oggi" : "Inizia la sfida di oggi";
    hero.onclick = ds.r.length >= ids.length ? () => go("allenamento") : startDaily;
    sec.textContent = "Leggi: " + art.titolo; sec.onclick = () => go("impara-" + art.id);
  }

  // la banda rossa in basso: i numeri
  const kw = knownWords(), nsol = ESV.filter((e) => solved(e.id)).length, st = streak(), vis = MODV.reduce((n, m) => n + m.video.filter((v) => S.video[v[0]]).length, 0);
  $("#kpis").innerHTML = [
    [kw, "/" + WORDS.length, "Parole imparate", "nelle flashcard e negli esercizi"],
    [nsol, "/" + ESV.length, "Esercizi risolti", "in " + CAPS_ES.length + " capitoli"],
    [st, st === 1 ? " giorno" : " giorni", "Di fila", "il record è " + bestStreak()],
    [vis, "/" + TOT_VIDEO, "Video visti", "in " + MODV.length + " moduli"],
  ].map(([v, sm, l, c], i) => `<div class="kpi rv" style="--i:${i}"><div class="v">${v}<small>${esc(sm)}</small></div><div class="l">${l}</div><div class="c">${c}</div></div>`).join("");

  // la sfida del giorno
  const r = ds.r, done = r.length >= ids.length, score = r.filter(Boolean).length;
  $("#dailyBox").innerHTML = `
    <div class="cardhead"><h2>La sfida di oggi</h2><span class="num">${VERS[S.ver].nome} #${dailyNo()}</span></div>
    <p class="big num">${done ? `${score} su ${ids.length}` : r.length ? `${r.length} di ${ids.length} fatte` : "Dieci domande"}</p>
    <p>${done ? `Torna domani per la sfida #${dailyNo() + 1}. ${score >= 8 ? "Mabrouk!" : "Le risposte sbagliate restano in Da ripassare."}` : "Le stesse per tutti, oggi: una per tipo, dal significato all'ascolto, dalla lettura ai verbi. Il risultato si copia come quello di Wordle."}</p>
    <div class="dots" aria-label="Risposte di oggi">${ids.map((_, i) => `<i class="${r[i] === 1 ? "ok" : r[i] === 0 ? "ko" : ""}"></i>`).join("")}</div>
    <div class="row">${done ? '<button class="btn" id="dCopy">Copia il risultato</button><button class="btn" id="dSee">Rivedi le risposte</button>' : `<button class="btn" id="dGo">${r.length ? "Continua" : "Inizia"}</button>`}</div>`;
  if (done) { $("#dCopy").onclick = () => copyDaily(); $("#dSee").onclick = () => showDailyResult(); }
  else $("#dGo").onclick = startDaily;

  // anelli
  const letti = ARTV.filter((a) => S.letti[a.id]).length;
  const lt = ESV.filter((e) => e.tipo === "lettere" || e.tipo === "leggi");
  const cj = ESV.filter((e) => e.tipo === "coniuga");
  const ring = (v, tot, t) => { const c = 2 * Math.PI * 26, p = tot ? v / tot : 0; return `<div class="ring"><svg viewBox="0 0 64 64" aria-hidden="true"><circle class="bg" cx="32" cy="32" r="26"/><circle class="fg" cx="32" cy="32" r="26" stroke-dasharray="${c.toFixed(1)}" stroke-dashoffset="${(c * (1 - p)).toFixed(1)}"/></svg><div><b>${v}<span> / ${tot}</span></b><span>${t}</span></div></div>`; };
  $("#rings").innerHTML = ring(letti, ARTV.length, "lezioni lette in Impara") + ring(lt.filter((e) => solved(e.id)).length, lt.length, "esercizi su lettere e lettura") + ring(cj.filter((e) => solved(e.id)).length, cj.length, "verbi coniugati");

  // la prossima lezione
  const cap = CAP.get(art.cap);
  $("#nextBox").innerHTML = `<h3>La prossima lezione</h3><p class="t">${esc(art.titolo)}</p><p class="meta">${esc(cap.t)}: ${esc(cap.s.toLowerCase())}</p><div class="row actions"><button class="btn primary" id="nGo">Leggi la lezione</button><button class="btn" id="nEs">Esercizi del capitolo</button></div>`;
  $("#nGo").onclick = () => go("impara-" + art.id);
  $("#nEs").onclick = () => { setFilterChapters(art.cap ? [art.cap] : [1]); go("allenamento"); };

  // la parola del giorno
  const w = WORDS[hash(VERS[S.ver].seme + "parola-" + dk()) % WORDS.length], f = wv(w);
  const due = WORDS.filter((x) => S.parole[pk(x)] && S.parole[pk(x)].due <= Date.now()).length;
  $("#ripBox").innerHTML = `<h3>La parola di oggi</h3><div class="wordday"><span class="ar">${esc(f.ar)}</span>${sayBtn(f.ar)}</div><p class="t">${esc(f.tr)}</p><p>${esc(w.it)}${f.altro ? ` <span class="meta">· ${f.altro.nome.toLowerCase()} <span class="ar">${esc(f.altro.ar)}</span> ${esc(f.altro.tr)}</span>` : ""}</p><div class="row actions"><button class="btn" id="rGo">${due ? `Ripassa ${due} ${due === 1 ? "parola" : "parole"}` : "Apri le flashcard"}</button></div>`;
  $("#rGo").onclick = () => go("parole");

  // capitoli
  $("#bars").innerHTML = CAPS_ES.map((n, i) => {
    const list = byCap[n] || [], s = list.filter((e) => solved(e.id)).length;
    return `<button class="barrow" data-cap="${n}"><span class="n">${esc(CAP.get(n).t)}</span><span class="track"><i style="width:${list.length ? (100 * s) / list.length : 0}%"></i></span><span class="c">${s} / ${list.length}</span></button>`;
  }).join("");
  $$("#bars .barrow").forEach((b) => (b.onclick = () => { setFilterChapters([+b.dataset.cap]); go("allenamento"); }));
}
$("#btnContinua").addEventListener("click", () => go("allenamento"));
$("#btnProvaHome").addEventListener("click", () => go("prova"));

function startDaily() {
  const ids = dailyIds(), ds = dailyState();
  if (ds.r.length >= ids.length) { showDailyResult(); return; }
  sess = { kind: "daily", ids, i: ds.r.length };
  go("es-" + ids[sess.i]);
}
function dailyText() {
  const ds = dailyState(), ids = dailyIds();
  // i quadratini sono il testo da incollare in chat, come in Wordle, non un pezzo dell'interfaccia
  return `${VERS[S.ver].nome} #${dailyNo()} ${ds.r.filter(Boolean).length}/${ids.length}\n${ids.map((_, i) => (ds.r[i] ? "🟩" : "🟥")).join("")}\n${S.ver === "msa" ? "l'arabo standard" : "il libanese"}, ogni giorno`; // taste-skill-ignore
}
async function copyDaily() {
  const ok = await copy(dailyText());
  if (ok) toast("Risultato copiato.");
  else { const sb = $("#resShare"); sb.textContent = dailyText(); sb.classList.remove("hidden"); showDailyResult(true); }
}
function answerText(e) {
  if (e.tipo === "scrivi") return e.acc[0];
  if (e.tipo === "ordina") return e.tessere.join(" ");
  if (e.tipo === "dialogo") return "tre domande sul dialogo";
  const o = e.opz[e.ok]; return typeof o === "object" ? `${o.t} (${o.ar})` : o;
}
function showDailyResult(keepShare) {
  const ds = dailyState(), ids = dailyIds(), sc = ds.r.filter(Boolean).length;
  $("#resT").textContent = "La sfida di oggi";
  $("#resScore").innerHTML = `${sc}<small> / ${ids.length}</small>`;
  $("#resInfo").textContent = `${VERS[S.ver].nome} #${dailyNo()} · ${streak()} ${streak() === 1 ? "giorno" : "giorni"} di fila`;
  if (!keepShare) $("#resShare").classList.add("hidden");
  $("#resList").innerHTML = `<div class="hist">${ids.map((id, i) => { const e = EX.get(id); return `<div class="h"><span>${esc(e.titolo)}: ${arWrap(answerText(e))}</span><b class="${ds.r[i] ? "ok" : "ko"}">${ds.r[i] === 1 ? "giusta" : ds.r[i] === 0 ? "sbagliata" : "—"}</b></div>`; }).join("")}</div>`;
  $("#resCopy").classList.remove("hidden");
  $("#resCopy").onclick = copyDaily;
  openModal("resBox");
}

/* ================================================================== IMPARA */
function otherVerFor(cap) { const c = CAP.get(cap); return c && c.v !== "tutti" && c.v !== S.ver ? c.v : null; }
function renderImpara(id) {
  // un indirizzo che porta a una lezione dell'altra versione la fa diventare la versione attiva
  if (ARTI.has(id)) { const o = otherVerFor(ART[ARTI.get(id)].cap); if (o) { S.ver = o; save(); applyVer(); } }
  const a = ARTI.has(id) ? ART[ARTI.get(id)] : nextArticle();
  const i = ARTV.indexOf(a);
  S.letti[a.id] = 1; save();
  // indice
  let nav = "";
  for (const c of CAPV) {
    const list = ARTV.filter((x) => x.cap === c.n);
    if (!list.length) continue;
    nav += `<p class="cap">${esc(c.t)}</p>` + list.map((x) => `<button data-a="${x.id}" class="${x.id === a.id ? "on " : ""}${S.letti[x.id] ? "read" : ""}"${x.id === a.id ? ' aria-current="page"' : ""}><span class="ck"></span>${esc(x.titolo)}</button>`).join("");
  }
  const nv = $("#impNav"); nv.innerHTML = nav;
  $$("button", nv).forEach((b) => (b.onclick = () => go("impara-" + b.dataset.a)));
  const on = $("button.on", nv); if (on && nv.scrollHeight > nv.clientHeight) nv.scrollTop = on.offsetTop - nv.clientHeight / 3;

  const cap = CAP.get(a.cap);
  const prev = ARTV[i - 1], next = ARTV[i + 1];
  const hasEs = (byCap[a.cap] || []).length > 0;
  $("#impArt").innerHTML = `<p class="kick">${esc(cap.t)} · ${esc(cap.s)}</p><h1>${esc(a.titolo)}</h1>${a.blocchi.map(blocco).join("")}
    <div class="impfoot">${prev ? `<button class="btn" data-a="${prev.id}">‹ ${esc(prev.titolo)}</button>` : "<span></span>"}
    ${hasEs ? `<button class="btn primary" id="artEs">Esercizi: ${esc(cap.t)}</button>` : ""}
    ${next ? `<button class="btn" data-a="${next.id}">${esc(next.titolo)} ›</button>` : "<span></span>"}</div>`;
  const art = $("#impArt");
  $$(".impfoot [data-a]", art).forEach((b) => (b.onclick = () => go("impara-" + b.dataset.a)));
  if (hasEs) $("#artEs").onclick = () => { setFilterChapters([a.cap]); go("allenamento"); };
  wireArticle(art);
}
function blocco(b) {
  const [k, ...x] = b;
  if (k === "p") return `<p>${x[0]}</p>`;
  if (k === "ex") return `<div class="exs">${x[0].map(([ar, tr, it]) => `<div class="exrow">${sayBtn(ar)}<span class="ar">${esc(ar)}</span><span class="tr">${esc(tr)}</span><span class="it">${esc(it)}</span></div>`).join("")}</div>`;
  if (k === "tab") return `<div class="tbl"><table><thead><tr>${x[0].map((h) => `<th>${esc(h)}</th>`).join("")}</tr></thead><tbody>${x[1].map((r) => `<tr>${r.map((c) => `<td>${arTr(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
  if (k === "box") return `<div class="box ${x[0]}"><b class="h">${esc(x[1])}</b><p>${x[2]}</p></div>`;
  if (k === "alfabeto") return `<div class="row abcbar"><button class="btn small" id="abcPlay">${ICO.say}<span>Ascolta tutto l'alfabeto</span></button><button class="btn small" id="abcQuiz">${ICO.say}<span>Gioca: che lettera senti?</span></button><span class="meta" id="abcMsg" aria-live="polite">Tocca una lettera per sentirne il nome.</span></div><div class="abc" role="group" aria-label="Le 28 lettere">${LETTERE.map((l, i) => `<button data-l="${l.id}" class="${i ? "" : "on"}" aria-label="${esc(l.nome)}"><span class="l">${esc(l.l)}</span><span class="n">${esc(l.nome)}</span></button>`).join("")}</div><div class="lettera" id="letBox" aria-live="polite">${letteraHtml(LETTERE[0])}</div>
    <h3>Tre segni che non sono lettere</h3><div class="exs">${SEGNI.map((l) => `<div class="exrow">${sayBtn(l.es[0])}<span class="ar">${esc(l.l)}</span><span class="wide"><b>${esc(l.nome)}</b><span class="it">${esc(l.suono)}</span><span class="tr"><span class="ar">${esc(l.es[0])}</span> ${esc(l.es[1])} · ${esc(l.es[2])}</span></span></div>`).join("")}</div>`;
  if (k === "harakat") return `<div class="exs">${A.harakat.map((h) => `<div class="exrow">${sayBtn(h.es[0])}<span class="ar">${esc(h.es[0])}</span><span><b>${esc(h.nome)}</b> <span class="tr">${esc(h.es[1])}</span></span><span class="it">${esc(h.spiega)}</span></div>`).join("")}</div>`;
  if (k === "coniuga") {
    const v = A.verbi.find((y) => y.id === x[0]); if (!v) return "";
    const rows = A.persone.map((p, i) => `<tr><td><b>${esc(p)}</b> <span class="meta">${esc(A.personeIt[i])}</span></td><td>${esc(v.pres[i])}</td><td>${v.pass_ ? esc(v.pass_[i]) : "—"}</td><td>${esc(v.fut[i])}</td></tr>`).join("");
    return `<div class="box"><b class="h">${esc(v.it)}: <span class="ar">${esc(v.ar)}</span> · in arabo standard <span class="ar">${esc(v.msa)}</span></b><div class="tbl"><table><thead><tr><th></th><th>Presente</th><th>Passato</th><th>Futuro</th></tr></thead><tbody>${rows}</tbody></table></div>${v.pass_ ? "" : '<p class="tip">Al passato questo verbo si usa poco: per «mi è piaciuto» si dice ʿajabne.</p>'}</div>`;
  }
  if (k === "coniugam") {
    const v = A.verbiMsa.find((y) => y.id === x[0]); if (!v) return "";
    const rows = A.personeMsa.map((p, i) => `<tr><td><span class="ar">${esc(p)}</span> <span class="meta">${esc(A.personeIt[i])}</span></td><td>${arTr(v.pass_[i].ar + " · " + v.pass_[i].t)}</td><td>${arTr(v.pres[i].ar + " · " + v.pres[i].t)}</td></tr>`).join("");
    return `<div class="box"><b class="h">${esc(v.it)}: <span class="ar">${esc(v.ar)}</span>${v.forma ? ` · forma ${esc(v.forma)}` : ""}${v.tipo ? ` · verbo ${esc(v.tipo)}` : ""}</b><div class="tbl"><table><thead><tr><th></th><th>Passato</th><th>Presente</th></tr></thead><tbody>${rows}</tbody></table></div></div>`;
  }
  if (k === "parole") {
    const list = A.parole.filter((w) => w.tema === x[0] && (S.ver === "leb" ? !w.solo : w.mp));
    const row = (w, hide) => { const f = wv(w); return `<div class="exrow${hide ? " more-w hidden" : ""}">${sayBtn(f.ar)}<span class="ar">${esc(f.ar)}</span><span class="tr">${esc(f.alt.join(" / "))}</span><span class="it">${esc(w.it)}</span></div>`; };
    return `<div class="exs">${list.map((w, i) => row(w, i >= 10)).join("")}</div><div class="row">${list.length > 10 ? `<button class="linkbtn" data-more>Mostra tutte le ${list.length} parole</button>` : ""}<button class="linkbtn" data-fc="${esc(x[0])}">Ripassale con le flashcard</button></div>`;
  }
  if (k === "video") {
    const m = MOD.get(x[0]); if (!m) return "";
    const canali = [...new Set(m.video.map((v) => A.canali[v[2]] && A.canali[v[2]].nome))].filter(Boolean).slice(0, 3).join(", ");
    return `<button class="vidlink" data-mod="${m.id}">${ICO.play}<span>Guarda il modulo «${esc(m.titolo)}»<small>${m.video.length} lezioni video · ${esc(canali)}</small></span></button>`;
  }
  return "";
}
function letteraHtml(l) {
  const nomi = ["isolata", "iniziale", "mediana", "finale"];
  return `<div><h3><span class="ar">${esc(l.ar)}</span> ${esc(l.nome)}</h3>
    <p><b>Arabizi:</b> ${esc(l.az)} · <b>trascrizione:</b> ${esc(l.tr)}</p><p>${esc(l.suono)}</p>
    ${l.leb ? `<p><b>In libanese:</b> ${esc(l.leb)}</p>` : ""}
    ${l.sole ? "<p>È una lettera solare: l'articolo el- le si attacca e si raddoppia (esh-shams, il sole).</p>" : ""}
    ${l.lega ? "" : "<p>Non si lega alla lettera che viene dopo.</p>"}
    <div class="syl">${vocali(l).map((v, i) => `<button class="sylb" data-say="${esc(v)}" aria-label="Ascolta ${vocTr(l)[i]}"><span class="ar">${esc(v)}</span><small>${esc(vocTr(l)[i])}</small></button>`).join("")}</div>
    <div class="row listen"><button class="btn small" data-say="${esc(l.ar)}">${ICO.say}<span>Il nome</span></button><button class="btn small" data-say="${esc(vocali(l).join(" "))}">${ICO.say}<span>Con le tre vocali</span></button><button class="btn small" data-say="${esc(l.es[0])}">${ICO.say}<span>L'esempio</span></button></div>
    <p class="exline"><span class="ar">${esc(l.es[0])}</span> <span class="tr">${esc(l.es[1])}</span> · ${esc(l.es[2])}</p></div>
    <div class="forme">${l.forme.map((f, i) => `<div><span class="ar">${esc(f)}</span><small>${nomi[i]}</small></div>`).join("")}</div>`;
}
let abcRun = 0;           // cresce a ogni avvio o arresto della lettura in fila
let quiz = null;          // {l, ok, n} durante il gioco «che lettera senti?»
function showLetter(root, l) {
  $$(".abc button", root).forEach((x) => x.classList.toggle("on", x.dataset.l === l.id));
  $("#letBox").innerHTML = letteraHtml(l);
}
function quizNext() {
  const l = LETTERE[Math.floor(Math.random() * LETTERE.length)];
  quiz.l = l; speak(l.ar);
  $("#abcMsg").innerHTML = `Domanda ${quiz.n + 1}: tocca la lettera che hai sentito. <button class="linkbtn" id="abcAgain">Riascolta</button> <button class="linkbtn" id="abcStop">Basta</button>`;
  $("#abcAgain").onclick = () => speak(quiz.l.ar);
  $("#abcStop").onclick = quizEnd;
}
function quizEnd() {
  if (!quiz) return;
  $("#abcMsg").textContent = quiz.n ? `Fine del gioco: ${quiz.ok} giuste su ${quiz.n}.` : "Tocca una lettera per sentirne il nome.";
  $("#abcQuiz").lastElementChild.textContent = "Gioca: che lettera senti?";
  quiz = null;
}
function wireArticle(root) {
  abcRun++; quiz = null;
  $$(".abc button", root).forEach((b) => (b.onclick = () => {
    const l = LETTERE.find((y) => y.id === b.dataset.l);
    if (quiz && quiz.l) {
      const giusta = l.id === quiz.l.id; quiz.n++; if (giusta) quiz.ok++;
      const target = $(`.abc button[data-l="${quiz.l.id}"]`, root);
      target.classList.add("hit"); if (!giusta) { b.classList.add("miss"); }
      setTimeout(() => { target.classList.remove("hit"); b.classList.remove("miss"); }, 900);
      showLetter(root, quiz.l);
      $("#abcMsg").textContent = giusta ? `Giusto, è la ${quiz.l.nome}. ${quiz.ok} su ${quiz.n}.` : `No: hai toccato la ${l.nome}, era la ${quiz.l.nome}. ${quiz.ok} su ${quiz.n}.`;
      quiz.l = null;
      setTimeout(() => { if (quiz) quizNext(); }, 1500);
      return;
    }
    abcRun++; showLetter(root, l); speak(l.ar);
  }));
  const play = $("#abcPlay", root);
  if (play) play.onclick = async () => {
    const my = ++abcRun; quizEnd();
    if (play.dataset.on) { delete play.dataset.on; play.lastElementChild.textContent = "Ascolta tutto l'alfabeto"; zitto(); return; }
    play.dataset.on = "1"; play.lastElementChild.textContent = "Ferma";
    zitto();
    for (const l of LETTERE) {
      if (my !== abcRun || view !== "impara") break;
      showLetter(root, l);
      $("#abcMsg").textContent = `${l.nome} · ${l.az}`;
      // almeno 0,9 s per lettera, anche se la voce manca o finisce prima: così si vede la lettera evidenziata
      await Promise.all([speakOne(l.ar), new Promise((r) => setTimeout(r, 900))]);
      await new Promise((r) => setTimeout(r, 200));
    }
    if (my === abcRun) { delete play.dataset.on; play.lastElementChild.textContent = "Ascolta tutto l'alfabeto"; $("#abcMsg").textContent = "Tocca una lettera per sentirne il nome."; }
  };
  const qz = $("#abcQuiz", root);
  if (qz) qz.onclick = () => {
    abcRun++; if (play) { delete play.dataset.on; play.lastElementChild.textContent = "Ascolta tutto l'alfabeto"; }
    if (quiz) { quizEnd(); return; }
    quiz = { l: null, ok: 0, n: 0 }; qz.lastElementChild.textContent = "Fine del gioco"; quizNext();
  };
  $$("[data-more]", root).forEach((b) => (b.onclick = () => { $$(".more-w", b.closest(".row").previousElementSibling).forEach((r) => r.classList.remove("hidden")); b.remove(); }));
  $$("[data-fc]", root).forEach((b) => (b.onclick = () => { S.fcTema = b.dataset.fc; save(); go("parole"); }));
  $$("[data-mod]", root).forEach((b) => (b.onclick = () => go("corso-" + b.dataset.mod)));
}

/* ================================================================== ALLENAMENTO */
function filtri() {
  S.filtriV ||= {};
  if (!S.filtriV[S.ver]) S.filtriV[S.ver] = { ch: CAPS_ES.slice(), st: "", q: "", liv: [], tipo: [] };
  const f = S.filtriV[S.ver];
  f.ch = f.ch.filter((n) => CAPS_ES.includes(n));
  return f;
}
function setFilterChapters(ch) { const f = filtri(); f.ch = ch.slice(); f.st = ""; f.q = ""; f.liv = []; f.tipo = []; save(); }
const normAr = (s) => String(s).replace(/[\u064B-\u0652\u0670\u0640]/g, "");
function hay(e) {
  if (e._h) return e._h;
  const bits = [e.titolo, e.q, e.big, e.sub, e.spiega, e.tipo === "ascolto" ? "" : e.nascondi];
  if (e.opz) bits.push(...e.opz.map((o) => (typeof o === "object" ? o.t + " " + o.ar : o)));
  if (e.tessere) bits.push(e.tessere.join(" "), e.frase);
  if (e.acc) bits.push(...e.acc);
  return (e._h = normAr(bits.filter(Boolean).join(" ").toLowerCase()));
}
function filtered() {
  const f = filtri(), q = normAr(f.q.trim().toLowerCase()), ch = new Set(f.ch), liv = new Set(f.liv), tipo = new Set(f.tipo);
  return ESV.filter((e) => ch.has(e.cap) && (!liv.size || liv.has(e.liv)) && (!tipo.size || tipo.has(e.tipo))
    && (!f.st || (f.st === "done" ? solved(e.id) : f.st === "todo" ? !solved(e.id) : toReview(e.id)))
    && (!q || hay(e).includes(q)));
}
let listShown = 80;
function renderList() {
  const f = filtri();
  // capitoli
  $("#chList").innerHTML = CAPS_ES.map((n) => { const l = byCap[n], s = l.filter((e) => solved(e.id)).length; return `<label title="${esc(CAP.get(n).s)}"><input type="checkbox" value="${n}" ${f.ch.includes(n) ? "checked" : ""}><span class="nm">${esc(CAP.get(n).t)}</span><span class="c">${s}/${l.length}</span></label>`; }).join("");
  $$("#chList input").forEach((c) => {
    c.onchange = () => { f.ch = $$("#chList input").filter((x) => x.checked).map((x) => +x.value); listShown = 80; save(); renderList(); };
    c.parentElement.ondblclick = (ev) => { ev.preventDefault(); f.ch = [+c.value]; listShown = 80; save(); renderList(); };
  });
  $("#chCount").textContent = `${f.ch.length} di ${CAPS_ES.length}`;
  $$("#fState button").forEach((b) => { b.classList.toggle("on", b.dataset.v === f.st); b.onclick = () => { f.st = b.dataset.v; listShown = 80; save(); renderList(); }; });
  $("#fLiv").innerHTML = [1, 2, 3, 4].map((l) => `<button data-v="${l}" class="${f.liv.includes(l) ? "on" : ""}" aria-pressed="${f.liv.includes(l)}">${LIV[l]}</button>`).join("");
  $$("#fLiv button").forEach((b) => (b.onclick = () => { const v = +b.dataset.v; f.liv = f.liv.includes(v) ? f.liv.filter((x) => x !== v) : [...f.liv, v]; listShown = 80; save(); renderList(); }));
  $("#fTipo").innerHTML = Object.entries(TIPI).filter(([k]) => ESV.some((e) => e.tipo === k)).map(([k, t]) => `<button data-v="${k}" class="${f.tipo.includes(k) ? "on" : ""}" aria-pressed="${f.tipo.includes(k)}">${t}</button>`).join("");
  $$("#fTipo button").forEach((b) => (b.onclick = () => { const v = b.dataset.v; f.tipo = f.tipo.includes(v) ? f.tipo.filter((x) => x !== v) : [...f.tipo, v]; listShown = 80; save(); renderList(); }));
  const qi = $("#fQ"); if (qi.value !== f.q) qi.value = f.q;

  const list = filtered();
  const nsol = list.filter((e) => solved(e.id)).length;
  const tot = ESV.filter((e) => solved(e.id)).length;
  $("#listInfo").textContent = `${VERS[S.ver].nome}: ${ESV.length} esercizi in ${CAPS_ES.length} capitoli, ne hai risolti ${tot}. Con questi filtri: ${list.length}, risolti ${nsol}.`;
  $("#listMeter").style.width = list.length ? (100 * nsol) / list.length + "%" : "0";
  let html = "", shown = 0;
  for (const n of CAPS_ES) {
    if (shown >= listShown) break;
    const g = list.filter((e) => e.cap === n);
    if (!g.length) continue;
    const part = g.slice(0, listShown - shown); shown += part.length;
    html += `<section class="group"><div class="gh"><h2>${esc(CAP.get(n).t)}</h2><span class="meta">${g.filter((e) => solved(e.id)).length} di ${g.length} risolti</span></div><div class="rows">${part.map(rowHtml).join("")}</div></section>`;
  }
  $("#groups").innerHTML = html || `<div class="panel"><h2>Nessun esercizio con questi filtri</h2><p class="meta">Prova a togliere un filtro o a scegliere più capitoli.</p></div>`;
  $("#btnMore").classList.toggle("hidden", shown >= list.length);
  $("#btnMore").textContent = `Mostra altri (${list.length - shown})`;
  $$("#groups .rowb").forEach((b) => (b.onclick = () => { sess = { kind: "list", ids: list.map((e) => e.id), i: list.findIndex((e) => e.id === b.dataset.id) }; go("es-" + b.dataset.id); }));
}
function rowHtml(e) {
  const s = S.es[e.id];
  const st = s && s.ok && s.last ? ["ok", "Risolto"] : s && s.last === 0 ? ["ko", "Da ripassare"] : s && s.ok ? ["ok", "Risolto"] : ["", "Da fare"];
  let d = esc(e.q);
  if (e.big && e.tipo !== "ascolto") d = `<span class="ar">${esc(e.big)}</span>${e.sub ? " " + esc(e.sub) : ""} · ${esc(e.q)}`;
  return `<button class="rowb" data-id="${e.id}"><span><span class="t">${esc(e.titolo)}</span><span class="d">${d}</span></span>${chipLiv(e.liv)}<span class="st ${st[0]}">${st[1]}</span></button>`;
}
let qT;
$("#fQ").addEventListener("input", (ev) => { clearTimeout(qT); qT = setTimeout(() => { filtri().q = ev.target.value; listShown = 80; save(); renderList(); }, 140); });
$("#chToggle").addEventListener("click", () => { const open = $("#chSide").classList.toggle("open"); $("#chToggle").setAttribute("aria-expanded", open); });
$("#chAll").addEventListener("click", () => { filtri().ch = CAPS_ES.slice(); save(); renderList(); });
$("#chNone").addEventListener("click", () => { filtri().ch = []; save(); renderList(); });
$("#btnReset").addEventListener("click", () => { S.filtriV[S.ver] = null; listShown = 80; save(); renderList(); });
$("#btnMore").addEventListener("click", () => { listShown += 80; renderList(); });
$("#btnBegin").addEventListener("click", () => {
  const list = filtered(); if (!list.length) return toast("Nessun esercizio con questi filtri.");
  const first = list.find((e) => !solved(e.id)) || list[0];
  sess = { kind: "list", ids: list.map((e) => e.id), i: list.indexOf(first) }; go("es-" + first.id);
});
$("#btnRandom").addEventListener("click", () => {
  const list = filtered(); if (!list.length) return toast("Nessun esercizio con questi filtri.");
  const todo = list.filter((e) => !solved(e.id)); const pick = (todo.length ? todo : list)[Math.floor(Math.random() * (todo.length || list.length))];
  sess = { kind: "list", ids: shuffle(list.map((e) => e.id)), i: 0 }; sess.ids.splice(sess.ids.indexOf(pick.id), 1); sess.ids.unshift(pick.id);
  go("es-" + pick.id);
});

/* ================================================================== ESERCIZIO */
let cur = null; // {e, done, pick, tiles, dlg}
function skel(s) {
  return String(s).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’'`ʼ‘]/g, "")
    .replace(/[^a-z0-9]/g, "").replace(/i/g, "e").replace(/u/g, "o").replace(/(.)\1+/g, "$1");
}
function lev(a, b) {
  const m = a.length, n = b.length; if (Math.abs(m - n) > 2) return 9;
  let p = Array.from({ length: n + 1 }, (_, j) => j);
  for (let i = 1; i <= m; i++) { const c = [i]; for (let j = 1; j <= n; j++) c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = c; }
  return p[n];
}
function checkWritten(e, val) {
  const v = skel(val); if (!v) return { ok: false };
  for (const a of e.acc) if (skel(a) === v) return { ok: true, exact: val.trim().toLowerCase() === a.toLowerCase() };
  for (const a of e.acc) { const t = skel(a); if (t.length >= 5 && lev(v, t) <= (t.length >= 10 ? 2 : 1)) return { ok: true, near: a }; }
  return { ok: false };
}
function tilePool(e) {
  const r = rng(hash(e.id)); let idx = shuffle(e.tessere.map((_, i) => i), r);
  if (e.tessere.length > 1 && idx.every((v, i) => e.tessere[v] === e.tessere[i])) idx = idx.slice(1).concat(idx[0]);
  return idx;
}

function renderEs(id) {
  const e = EX.get(id);
  if (!e) { go("allenamento"); return; }
  const o = otherVerFor(e.cap); if (o) { S.ver = o; save(); applyVer(); sess = null; }
  if (!sess || !sess.ids.includes(id)) {
    const list = filtered(); const ids = list.some((x) => x.id === id) ? list.map((x) => x.id) : byCap[e.cap].map((x) => x.id);
    sess = { kind: "list", ids, i: ids.indexOf(id) };
  } else sess.i = sess.ids.indexOf(id);
  const prova = sess.kind === "prova", daily = sess.kind === "daily";
  cur = { e, done: false, pick: null, tiles: [], dlg: [] };
  if (prova) { const a = sess.ans[id]; if (e.tipo === "ordina" && Array.isArray(a)) cur.tiles = a.slice(); if (e.tipo === "dialogo" && Array.isArray(a)) cur.dlg = a.slice(); }

  $("#esBack").textContent = prova ? "Prova a tempo" : daily ? "Oggi" : "Allenamento";
  $("#esBack").onclick = () => go(prova ? "prova" : daily ? "oggi" : "allenamento");
  $("#esWhere").textContent = prova ? `Domanda ${sess.i + 1} di ${sess.ids.length}` : daily ? `Sfida di oggi · ${sess.i + 1} di ${sess.ids.length}` : `${CAP.get(e.cap).t} · ${sess.i + 1} di ${sess.ids.length}`;
  $("#provaBar").classList.toggle("hidden", !prova);
  if (prova) startTimer(); else stopTimer();

  const s = S.es[id];
  const stato = !prova && s ? (s.ok ? '<span class="chip lv1">Già risolto</span>' : '<span class="chip lv3">Da ripassare</span>') : "";
  let h = `<h1>${esc(e.titolo)}</h1><div class="tags">${chipLiv(e.liv)}<span class="chip">${TIPI[e.tipo]}</span><span class="chip">${esc(CAP.get(e.cap).t)}</span>${stato}</div><p class="q">${esc(e.q)}</p>`;
  if (e.tipo === "ascolto") h += `<div class="bigar listen" id="big">${sayBtn(e.audio, true)}<span class="ar">${esc(e.nascondi)}</span>${e.sub ? `<span class="sub hidden">${esc(e.sub)}</span>` : ""}</div>`;
  else if (e.big) h += `<div class="bigar${e.big.length > 18 ? " long" : ""}" id="big"><span class="ar">${esc(e.big)}</span>${e.audio && e.tipo !== "leggi" && !e.nascondiAudio ? sayBtn(e.audio, true) : ""}${e.sub && e.tipo !== "significato" ? `<span class="sub">${esc(e.sub)}</span>` : e.sub ? `<span class="sub hidden">${esc(e.sub)}</span>` : ""}</div>`;

  if (e.opz) h += `<div class="opts" id="opts">${e.opz.map((o, i) => optHtml(o, i)).join("")}</div>`;
  else if (e.tipo === "scrivi") h += `<form class="answer" id="wForm" autocomplete="off"><input type="text" id="wIn" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="Scrivi qui in arabizi" aria-label="La tua risposta in arabizi" aria-describedby="wHelp"><button class="btn primary" type="submit">${prova ? "Avanti" : "Controlla"}</button></form><p class="tip" id="wHelp">2 = hamza o qāf, 3 = ʿayn, 7 = ḥā', 5 o kh = khā', gh = ghayn. E/i e o/u valgono uguale, i trattini si possono omettere.</p>`;
  else if (e.tipo === "ordina") {
    cur.pool = tilePool(e);
    h += `<div class="tiles" id="tAns" aria-label="La tua frase" aria-live="polite"></div><div class="tiles pool" id="tPool">${cur.pool.map((p) => `<button class="tile" data-p="${p}">${esc(e.tessere[p])}</button>`).join("")}</div>
      <div class="row"><button class="btn small" id="tClear">Ricomincia</button>${prova ? "" : '<button class="btn primary" id="tCheck" disabled>Controlla</button>'}</div>`;
  } else if (e.tipo === "dialogo") {
    h += `<div class="dlg">${e.battute.map((b) => `<div class="line"><span class="who">${esc(b.chi)}</span><div><span class="ar">${esc(b.ar)}</span><span class="tr">${esc(b.tr)}</span><span class="it hidden">${esc(b.it)}</span></div>${sayBtn(b.ar)}</div>`).join("")}</div>
      <div class="row"><button class="linkbtn" id="dlgAll">Ascolta tutto il dialogo</button><button class="linkbtn" id="dlgIt">Mostra la traduzione</button></div>
      ${e.domande.map((d, qi) => `<div class="dlgq"><p class="q">${esc(d.q)}</p><div class="opts">${d.opz.map((o, i) => `<button class="opt" data-q="${qi}" data-i="${i}"><span class="k">${"ABCD"[i]}</span><span>${esc(o)}</span></button>`).join("")}</div></div>`).join("")}`;
  }
  h += `<div id="fb" aria-live="polite"></div><div class="esnav" id="esNav"></div>`;
  const card = $("#esCard"); card.innerHTML = h; card.classList.remove("pop", "shake");
  $("#keyHint").classList.toggle("hidden", e.tipo === "scrivi" || e.tipo === "ordina");

  // collegamenti
  if (e.opz) $$("#opts .opt").forEach((b) => (b.onclick = () => choose(+b.dataset.i)));
  if (e.tipo === "scrivi") {
    const inp = $("#wIn");
    if (prova && typeof sess.ans[id] === "string") inp.value = sess.ans[id];
    if (prova) inp.oninput = () => { sess.ans[id] = inp.value; saveProva(); };
    $("#wForm").onsubmit = (ev) => { ev.preventDefault(); if (prova) { sess.ans[id] = inp.value; saveProva(); nextEs(); } else if (!cur.done) answerWritten(inp.value); else nextEs(); };
    setTimeout(() => inp.focus({ preventScroll: true }), 30);
  }
  if (e.tipo === "ordina") { drawTiles(); $("#tClear").onclick = () => { if (cur.done) return; cur.tiles = []; drawTiles(); }; if (!prova) $("#tCheck").onclick = answerTiles; }
  if (e.tipo === "dialogo") {
    $$(".dlgq .opt").forEach((b) => (b.onclick = () => chooseDlg(+b.dataset.q, +b.dataset.i)));
    $("#dlgAll").onclick = () => speak(e.battute.map((b) => b.ar));
    $("#dlgIt").onclick = (ev) => { const show = $$(".line .it.hidden").length > 0; $$(".line .it").forEach((x) => x.classList.toggle("hidden", !show)); ev.target.textContent = show ? "Nascondi la traduzione" : "Mostra la traduzione"; };
    if (prova) cur.dlg.forEach((v, qi) => { if (v != null) markDlgSel(qi, v); });
  }
  if (prova && e.opz && typeof sess.ans[id] === "number") markSel(sess.ans[id]);
  if (e.tipo === "ascolto") setTimeout(() => speak(e.audio), 250);
  drawNav();
}
function optHtml(o, i) {
  const k = `<span class="k">${"ABCD"[i]}</span>`;
  if (typeof o === "object") return `<button class="opt" data-i="${i}">${k}<span class="stack"><span class="ar">${esc(o.ar)}</span><span class="tr">${esc(o.t)}</span></span></button>`;
  return hasAr(o) ? `<button class="opt arbig" data-i="${i}">${k}<span class="ar">${esc(o)}</span></button>` : `<button class="opt" data-i="${i}">${k}<span>${esc(o)}</span></button>`;
}
function drawNav() {
  const nav = $("#esNav"), prova = sess.kind === "prova", daily = sess.kind === "daily", last = sess.i >= sess.ids.length - 1;
  let left = "", right = "";
  if (!daily) left = `<button class="btn" id="esPrev" ${sess.i ? "" : "disabled"}>‹ Precedente</button>`;
  if (prova) right = last ? '<button class="btn primary" id="esEnd">Consegna la prova</button>' : '<button class="btn" id="esNext">Avanti ›</button>';
  else if (daily) right = cur.done ? `<button class="btn primary" id="esNext">${last ? "Vedi il risultato" : "Avanti ›"}</button>` : "";
  else right = cur.done ? `<button class="btn primary" id="esNext">${last ? "Torna all'elenco" : "Avanti ›"}</button>` : `<button class="btn ghost" id="esNext">${last ? "Torna all'elenco" : "Salta ›"}</button>`;
  nav.innerHTML = (left || "<span></span>") + right;
  if ($("#esPrev")) $("#esPrev").onclick = () => { if (sess.i > 0) go("es-" + sess.ids[sess.i - 1]); };
  if ($("#esNext")) $("#esNext").onclick = nextEs;
  if ($("#esEnd")) $("#esEnd").onclick = consegna;
}
function nextEs() {
  if (sess.kind === "daily") {
    if (!cur.done) return;
    if (sess.i >= sess.ids.length - 1) { go("oggi"); showDailyResult(); return; }
    go("es-" + sess.ids[sess.i + 1]); return;
  }
  if (sess.i >= sess.ids.length - 1) { if (sess.kind === "prova") consegna(); else go("allenamento"); return; }
  go("es-" + sess.ids[sess.i + 1]);
}
function settle(ok, extra) {
  const e = cur.e; cur.done = true;
  if (sess.kind === "daily") { const ds = dailyState(); if (ds.r[sess.i] == null) { ds.r[sess.i] = ok ? 1 : 0; for (let k = 0; k < sess.i; k++) if (ds.r[k] == null) ds.r[k] = 0; } }
  mark(e.id, ok);
  const big = $("#big");
  if (big) { big.classList.add("reveal"); const sub = $(".sub.hidden", big); if (sub) sub.classList.remove("hidden"); }
  const audio = e.audio || null;
  $("#fb").innerHTML = `<div class="feedback ${ok ? "ok" : "ko"}"><b>${ok ? (extra && extra.near ? "Quasi perfetto" : "Giusto") : "Non è così"}</b><div class="row" style="flex-wrap:nowrap;align-items:flex-start"><span>${extra && extra.html ? extra.html : ""}${arWrap(e.spiega || "")}</span>${audio ? sayBtn(audio) : ""}</div></div>`;
  const card = $("#esCard"); void card.offsetWidth; card.classList.add(ok ? "pop" : "shake");
  if (ok && audio && e.tipo !== "ascolto") speak(audio);
  drawNav();
  const nx = $("#esNext"); if (nx) nx.focus({ preventScroll: true });
}
function markSel(i) { $$("#opts .opt").forEach((b, j) => b.classList.toggle("sel", j === i)); }
function choose(i) {
  const e = cur.e;
  if (sess.kind === "prova") { sess.ans[e.id] = i; saveProva(); markSel(i); return; }
  if (cur.done) return;
  const ok = i === e.ok;
  $$("#opts .opt").forEach((b, j) => { b.disabled = true; if (j === e.ok) b.classList.add("ok"); else if (j === i) b.classList.add("ko"); });
  settle(ok);
}
function answerWritten(val) {
  if (!val.trim()) { $("#wIn").focus(); return; }
  const e = cur.e, r = checkWritten(e, val);
  $("#wIn").disabled = true;
  const right = e.acc.join(" oppure ");
  settle(r.ok, { near: r.near, html: r.ok ? (r.near ? `Si scrive <b>${esc(r.near)}</b>. ` : "") : `Si scrive <b>${esc(right)}</b>. Hai scritto «${esc(val)}». ` });
  $("#wForm button").textContent = "Avanti ›";
}
function drawTiles() {
  const e = cur.e, used = new Set(cur.tiles);
  $("#tAns").innerHTML = cur.tiles.map((p, k) => `<button class="tile" data-k="${k}">${esc(e.tessere[p])}</button>`).join("");
  $$("#tPool .tile").forEach((b) => b.classList.toggle("used", used.has(+b.dataset.p)));
  $$("#tPool .tile").forEach((b) => (b.onclick = () => { if (cur.done || used.has(+b.dataset.p)) return; cur.tiles.push(+b.dataset.p); afterTiles(); }));
  $$("#tAns .tile").forEach((b) => (b.onclick = () => { if (cur.done) return; cur.tiles.splice(+b.dataset.k, 1); afterTiles(); }));
  const chk = $("#tCheck"); if (chk) chk.disabled = cur.tiles.length !== e.tessere.length || cur.done;
}
function afterTiles() { drawTiles(); if (sess.kind === "prova") { sess.ans[cur.e.id] = cur.tiles.slice(); saveProva(); } }
const tilesOk = (e, t) => t.map((p) => e.tessere[p]).join(" ") === e.tessere.join(" ");
function answerTiles() {
  const e = cur.e; if (cur.tiles.length !== e.tessere.length) return;
  const ok = tilesOk(e, cur.tiles);
  settle(ok, { html: ok ? "" : `La frase giusta è <b>${esc(e.tessere.join(" "))}</b>. ` });
  $("#tCheck").disabled = true;
}
function markDlgSel(qi, i) { $$(`.dlgq .opt[data-q="${qi}"]`).forEach((b) => b.classList.toggle("sel", +b.dataset.i === i)); }
function chooseDlg(qi, i) {
  const e = cur.e;
  if (sess.kind === "prova") { cur.dlg[qi] = i; sess.ans[e.id] = cur.dlg.slice(); saveProva(); markDlgSel(qi, i); return; }
  if (cur.done || cur.dlg[qi] != null) return;
  cur.dlg[qi] = i;
  const d = e.domande[qi];
  $$(`.dlgq .opt[data-q="${qi}"]`).forEach((b) => { b.disabled = true; const j = +b.dataset.i; if (j === d.ok) b.classList.add("ok"); else if (j === i) b.classList.add("ko"); });
  if (e.domande.every((_, k) => cur.dlg[k] != null)) {
    const n = e.domande.filter((dd, k) => cur.dlg[k] === dd.ok).length;
    settle(n === e.domande.length, { html: `${n} risposte giuste su ${e.domande.length}. ${n === e.domande.length ? "Hai battuto il boss del capitolo. " : "Riascolta il dialogo e riprova più tardi: resta in Da ripassare. "}` });
  }
}

/* tastiera: 1-4 o a-d per rispondere, Invio per andare avanti, spazio per ascoltare */
document.addEventListener("keydown", (ev) => {
  if (ev.key === "Escape") { closeModals(); return; }
  if ($(".modal:not(.hidden)")) return;
  if (ev.metaKey || ev.ctrlKey || ev.altKey) return;
  const typing = /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
  if (view === "es" && cur) {
    if (typing) return;
    const e = cur.e, k = ev.key.toLowerCase();
    const n = "1234".indexOf(k) >= 0 ? "1234".indexOf(k) : "abcd".indexOf(k);
    if (n >= 0 && k.length === 1) {
      if (e.opz && n < e.opz.length) { ev.preventDefault(); choose(n); }
      else if (e.tipo === "dialogo") { const qi = e.domande.findIndex((_, q) => cur.dlg[q] == null); const q = qi < 0 ? (sess.kind === "prova" ? e.domande.length - 1 : -1) : qi; if (q >= 0 && n < e.domande[q].opz.length) { ev.preventDefault(); chooseDlg(q, n); } }
    } else if (ev.key === "Enter" && (cur.done || sess.kind === "prova")) {
      if (document.activeElement && document.activeElement.tagName === "BUTTON" && document.activeElement.id !== "esNext") return;
      ev.preventDefault(); nextEs();
    } else if (ev.key === " " && ((e.audio && (!e.nascondiAudio || cur.done)) || e.tipo === "dialogo")) {
      if (document.activeElement && document.activeElement.tagName === "BUTTON") return;
      ev.preventDefault(); speak(e.tipo === "dialogo" ? e.battute.map((b) => b.ar) : e.audio);
    } else if (ev.key === "ArrowRight" && sess.kind !== "daily") { if (sess.i < sess.ids.length - 1) go("es-" + sess.ids[sess.i + 1]); }
    else if (ev.key === "ArrowLeft" && sess.kind !== "daily") { if (sess.i > 0) go("es-" + sess.ids[sess.i - 1]); }
  } else if (view === "parole" && !typing) {
    if (ev.key === " " || ev.key === "Enter") { if (!fc.shown && fc.w) { ev.preventDefault(); revealCard(); } }
    else if (fc.shown && (ev.key === "1" || ev.key === "2")) { ev.preventDefault(); rateCard(ev.key === "2"); }
  }
});

/* i bottoni ▶ ovunque */
document.addEventListener("click", (ev) => { const b = ev.target.closest("[data-say]"); if (b) { ev.stopPropagation(); speak(b.dataset.say); } }, true);

/* ================================================================== CORSO */
function renderCorso(mid) {
  const st = S.corso || {};
  const modOk = (x) => x && MODV.includes(x);
  if (MOD.get(mid) && !modOk(MOD.get(mid))) { S.ver = MOD.get(mid).v; save(); applyVer(); }
  let m = [MOD.get(mid), MOD.get(st.m)].find(modOk) || MODV.find((x) => x.video.some((v) => !S.video[v[0]])) || MODV[0];
  let i = st.m === m.id && typeof st.i === "number" ? st.i : Math.max(0, m.video.findIndex((v) => !S.video[v[0]]));
  if (i >= m.video.length) i = 0;
  S.corso = { m: m.id, i }; save();
  $("#corsoLede").textContent = S.ver === "msa"
    ? `Le migliori lezioni gratuite di arabo standard su YouTube, in ${MODV.length} moduli che seguono i capitoli di Impara, con gli appunti in italiano.`
    : `Le migliori lezioni gratuite di libanese su YouTube, in ${MODV.length} moduli che seguono i capitoli di Impara, con gli appunti in italiano.`;
  $("#modList").innerHTML = MODV.map((x) => { const s = x.video.filter((v) => S.video[v[0]]).length; return `<button data-m="${x.id}" class="${x.id === m.id ? "on" : ""}"${x.id === m.id ? ' aria-current="true"' : ""}><span class="nm">${esc(x.titolo)}</span><span class="c">${s}/${x.video.length}</span><span class="mtrack"><i style="width:${(100 * s) / x.video.length}%"></i></span></button>`; }).join("");
  $$("#modList button").forEach((b) => (b.onclick = () => { S.corso = { m: b.dataset.m }; go("corso-" + b.dataset.m); }));
  $("#mTitle").textContent = m.titolo;
  $("#mSub").textContent = `${m.lingua === "MSA" ? "Arabo standard" : m.lingua} · capitoli: ${m.cap.filter(capOk).map((n) => CAP.get(n).t).join(", ")}`;
  $("#mCount").textContent = `${m.video.filter((v) => S.video[v[0]]).length} di ${m.video.length} viste`;
  $("#mApp").innerHTML = `<ul>${m.appunti.map((a) => `<li>${esc(a)}</li>`).join("")}</ul>`;
  $("#mEs").onclick = () => { setFilterChapters(m.cap.filter((n) => byCap[n] && capOk(n))); go("allenamento"); };
  const firstArt = ARTV.find((a) => m.cap.includes(a.cap));
  $("#mImp").onclick = () => go("impara-" + (firstArt ? firstArt.id : ARTV[0].id));
  drawLessons(m, i);
  // canali e fonti
  $("#canali").innerHTML = Object.values(A.canali).map((c) => `<a class="fonte" href="${esc(c.url)}" target="_blank" rel="noopener"><b>${esc(c.nome)}</b><small>${esc(c.chi)}</small><p>${esc(c.cosa)}</p></a>`).join("");
  $("#fonti").innerHTML = A.fonti.map((f) => `<a class="fonte" href="${esc(f.url)}" target="_blank" rel="noopener"><b>${esc(f.t)}</b><small>${esc(f.tipo)} · ${esc(f.chi)}</small><p>${esc(f.cosa)}</p><span class="chip ${f.gratis ? "lv1" : ""}">${f.gratis ? "Gratis" : "A pagamento o in prestito"}</span></a>`).join("");
}
function drawLessons(m, i) {
  const [vid, title, ch] = m.video[i];
  const canale = A.canali[ch] ? A.canali[ch].nome : ch;
  const pl = $("#player");
  const local = MEDIA[vid];
  if (local) {
    pl.innerHTML = `<video controls preload="metadata" src="${esc(local.video)}">${(local.subs || []).map((s, k) => `<track kind="subtitles" src="${esc(s)}" label="${esc(s.split(".").slice(-2, -1)[0] || "Sottotitoli")}" ${k ? "" : "default"}>`).join("")}</video>`;
  } else if (LOCAL_HTTP) {
    pl.innerHTML = `<button class="poster" id="posterBtn" aria-label="Guarda ${esc(title)}"><span class="mid">${ICO.play}<span><b>${esc(title)}</b><small>${esc(canale)} · su YouTube, qui nella pagina</small></span></span></button>`;
    $("#posterBtn").onclick = () => { pl.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(vid)}?autoplay=1&rel=0&hl=it&cc_lang_pref=it" title="${esc(title)}" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>`; };
  } else {
    pl.innerHTML = `<a class="poster" href="https://www.youtube.com/watch?v=${encodeURIComponent(vid)}" target="_blank" rel="noopener"><span class="mid">${ICO.play}<span><b>${esc(title)}</b><small>${esc(canale)} · si apre su YouTube</small></span></span></a>`;
  }
  $("#nowPlay").textContent = `Lezione ${i + 1} di ${m.video.length} · ${canale}${S.video[vid] ? " · vista" : ""}${local ? " · dal tuo file in media/" : ""}`;
  $("#lezPrev").disabled = i === 0;
  $("#lezNext").textContent = i >= m.video.length - 1 ? "Segna vista" : "Vista, la prossima ›";
  $("#lezPrev").onclick = () => { S.corso.i = i - 1; save(); drawLessons(m, i - 1); };
  $("#lezNext").onclick = () => { S.video[vid] = 1; save(); if (i < m.video.length - 1) { S.corso.i = i + 1; save(); drawLessons(m, i + 1); } else renderCorso(m.id); refreshCorsoCounts(m); };
  $("#mLez").innerHTML = m.video.map(([v, t, c], k) => `<div class="lez ${k === i ? "on" : ""}"><input type="checkbox" data-v="${esc(v)}" ${S.video[v] ? "checked" : ""} aria-label="Vista: ${esc(t)}"><button data-k="${k}"${k === i ? ' aria-current="true"' : ""}>${esc(t)}</button><span class="ch">${esc(A.canali[c] ? A.canali[c].nome.replace(/^Lebanese Arabic with /, "") : c)}</span></div>`).join("");
  $$("#mLez button").forEach((b) => (b.onclick = () => { S.corso.i = +b.dataset.k; save(); drawLessons(m, +b.dataset.k); $("#player").scrollIntoView({ behavior: "smooth", block: "center" }); }));
  $$("#mLez input").forEach((c) => (c.onchange = () => { if (c.checked) S.video[c.dataset.v] = 1; else delete S.video[c.dataset.v]; addDay(); save(); refreshCorsoCounts(m); }));
}
function refreshCorsoCounts(m) {
  const s = m.video.filter((v) => S.video[v[0]]).length;
  $("#mCount").textContent = `${s} di ${m.video.length} viste`;
  const b = $(`#modList button[data-m="${m.id}"]`); if (b) { $(".c", b).textContent = `${s}/${m.video.length}`; $(".mtrack i", b).style.width = (100 * s) / m.video.length + "%"; }
}

/* ================================================================== PAROLE: flashcard con cinque scatole */
const INT = [0, 0, DAY, 3 * DAY, 7 * DAY, 21 * DAY];
const fc = { w: null, shown: false, last: null, force: false };
function deck() { return WORDS.filter((w) => !S.fcTema || w.tema === S.fcTema); }
function pickCard() {
  const d = deck(), now = Date.now();
  const P = (w) => S.parole[pk(w)];
  const due = d.filter((w) => P(w) && P(w).due <= now).sort((a, b) => P(a).b - P(b).b || P(a).due - P(b).due);
  const fresh = d.filter((w) => !P(w));
  let pool = due.length ? due : fresh;
  if (!pool.length && fc.force) pool = d.slice().sort((a, b) => P(a).b - P(b).b);
  if (!pool.length) return null;
  if (pool.length > 1 && pool[0].id === fc.last) return pool[1];
  if (pool.length === 1 && pool[0].id === fc.last && fresh.length && pool !== fresh) return fresh[0];
  return pool[0];
}
function renderParole() {
  const sel = $("#fcTema");
  if (S.fcTema && !temaOk(S.fcTema)) S.fcTema = "";
  if (sel.dataset.ver !== S.ver) {
    sel.dataset.ver = S.ver;
    sel.innerHTML = `<option value="">Tutte le parole (${WORDS.length})</option>` + Object.entries(A.temi).filter(([k]) => temaOk(k)).map(([k, t]) => `<option value="${k}">${esc(t.t)} (${WORDS.filter((w) => w.tema === k).length})</option>`).join("");
    sel.onchange = () => { S.fcTema = sel.value; fc.force = false; save(); fc.w = null; drawCard(); drawBoxes(); };
    $("#fcRev").onchange = () => { S.fcRev = $("#fcRev").checked; save(); drawCard(); };
  }
  sel.value = S.fcTema || ""; $("#fcRev").checked = !!S.fcRev;
  const m = S.ver === "msa";
  $("#dictHd").innerHTML = `<span></span><span>${m ? "Arabo standard" : "Libanese"}</span><span>${m ? "Trascrizione" : "Arabizi"}</span><span>Italiano</span><span class="msa">${m ? "Libanese" : "Arabo standard"}</span>`;
  fc.w = null; drawCard(); drawBoxes(); drawDict();
}
function drawBoxes() {
  const d = deck(), cnt = [0, 0, 0, 0, 0, 0];
  for (const w of d) { const p = S.parole[pk(w)]; if (p) cnt[p.b]++; }
  const nuove = d.filter((w) => !S.parole[pk(w)]).length, due = d.filter((w) => S.parole[pk(w)] && S.parole[pk(w)].due <= Date.now()).length;
  const label = ["", "ogni volta", "dopo 1 giorno", "dopo 3 giorni", "dopo 7 giorni", "dopo 21 giorni"];
  $("#fcBoxes").innerHTML = [1, 2, 3, 4, 5].map((b) => `<div><b>${cnt[b]}</b><small>${label[b]}</small></div>`).join("");
  $("#fcInfo").textContent = `${nuove} ${nuove === 1 ? "parola nuova" : "parole nuove"} e ${due} da ripassare adesso. ${TOUCH ? "Tocca la carta per girarla, poi scorri a destra se la sapevi, a sinistra se no." : "Tasti: spazio per girare la carta, 1 non la sapevo, 2 la sapevo."}`;
}
function drawCard() {
  const box = $("#fcCard");
  if (!fc.w) { fc.w = pickCard(); fc.shown = false; }
  const w = fc.w;
  if (!w) {
    const d = deck(); const next = d.map((x) => S.parole[pk(x)] && S.parole[pk(x)].due).filter(Boolean).sort((a, b) => a - b)[0];
    box.innerHTML = `<div class="face"><p class="it">Hai ripassato tutto.</p><p class="meta">${next ? `La prossima parola torna ${new Date(next).toLocaleDateString("it-IT", { weekday: "long", day: "numeric", month: "long" })}.` : ""}</p></div><div class="acts"><button class="btn primary big" id="fcMore">Ripassa comunque</button></div>`;
    $("#fcMore").onclick = () => { fc.force = true; fc.w = null; drawCard(); };
    return;
  }
  const p = S.parole[pk(w)], f = wv(w);
  const where = `${esc(A.temi[w.tema].t)} · ${p ? `scatola ${p.b}` : "nuova"}`;
  const front = S.fcRev ? `<div class="it">${esc(w.it)}</div>` : `<div class="ar">${esc(f.ar)}</div>`;
  const back = S.fcRev ? `<div class="ar">${esc(f.ar)}</div><div class="tr">${esc(f.alt.join(" / "))}</div>` : `<div class="tr">${esc(f.alt.join(" / "))}</div><div class="it">${esc(w.it)}</div>`;
  box.innerHTML = `<p class="meta">${where}</p><div class="face">${front}${fc.shown ? back + (f.altro ? `<div class="msa">${f.altro.nome}: <span class="ar">${esc(f.altro.ar)}</span> ${esc(f.altro.tr)}</div>` : "") : ""}</div>
    <div class="acts">${sayBtn(f.ar, true)}${fc.shown ? '<button class="btn no big" id="fcNo">Non la sapevo</button><button class="btn primary big" id="fcYes">La sapevo</button>' : '<button class="btn primary big" id="fcShow">Gira la carta</button>'}</div>`;
  if (fc.shown) { $("#fcNo").onclick = () => rateCard(false); $("#fcYes").onclick = () => rateCard(true); }
  else $("#fcShow").onclick = revealCard;
}
function revealCard() { fc.shown = true; drawCard(); if (!S.fcRev) return; speak(wv(fc.w).ar); }
function rateCard(ok) {
  const w = fc.w; if (!w) return;
  const k = pk(w), p = S.parole[k] || { b: 1 };
  p.b = ok ? Math.min(5, (S.parole[k] ? p.b : 1) + 1) : 1;
  p.due = Date.now() + INT[p.b];
  S.parole[k] = p; addDay(); save();
  fc.last = w.id; fc.w = null; drawCard(); drawBoxes();
  const c = $("#fcCard"); c.classList.remove("pop"); void c.offsetWidth; c.classList.add("pop");
}
let dictShown = 60;
function drawDict() {
  const q = normAr($("#dQ").value.trim().toLowerCase());
  const list = WORDS.filter((w) => !q || normAr([w.ar, w.alt.join(" "), w.it, w.msa, w.msatr].join(" ").toLowerCase()).includes(q));
  $("#dictCount").textContent = `${list.length} parole`;
  $("#dictRows").innerHTML = list.slice(0, dictShown).map((w) => { const f = wv(w); return `<div class="rowd">${sayBtn(f.ar)}<span class="ar">${esc(f.ar)}</span><span class="tr">${esc(f.alt.join(" / "))}</span><span>${esc(w.it)}</span><span class="msa">${f.altro ? `<span class="ar">${esc(f.altro.ar)}</span> ${esc(f.altro.tr)}` : "—"}</span></div>`; }).join("") || '<p class="meta" style="padding:12px">Nessuna parola trovata.</p>';
  $("#dMore").classList.toggle("hidden", list.length <= dictShown);
  $("#dMore").textContent = `Mostra altre (${list.length - dictShown})`;
}
$("#dQ").addEventListener("input", () => { dictShown = 60; drawDict(); });
$("#dMore").addEventListener("click", () => { dictShown += 120; drawDict(); });

/* ================================================================== PROVA A TEMPO */
let timer = null;
function saveProva() { S.prova = sess && sess.kind === "prova" ? sess : null; save(); }
function renderProva() {
  const ch = $("#pCh");
  if (ch.dataset.ver !== S.ver) ch.dataset.ver = S.ver, ch.innerHTML = '<option value="all">Tutti i capitoli</option><option value="read">I capitoli che hai letto in Impara</option>' + CAPS_ES.map((n) => `<option value="${n}">${esc(CAP.get(n).t)}</option>`).join("");
  const live = S.prova && S.prova.end > Date.now();
  if (S.prova && !live) { sess = S.prova; consegna(); return; }
  $("#btnProvaResume").classList.toggle("hidden", !live);
  const prove = S.prove.filter((p) => (p.v || "leb") === S.ver);
  $("#provaHist").innerHTML = prove.length ? prove.slice(0, 8).map((p) => `<div class="h"><span>${new Date(p.d + "T12:00").toLocaleDateString("it-IT", { day: "numeric", month: "long" })} · ${p.n} domande · ${Math.round(p.sec / 60)} min</span><b class="num">${p.pct}%</b></div>`).join("") : '<p class="meta">Ancora nessuna prova.</p>';
}
$("#btnProvaResume").addEventListener("click", () => { sess = S.prova; go("es-" + sess.ids[sess.i || 0]); });
$("#btnProvaStart").addEventListener("click", () => {
  const n = +$("#pN").value, min = +$("#pTime").value, lv = $("#pLiv").value, chv = $("#pCh").value;
  let caps = CAPS_ES;
  if (chv === "read") { const s = new Set(ARTV.filter((a) => S.letti[a.id]).map((a) => a.cap)); caps = CAPS_ES.filter((c) => s.has(c)); if (!caps.length) { toast("Non hai ancora letto lezioni: uso tutti i capitoli."); caps = CAPS_ES; } }
  else if (chv !== "all") caps = [+chv];
  const set = new Set(caps);
  let pool = ESV.filter((e) => set.has(e.cap));
  const dlg = pool.filter((e) => e.tipo === "dialogo");
  if (lv === "1") pool = pool.filter((e) => e.liv === 1);
  else if (lv === "3") pool = pool.filter((e) => e.liv >= 3);
  else pool = pool.filter((e) => e.liv <= 3 && e.tipo !== "dialogo");
  if (!pool.length) { toast("Nessun esercizio per questa scelta."); return; }
  const cap = Math.ceil(n / 4), per = {}, ids = [];
  for (const e of shuffle(pool)) { if (ids.length >= n) break; if ((per[e.tipo] || 0) >= cap) continue; per[e.tipo] = (per[e.tipo] || 0) + 1; ids.push(e.id); }
  for (const e of shuffle(pool)) { if (ids.length >= n) break; if (!ids.includes(e.id)) ids.push(e.id); }
  if (lv === "mix" && dlg.length) ids[ids.length - 1] = dlg[Math.floor(Math.random() * dlg.length)].id;
  sess = { kind: "prova", ids, i: 0, ans: {}, start: Date.now(), end: Date.now() + min * 60000, min };
  saveProva(); go("es-" + ids[0]);
});
function startTimer() {
  const bar = $("#provaBar");
  if (!$("#pbT", bar)) bar.innerHTML = '<div class="in"><b id="pbN"></b><div class="track"><i id="pbT"></i></div><b id="pbTime"></b><button class="btn small" id="pbEnd">Consegna</button></div>';
  $("#pbEnd").onclick = consegna;
  const tick = () => {
    if (!sess || sess.kind !== "prova") return stopTimer();
    const left = Math.max(0, sess.end - Date.now()), tot = sess.min * 60000;
    const na = Object.keys(sess.ans).length;
    $("#pbN").textContent = `Domanda ${sess.i + 1} di ${sess.ids.length} · ${na} ${na === 1 ? "risposta data" : "risposte date"}`;
    $("#pbT").style.width = (100 * left) / tot + "%";
    $("#pbTime").textContent = `${Math.floor(left / 60000)}:${String(Math.floor((left % 60000) / 1000)).padStart(2, "0")}`;
    if (left <= 0) { toast("Tempo scaduto: la prova è stata consegnata."); consegna(); }
  };
  tick(); clearInterval(timer); timer = setInterval(tick, 1000);
}
function stopTimer() { clearInterval(timer); timer = null; }
function scoreOne(e, a) {
  if (e.tipo === "dialogo") { const arr = Array.isArray(a) ? a : []; return [e.domande.filter((d, k) => arr[k] === d.ok).length, e.domande.length]; }
  if (e.tipo === "scrivi") return [typeof a === "string" && checkWritten(e, a).ok ? 1 : 0, 1];
  if (e.tipo === "ordina") return [Array.isArray(a) && a.length === e.tessere.length && tilesOk(e, a) ? 1 : 0, 1];
  return [a === e.ok ? 1 : 0, 1];
}
function consegna() {
  if (!sess || sess.kind !== "prova") return;
  stopTimer();
  const s = sess; let pt = 0, max = 0; const wrong = [];
  for (const id of s.ids) {
    const e = EX.get(id); if (!e) continue;
    const [p, m] = scoreOne(e, s.ans[id]); pt += p; max += m;
    if (s.ans[id] != null) mark(id, p === m);
    if (p < m) wrong.push(e);
  }
  const sec = Math.round((Math.min(Date.now(), s.end) - s.start) / 1000), pct = max ? Math.round((100 * pt) / max) : 0;
  S.prove.unshift({ d: dk(), n: s.ids.length, pt, max, pct, sec, v: S.ver }); S.prove = S.prove.slice(0, 30);
  S.prova = null; sess = null; save();
  $("#resT").textContent = "Prova consegnata";
  $("#resScore").innerHTML = `${pct}<small>%</small>`;
  $("#resInfo").textContent = `${pt} ${pt === 1 ? "punto" : "punti"} su ${max} · ${Math.floor(sec / 60)} min ${sec % 60} s`;
  $("#resShare").classList.add("hidden");
  $("#resList").innerHTML = wrong.length ? `<h3>Da ripassare</h3><div class="hist">${wrong.map((e) => `<div class="h"><span>${arWrap(e.q)}</span><b>${arWrap(answerText(e))}</b></div>`).join("")}</div>` : "<p>Tutto giusto. Mabrouk!</p>";
  $("#resCopy").classList.add("hidden");
  if (view !== "prova") go("prova"); else renderProva();
  openModal("resBox");
}

/* ================================================================== media scaricati: media/<id>.mp4 (vedi serve.py) */
function loadMedia() {
  if (!LOCAL_HTTP || location.hostname.endsWith("github.io")) return;   // i video scaricati ci sono solo con serve.py
  fetch("api/media", { cache: "no-store" }).then((r) => (r.ok ? r.json() : null)).then((j) => { if (j && typeof j === "object") { MEDIA = j; if (view === "corso") renderCorso(S.corso && S.corso.m); } }).catch(() => {});
}

/* ================================================================== avvio */
$("#heroCedar").innerHTML = cedarSvg("var(--cedar)", "");
$(".brand svg").innerHTML = '<rect width="32" height="32" rx="8" fill="#fff"/><svg x="3" y="4" width="26" height="24" viewBox="0 0 300 340">' + cedarPaths("#007a3d") + "</svg>";
/* il cambio di versione: tutto si ricalcola e si resta nella stessa sezione */
function setVer(v) {
  if (v === S.ver || !VERS[v]) return;
  const art = view === "impara" ? decodeURIComponent(location.hash.slice(1)).replace(/^impara-?/, "") : "";
  S.ver = v; save(); applyVer(); sess = null; fc.w = null; fc.last = null; listShown = 80;
  toast(`${VERS[v].nome}: ${VERS[v].lingua}.`);
  if (view === "es") go("allenamento");
  else if (view === "impara") go("impara-" + (ARTI.has(art) && ARTV.includes(ART[ARTI.get(art)]) ? art : nextArticle().id));
  else if (view === "corso") go("corso");
  else route();
}
$$("#verSw button").forEach((b) => (b.onclick = () => setVer(b.dataset.ver)));

/* flashcard col pollice: tocco per girare, scorrimento a destra «la sapevo», a sinistra «non la sapevo» */
(() => {
  const box = $("#fcCard"); if (!box) return;
  let x0 = null, y0 = 0;
  box.addEventListener("pointerdown", (ev) => { if (ev.pointerType === "mouse" || ev.target.closest("button")) return; x0 = ev.clientX; y0 = ev.clientY; });
  box.addEventListener("pointermove", (ev) => {
    if (x0 == null || !fc.shown) return;
    const dx = ev.clientX - x0; if (Math.abs(dx) < Math.abs(ev.clientY - y0)) return;
    box.style.transform = `translateX(${dx * 0.6}px) rotate(${dx / 40}deg)`; box.dataset.swipe = dx > 40 ? "si" : dx < -40 ? "no" : "";
  });
  const fine = (ev) => {
    if (x0 == null) return;
    const dx = ev.clientX - x0, dy = ev.clientY - y0; x0 = null; box.style.transform = ""; box.dataset.swipe = "";
    if (!fc.w) return;
    if (!fc.shown) { if (Math.abs(dx) < 12 && Math.abs(dy) < 12) revealCard(); return; }
    if (Math.abs(dx) > 80 && Math.abs(dx) > Math.abs(dy)) rateCard(dx > 0);
  };
  box.addEventListener("pointerup", fine);
  box.addEventListener("pointercancel", () => { x0 = null; box.style.transform = ""; box.dataset.swipe = ""; });
})();

/* offline e installabile: il service worker funziona su https e su localhost */
if ("serviceWorker" in navigator && (location.protocol === "https:" || ["localhost", "127.0.0.1"].includes(location.hostname))) {
  addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(() => {}));
}
applyVer();
loadMedia();
route();
})();
