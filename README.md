# Vertragsmanagementsystem

## Einrichtung
1. In pgAdmin die Datenbank `vertragsverwaltung` anlegen.
2. `01_schema_postgres.sql` darin ausführen (legt alle Tabellen an).
3. `03_laufzeit_optional.sql` ausführen (unbefristete Verträge brauchen keine Laufzeit).
4. Optional: `02_app_benutzer_postgres.sql` ausführen (eigener Benutzer `vm_app` mit weniger Rechten).
5. Python-Pakete installieren:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
6. Datenbank-Zugangsdaten prüfen: oben in `vertragsverwaltung_gui.py` (`DB_CONFIG`).

## Starten
| Datei | Zweck |
|---|---|
| `vertraege_uebersicht.py` | **Hauptprogramm für Endbenutzer:** Übersicht, Filter, Verträge anlegen und bearbeiten |
| `vertrag_erfassen.py` | nur das Formular „Neuen Vertrag erfassen“ |
| `vertragsverwaltung_gui.py` | Verwaltung: Rollen, Benutzer, Abteilungen; enthält auch die Datenbankschicht |

Alle drei Dateien müssen im selben Ordner liegen.
