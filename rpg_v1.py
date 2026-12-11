# Mini-RPG - Version 1
# Hauptmenü mit Hauptschleife und Beenden

# Startwerte vom Spieler
spieler = {"leben": 100, "gold": 20, "besiegt": 0, "schwert": False}

# Hauptschleife: läuft, solange der Spieler noch Leben hat
while spieler["leben"] > 0:
    print()
    print("=== MINI-RPG ===")
    print("Leben:", spieler["leben"], "| Gold:", spieler["gold"])
    print()
    print("1 = Kämpfen")
    print("2 = Shop")
    print("3 = Inventar")
    print("4 = Heiltrank benutzen")
    print("5 = Beenden")

    wahl = input("Deine Wahl: ")

    if wahl == "1":
        print("Kampf kommt noch.")
    elif wahl == "2":
        print("Shop kommt noch.")
    elif wahl == "3":
        print("Inventar kommt noch.")
    elif wahl == "4":
        print("Heiltrank kommt noch.")
    elif wahl == "5":
        print("Spiel beendet.")
        break
    else:
        print("Ungültige Eingabe, bitte 1 bis 5 eingeben.")