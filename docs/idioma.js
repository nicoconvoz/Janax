// idioma.js: a language selector for every page of the site, with no translation written by hand (the author,
// 2026-12-02: "una especie de boton para cambiarle el idioma; usa javascript para no tener que traducir todo").
//
// The pages are written in Spanish. Choosing another language opens the same page through Google's translating
// proxy (<host>.translate.goog), which serves it translated and keeps every link inside the translation. Nothing is
// loaded from anywhere while the page is read in Spanish: Google sees a page only when its reader asks for it.
// The translation is a machine's: the Spanish text is the one that counts.
(function () {
  "use strict";
  var ORIGINAL = "es";
  var IDIOMAS = [
    ["es", "Español"], ["en", "English"], ["pt", "Português"], ["fr", "Français"], ["it", "Italiano"],
    ["de", "Deutsch"], ["zh-CN", "中文"], ["ja", "日本語"], ["ko", "한국어"], ["ru", "Русский"],
    ["ar", "العربية"], ["hi", "हिन्दी"]
  ];
  var SUFIJO = ".translate.goog";

  // "a.b-c.io" <-> "a-b--c-io": how the proxy writes a host inside its own
  function aProxy(host) { return host.replace(/-/g, "--").replace(/\./g, "-"); }
  function deProxy(host) { return host.replace(/--/g, "\u0000").replace(/-/g, ".").replace(/\u0000/g, "-"); }

  var traducida = location.hostname.slice(-SUFIJO.length) === SUFIJO;
  var hostReal = traducida ? deProxy(location.hostname.slice(0, -SUFIJO.length)) : location.hostname;
  var parametros = new URLSearchParams(location.search);
  var actual = traducida ? (parametros.get("_x_tr_tl") || ORIGINAL) : ORIGINAL;
  // (a page opened from the disk or from this machine is not on the net: the proxy cannot reach it)
  var publica = /^https?:$/.test(location.protocol) && hostReal !== "" && hostReal !== "localhost" && !/^[0-9.]+$/.test(hostReal);

  function direccion(idioma) {
    var q = new URLSearchParams(location.search);
    ["_x_tr_sl", "_x_tr_tl", "_x_tr_hl", "_x_tr_pto", "_x_tr_hist", "_x_tr_sch"].forEach(function (k) { q.delete(k); });
    if (idioma === ORIGINAL) {
      var s = q.toString();
      return "https://" + hostReal + location.pathname + (s ? "?" + s : "") + location.hash;
    }
    q.set("_x_tr_sl", ORIGINAL); q.set("_x_tr_tl", idioma); q.set("_x_tr_hl", idioma);
    return "https://" + aProxy(hostReal) + SUFIJO + location.pathname + "?" + q.toString() + location.hash;
  }

  function poner() {
    if (document.getElementById("idioma")) return;
    var cuerpo = getComputedStyle(document.body);
    var caja = document.createElement("label");
    caja.id = "idioma";
    caja.className = "notranslate";
    caja.setAttribute("translate", "no");
    caja.title = "Idioma / Language (traducción automática)";
    caja.style.cssText = "position:fixed;top:10px;right:12px;z-index:9999;display:flex;align-items:center;gap:6px;" +
      "padding:4px 8px;border:1px solid " + cuerpo.color + ";border-radius:999px;font:14px/1.2 system-ui,sans-serif;" +
      "background:" + cuerpo.backgroundColor + ";color:" + cuerpo.color + ";opacity:.92";
    var globo = document.createElement("span");
    globo.textContent = "🌐";
    globo.setAttribute("aria-hidden", "true");
    var lista = document.createElement("select");
    lista.setAttribute("aria-label", "Idioma / Language");
    lista.style.cssText = "font:inherit;color:inherit;background:" + cuerpo.backgroundColor + ";border:0;outline-offset:2px;cursor:pointer";
    IDIOMAS.forEach(function (par) {
      var o = document.createElement("option");
      o.value = par[0]; o.textContent = par[1]; o.lang = par[0];
      if (par[0] === actual) o.selected = true;
      lista.appendChild(o);
    });
    if (!publica) {
      lista.disabled = true;
      caja.title = "La traducción necesita la página publicada en la red";
    }
    lista.addEventListener("change", function () { location.href = direccion(lista.value); });
    caja.appendChild(globo); caja.appendChild(lista);
    document.body.appendChild(caja);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", poner); else poner();
  // (for the tests: node idioma.js has no document)
  if (typeof module !== "undefined") module.exports = { aProxy: aProxy, deProxy: deProxy };
})();
