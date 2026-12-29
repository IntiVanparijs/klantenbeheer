# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 15:09:55 2026

@author: Gebruiker
"""

from data_layer.database import maak_tabellen
from data_layer.klant_repository import zoek_klant, wijzig_email


def main():
    maak_tabellen()
    print(zoek_klant(1))
    wijzig_email(1, "nieuw@bakkerijtest.be")
    print(zoek_klant(1))
    print(zoek_klant(99))


if __name__ == "__main__":
    main()