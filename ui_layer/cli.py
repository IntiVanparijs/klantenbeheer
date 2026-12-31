# -*- coding: utf-8 -*-
"""
Created on Wed Dec 30 14:43:56 2026

@author: Gebruiker
"""

from data_layer.klant_repository import voeg_klant_toe, geef_klanten, zoek_klant, wijzig_email
from data_layer.project_repository import voeg_project_toe, geef_projecten, wijzig_status
from service_layer.rapport import maak_rapport


def vraag_getal(vraag):
    while True:
        try:
            return int(input(vraag))
        except ValueError:
            print("Geef een getal in.")


def toon_klanten():
    for klant in geef_klanten():
        print(f"{klant.id}. {klant.naam} ({klant.email})")


def nieuwe_klant():
    naam = input("Naam: ")
    email = input("Email: ")
    voeg_klant_toe(naam, email)
    print("Klant toegevoegd.")


def email_aanpassen():
    klant_id = vraag_getal("Id van de klant: ")
    if zoek_klant(klant_id) is None:
        print("Klant niet gevonden.")
    else:
        email = input("Nieuwe email: ")
        wijzig_email(klant_id, email)
        print("Email gewijzigd.")


def toon_projecten():
    for project in geef_projecten():
        klant = zoek_klant(project.klant_id)
        print(f"{project.id}. {project.titel} voor {klant.naam}: {project.status}")


def nieuw_project():
    klant_id = vraag_getal("Id van de klant: ")
    if zoek_klant(klant_id) is None:
        print("Klant niet gevonden.")
    else:
        titel = input("Titel: ")
        status = input("Status: ")
        voeg_project_toe(klant_id, titel, status)
        print("Project toegevoegd.")


def status_aanpassen():
    project_id = vraag_getal("Id van het project: ")
    status = input("Nieuwe status: ")
    wijzig_status(project_id, status)
    print("Status gewijzigd.")


def rapport_maken():
    maak_rapport()
    print("Rapport gemaakt.")


def toon_menu():
    print()
    print("1. Klanten tonen")
    print("2. Klant toevoegen")
    print("3. Email van klant wijzigen")
    print("4. Projecten tonen")
    print("5. Project toevoegen")
    print("6. Status van project wijzigen")
    print("7. Rapport maken (csv)")
    print("0. Stoppen")


def start():
    while True:
        toon_menu()
        keuze = input("Je keuze: ")

        if keuze == "1":
            toon_klanten()
        elif keuze == "2":
            nieuwe_klant()
        elif keuze == "3":
            email_aanpassen()
        elif keuze == "4":
            toon_projecten()
        elif keuze == "5":
            nieuw_project()
        elif keuze == "6":
            status_aanpassen()
        elif keuze == "7":
            rapport_maken()
        elif keuze == "0":
            print("Tot ziens!")
            break
        else:
            print("Ongeldige keuze.")