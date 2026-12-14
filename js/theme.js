// Light and dark switch in the header (see _includes/header.html).
// The choice is saved in localStorage as "theme" and applied before the
// page paints by the small script in _includes/head.html. With no choice
// saved, the CSS decides (see _sass/_dark-mode.scss).
(function () {
  var button = document.querySelector('.theme-toggle');
  if (!button) return;
  var root = document.documentElement;
  var systemDark = window.matchMedia('(prefers-color-scheme: dark) and (hover: hover) and (pointer: fine)');

  function current() {
    return root.getAttribute('data-theme') || (systemDark.matches ? 'dark' : 'light');
  }

  function label() {
    var dark = current() === 'dark';
    button.setAttribute('aria-pressed', dark ? 'true' : 'false');
    button.setAttribute('title', dark ? 'Switch to light mode' : 'Switch to dark mode');
  }

  button.addEventListener('click', function () {
    var next = current() === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('theme', next); } catch (e) {}
    label();
  });

  if (systemDark.addEventListener) systemDark.addEventListener('change', label);
  label();
})();
