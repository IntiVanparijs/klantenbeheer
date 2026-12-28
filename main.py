# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 15:09:55 2026

@author: Gebruiker
"""

from data_layer.database import maak_tabellen


def main():
    maak_tabellen()
    print("De database is klaar.")


if __name__ == "__main__":
    main()