-- =====================================================
-- Eigener Datenbank-Benutzer für das Programm (optional)
-- Datei: 02_app_benutzer_mysql.sql
--
-- Das Programm soll nicht als "root" arbeiten. vm_app darf nur Daten
-- lesen und ändern, aber keine Tabellen anlegen oder löschen.
--
-- Vorher: 01_schema_mysql.sql ausführen.
-- Ausführen in MySQL Workbench: Datei öffnen -> Blitz-Symbol (Execute)
--
-- Danach in vertragsverwaltung_gui.py bei DB_CONFIG eintragen:
--     "user": "vm_app",  "password": "<das Passwort von unten>"
-- =====================================================

-- 1. Benutzer anlegen (nur Anmeldung vom eigenen Rechner aus)
--    Passwort bitte ändern: 'vm_app_passwort' durch ein eigenes ersetzen.
CREATE USER IF NOT EXISTS 'vm_app'@'localhost' IDENTIFIED BY 'vm_app_passwort';

-- 2. Nur Daten lesen/ändern, keine Tabellen anlegen/löschen
GRANT SELECT, INSERT, UPDATE, DELETE ON vertragsverwaltung.* TO 'vm_app'@'localhost';

-- 3. Kontrolle: zeigt die Rechte von vm_app
SHOW GRANTS FOR 'vm_app'@'localhost';
