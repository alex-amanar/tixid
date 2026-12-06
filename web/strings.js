/* tixid strings — the single source of truth for every user-visible string.
 *
 * Exposes on window:
 *   TIXID_STRINGS  the raw dictionary { en: {...}, ro: {...} }
 *   getLang()       current language code ("en" | "ro")
 *   setLang(l)      switch language: persists to localStorage ("tixid.lang"),
 *                   sets <html lang>, and dispatches a "tixid:lang" event on
 *                   window so pages can re-render without a reload
 *   T(key, vars)    lookup with {placeholder} interpolation; missing key falls
 *                   back to English, then to the key itself (never crashes)
 *
 * Language resolution at load: localStorage override first, else
 * navigator.language starting with "ro" -> ro, else en.
 */
(function () {
  "use strict";

  const TIXID_STRINGS = {
    en: {
      /* header / chrome */
      "header.newGame": "new game",
      "header.newGameTitle": "back to setup",
      "header.freshRound": "fresh round",
      "header.generating": "generating\u2026",
      "nav.round": "round {a}/{b}",

      /* setup phase (tablet) */
      "setup.howMany": "How many players?",
      "setup.note": "Pawns are numbered 1\u20138; each round the storyteller\u2019s pawn sits out. The storyteller\u2019s secret image appears on the phone (open /secret there); everyone else guesses by dragging their pawn onto an image.",

      /* shared phase bits */
      "phase.player": "Player {n}",
      "phase.storyteller": "the storyteller",
      "phase.secretBar": "{who} is the storyteller \u2014 the secret image is on the phone. Describe out loud.",
      "phase.guessHint": "Which image was described? Drag your pawn onto it.",
      "phase.revealBtn": "reveal \u2192",
      "phase.pawnsLabel": "pawns:",
      "phase.revealHits": "{a}/{b} pawns found the described image.",
      "phase.nextBtn": "next round \u2192",
      "phase.theOne": "\u2605 THE ONE",
      "phase.cardAlt": "card {n}",

      /* rating dialog (tablet, gates the round end) */
      "rating.title": "How was this round?",
      "rating.notePlaceholder": "optional note\u2026",
      "rating.submit": "submit rating",
      "rating.skip": "skip",
      "rating.saved": "rating saved \u2014 thanks",

      /* empty state + toasts */
      "empty.noRounds": "No rounds yet. Hit \u201cfresh round\u201d to generate one, or run the pipeline offline.",
      "toast.freshReady": "fresh round ready",
      "toast.backToStart": "back to the start of the pack",
      "toast.server": "server: {msg}",
      "toast.unreachable": "server unreachable",

      /* phone page */
      "phone.waitingServer": "waiting for the server\u2026",
      "phone.waitingMsg": "Waiting for player count on the tablet.",
      "phone.waitingNote": "This page shows the storyteller\u2019s secret image. Keep it face-down until your round.",
      "phone.storytellerLabel": "{who} is the storyteller",
      "phone.doneBtn": "Done describing \u2192",
      "phone.loadingImg": "loading the secret image\u2026",
      "phone.guessMsg": "Guessing\u2026 pawns are on the tablet.",
      "phone.guessNote": "No image here \u2014 the pack is on the tablet. Let the players drag their pawns.",
      "phone.revealMsg": "Reveal is on the tablet.",
      "phone.roundId": "round: {id}",
      "phone.roundNum": "round {a}",
      "phone.secretImgAlt": "the secret image"
    },

    ro: {
      /* header / chrome */
      "header.newGame": "joc nou",
      "header.newGameTitle": "\u00eencapoi la set\u0103ri",
      "header.freshRound": "rund\u0103 nou\u0103",
      "header.generating": "se genereaz\u0103\u2026",
      "nav.round": "runda {a}/{b}",

      /* setup phase (tablet) */
      "setup.howMany": "C\u00e2\u021bi juc\u0103tori?",
      "setup.note": "Pionii sunt numera\u021bi 1\u20138; \u00een fiecare rund\u0103 pionul povestitorului st\u0103 pe margine. Imaginea secret\u0103 a povestitorului apare pe telefon (deschide\u021bi /secret acolo); ceilal\u021bi juc\u0103tori ghicesc tr\u0103g\u00e2nd-\u0219i pionul pe o imagine.",

      /* shared phase bits */
      "phase.player": "Juc\u0103torul {n}",
      "phase.storyteller": "povestitorul",
      "phase.secretBar": "{who} este povestitorul \u2014 imaginea secret\u0103 e pe telefon. Descrie cu voce tare.",
      "phase.guessHint": "Care imagine a fost descris\u0103? Trage\u021bi-v\u0103 pionul pe ea.",
      "phase.revealBtn": "arat\u0103 r\u0103spunsul \u2192",
      "phase.pawnsLabel": "pioni:",
      "phase.revealHits": "{a}/{b} pioni au g\u0103sit imaginea descris\u0103.",
      "phase.nextBtn": "runda urm\u0103toare \u2192",
      "phase.theOne": "\u2605 ACEASTA E",
      "phase.cardAlt": "cardul {n}",

      /* rating dialog (tablet, gates the round end) */
      "rating.title": "Cum a fost runda?",
      "rating.notePlaceholder": "noti\u021boe op\u021bional\u0103\u2026",
      "rating.submit": "salveaz\u0103 nota",
      "rating.skip": "sari peste",
      "rating.saved": "not\u0103 salvat\u0103 \u2014 mul\u021bumesc",

      /* empty state + toasts */
      "empty.noRounds": "\u00cenc\u0103 nu ave\u021bi nicio rund\u0103. Ap\u0103sa\u021bi \u201erund\u0103 nou\u0103\u201d ca s\u0103 genera\u021bi una, sau rula\u021bi pipeline-ul offline.",
      "toast.freshReady": "rund\u0103 nou\u0103 preg\u0103tit\u0103",
      "toast.backToStart": "\u00eencapoi la \u00eenceputul pachetului",
      "toast.server": "server: {msg}",
      "toast.unreachable": "serverul nu r\u0103spunde",

      /* phone page */
      "phone.waitingServer": "se a\u0219teapt\u0103 serverul\u2026",
      "phone.waitingMsg": "A\u0219tept\u0103m num\u0103rul de juc\u0103tori pe tablet\u0103.",
      "phone.waitingNote": "Aici se arat\u0103 imaginea secret\u0103 a povestitorului. \u021aine-o \u00eentors\u0103 p\u00e2n\u0103 \u00een runda ta.",
      "phone.storytellerLabel": "{who} este povestitorul",
      "phone.doneBtn": "Am terminat descrierea \u2192",
      "phone.loadingImg": "se \u00eencarc\u0103 imaginea secret\u0103\u2026",
      "phone.guessMsg": "Se ghice\u0219te\u2026 pioni sunt pe tablet\u0103.",
      "phone.guessNote": "Nicio imagine aici \u2014 pachetul e pe tablet\u0103. L\u0103sa\u021bi-i pe juc\u0103tori s\u0103-\u0219i mute pionii.",
      "phone.revealMsg": "Dezv\u0103luirea e pe tablet\u0103.",
      "phone.roundId": "runda: {id}",
      "phone.roundNum": "runda {a}",
      "phone.secretImgAlt": "imaginea secret\u0103"
    }
  };

  let lang = resolveLang();

  function resolveLang() {
    try {
      const saved = localStorage.getItem("tixid.lang");
      if (saved && TIXID_STRINGS[saved]) return saved;
    } catch (_) { /* private mode etc. */ }
    const nav = String(navigator.language || "en").toLowerCase();
    return nav.indexOf("ro") === 0 ? "ro" : "en";
  }

  function getLang() { return lang; }

  function setLang(l) {
    if (!TIXID_STRINGS[l]) return; // unknown language: ignore, never crash
    lang = l;
    try { localStorage.setItem("tixid.lang", l); } catch (_) {}
    document.documentElement.lang = l;
    window.dispatchEvent(new Event("tixid:lang"));
  }

  function T(key, vars) {
    let s = (TIXID_STRINGS[lang] || {})[key];
    if (s === undefined) s = TIXID_STRINGS.en[key]; // en fallback
    if (s === undefined) return key;                 // last resort: the key itself
    if (vars) {
      s = String(s).replace(/\{(\w+)\}/g, function (m, name) {
        return Object.prototype.hasOwnProperty.call(vars, name) ? String(vars[name]) : m;
      });
    }
    return s;
  }

  document.documentElement.lang = lang;

  window.TIXID_STRINGS = TIXID_STRINGS;
  window.getLang = getLang;
  window.setLang = setLang;
  window.T = T;
})();
