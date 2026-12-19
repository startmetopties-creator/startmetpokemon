/* Kerststrook The Arca, t/m maandag 21 december 2026 (geladen door nav.js, daarna vanzelf weg).
 * Smalle strook onder de breadcrumb (gidsen) of onder de hero (home). Weggeklikt: niet meer tonen.
 * Meten: mintarca_click met inhoud kerst-strook.
 */
(function () {
  var KEY = 'smp_kerst_strook_weg';
  try { if (localStorage.getItem(KEY)) return; } catch (e) {}
  if (/^\/(disclaimer|privacyverklaring|contact|bedankt|bedankt-nieuwsbrief|404|hoe-wij-werken)(\.html)?$/.test(location.pathname)) return;
  var camp = encodeURIComponent((location.pathname.replace(/\.html$/, '').replace(/^\/|\/$/g, '') || 'home').replace(/\//g, '-'));
  var url = 'https://mintarca.com/nl/collections/the-arca?utm_source=startmetpokemon&utm_medium=strook&utm_campaign=' + camp + '&utm_content=kerst-strook';

  var s = document.createElement('style');
  s.textContent = [
    '#smp-kerst{background:#F4F3F0;color:#111;font:500 .88rem/1.4 Figtree,system-ui,sans-serif;position:relative;z-index:5}',
    '#smp-kerst .ks-in{max-width:1100px;margin:0 auto;padding:10px 48px 10px 20px;display:flex;align-items:center;justify-content:center;gap:6px 14px;flex-wrap:wrap;text-align:center}',
    '#smp-kerst b{font-weight:700}',
    '#smp-kerst a{color:#111;font-weight:700;text-decoration:underline;text-underline-offset:3px;white-space:nowrap}',
    '#smp-kerst .ks-x{position:absolute;right:8px;top:50%;transform:translateY(-50%);width:32px;height:32px;border:0;background:none;color:#555;font-size:20px;line-height:1;cursor:pointer}',
    '@media(max-width:640px){#smp-kerst{font-size:.8rem}#smp-kerst .ks-in{padding:9px 40px 9px 14px}}'
  ].join('');
  document.head.appendChild(s);

  var el = document.createElement('div');
  el.id = 'smp-kerst';
  el.setAttribute('role', 'region');
  el.setAttribute('aria-label', 'Aanbieding van de makers van deze site');
  el.innerHTML = '<div class="ks-in"><span><b>Op tijd voor kerst:</b> bestel The Arca uiterlijk maandag 21 december.</span>' +
    '<a href="' + url + '" target="_blank" rel="sponsored noopener">Bekijk The Arca</a></div>' +
    '<button type="button" class="ks-x" aria-label="Sluiten">&times;</button>';
  el.querySelector('.ks-x').addEventListener('click', function () {
    try { localStorage.setItem(KEY, '1'); } catch (e) {}
    el.parentNode.removeChild(el);
  });

  var anker = document.querySelector('.breadcrumb') || document.querySelector('section.hero, header.hero, #hero, section');
  if (anker && anker.parentNode) anker.parentNode.insertBefore(el, anker.nextSibling);
})();
