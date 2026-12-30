# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 15:09:55 2026

@author: Gebruiker
"""

from data_layer.database import maak_tabellen
from ui_layer.cli import start


def main():
    maak_tabellen()
    start()


if __name__ == "__main__":
    main()