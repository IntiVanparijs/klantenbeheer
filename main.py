# -*- coding: utf-8 -*-
"""
Created on Mon Dec 28 15:09:55 2026

@author: Gebruiker
"""

from domain.klant import Klant
from domain.project import Project


def main():
    klant = Klant(1, "Bakkerij Test", "info@bakkerijtest.be")
    project = Project(1, 1, "Nieuwe website", "bezig")
    print(klant)
    print(project)


if __name__ == "__main__":
    main()