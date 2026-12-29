# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 15:09:55 2026

@author: Gebruiker
"""

from data_layer.database import maak_tabellen
from data_layer.project_repository import voeg_project_toe, geef_projecten, wijzig_status


def main():
    maak_tabellen()
    voeg_project_toe(1, "Nieuwe website", "bezig")
    print(geef_projecten())
    wijzig_status(1, "klaar")
    print(geef_projecten())


if __name__ == "__main__":
    main()