# GeoBlog: einen Beitrag veröffentlichen

1. Lege `geoblog/_src/<name>.md` an. Der Dateiname wird zur Adresse `mlfischer.github.io/geoblog/<name>/`:
   Kleinbuchstaben, Wörter mit Bindestrich, z. B. `kunst-des-weglassens`.
2. Oben in die Datei kommt der Kopf zwischen zwei `---`-Zeilen:
   `title`, `date` (JJJJ-MM-TT), `lang` (`de` oder `en`), `lead` (ein bis drei Sätze für Vorspann, Übersicht und
   Linkvorschau), `draft: false`. Gibt es den Beitrag in beiden Sprachen, nennt `pair:` jeweils den Namen der anderen Fassung.
3. Darunter der Text in Markdown: `## Zwischentitel`, `*kursiv*`, `**fett**`, `[Link](https://…)`, Listen, `> Zitat`.
   Quellen zuletzt unter `## Quellen {.sources}` (englisch `## Sources {.sources}`); sie werden klein gesetzt.
4. Bauen, im Repository-Ordner: `pip install markdown`, dann `python3 geoblog/_tools/build_geoblog.py`.
   Das schreibt `geoblog/<name>/index.html`, `geoblog/posts.json` (die Übersicht im Tab GeoBlog) und `geoblog/feed.xml`.
5. Ansehen (optional): `python3 -m http.server 8000`, dann http://localhost:8000/#geoblog im Browser öffnen.
6. Committen und pushen. Nach ein bis zwei Minuten steht der Beitrag oben im GeoBlog, mit eigener Seite und im Feed.

Das Repository ist öffentlich: Entwürfe nicht hier ablegen. Zum Ansehen eines Entwurfs:
`python3 geoblog/_tools/build_geoblog.py --src <ordner-mit-entwürfen> --out <vorschau-ordner>/geoblog --drafts`.
