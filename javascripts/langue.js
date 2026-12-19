// Choix de la langue à l'arrivée sur l'accueil :
// - si le visiteur a déjà choisi une langue (sélecteur), on la respecte ;
// - sinon, un navigateur qui n'est pas en français est envoyé vers /en/.
(function () {
  var cle = "langue-choisie";
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[hreflang]");
    if (a) { try { localStorage.setItem(cle, a.getAttribute("hreflang")); } catch (err) {} }
  });
  if (location.pathname !== "/" && location.pathname !== "/index.html") return;
  var choix = null;
  try { choix = localStorage.getItem(cle); } catch (err) {}
  var nav = (navigator.languages && navigator.languages[0]) || navigator.language || "fr";
  var veut = choix || (nav.toLowerCase().indexOf("fr") === 0 ? "fr" : "en");
  if (veut === "en") location.replace("/en/");
})();
