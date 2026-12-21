#!/usr/bin/env python3
"""GeoBlog builder: Markdown posts -> static post pages, posts.json (read by the GeoBlog tab) and an Atom feed.

    python3 geoblog/_tools/build_geoblog.py                      # published posts from geoblog/_src into geoblog/
    python3 geoblog/_tools/build_geoblog.py --src DIR --out DIR --drafts   # local preview, drafts included

A post is one Markdown file; its file name is the URL (geoblog/<name>/). It starts with a short header:

    ---
    title: Beweis durch Code?
    date: 2026-12-01
    lang: de              (de or en: language of the post and of the page around it)
    lead: One to three sentences under the title, in the list and in link previews.
    draft: true           (drafts are only built with --drafts and never listed in the feed)
    pair: neocartography  (optional: the same post in the other language; set it in both files)
    ---

The body is Markdown: ## subheadings (they make the contents list), *italic*, **bold**, [links](url),
lists, > quotes, footnotes[^1]. A last heading "## Quellen {.sources}" (or "## Sources {.sources}") is set
small as the source list. Needs: pip install markdown
"""
import argparse, datetime as dt, html, json, math, os, re, sys
import markdown
from urllib.parse import quote
from markdown.extensions.toc import slugify


def slug_ascii(value, separator):
    # anchors without umlauts: Schönheit -> schoenheit
    for a, b in (('ä', 'ae'), ('ö', 'oe'), ('ü', 'ue'), ('Ä', 'Ae'), ('Ö', 'Oe'), ('Ü', 'Ue'), ('ß', 'ss')):
        value = value.replace(a, b)
    return slugify(value, separator)

TOOLS = os.path.dirname(os.path.abspath(__file__))
BLOG = os.path.dirname(TOOLS)                      # geoblog/
SITE = 'https://mlfischer.github.io'
WPM = 200                                          # reading speed for the reading time

MONTHS = {'de': ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'],
          'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']}
NAV = [('ueber', 'About', 'Über'), ('publikationen', 'Research', 'Forschung'), ('expertise', 'Expertise', 'Expertise'),
       ('geonews', 'GeoNews', 'GeoNews'), ('geoblog', 'GeoBlog', 'GeoBlog'), ('geolab', 'GeoLab', 'GeoLab'),
       ('klettergeologie', 'GeoCrimps', 'GeoCrimps')]
UI = {
    'de': dict(other='English version', skip='Zum Text', nav='Hauptnavigation', toc='Inhalt', reply='Gedanken dazu?', mail='Schreib mir',
               all='Alle Beiträge im GeoBlog', uni='Universität Potsdam', draft='Entwurf', locale='de_DE',
               minutes=lambda n: f'{n}\u00a0Min.\u00a0Lesezeit',
               colophon='Gesetzt in Inter. Farben gemessen an Ernst Haeckels Aquarell „Urwald am Blauen Fluß (Kelany-Ganga)“, Ceylon 1882.'),
    'en': dict(other='Deutsche Fassung', skip='Skip to text', nav='Main', toc='Contents', reply='Thoughts on this?', mail='Write to me',
               all='All posts in GeoBlog', uni='University of Potsdam', draft='Draft', locale='en_GB',
               minutes=lambda n: f'{n}\u00a0min read',
               colophon='Set in Inter. Colours measured from Ernst Haeckel’s watercolour “Urwald am Blauen Fluß (Kelany-Ganga)”, Ceylon 1882.'),
}


def read_post(path):
    raw = open(path, encoding='utf-8').read()
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)$', raw, re.S)
    if not m:
        sys.exit(f'{path}: missing header between --- lines')
    meta = {}
    for line in m.group(1).splitlines():
        if line.strip():
            k, _, v = line.partition(':')
            meta[k.strip()] = v.strip()
    for k in ('title', 'date', 'lang', 'lead'):
        if not meta.get(k):
            sys.exit(f'{path}: header needs "{k}:"')
    if meta['lang'] not in UI:
        sys.exit(f'{path}: lang must be de or en')
    dt.date.fromisoformat(meta['date'])                                   # fails loudly on a bad date
    meta['draft'] = meta.get('draft', 'false').lower() in ('true', 'yes', '1')
    meta['slug'] = os.path.splitext(os.path.basename(path))[0]
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', meta['slug']):
        sys.exit(f'{path}: file name must be lowercase words joined by hyphens')
    meta['body_md'] = m.group(2).strip() + '\n'
    return meta


