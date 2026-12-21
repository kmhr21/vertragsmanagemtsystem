# Vertragsmanagementsystem

Python + MySQL. Oberfläche mit CustomTkinter.

## Einrichtung (MySQL Workbench)
1. MySQL Server 8 und MySQL Workbench installieren (MySQL Installer für Windows).
2. In MySQL Workbench die Verbindung **Local instance MySQL** öffnen.
3. **File → Open SQL Script…** → `01_schema_mysql.sql` → Blitz-Symbol (Execute).
   Legt die Datenbank `vertragsverwaltung` mit allen Tabellen an.
4. Optional: `02_app_benutzer_mysql.sql` ausführen (eigener Benutzer `vm_app` mit weniger Rechten).
5. Python-Pakete installieren:
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
6. Datenbank-Zugangsdaten prüfen: oben in `vertragsverwaltung_gui.py` (`DB_CONFIG`).

## Daten aus PostgreSQL übernehmen (einmalig)
Nach Schritt 3, solange PostgreSQL noch läuft:
```
python umzug_postgres_nach_mysql.py
```
Kopiert alle Daten mit denselben IDs. Bricht ab, wenn in MySQL schon Daten stehen.

## Starten
| Datei | Zweck |
|---|---|
| `vertraege_uebersicht.py` | **Hauptprogramm für Endbenutzer:** Übersicht, Filter, Verträge anlegen und bearbeiten |
| `vertrag_erfassen.py` | nur das Formular „Neuen Vertrag erfassen“ |
| `vertragsverwaltung_gui.py` | Verwaltung: Rollen, Benutzer, Abteilungen; enthält auch die Datenbankschicht |

Alle drei Dateien müssen im selben Ordner liegen.

## PostgreSQL (frühere Version)
Das Programm läuft weiterhin auch mit PostgreSQL: in `vertragsverwaltung_gui.py`
`DB_TYPE = "postgres"` setzen und die Dateien `01_schema_postgres.sql`,
`03_laufzeit_optional.sql` und `02_app_benutzer_postgres.sql` in pgAdmin verwenden.
