# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 15:09:55 2026

@author: Gebruiker
"""

from data_layer.database import maak_tabellen
from data_layer.klant_repository import voeg_klant_toe, geef_klanten


def main():
    maak_tabellen()
    voeg_klant_toe("Bakkerij Test", "info@bakkerijtest.be")
    voeg_klant_toe("Kapsalon Voorbeeld", "info@kapsalonvoorbeeld.be")

    for klant in geef_klanten():
        print(klant)


if __name__ == "__main__":
    main()