(function () {
  var topicButtons = document.querySelectorAll("[data-filter]");
  var languageButtons = document.querySelectorAll("[data-language]");
  var cards = document.querySelectorAll("[data-categories]");
  var empty = document.getElementById("filter-empty");
  var akkadianNote = document.getElementById("akkadian-note");
  if (!cards.length || (!topicButtons.length && !languageButtons.length)) return;

  var topic = "all";
  var language = "all";

  function apply() {
    var shown = 0;
    cards.forEach(function (card) {
      var cats = (card.getAttribute("data-categories") || "").split("|");
      var langs = (card.getAttribute("data-languages") || "").split("|");
      var topicOk = topic === "all" || cats.indexOf(topic) !== -1;
      var languageOk = language === "all" || langs.indexOf(language) !== -1;
      var ok = topicOk && languageOk;
      card.hidden = !ok;
      if (ok) shown += 1;
    });
    if (empty) empty.hidden = shown !== 0;
    if (akkadianNote) akkadianNote.hidden = language !== "akkadian";
    topicButtons.forEach(function (button) {
      var on = button.getAttribute("data-filter") === topic;
      button.setAttribute("aria-pressed", on ? "true" : "false");
    });
    languageButtons.forEach(function (button) {
      var on = button.getAttribute("data-language") === language;
      button.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  topicButtons.forEach(function (button) {
    button.addEventListener("click", function () {
      topic = button.getAttribute("data-filter");
      apply();
    });
  });
  languageButtons.forEach(function (button) {
    button.addEventListener("click", function () {
      language = button.getAttribute("data-language");
      apply();
    });
  });
})();
