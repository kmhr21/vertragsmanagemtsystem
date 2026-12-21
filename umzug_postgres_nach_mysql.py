"""
Umzug der Daten von PostgreSQL nach MySQL (einmalig ausführen)

Kopiert alle Zeilen aller Tabellen aus der PostgreSQL-Datenbank in die
MySQL-Datenbank. Die IDs bleiben gleich, damit alle Fremdschlüssel
(z. B. vertrag.id_vertragspartner) weiter stimmen.

Voraussetzungen:
    1. In MySQL Workbench 01_schema_mysql.sql ausgeführt (leere Tabellen).
    2. PostgreSQL läuft noch und enthält die alten Daten.
    3. pip install mysql-connector-python "psycopg[binary]"
    4. Zugangsdaten unten (POSTGRES_CONFIG) und in vertragsverwaltung_gui.py
       (DB_CONFIG, jetzt für MySQL) stimmen.

Ausführen:
    python umzug_postgres_nach_mysql.py

Sicherheit:
    * Bricht ab, wenn in MySQL schon Daten stehen (keine doppelten Zeilen).
    * Alles läuft in EINER Transaktion: Bei einem Fehler wird in MySQL
      nichts übernommen.
    * PostgreSQL wird nur gelesen, dort ändert sich nichts.
"""

import sys

import mysql.connector
import psycopg

from vertragsverwaltung_gui import DB_CONFIG as MYSQL_CONFIG


# Zugangsdaten der ALTEN PostgreSQL-Datenbank (wie bisher in pgAdmin)
POSTGRES_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "user": "postgres",
    "password": "root",
    "database": "vertragsverwaltung",
}

# Reihenfolge wichtig: zuerst Tabellen, auf die andere verweisen
TABELLEN = [
    ("rolle", "id_rolle"),
    ("abteilung", "id_abteilung"),
    ("vertragsart", "id_vertragsart"),
    ("laufzeit", "id_laufzeit"),
    ("vertragspartner", "id_vertragspartner"),
    ("benutzer", "id_benutzer"),
    ("ansprechpartner", "id_ansprechpartner"),
    ("vertrag", "id_vertrag"),
    ("dokument", "id_dokument"),
]


def main():
    print("Verbinde mit PostgreSQL ...")
    quelle = psycopg.connect(host=POSTGRES_CONFIG["host"], port=POSTGRES_CONFIG["port"],
                             user=POSTGRES_CONFIG["user"], password=POSTGRES_CONFIG["password"],
                             dbname=POSTGRES_CONFIG["database"])
    print("Verbinde mit MySQL ...")
    ziel = mysql.connector.connect(host=MYSQL_CONFIG["host"], port=MYSQL_CONFIG["port"],
                                   user=MYSQL_CONFIG["user"], password=MYSQL_CONFIG["password"],
                                   database=MYSQL_CONFIG["database"],
                                   charset="utf8mb4", collation="utf8mb4_unicode_ci",
                                   autocommit=False)
    q = quelle.cursor()
    z = ziel.cursor()

    # 1. In MySQL dürfen noch keine Daten stehen
    for tabelle, _ in TABELLEN:
        z.execute(f"SELECT COUNT(*) FROM {tabelle}")
        if z.fetchone()[0]:
            print(f"\nAbbruch: In MySQL enthält die Tabelle '{tabelle}' schon Daten.")
            print("Der Umzug ist nur in eine leere Datenbank gedacht. Es wurde nichts geändert.")
            sys.exit(1)

    # 2. Alles kopieren, in einer Transaktion
    try:
        for tabelle, schluessel in TABELLEN:
            q.execute(f"SELECT * FROM {tabelle} ORDER BY {schluessel}")
            spalten = [b[0] for b in q.description]
            zeilen = q.fetchall()
            if zeilen:
                sql = (f"INSERT INTO {tabelle} ({', '.join(spalten)}) "
                       f"VALUES ({', '.join(['%s'] * len(spalten))})")
                z.executemany(sql, zeilen)
            print(f"  {tabelle:<16} {len(zeilen):>4} Zeilen übernommen")
        ziel.commit()
    except Exception as fehler:
        ziel.rollback()
        print(f"\nFehler: {fehler}")
        print("In MySQL wurde nichts übernommen (Rollback).")
        sys.exit(1)
    finally:
        quelle.close()

    # 3. Kontrolle: gleiche Anzahl Zeilen auf beiden Seiten
    quelle = psycopg.connect(host=POSTGRES_CONFIG["host"], port=POSTGRES_CONFIG["port"],
                             user=POSTGRES_CONFIG["user"], password=POSTGRES_CONFIG["password"],
                             dbname=POSTGRES_CONFIG["database"])
    q = quelle.cursor()
    alles_gleich = True
    for tabelle, _ in TABELLEN:
        q.execute(f"SELECT COUNT(*) FROM {tabelle}")
        z.execute(f"SELECT COUNT(*) FROM {tabelle}")
        a, b = q.fetchone()[0], z.fetchone()[0]
        if a != b:
            alles_gleich = False
            print(f"  Achtung: {tabelle}: PostgreSQL {a}, MySQL {b}")
    quelle.close()
    ziel.close()
    print("\nFertig. Alle Daten sind in MySQL." if alles_gleich
          else "\nFertig, aber die Anzahl stimmt nicht überall (siehe oben).")


if __name__ == "__main__":
    main()
