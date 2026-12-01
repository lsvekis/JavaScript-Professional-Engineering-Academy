/* Form guard for the sandboxed preview. A real page that submits a form without event.preventDefault() sends
   the form and loads a new page, which would wipe the preview. This listener runs last (window, bubble phase),
   so it only acts when the learner's code did not cancel the submission: it stops the navigation and prints a note. */
(function () {
  "use strict";
  window.addEventListener("submit", (event) => {
    if (event.defaultPrevented) return;
    event.preventDefault();
    (window.__jspaConsole || console).warn("Note: nothing called event.preventDefault(), so a real page would now submit this form and load a new page. The preview stopped that navigation.");
  });
})();
