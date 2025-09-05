import random
import time
print("Välkommen till Zombiespelet!🧟")     #Skriver ut ett meddelande, en string.
Name = input("Skriv ditt namn: ")   #Spelaren skriver sitt namn, en string.
print(f"Hej {Name}, nu ska du slåss mot en zombie!")
player_health = 100     #Spelarens hälsa, en integer.
zombie_health = 100     #Zombiens hälsa, en integer.
while player_health > 0 and zombie_health > 0:  #Spelet fortsätter så länge spelaren och zombien lever, en while-loop.
    attack = random.randint(10, 20)
    zombie_health -= attack
    print(f"Du gör {attack} skada mot zombien, zombien har {zombie_health} liv kvar.🧟")

    if zombie_health <= 0:
        print("Du besegrade zombien!🎉")
        break

    time.sleep(2)

    attack = random.randint(10, 20)
    player_health -= attack
    print(f"Zombien gör {attack} skada mot dig, du har {player_health} liv kvar.❤️")

    if player_health <= 0:
        print("Zombien besegrade dig.💀")
        break
