// @hugocxl/design theme switch. Load it in <head> as a classic script so the page never flashes
// the wrong theme. It follows the system appearance until the visitor presses a [data-ds-theme]
// button, then remembers their choice in localStorage ("ds-theme"). A page that comes in one theme
// only says so on <html>, with data-theme and data-theme-lock set to it ("dark" or "light"): it
// keeps that theme whatever the system or the stored choice, and its button does nothing.
(function () {
  var root = document.documentElement;
  var lock = root.dataset.themeLock;
  var query = window.matchMedia('(prefers-color-scheme: dark)');
  function stored() { try { return localStorage.getItem('ds-theme'); } catch (e) { return null; } }
  function apply() { root.dataset.theme = lock || stored() || (query.matches ? 'dark' : 'light'); }
  apply();
  query.addEventListener('change', apply);
  document.addEventListener('click', function (event) {
    if (lock || !event.target.closest || !event.target.closest('[data-ds-theme]')) return;
    try { localStorage.setItem('ds-theme', root.dataset.theme === 'dark' ? 'light' : 'dark'); } catch (e) {}
    apply();
  });
})();
