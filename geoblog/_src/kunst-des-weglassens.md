---
title: Die Kunst des Weglassens
date: 2026-11-30
lang: de
pair: art-of-omission
lead: Ein Beweis, den eine Maschine prüft, muss nicht schön sein, um zu stimmen. Was heißt das für eine datengetriebene Geowissenschaft, deren Analysen bald niemand mehr ganz überblickt? Ein paar Gedanken zu Verifikation, Interpretation und der Kunst des Weglassens.
draft: false
---

## Wissen vor Verstehen

Am 20. November 2026 hat der Mathematiker Levent Alpöge einen Beweis der Riemannschen Vermutung veröffentlicht. Dieser wurde über sechs Wochen im Wechselspiel mit dem KI-System Claude entwickelt. Mich hat (offensichtlicherweise) daran weniger die Nachricht selbst beschäftigt als die Art, wie der Beweis geprüft wurde. Er liegt als rund 17 Millionen Zeilen Code in der Beweissprache Lean vor, in der ein Computer jeden einzelnen Schluss nachprüft. Schon am nächsten Tag erklärten die Teams hinter Lean und seiner Mathematikbibliothek Mathlib, sie hätten volles Vertrauen in die Korrektheit des Beweises.

Zum ersten Mal habe ich wirklich begriffen, was das bedeutet. Es gibt eine mathematische Sprache, deren logische Stringenz sich maschinell überprüfen lässt. Ein Beweis muss darin weder elegant noch schön sein, um zu stimmen. Dieser Beweis ist es ganz klar nicht, zumindest noch nicht: Kritiker fanden in Alpöges vierseitiger Zusammenfassung unsinnige Aussagen. Überzeugend ist vor allem die Formalisierung.

Der nächste Schritt gehört wieder uns Menschen: den Beweis zu verstehen, zu vereinfachen und vielleicht irgendwann schön zu machen. Trotzdem stehen alle Arbeiten, die die Vermutung als offene Frage behandelt haben, jetzt einer formal bewiesenen Aussage gegenüber. Wir wissen etwas, das wir (noch) nicht verstehen.

## Was beweist unser Code?

Welche Aufgabe haben wir in der Klimaforschung, wenn wir mit Daten und Code arbeiten? Beweisen wir mit Code? Gilt unser Code als geprüft, weil wir jeden einzelnen Schritt verstehen und dabei trotzdem Fehler und falsche Annahmen einbauen können? Oder weil er getestet ist und mit synthetischen Daten die erwarteten Ergebnisse liefert? Wenn ein Code aber genau das tut, was wir erwarten: Bestätigt er dann mehr als unsere eigene Erwartung?

Die Modellierung kennt für diese Frage zwei Begriffe. Verifikation prüft, ob wir die Gleichungen richtig lösen. Validierung fragt, ob wir die richtigen Gleichungen lösen. In der Mathematik lässt sich beides weitgehend absichern: Beim Riemann-Beweis wurde zum Beispiel extra geprüft, ob die formalisierte Aussage wirklich die gemeinte ist. Für Modelle natürlicher Systeme gibt es diese Gewissheit nicht. Naomi Oreskes und Kollegen haben schon 1994 argumentiert, dass sie sich nie endgültig verifizieren oder validieren, sondern nur bestätigen lassen, und auch das nur teilweise.

Es gibt sicher großartige, hochkomplexe Verfahren, die möglichst viele Klimadaten miteinander verschneiden und erklären, warum an einem bestimmten Ort dies oder jenes geschieht: warum wir etwa in den Sedimenten von Chew Bahir in Südäthiopien plötzlich mehr oder weniger Kalium finden, dort ein Maß dafür, wie trocken es war. Aber kaum jemand wird solche Verfahren nutzen, wenn ihre Komplexität zwar Antworten liefert, diese sich aber weder verdichten noch vermitteln lassen.

## Die Karte als Vorbild

Als Geograph denke ich hier an die Karte. Eine Karte im Maßstab 1:1 ist vollständig und deswegen nutzlos. Lewis Carroll und Jorge Luis Borges haben diese Idee literarisch durchgespielt. Eine gute Karte ist gut, weil sie weglässt.

