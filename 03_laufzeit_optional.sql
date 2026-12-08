-- =====================================================
-- Laufzeit wird für unbefristete Verträge freiwillig
-- Datei: 03_laufzeit_optional.sql
--
-- Ausgangslage: vertrag.id_laufzeit war NOT NULL. Ein Vertrag ohne
-- Laufzeit wurde von der Datenbank abgelehnt, egal was das Formular tat.
--
-- Ein unbefristeter Vertrag hat kein Enddatum und damit auch keine
-- feste Laufzeit. NULL heißt in SQL "nicht anwendbar" und ist hier
-- der richtige Wert. Ein Platzhalter-Eintrag "unbefristet" in der
-- Tabelle laufzeit wäre eine Hilfskonstruktion und würde dasselbe
-- aussagen wie das leere Enddatum.
--
-- Damit daraus keine Nachlässigkeit wird, sichert eine Prüfregel die
-- Geschäftsregel in der Datenbank ab: Wer ein Enddatum hat, braucht
-- weiterhin eine Laufzeit.
--
-- Ausführen in pgAdmin:
--   Rechtsklick auf die Datenbank "vertragsverwaltung" -> Query Tool -> F5
-- Mehrfaches Ausführen ist unschädlich.
-- =====================================================


-- 1. Laufzeit darf fehlen
ALTER TABLE vertrag ALTER COLUMN id_laufzeit DROP NOT NULL;


-- 2. Befristete Verträge brauchen weiterhin eine Laufzeit
ALTER TABLE vertrag DROP CONSTRAINT IF EXISTS chk_vertrag_laufzeit;

ALTER TABLE vertrag ADD CONSTRAINT chk_vertrag_laufzeit
    CHECK (end_datum IS NULL OR id_laufzeit IS NOT NULL);


-- =====================================================
-- 3. Kontrolle
-- =====================================================

-- Muss "YES" liefern:
SELECT column_name, is_nullable
FROM   information_schema.columns
WHERE  table_name = 'vertrag'
  AND  column_name = 'id_laufzeit';

-- Muss die Prüfregel chk_vertrag_laufzeit auflisten:
SELECT con.conname, pg_get_constraintdef(con.oid) AS regel
FROM   pg_constraint con
JOIN   pg_class rel ON rel.oid = con.conrelid
WHERE  rel.relname = 'vertrag'
  AND  con.conname = 'chk_vertrag_laufzeit';
