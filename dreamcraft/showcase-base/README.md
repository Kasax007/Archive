# Schaubasis „Dream Citadel“ – Bauwerkzeug und Entwürfe

Die große Schaubasis für den Community-Server wird als Code gebaut: Python setzt die Blöcke in ein Volumen mit
**lokalen** Koordinaten (0/0 = Mitte des Grundstücks), ein eigener Raytracer (`render.cpp`) zeichnet Bilder mit den
Texturen und Modellen des Packs. Lage, Gelände und Seed stehen bewusst **nicht** hier (öffentliches Repo).

| Datei | Zweck |
| --- | --- |
| `design/kit.py` | Volumen, Blockzustände, Rauschen, Malen, Verbindungen (Zäune, Mauern, Treppen), Bilder |
| `design/land.py`, `arch.py`, `props.py`, `house.py`, `sculpt.py` | Inseln, Bäume, Wege / Dächer, Türme, Brücken / Gartenmöbel / Häuser / Figuren |
| `design/d_*.py` | die einzelnen Themeninseln, jede für sich ausführbar (zeichnet zwei Bilder) |
| `helper/` | kleine Mod nur für den Testserver: Volumen speichern, laden, Haltbarkeit prüfen |
