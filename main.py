import csv
from datetime import datetime

def vraag_input():
    naam = input("Naam medewerker: ")
    
    while True:
        datum = input("Datum (YYYY-MM-DD): ")
        try:
            datetime.strptime(datum, "%Y-%m-%d")
            break
        except ValueError:
            print("Ongeldige datum, probeer opnieuw.")

    while True:
        try:
            uren = float(input("Aantal uren gewerkt: "))
            break
        except ValueError:
            print("Voer een geldig getal in.")

    project = input("Project: ")
    beschrijving = input("Beschrijving: ")

    return [naam, datum, uren, project, beschrijving]


def schrijf_csv(data):
    bestand = "urenregistratie.csv"

    try:
        with open(bestand, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Naam", "Datum", "Uren", "Project", "Beschrijving"])
    except FileExistsError:
        pass

    with open(bestand, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(data)


def main():
    print("=== Urenregistratie Systeem ===")
    
    data = vraag_input()
    schrijf_csv(data)

    print("Gegevens opgeslagen in CSV!")


if __name__ == "__main__":
    main()