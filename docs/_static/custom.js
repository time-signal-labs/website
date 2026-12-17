// Light/dark switch with two states only (Shibuya's own switch also cycles
// through an "auto" state).
document.addEventListener('DOMContentLoaded', function () {
  const btn = document.querySelector('.js-theme');
  if (!btn) return;

  // Clone to strip Shibuya's existing click handler
  const newBtn = btn.cloneNode(true);
  btn.parentNode.replaceChild(newBtn, btn);

  function setMode(mode) {
    const html = document.documentElement;
    html.setAttribute('data-color-mode', mode);
    html.classList.remove('light', 'dark');
    html.classList.add(mode);
    localStorage._theme = mode;
  }

  // Initialise: respect previous choice, else follow system preference
  let current;
  if (localStorage._theme === 'dark' || localStorage._theme === 'light') {
    current = localStorage._theme;
  } else {
    current = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  }
  setMode(current);

  newBtn.addEventListener('click', function () {
    current = current === 'light' ? 'dark' : 'light';
    setMode(current);
  });
});

// Menu for phones: the button next to the light/dark switch opens and closes
// the list of pages. It closes again on a second tap, on a tap anywhere
// outside it, on Escape, and when a page in it is chosen.
document.addEventListener('DOMContentLoaded', function () {
  const button = document.querySelector('.nav-menu-button');
  const menu = document.getElementById('nav-menu');
  if (!button || !menu) return;

  function setOpen(open) {
    button.setAttribute('aria-expanded', String(open));
    menu.hidden = !open;
  }

  button.addEventListener('click', function (event) {
    event.stopPropagation();
    setOpen(menu.hidden);
  });

  document.addEventListener('click', function (event) {
    if (!menu.hidden && !menu.contains(event.target)) setOpen(false);
  });

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && !menu.hidden) {
      setOpen(false);
      button.focus();
    }
  });

  menu.querySelectorAll('a').forEach(function (link) {
    link.addEventListener('click', function () { setOpen(false); });
  });
});

