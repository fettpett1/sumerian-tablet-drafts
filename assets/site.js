(function () {
  var buttons = document.querySelectorAll("[data-filter]");
  var cards = document.querySelectorAll("[data-categories]");
  var empty = document.getElementById("filter-empty");
  if (!buttons.length || !cards.length) return;

  function apply(name) {
    var shown = 0;
    cards.forEach(function (card) {
      var cats = (card.getAttribute("data-categories") || "").split("|");
      var ok = name === "all" || cats.indexOf(name) !== -1;
      card.hidden = !ok;
      if (ok) shown += 1;
    });
    if (empty) empty.hidden = shown !== 0;
    buttons.forEach(function (button) {
      var on = button.getAttribute("data-filter") === name;
      button.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }

  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      apply(button.getAttribute("data-filter"));
    });
  });
})();
