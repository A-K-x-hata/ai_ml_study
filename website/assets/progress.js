// Tracks which days you've marked done. Saved in this browser only.
(function () {
  var KEY = "aiml90-done";
  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { return {}; } }
  function save(d) { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) {} }
  var done = load();
  document.querySelectorAll("[data-day-toggle]").forEach(function (cb) {
    var d = cb.getAttribute("data-day-toggle");
    cb.checked = !!done[d];
    cb.addEventListener("change", function () {
      var x = load(); if (cb.checked) x[d] = 1; else delete x[d]; save(x);
    });
  });
  document.querySelectorAll("[data-day-card]").forEach(function (el) {
    if (done[el.getAttribute("data-day-card")]) el.classList.add("done");
  });
  var bar = document.querySelector("[data-progress]");
  if (bar) {
    var n = Object.keys(done).length;
    bar.style.setProperty("--pct", (n / 90 * 100) + "%");
    var lbl = document.querySelector("[data-progress-label]");
    if (lbl) lbl.textContent = n + " / 90 days done";
  }
})();
