# Energy News Tracker – neue Energieanbieter in Deutschland

Nachrichten und Feedback-Dashboard für neue Energieanbieter in Deutschland (Octopus Energy, 1KOMMA5°, Enpal, Tibber, The Mobility House):

- Top 5 Themen im deutschen Energiemarkt der Woche, mit weiteren Quellen und Kommunikationsvorschlägen
- Das gewählte Unternehmen in den Medien, mit Zusammenfassung und Stimmung (+/−)
- Kundenfeedback: Bewertungen auf Trustpilot, Check24, Verivox und Google Maps mit Verlauf
- Social Media: Themen und Stimmung auf LinkedIn und Facebook

`index.html` lädt die Daten aus `data.json`. Die Rohdaten liegen als Excel in `exports/`.

Lokal ansehen: `index.html` einfach per Doppelklick öffnen. Die Daten kommen dann aus `data.js`, einer Kopie von `data.json`. Wer `data.json` ändert, erzeugt `data.js` neu mit `python scripts/build_datajs.py`.

## Wöchentliche E-Mail

`python scripts/build_email.py` baut aus `data.json` die Datei `email.html`: das Dashboard als E-Mail (nur Tabellen und Inline-Styles, ohne Klick lesbar). Eine geplante Aufgabe in Claude aktualisiert die Daten jeden Montag früh (Eastern Time) und verschickt diese E-Mail.

## Unternehmensauswahl

Oben im Dashboard wählt man das Unternehmen: Octopus Energy Deutschland, 1KOMMA5°, Enpal, Tibber oder The Mobility House. Mit dem Unternehmen wechseln die Kommunikationsvorschläge zu den Marktthemen, die Medienanalyse und das Kundenfeedback. Ein Link wie `index.html#enpal` öffnet direkt die Enpal-Ansicht.

In `data.json` liegen die Octopus-Daten wie bisher unter `octopus`, `reviews` und `social`; weitere Unternehmen stehen unter `companies.<id>` (`news`, `reviews`, `headline`, `lede`), ihre Kommunikationsvorschläge unter `market[].commsBy.<id>`. Ein neues Unternehmen braucht nur einen Eintrag in `companies` und je Marktthema einen in `commsBy`. Social Media gibt es bisher nur für Octopus.

## Sicherheit und Datenschutz

- Keine externen Skripte, Schriften oder Tracker: Die Schrift Manrope liegt in `fonts/` (SIL Open Font License 1.1).
- Content-Security-Policy und `no-referrer` im `<head>` von `index.html`.
- Alle Daten aus `data.json` werden vor der Anzeige bereinigt (Links nur http/https, Zahlenfelder als Zahl, Texte HTML-escaped).
- Social-Media-Autor:innen sind anonymisiert; es werden keine Zugangsdaten oder Schlüssel im Repository gespeichert.
