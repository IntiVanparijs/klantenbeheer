\# Klantenbeheer



Met dit programma hou ik mijn klanten en hun websiteprojecten bij. Het werkt in de terminal en de gegevens zitten in een SQLite-database.



Je kan klanten en projecten toevoegen en bekijken, het emailadres van een klant of de status van een project aanpassen, en een csv-rapport maken van alle projecten.



\## Installeren



```

git clone https://github.com/IntiVanparijs/klantenbeheer.git

cd klantenbeheer

python -m venv .venv

.venv\\Scripts\\activate

pip install -r requirements.txt

```



requirements.txt is leeg omdat ik geen extra packages gebruik.



\## Instellingen



Maak een kopie van `settings\_voorbeeld.py` en noem die `settings.py`. Daarin staat:



```python

DB\_PAD = "klanten.db"

RAPPORT\_PAD = "rapport.csv"

```



`DB\_PAD` is de plaats van de database, `RAPPORT\_PAD` is waar het rapport komt.



\## Database



Zet `klanten.db` in dezelfde map als `main.py`. Als er geen database is, maakt het programma zelf een lege aan.



Er zijn twee tabellen: `klanten` en `projecten`. Elk project hoort bij een klant.



\## Starten



```

python main.py

```

