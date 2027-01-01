# Author: Dylan Lomban
import os
import sys

print(os.path.abspath(__file__))
print("================ Fragrance Store ====================")
print("\nWelcome to our Man Fragrance store!")
print("COUTION!! ONLY CAN CHOOSE 1 ANSWERS! \n AND MUST TYPE THE RIGHT WORD \nFollow each character at choosen")

print("If you want to continue your shopping, please type (yes/no):")

while True:
    continue_shopping = input("\nDo you want to continue shopping? : ").strip().lower()

    if continue_shopping == "no":
        print("\nThank you for your visit in our store, we hope you will come back again!")
        sys.exit()

    elif continue_shopping == "yes":
        print("\nWe will help you to choose the right fragrance for you.")
        print("Please choose your type of fragrance:")
        print("\n1. Daytime Perfume")
        print("2. Nighttime Perfume")

        while True:
            choose = input("\nChoose your type of fragrance (name or number): ").strip().title()

            if choose == "Daytime Perfume" or choose == "1":
                while True:
                    print("\nPlease choose your type of notes:")
                    print("1. Citrus Notes\n2. Aquatic Notes\n3. Fruity Notes")
                    notes = input("\nChoose your own notes (name or number): ").strip().title()

                    if notes == "Citrus Notes" or notes == "1":
                        print("\nYour fragrance options:")
                        print("1. Dior Sauvage (Rp. 1,500,000)")
                        print("2. Chanel Bleu De Chanel (Rp. 2,000,000)")
                        print("3. Versace Dylan Blue (Rp. 1,800,000)")
                        while True:
                            fragrance = input("\nChoose your fragrance (NAME ONLY!): ").strip().title()
                            if fragrance == "Dior Sauvage":
                                fragrance_name = "Dior Sauvage"
                                price = 1500000
                                break
                            elif fragrance == "Chanel Bleu De Chanel":
                                fragrance_name = "Chanel Bleu De Chanel"
                                price = 2000000
                                break
                            elif fragrance == "Versace Dylan Blue":
                                fragrance_name = "Versace Dylan Blue"
                                price = 1800000
                                break
                            else:
                                print("\nInvalid choice, please correct your choice.")
                                continue
                        break

                    elif notes == "Aquatic Notes" or notes == "2":
                        print("\nYour fragrance options:")
                        print("1. Giorgio Armani Acqua Di Gio (Rp. 1,600,000)")
                        print("2. Davidoff Cool Water (Rp. 1,400,000)")
                        print("3. Nautica Voyage (Rp. 1,300,000)")
                        while True:
                            fragrance = input("\nChoose your fragrance (NAME ONLY!): ").strip().title()
                            if fragrance == "Giorgio Armani Acqua Di Gio":
                                fragrance_name = "Giorgio Armani Acqua Di Gio"
                                price = 1600000
                                break
                            elif fragrance == "Davidoff Cool Water":
                                fragrance_name = "Davidoff Cool Water"
                                price = 1400000
                                break
                            elif fragrance == "Nautica Voyage":
                                fragrance_name = "Nautica Voyage"
                                price = 1300000
                                break
                            else:
                                print("\nInvalid choice, please correct your choice.")
                                continue
                        break

                    elif notes == "Fruity Notes" or notes == "3":
                        print("\nYour fragrance options:")
                        print("1. Xerjoff Erba Pura (Rp. 1,700,000)")
                        print("2. Creed Aventus (Rp. 2,500,000)")
                        print("3. Gucci Bloom (Rp. 2,000,000)")
                        while True:
                            fragrance = input("\nChoose your fragrance (NAME ONLY!): ").strip().title()
                            if fragrance == "Xerjoff Erba Pura":
                                fragrance_name = "Xerjoff Erba Pura"
                                price = 1700000
                                break
                            elif fragrance == "Creed Aventus":
                                fragrance_name = "Creed Aventus"
                                price = 2500000
                                break
                            elif fragrance == "Gucci Bloom":
                                fragrance_name = "Gucci Bloom"
                                price = 2000000
                                break
                            else:
                                print("\nInvalid choice, please correct your choice.")
                                continue
                        break

                    else:
                        print("\nInvalid choice, please try again.")
                        continue
                break

            elif choose == "Nighttime Perfume" or choose == "2":
                while True:
                    print("\nPlease choose your type of notes:")
                    print("1. Citrus Notes\n2. Floral Notes\n3. Woody Notes")
                    notes = input("\nChoose your notes (name or number): ").strip().title()

                    if notes == "Citrus Notes" or notes == "1":
                        print("\nYour fragrance options:")
                        print("1. Maison Margiela By the Fireplace (Rp. 2,200,000)")
                        print("2. Jo Malone Pearls & Freesias (Rp. 1,900,000)")
                        print("3. Dior Miss Dior (Rp. 2,100,000)")
                        while True:
                            fragrance = input("\nChoose your fragrance (NAME ONLY!): ").strip().title()
                            if fragrance == "Maison Margiela By the Fireplace":
                                fragrance_name = "Maison Margiela By the Fireplace"
                                price = 2200000
                                break
                            elif fragrance == "Jo Malone Pearls & Freesias":
                                fragrance_name = "Jo Malone Pearls & Freesias"
                                price = 1900000
                                break
                            elif fragrance == "Dior Miss Dior":
                                fragrance_name = "Dior Miss Dior"
                                price = 2100000
                                break
                            else:
                                print("\nInvalid choice, please correct your choice.")
                                continue
                        break

                    elif notes == "Floral Notes" or notes == "2":
                        print("\nYour fragrance options:")
                        print("1. Chanel No.5 (Rp. 2,800,000)")
                        print("2. Yves Saint Laurent La Nuit De L'Homme (Rp. 2,400,000)")
                        print("3. Tom Ford Oud Wood (Rp. 3,500,000)")
                        while True:
                            fragrance = input("\nChoose your fragrance (NAME ONLY!): ").strip().title()
                            if fragrance == "Chanel No.5":
                                fragrance_name = "Chanel No.5"
                                price = 2800000
                                break
                            elif fragrance == "Yves Saint Laurent La Nuit De L'Homme":
                                fragrance_name = "Yves Saint Laurent La Nuit De L'Homme"
                                price = 2400000
                                break
                            elif fragrance == "Tom Ford Oud Wood":
                                fragrance_name = "Tom Ford Oud Wood"
                                price = 3500000
                                break
                            else:
                                print("\nInvalid choice, please correct your choice.")
                                continue
                        break

                    elif notes == "Woody Notes" or notes == "3":
                        print("\nYour fragrance options:")
                        print("1. Amouage Interlude (Rp. 3,200,000)")
                        print("2. Mancini Di Milano (Rp. 2,800,000)")
                        print("3. Mugler Alien (Rp. 3,510,000)")
                        while True:
                            fragrance = input("\nChoose your fragrance (NAME ONLY!): ").strip().title()
                            if fragrance == "Amouage Interlude":
                                fragrance_name = "Amouage Interlude"
                                price = 3200000
                                break
                            elif fragrance == "Mancini Di Milano":
                                fragrance_name = "Mancini Di Milano"
                                price = 2800000
                                break
                            elif fragrance == "Mugler Alien":
                                fragrance_name = "Mugler Alien"
                                price = 3510000
                                break
                            else:
                                print("\nInvalid choice, please correct your choice.")
                                continue
                        break

                    else:
                        print("\nInvalid choice, please try again.")
                        continue
                break

            else:
                print("\nInvalid choice, please correct your choice.")
                continue

        break

    else:
        print("\nInvalid choice, please correct your choice.")
        continue

while True:
    try:
        nominal = int(input("\nEnter your nominal money for purchase (Rp) \n ONLY NUMBERS WITHOUT SPACE!:"))
    except ValueError:
        print("\nInvalid choice, please enter the right input.")
        continue

    if nominal < price:
        print("\nYour money is not enough!, please input enough money for payment!")
        continue
    else:
        change = nominal - price
        print("\n=================Receipt=================")
        print(f"Your fragrance is: {fragrance_name}")
        print(f"Total Money      : Rp {nominal:,}")
        print(f"Price            : Rp {price:,}")
        print(f"Your Change is   : Rp {change:,}")
        print("=====Thank You For Shopping In Our Store=====")
        sys.exit()
