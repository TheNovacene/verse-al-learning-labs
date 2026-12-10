/* Relating Intelligently · labs and private reflection journal.
   Nothing here stores or sends anything: no cookies, no localStorage, no network.
   Reflections live only in this tab until the learner copies or downloads them. */
(function () {
  "use strict";

  // Tabs (WAI-ARIA tabs pattern, arrow-key navigation)
  document.querySelectorAll(".lab-tabs").forEach(function (list) {
    var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
    function select(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
      });
      if (focus) tab.focus();
    }
    tabs.forEach(function (tab, i) {
      tab.addEventListener("click", function () { select(tab, false); });
      tab.addEventListener("keydown", function (e) {
        var j = null;
        if (e.key === "ArrowRight") j = (i + 1) % tabs.length;
        if (e.key === "ArrowLeft") j = (i - 1 + tabs.length) % tabs.length;
        if (e.key === "Home") j = 0;
        if (e.key === "End") j = tabs.length - 1;
        if (j !== null) { e.preventDefault(); select(tabs[j], true); }
      });
    });
  });

  // Copy buttons
  function copyText(text, btn) {
    var done = function () {
      var old = btn.textContent;
      btn.textContent = "Copied";
      setTimeout(function () { btn.textContent = old; }, 1600);
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () {});
    } else {
      var ta = document.createElement("textarea");
      ta.value = text; ta.setAttribute("readonly", ""); ta.style.position = "absolute"; ta.style.left = "-9999px";
      document.body.appendChild(ta); ta.select();
      try { document.execCommand("copy"); done(); } catch (e) {}
      document.body.removeChild(ta);
    }
  }
  document.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var el = document.getElementById(btn.getAttribute("data-copy"));
      var text = el.value !== undefined ? el.value : el.textContent;
      if (text.trim()) copyText(text.trim(), btn);
    });
  });

  // Download all reflections as a plain text file, made in the browser.
  var dl = document.getElementById("download-reflections");
  var status = document.getElementById("jx-status");
  if (dl) {
    dl.addEventListener("click", function () {
      var parts = [];
      document.querySelectorAll("textarea.reflect").forEach(function (ta) {
        if (ta.value.trim()) {
          var h = ta.closest(".module").querySelector("h2").textContent;
          parts.push("Module " + ta.getAttribute("data-module") + ": " + h + "\n" +
                     ta.getAttribute("data-question") + "\n\n" + ta.value.trim());
        }
      });
      if (!parts.length) {
        status.textContent = "You haven’t written any reflections yet. Try a Relational lab first.";
        return;
      }
      var today = new Date().toISOString().slice(0, 10);
      var text = "My Relating Intelligently reflections\n" + today + "\n\n" + parts.join("\n\n---\n\n") + "\n";
      var url = URL.createObjectURL(new Blob([text], { type: "text/plain;charset=utf-8" }));
      var a = document.createElement("a");
      a.href = url; a.download = "my-relating-intelligently-reflections.txt";
      document.body.appendChild(a); a.click(); document.body.removeChild(a);
      setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
      status.textContent = "Downloaded. It’s yours: keep it, share it or delete it.";
    });
  }
})();
