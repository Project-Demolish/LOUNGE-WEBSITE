// Mobile menu. Without JavaScript the links are simply always visible.
document.documentElement.classList.add('js');
const button = document.querySelector('.menu-button');
const menu = document.getElementById('menu');
const narrow = window.matchMedia('(max-width: 1080px)');

function setOpen(open) {
  menu.classList.toggle('open', open);
  button.setAttribute('aria-expanded', String(open));
  button.textContent = open ? 'Close' : 'Menu';
}
function sync() { button.hidden = !narrow.matches; setOpen(false); }

button.addEventListener('click', () => setOpen(!menu.classList.contains('open')));
menu.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && menu.classList.contains('open')) { setOpen(false); button.focus(); }
});
narrow.addEventListener('change', sync);
sync();
