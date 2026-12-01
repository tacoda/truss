(function () {
  // Highlight the current page in the sidebar.
  var path = location.pathname.replace(/\/+$/, "");
  var file = path.split("/").pop() || "index.html";
  var depth = path.split("/").length - 1; // segments before the file
  var rootRel = path.replace(/^\//, "");
  var links = document.querySelectorAll(".sidenav a[data-page]");
  for (var i = 0; i < links.length; i++) {
    var page = links[i].getAttribute("data-page");
    if (rootRel === page || (depth === 0 && page === "index.html") || rootRel.endsWith("/" + page)) {
      links[i].classList.add("active");
    }
  }

  // Mobile sidebar toggle.
  var toggle = document.getElementById("nav-toggle");
  var sidebar = document.getElementById("sidebar");
  if (toggle && sidebar) {
    toggle.addEventListener("click", function () {
      sidebar.classList.toggle("open");
    });
  }

  // Client-side search over window.TRUSS_SEARCH = [{t, u, d}].
  var input = document.getElementById("search");
  var results = document.getElementById("search-results");
  if (!input || !results || !window.TRUSS_SEARCH) return;

  // Convert a root-relative url to one relative to the current page.
  function localize(u) {
    var prefix = "";
    for (var i = 0; i < depth; i++) prefix += "../";
    return prefix + u;
  }

  function render(q) {
    var items = window.TRUSS_SEARCH;
    if (!q) { results.classList.add("hidden"); results.innerHTML = ""; return; }
    var needle = q.toLowerCase();
    var hits = [];
    for (var i = 0; i < items.length; i++) {
      var it = items[i];
      var hay = (it.t + " " + it.d).toLowerCase();
      var idx = hay.indexOf(needle);
      if (idx !== -1) hits.push({ t: it.t, u: it.u, s: idx });
    }
    hits.sort(function (a, b) { return a.s - b.s; });
    hits = hits.slice(0, 12);
    if (!hits.length) {
      results.innerHTML = '<a><small>No matches</small></a>';
    } else {
      results.innerHTML = hits.map(function (h) {
        return '<a href="' + localize(h.u) + '">' + h.t +
               "<small>" + h.u + "</small></a>";
      }).join("");
    }
    results.classList.remove("hidden");
  }

  var timer = null;
  input.addEventListener("input", function () {
    clearTimeout(timer);
    timer = setTimeout(function () { render(input.value.trim()); }, 120);
  });
  input.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { input.value = ""; render(""); }
  });
})();
