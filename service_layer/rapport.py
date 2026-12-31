# -*- coding: utf-8 -*-
"""
Created on Thu Dec 31 01:08:51 2026

@author: Gebruiker
"""

import csv
import settings
from data_layer.klant_repository import zoek_klant
from data_layer.project_repository import geef_projecten


def maak_rapport():
    with open(settings.RAPPORT_PAD, 'w', newline='') as f:
        csv_writer = csv.writer(f, delimiter=';')
        csv_writer.writerow(['klant', 'email', 'project', 'status'])

        for project in geef_projecten():
            klant = zoek_klant(project.klant_id)
            csv_writer.writerow([klant.naam, klant.email, project.titel, project.status])