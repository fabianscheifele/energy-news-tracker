# Energy News Tracker – Octopus Energy Deutschland

Nachrichten und Feedback-Dashboard für neue Energieanbieter in Deutschland (Octopus Energy, 1KOMMA5°, Enpal, Tibber):

- Top 5 Themen im deutschen Energiemarkt der Woche, mit weiteren Quellen und Kommunikationsvorschlägen
- Das gewählte Unternehmen in den Medien, mit Zusammenfassung und Stimmung (+/−)
- Kundenfeedback: Bewertungen auf Trustpilot, Check24, Verivox und Google Maps mit Verlauf
- Social Media: Themen und Stimmung auf LinkedIn und Facebook

`index.html` lädt die Daten aus `data.json`. Die Rohdaten liegen als Excel in `exports/`.

Lokal ansehen: `index.html` einfach per Doppelklick öffnen. Die Daten kommen dann aus `data.js`, einer Kopie von `data.json`. Wer `data.json` ändert, erzeugt `data.js` neu mit `python scripts/build_datajs.py`.

## Wöchentliche E-Mail

`python scripts/build_email.py` baut aus `data.json` die Datei `email.html`: das Dashboard als E-Mail (nur Tabellen und Inline-Styles, ohne Klick lesbar). Eine geplante Aufgabe in Claude aktualisiert die Daten jeden Montag früh (Eastern Time) und verschickt diese E-Mail.
