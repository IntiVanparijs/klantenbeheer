# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 16:20:44 2026

@author: Gebruiker
"""

import sqlite3
import settings
from domain.klant import Klant


def voeg_klant_toe(naam, email):
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO klanten (naam, email) VALUES (?, ?)", (naam, email))
    conn.commit()
    conn.close()


def geef_klanten():
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("SELECT id, naam, email FROM klanten")
    rows = cursor.fetchall()
    conn.close()

    klanten = []
    for row in rows:
        klanten.append(Klant(row[0], row[1], row[2]))
    return klanten

def zoek_klant(klant_id):
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("SELECT id, naam, email FROM klanten WHERE id = ?", (klant_id,))
    row = cursor.fetchone()
    conn.close()

    if row is None:
        return None
    return Klant(row[0], row[1], row[2])


def wijzig_email(klant_id, email):
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("UPDATE klanten SET email = ? WHERE id = ?", (email, klant_id))
    conn.commit()
    conn.close()