def render(meta, template):
    md = markdown.Markdown(extensions=['extra', 'sane_lists', 'toc'],
                           extension_configs={'toc': {'slugify': slug_ascii, 'toc_depth': '2'}})
    body = md.convert(meta['body_md'])
    lang, ui = meta['lang'], UI[meta['lang']]
    other = 'en' if lang == 'de' else 'de'
    words = len(re.findall(r'\w+', re.sub(r'<[^>]+>', ' ', body)))
    minutes = max(1, math.ceil(words / WPM))
    d = dt.date.fromisoformat(meta['date'])
    human = f'{d.day}.\u00a0{MONTHS["de"][d.month - 1]}\u00a0{d.year}' if lang == 'de' else f'{d.day}\u00a0{MONTHS["en"][d.month - 1]}\u00a0{d.year}'
    toc = ''.join(f'<a href="#{t["id"]}">{t["name"]}</a>' for t in md.toc_tokens
                  if t['name'] not in ('Quellen', 'Sources', 'Anmerkungen', 'Notes'))
    cur = ' aria-current="page"'
    nav = ''.join(f'<a href="/#{k}"{cur if k == "geoblog" else ""}>{de if lang == "de" else en}</a>' for k, en, de in NAV)
    url = f'{SITE}/geoblog/{meta["slug"]}/'
    jsonld = json.dumps({'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': meta['title'],
                         'description': meta['lead'], 'datePublished': meta['date'], 'inLanguage': lang,
                         'mainEntityOfPage': url, 'url': url,
                         'author': {'@type': 'Person', 'name': 'Markus L. Fischer', 'url': SITE + '/'},
                         'isPartOf': {'@type': 'Blog', 'name': 'GeoBlog', 'url': SITE + '/#geoblog'}},
                        ensure_ascii=False).replace('</', '<\\/')
    esc = lambda s: html.escape(s, quote=True)
    # "Main – Sub": the subtitle gets its own line in the page head (the dash stays for readers and copy)
    main, _, sub = meta['title'].partition(' – ')
    title_html = f'{esc(main)}<span class="vh"> – </span><span class="title-sub">{esc(sub)}</span>' if sub else esc(main)
    rep = {
        'LANG': lang, 'TITLE': esc(meta['title']), 'TITLE_HTML': title_html, 'DESCRIPTION': esc(meta['lead']), 'URL': url, 'DATE': meta['date'],
        'DATE_HUMAN': human, 'MINUTES_HUMAN': ui['minutes'](minutes), 'LEAD': esc(meta['lead']), 'BODY': body, 'TOC': toc,
        'NAV': nav, 'JSONLD': jsonld, 'OG_LOCALE': ui['locale'], 'YEAR': str(d.year),
        'ROBOTS': '<meta name="robots" content="noindex">\n' if meta['draft'] else '',
        'DRAFT_TAG': f' <span class="draft">{ui["draft"]}</span>' if meta['draft'] else '',
        'MAIL_SUBJECT': quote(meta['title']),
        'HREFLANG': (f'<link rel="alternate" hreflang="{lang}" href="{url}">\n'
                     f'<link rel="alternate" hreflang="{other}" href="{SITE}/geoblog/{meta["pair"]}/">\n') if meta.get('pair') else '',
        'LANG_LINK': (f' <a class="other" href="/geoblog/{meta["pair"]}/" hreflang="{other}" lang="{other}">{ui["other"]} →</a>') if meta.get('pair') else '',
        'UI_SKIP': ui['skip'], 'UI_NAV': ui['nav'], 'UI_TOC': ui['toc'], 'UI_REPLY': ui['reply'], 'UI_MAIL': ui['mail'],
        'UI_ALL': ui['all'], 'UI_UNI': ui['uni'], 'UI_COLOPHON': ui['colophon'],
    }
    out = re.sub(r'\{\{([A-Z_]+)\}\}', lambda m: rep[m.group(1)], template)
    return out, minutes, body, stream_html(body, meta['slug'])


