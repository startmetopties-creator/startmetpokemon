"""Zet op elke setpagina een korte alinea "getrokken?" tussen markers: direct onder de sectie
chase cards als die er is (sinds 19 dec 2026), anders boven de disclaimer.

Waarom (plan lezers naar MintArca, spoor C2, 8 december 2026): de setpagina's trekken
het meeste verkeer, maar die lezers hebben nog geen slab. Deze alinea brengt ze bij de
route kaart getrokken -> graden -> slab beschermen (/grading/goede-kaart-getrokken),
de rekenhulp en de bewaren-gidsen. Sets van de laatste drie jaar krijgen de getrokken-tekst,
oudere sets een tekst voor wie kaarten al in een slab koopt of heeft.

Pagina's met eigen getrokken-alinea of eigen MintArca-blok: geen MintArca-link in de alinea
(een blok per pagina). Aangekondigde sets worden overgeslagen.

Draaien vanuit de projectmap (opnieuw draaien is veilig):
  python tools/build-getrokken.py            schrijft
  python tools/build-getrokken.py --dry-run  laat alleen zien wat er verandert
"""
import json, os, re, sys, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DRY = '--dry-run' in sys.argv
START = '<!-- GETROKKEN:START (gegenereerd door tools/build-getrokken.py, niet met de hand aanpassen) -->'
END = '<!-- GETROKKEN:END -->'
GRENS = (datetime.date.today() - datetime.timedelta(days=3*365)).isoformat()

def guard(slug):
    return ('<a href="https://mintarca.com/nl/products/guard?utm_source=startmetpokemon&amp;utm_medium=gids&amp;utm_campaign=' + slug +
            '&amp;utm_content=getrokken" target="_blank" rel="sponsored noopener">hoes per slab</a> (van de makers van deze site)')

def tekst(naam, recent, slug, mag_link):
    hoes = guard(slug) if mag_link else '<a href="/bewaren/slab-protector">hoes per slab</a>'
    if recent:
        return (f'<p><strong>Een topkaart uit {naam} getrokken?</strong> Stop hem direct in een sleeve en een toploader. '
                f'Of graden loont, reken je uit met de <a href="/grading/grading-rekenhulp">grading-rekenhulp</a>; alle stappen van tafel tot slab staan in '
                f'<a href="/grading/goede-kaart-getrokken">een goede kaart getrokken, dit doe je nu</a>. Komt hij terug in een slab, dan houdt een {hoes} het plastic krasvrij.</p>')
    return (f'<p><strong>Kaarten uit {naam} in een slab?</strong> Van oudere sets wordt veel gegradeerd verkocht. Controleer bij een aankoop altijd het certificaatnummer bij de grader '
            f'en lees welke grader wat waard is in <a href="/grading/psa-vs-cgc-vs-bgs">PSA vs CGC vs BGS</a>. Slabs krassen makkelijk als ze tegen elkaar schuiven; '
            f'hoe je ze bewaart en vervoert staat in <a href="/bewaren/gegradeerde-kaarten-bewaren">gegradeerde kaarten bewaren</a>, en een {hoes} voorkomt krassen.</p>')

d = json.load(open(os.path.join(ROOT, 'sets/data/sets.json'), encoding='utf-8'))
n = 0
for serie in d['series']:
    for s in serie['sets']:
        page = s.get('page')
        if not page or s.get('status') == 'aangekondigd':
            continue
        f = os.path.join(ROOT, page.strip('/') + '.html')
        if not os.path.exists(f):
            continue
        html = open(f, encoding='utf-8').read()
        zonder = re.sub(r'[ ]*' + re.escape(START) + r'.*?' + re.escape(END) + r'\n\n?', '', html, flags=re.S)
        if 'kaarten getrokken?</strong>' in zonder or 'Een van deze kaarten getrokken' in zonder:
            continue
        mag_link = 'class="maker-block' not in zonder
        naam = s['name'].replace('\u2014', '-')  # zoals in de h1 (HS-Triumphant), geen em-dash op de site
        slug = page.strip('/').replace('sets/', '')
        blok = f'{START}\n    <div class="prose">\n      {tekst(naam, (s.get("releaseDate") or "") >= GRENS, slug, mag_link)}\n    </div>\n    {END}\n'
        # Sinds 19 dec 2026: direct onder de chase cards (daar lees je "getrokken?"), anders boven de disclaimer.
        m = re.search(r'id="chase-cards".*?\n(    <h2 )', zonder, flags=re.S)
        if m:
            nieuw = zonder[:m.start(1)] + '    ' + blok + '\n' + zonder[m.start(1):]
        else:
            anker = '    <aside class="disclaimer">'
            if zonder.count(anker) != 1:
                print('overgeslagen (geen disclaimer):', page); continue
            nieuw = zonder.replace(anker, '    ' + blok + '\n' + anker)
        if nieuw != html:
            n += 1
            if not DRY:
                open(f, 'w', encoding='utf-8').write(nieuw)
print(('zou wijzigen: ' if DRY else 'gewijzigd: ') + str(n) + ' setpagina\'s (grens recent: ' + GRENS + ')')
