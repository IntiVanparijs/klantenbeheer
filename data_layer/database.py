# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 16:04:01 2026

@author: Gebruiker
"""

import sqlite3
import settings


def maak_tabellen():
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS klanten (
            id INTEGER PRIMARY KEY,
            naam TEXT,
            email TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projecten (
            id INTEGER PRIMARY KEY,
            klant_id INTEGER,
            titel TEXT,
            status TEXT,
            FOREIGN KEY (klant_id) REFERENCES klanten(id)
        )
    """)

    conn.commit()
    conn.close()