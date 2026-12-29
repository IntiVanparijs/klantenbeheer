# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 18:43:44 2026

@author: Gebruiker
"""

import sqlite3
import settings
from domain.project import Project


def voeg_project_toe(klant_id, titel, status):
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO projecten (klant_id, titel, status) VALUES (?, ?, ?)", (klant_id, titel, status))
    conn.commit()
    conn.close()


def geef_projecten():
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("SELECT id, klant_id, titel, status FROM projecten")
    rows = cursor.fetchall()
    conn.close()

    projecten = []
    for row in rows:
        projecten.append(Project(row[0], row[1], row[2], row[3]))
    return projecten


def wijzig_status(project_id, status):
    conn = sqlite3.connect(settings.DB_PAD)
    cursor = conn.cursor()
    cursor.execute("UPDATE projecten SET status = ? WHERE id = ?", (status, project_id))
    conn.commit()
    conn.close()