def stream_html(body, slug):
    """The post body as shown in the GeoBlog tab: h2 -> h3 (the post title is the h2 there), ids prefixed so
    they cannot clash with other posts or with the page's own sections."""
    def head(m):
        return f'<{m.group(1)}h{int(m.group(2)) + 1}'
    s = re.sub(r'<(/?)h([1-5])\b', head, body)
    s = re.sub(r'\sid="([^"]+)"', lambda m: f' id="gb-{slug}-{m.group(1)}"', s)
    s = re.sub(r'href="#([^"]+)"', lambda m: f'href="#gb-{slug}-{m.group(1)}"', s)
    return s


def atom(posts):
    now = max(p['date'] for p in posts) if posts else dt.date.today().isoformat()
    e = lambda s: html.escape(s, quote=False)
    entries = ''.join(f'''
  <entry>
    <title>{e(p["title"])}</title>
    <link href="{SITE}/geoblog/{p["slug"]}/"/>
    <id>{SITE}/geoblog/{p["slug"]}/</id>
    <published>{p["date"]}T00:00:00Z</published>
    <updated>{p["date"]}T00:00:00Z</updated>
    <summary>{e(p["lead"])}</summary>
    <content type="html">{e(p["body"])}</content>
  </entry>''' for p in posts)
    return f'''<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>GeoBlog · Markus L. Fischer</title>
  <subtitle>Short texts on science and technology, from a spatial perspective</subtitle>
  <link href="{SITE}/geoblog/feed.xml" rel="self"/>
  <link href="{SITE}/#geoblog"/>
  <id>{SITE}/geoblog/</id>
  <updated>{now}T00:00:00Z</updated>
  <author><name>Markus L. Fischer</name><uri>{SITE}/</uri></author>{entries}
</feed>
'''


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--src', default=os.path.join(BLOG, '_src'), help='folder with the .md posts')
    ap.add_argument('--out', default=BLOG, help='the geoblog/ folder to write into')
    ap.add_argument('--drafts', action='store_true', help='also build drafts (local preview only)')
    a = ap.parse_args()
    template = open(os.path.join(TOOLS, 'post.html'), encoding='utf-8').read()
    posts = []
    for name in sorted(os.listdir(a.src)):
        if not name.endswith('.md'):
            continue
        meta = read_post(os.path.join(a.src, name))
        if meta['draft'] and not a.drafts:
            print(f'skip draft {name}')
            continue
        page, minutes, body, stream = render(meta, template)
        os.makedirs(os.path.join(a.out, meta['slug']), exist_ok=True)
        open(os.path.join(a.out, meta['slug'], 'index.html'), 'w', encoding='utf-8').write(page)
        posts.append(dict(slug=meta['slug'], url=f'/geoblog/{meta["slug"]}/', date=meta['date'], lang=meta['lang'],
                          title=meta['title'], lead=meta['lead'], minutes=minutes, draft=meta['draft'],
                          pair=meta.get('pair', ''), html=stream, body=body))
        print(f'built geoblog/{meta["slug"]}/  {meta["date"]}  {minutes} min{"  (draft)" if meta["draft"] else ""}')
    posts.sort(key=lambda p: p['date'], reverse=True)
    listing = [{k: v for k, v in p.items() if k != 'body' and not (k == 'pair' and not v)} for p in posts]
    json.dump({'posts': listing}, open(os.path.join(a.out, 'posts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(a.out, 'feed.xml'), 'w', encoding='utf-8').write(atom([p for p in posts if not p['draft']]))
    print(f'{len(posts)} post(s) -> posts.json, feed.xml')


if __name__ == '__main__':
    main()
