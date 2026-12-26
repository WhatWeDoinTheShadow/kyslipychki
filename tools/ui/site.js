// Спільний скрипт сайту. Збірка: див. tools/ui/README.md
import 'img-comparison-slider';
import PhotoSwipeLightbox from 'photoswipe/lightbox';

const $ = s => document.querySelector(s);

// меню: бургер на телефоні і «Портрети» на комп'ютері
const burger = $('.burger'), menu = $('#menu'), drop = $('.navdrop');
const setMenu = on => { menu.classList.toggle('on', on); burger.setAttribute('aria-expanded', on); };
if (burger) {
  burger.addEventListener('click', () => setMenu(!menu.classList.contains('on')));
  menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
}
document.addEventListener('click', e => {
  if (!e.target.closest('nav') && burger) setMenu(false);
  if (drop && (!e.target.closest('.navdrop') || e.target.closest('.navdrop a'))) drop.open = false;
});
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  if (drop && drop.open) { drop.open = false; drop.querySelector('summary').focus(); }
  if (burger && menu.classList.contains('on')) { setMenu(false); burger.focus(); }
});

// картини крупним планом
if ($('a[data-pswp-width]')) {
  const t = { uk: ['Закрити', 'Збільшити', 'Попередня', 'Наступна'], en: ['Close', 'Zoom', 'Previous', 'Next'], fr: ['Fermer', 'Agrandir', 'Précédent', 'Suivant'] }[document.documentElement.lang] || [];
  const lb = new PhotoSwipeLightbox({ gallery: 'main,body', children: 'a[data-pswp-width]', pswpModule: () => import('photoswipe'), bgOpacity: .93, closeTitle: t[0], zoomTitle: t[1], arrowPrevTitle: t[2], arrowNextTitle: t[3] });
  lb.init();
}

// дзеркало: кисла пичка сміється від дотику
const mirror = $('.mirror');
if (mirror) mirror.addEventListener('click', () => mirror.setAttribute('aria-pressed', mirror.getAttribute('aria-pressed') !== 'true'));

// згода на аналітику
const cc = $('#cc');
if (cc) {
  let v = null; try { v = localStorage.getItem('kp_consent'); } catch (e) {}
  if (!v) cc.hidden = false;
  const set = x => { try { localStorage.setItem('kp_consent', x); } catch (e) {} cc.hidden = true; if (x === 'yes') window.gtag('consent', 'update', { analytics_storage: 'granted' }); };
  $('#ccY').addEventListener('click', () => set('yes'));
  $('#ccN').addEventListener('click', () => set('no'));
}

// форма: підсвічуємо, чого бракує, і ведемо до першого порожнього поля
const f = $('#f');
if (f) {
  const bad = id => {
    const el = document.getElementById(id); if (!el) return false;
    const val = (el.value || '').trim();
    if (id === 'photo') return !($('#thumb').style.backgroundImage);
    if (id === 'contact') return !/^\S+@\S+\.\S+$/.test(val);
    if (id === 'phone') return val.replace(/\D/g, '').length < 7;
    return !val;
  };
  const ids = ['photo', 'name', 'contact', 'country', 'city', 'phone'];
  const mark = id => { const el = document.getElementById(id === 'photo' ? 'drop' : id); if (!el) return false; const b = bad(id); el.classList.toggle('bad', b); if (id !== 'photo') el.setAttribute('aria-invalid', b); return b; };
  let tried = false;
  f.addEventListener('submit', () => {
    tried = true;
    const first = ids.filter(mark)[0];
    if (first) { const el = document.getElementById(first === 'photo' ? 'drop' : first); el.scrollIntoView({ block: 'center', behavior: 'smooth' }); if (first !== 'photo') el.focus({ preventScroll: true }); }
  });
  f.addEventListener('input', () => { if (tried) ids.forEach(mark); });
  f.addEventListener('change', () => { if (tried) setTimeout(() => ids.forEach(mark), 300); });
}

// старі посилання на політику
if (location.hash === '#privacy') location.replace({ en: '/en/privacy/', fr: '/fr/confidentialite/' }[document.documentElement.lang] || '/konfidentsiinist/');
