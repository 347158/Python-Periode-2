menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}


def toon_menu():
    print("\n========== MENU ==========")

    for gerecht, gegevens in menu.items():
        prijs = gegevens[0]
        bereidingstijd = gegevens[1]

        print(f"{gerecht.capitalize():15} € {prijs:.2f} - {bereidingstijd} minuten")

    print("==========================\n")


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen? ").lower()

    if gerecht in menu:
        prijs = menu[gerecht][0]
        bereidingstijd = menu[gerecht][1]

        print(f"\nUw bestelling: {gerecht}")
        print(f"Prijs: € {prijs:.2f}")
        print(f"Bereidingstijd: {bereidingstijd} minuten")
        print("Uw gerecht wordt besteld!\n")
    else:
        print("\nSorry, dit gerecht staat niet op het menu.\n")


print("==============================")
print("Welkom bij ChatGPT's Restaurant!")
print("==============================")


while True:
    print("\n========== HOOFDMENU ==========")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")
    print("===============================")

    keuze = input("Wat wilt u doen? ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        print("\nBedankt voor uw bezoek!")
        print("Uw bestelling is afgerond. Tot ziens!")
        break

    else:
        print("\nOngeldige invoer. Kies 1, 2 of 3.")