Sie wählt aus, vereinfacht und verdichtet, bis ein Muster sichtbar wird. Etwas, das in der Fülle der Daten und in der Komplexität der Welt verborgen war. Die Kartographie nennt das Generalisierung – ein Handwerk mit eigenen Regeln, das bewusst Information opfert, um Erkenntnis zu gewinnen. Vielleicht brauchen komplexe Analysen genau das: eine gute Karte ihrer selbst.

## Schönheit als Werkzeug

In der Mathematik ist es oft die Schönheit eines Beweises, die ihn dem menschlichen Denken zugänglich macht. Im Schach ist es ähnlich: Es bleibt ein schöner Denksport, obwohl Computer uns längst überholt haben. So könnte es auch dem wissenschaftlichen Denken gehen. Einen echten Sinn für Ästhetik habe ich bisher in keiner KI gefunden, und ich halte ihn für eine der wesentlichen Bastionen menschlicher Fähigkeiten.

Beim Programmieren geht es mir genauso. Schöner Code besteht für mich aus wenigen, logisch aufgebauten Befehlen, die in sich schlüssig etwas hervorbringen, das vorher nicht sichtbar war. Komplexe Analysen auf die wesentlichen Schritte ihres Gedankengangs zu destillieren, könnte eine zentrale wissenschaftliche Aufgabe der Zukunft werden. Das dürfen Formeln sein oder einige Zeilen Code, die die Essenz einer Analyse und ihre Logik sichtbar machen.

Dahinter darf selbstverständlich eine geschlossene, umfangreich getestete und nur noch teilweise nachvollziehbare Analyse stehen. Das entbindet uns aber nicht davon, sie zu prüfen. Im Gegenteil: Ihre zentralen Befehle und Zusammenhänge herauszuarbeiten, sollte ein fester Teil künftiger Methodenarbeit werden.

## Was daraus folgt

Für die Lehre heißt das: Die Handschrift des Programmierens muss weiter gelernt werden. Die Pyramide wissenschaftlicher Erkenntnis braucht ein vollständiges Fundament aus Nullen und Einsen. Studierende sollten den Weg weiterhin selbst gehen, von binären Problemen über Syntax, Schleifen und Funktionen bis zu linearem und verschachteltem Code.

Wer Geowissenschaften betreibt, braucht dabei nach wie vor kein Detailwissen über funktionale oder objektorientierte Programmierung. Zu wissen, dass es diese Konzepte gibt, bleibt aber wichtig. Wichtiger wird, zu verstehen, wie sich die geschlossene Logik einer Analyse überprüfen lässt. Hier sollten wir Geowissenschaftler uns bei Informatik und Mathematik stets Methoden heranholen, statt darauf zu vertrauen, dass das Audit eines KI-Agenten schon bestmöglich funktioniert.

Wir sollten den Umgang mit synthetischen, vereinfachten Experimenten und systematischen Code-Kontrollen ausbauen und verallgemeinern. Und wir sollten die Chance nutzen, uns eine eigene wissenschaftliche Nische zu schaffen: Verifikation, Interpretation und Destillation komplexer Analysen. Vielleicht ist das die Neokartographie unserer Zeit: nicht alles zeigen, sondern das Richtige.

## Quellen {.sources}

- [Quanta Magazine: Update zu Alpöges Beweis der Riemannschen Vermutung](https://www.quantamagazine.org/update/169054/)
- [Lean FRO und Mathlib Initiative: Lean verification of the Riemann Hypothesis (21. November 2026)](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/)
- [Science News: Math’s holy grail, the Riemann hypothesis, appears solved with AI’s help](https://www.sciencenews.org/article/riemann-hypothesis-solved-math-ai)
- Oreskes, N., Shrader-Frechette, K. und Belitz, K. (1994): Verification, Validation, and Confirmation of Numerical Models in the Earth Sciences. *Science* 263, 641–646. [doi:10.1126/science.263.5147.641](https://doi.org/10.1126/science.263.5147.641)
