aanmeldingen = set()
playlist = []
status = {}


def toon_menu():
    print("\n===== SCHOOLFEEST =====")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg muziek toe aan playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")


def registreer_aanmeldingen():
    namen = input("Voer namen in (gescheiden door komma's): ")
    namen_lijst = namen.split(",")

    for naam in namen_lijst:
        naam = naam.strip()

        if naam == "":
            continue

        if naam in aanmeldingen:
            print(naam, "is al aangemeld.")
        else:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(naam, "is aangemeld!")



def bekijk_aanmeldingen():
    if len(aanmeldingen) == 0:
        print("Er zijn nog geen aanmeldingen.")
    else:
        print("\nAangemelde personen:")

        for naam in sorted(aanmeldingen):
            print(naam)



def voeg_muziek_toe():
    titel = input("Voer de titel van het nummer in: ")
    artiest = input("Voer de naam van de artiest in: ")

    nummer = (artiest, titel)
    playlist.append(nummer)

    print("Het nummer is toegevoegd aan de playlist!")



def bekijk_playlist():
    if len(playlist) == 0:
        print("De playlist is nog leeg.")
    else:
        print("\n===== PLAYLIST =====")

        for nummer in playlist:
            artiest, titel = nummer
            print(titel, "-", artiest)



def verwerk_betaling():
    naam = input("Voor wie is er betaald? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (True, aanwezig)
        print("Betaling voor", naam, "is verwerkt.")
    else:
        print(naam, "is niet aangemeld.")



def verwerk_aanwezigheid():
    naam = input("Wie is aangekomen op het feest? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (betaald, True)
        print(naam, "is nu aanwezig.")
    else:
        print(naam, "is niet aangemeld.")



def bekijk_status():
    naam = input("Van welke persoon wil je de status zien? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]

        print("\nStatus van", naam)
        print("Aangemeld: Ja")

        if betaald:
            print("Betaald: Ja")
        else:
            print("Betaald: Nee")

        if aanwezig:
            print("Aanwezig: Ja")
        else:
            print("Aanwezig: Nee")

    else:
        print(naam, "is niet aangemeld.")



def einde_programma():
    print("Het programma wordt afgesloten. Tot ziens!")



while True:
    toon_menu()

    keuze = input("Kies je optie (1-8): ")

    match keuze:
        case "1":
            registreer_aanmeldingen()

        case "2":
            bekijk_aanmeldingen()

        case "3":
            voeg_muziek_toe()

        case "4":
            bekijk_playlist()

        case "5":
            verwerk_betaling()

        case "6":
            verwerk_aanwezigheid()

        case "7":
            bekijk_status()

        case "8":
            einde_programma()
            break

        case _:
            print("Ongeldige keuze. Probeer opnieuw.")
