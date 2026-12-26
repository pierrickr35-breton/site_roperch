// Choix de la langue à l'arrivée sur l'accueil :
// - si le visiteur a déjà choisi une langue (sélecteur), on la respecte ;
// - sinon, un navigateur qui n'est pas en français est envoyé vers /en/.
(function () {
  var cle = "langue-choisie";
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[hreflang]");
    if (a) { try { localStorage.setItem(cle, a.getAttribute("hreflang")); } catch (err) {} }
  });
  // Page isolée en espagnol : indiquer sa langue au navigateur (césure, lecture vocale, traduction).
  if (/-es\/$/.test(location.pathname)) document.documentElement.lang = "es";
  if (location.pathname !== "/" && location.pathname !== "/index.html") return;
  var choix = null;
  try { choix = localStorage.getItem(cle); } catch (err) {}
  var nav = (navigator.languages && navigator.languages[0]) || navigator.language || "fr";
  var veut = choix || (nav.toLowerCase().indexOf("fr") === 0 ? "fr" : "en");
  if (veut === "en") location.replace("/en/");
})();
