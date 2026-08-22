import json
import os
import random

import pygame.mixer as pm

import sound, character, bundle, safe, residency

import pickle,time # PICKLE TIME

userdata = {
    "chars":[],
    "residencies":[],
    "username":"User",
    "nextcharid":character.next_id,
    "day":0
}

def getcharbyid(id) -> character.Character:
    for i in userdata['chars']:
        if id == i.id:
            return i
    return userdata['chars'][0]

def getresidencybycharid(id) -> residency.Residency | None:
    for i in userdata['residencies']:
        if id in i.residents:
            return i
    return None

def getrandomchar() -> character.Character:
    return random.choice(userdata['chars'])

picklefilename = bundle.get_resource("save.pkl")

killsound:pm.Sound
destroysound:pm.Sound

def printcharsandids():
    for i in userdata['chars']:
        print(f"{i.id}. {i.name}")

def savegame():
    userdata['nextcharid']=character.next_id
    with open(picklefilename, "wb") as f:
        pickle.dump(userdata, f)

def loadgame():
    global userdata
    with open(picklefilename, "rb") as f:
        a = pickle.load(f)
    userdata = a
    character.next_id = userdata['nextcharid']

def newgame():
    userdata["username"] = input("Username: ")
    savegame()

    print("\nWelcome to TextualLife!")

    print("Create your first Character!")
    createcharacter()

def createcharacter():
    ere = character.Character()
    ere.name = input("Name: ")
    ere.gender = character.Genders(safe.safe_int(input("""Gender

0: nonbinary
1: male
2: female

(Choose a number)
> """)))
    ere.pronoun1 = input("1st pronoun (example: they): ")
    ere.pronoun2 = input("2nd pronoun (example: them): ")
    ere.pronoun3 = input("3rd pronoun (example: their): ")

    ere.age =safe.safe_int(input("Age: "))
    ere.age = (ere.age + 2**63) % 2**64 - 2**63

    ere.sexuality = set(character.Genders(safe.safe_int(i)) for i in input("""What genders should this character be attracted to?

type a list of genders 0-2 seperated by space:

> """).split())
    
    userdata["chars"].append(ere)
    savegame()

def createresidency():
    ere = residency.Residency()
    ere.name = input("House Name: ")
    ere.capacity = safe.safe_int(input("House capacity: "))
    print("Who will be the owner?")
    printcharsandids()
    eo = safe.safe_int(input("> "))
    ere.owner = eo
    userdata['residencies'].append(ere)
    savegame()

def randomevent():
    global userdata
    opo = getrandomchar()
    eventtype = random.randint(1, 4)

    match eventtype:
        case 1: # money finding
            money = random.randint(10, 200)
            opo.money += money
            print(f"{opo.name} has found ${money}.")

        case 2: #potfri
            another = getrandomchar()
            while another == opo: # Prevent gooning
                another = getrandomchar()
            if opo.knows(another):
                return
            opo.relationships.add(character.Relationship({character.ShipLevels.SHIP_POTFRI}, another.id, 0))
            another.relationships.add(character.Relationship({character.ShipLevels.SHIP_POTFRI}, opo.id, 0))
            print(f"{opo.name} has met {another.name} for the first time.")

        case 3: # rent
            ar:residency.Residency = random.choice(userdata['residencies'])
            if ar.owner == 0: return
            tot = getcharbyid(ar.owner)
            if tot.money < ar.rent: # RESIDENT EVICTED. lol
                ar.residents.remove(tot.id)
                ar.owner = 0
                print(f"{tot.name} has been evicted from the house {ar.name} due to being too poor to pay rent.")
                return
            tot.money -= ar.rent
            print(f"{tot.name} has paid rent for {tot.pronoun3} house, {ar.name}")

        #case 4: # bonded
            

def advanceday(): # day ++
    global userdata
    userdata['day'] += 1
    print(f"It is now day {userdata['day']}")
    print("Events:")
    for i in range(random.randint(len(userdata['chars']) - 2, len(userdata['chars']) + 2)):
        randomevent()
    savegame()

oopa = True

def gamemainmenu():
    global oopa,killsound
    ae = safe.safe_int(input("""What will you do?

1. characters
2. manage residency
3. advance time
4. quit
> """))
    match ae:
        case 1: # characters
            print("-1: Import a character from JSON")
            print("0: create a new character")
            print("All characters:\n")
            o = 0
            for i in userdata['chars']:
                o += 1
                print(f"{o}. {i.name}")
            er = safe.safe_int(input("\n> "))

            if er == -1:
                fname = input("File name to import: ")
                with open(fname) as f:
                    opo = character.Character.importt(json.load(f))
                userdata['chars'].append(opo)
                savegame()
                return

            if er == 0:
                createcharacter()
                return

            cok:character.Character = userdata['chars'][er - 1]
            print("\n\n")
            print(cok)
            print(f"""
What will you do with {cok.pronoun2}?

1. kill {cok.pronoun2}
2. change {cok.pronoun3} identity
3. Export {cok.pronoun2} into a file
""")
            choice = safe.safe_int(input("> "))
            match choice:
                case 1:
                    userdata['chars'].remove(cok)
                    print("How dare you.")
                    sound.play_sound(killsound)
                    savegame()

                case 2:
                    cok.name = input("New Name: ")
                    cok.gender = character.Genders(safe.safe_int(input("New gender: ")))
                    cok.sexuality = set(character.Genders(safe.safe_int(i)) for i in input("New sexuality: ").split())
                    cok.pronoun1, cok.pronoun2, cok.pronoun3 = input("New pronouns (Example: they/them/their): ").split("/")
                    savegame()

                case 3:
                    fname = input("File name: ")
                    with open(fname, "w") as f:
                        json.dump(cok.export(), f)

        case 2: # houses
            print("0: create a new house")
            print("All houses:\n")
            o = 0
            for i in userdata['residencies']:
                o += 1
                print(f"{o}. {i.name}")
            er = safe.safe_int(input("\n> "))

            if er == 0:
                createresidency()
                return

            # house options
            cok:residency.Residency = userdata['residencies'][er - 1]
            print("\n\n")
            print(cok)
            print("Residents:")
            for i in cok.residents:
                print(getcharbyid(i).name)
            print(f"""
What will you do with this house?

1. Destroy it
2. Move a Resident into it

""")
            choice = safe.safe_int(input("> "))
            match choice:
                case 1:
                    userdata['residencies'].remove(cok)
                    print("House destroyed.")
                    sound.play_sound(destroysound)
                    savegame()

                case 2:
                    print("Which one?\n")
                    o = 0
                    for i in userdata['chars']:
                        o += 1
                        print(f"{o}. {i.name}")
                    er = safe.safe_int(input("\n> "))

                    bal:character.Character = userdata['chars'][er - 1]

                    if len(cok.residents) >= cok.capacity:
                        print("This house has already reached the max amount of people!")
                        return

                    # move outta existing house
                    ea = getresidencybycharid(bal.id)
                    if ea:
                        ea.residents.remove(bal.id)

                    cok.residents.append(bal.id)
                    cok.residents = list(set(cok.residents))
                    print(f"{bal.name} (ID: {bal.id}) has moved into {cok.name}.")
                    savegame()

        case 3:
            advanceday()

        case 4: #quit
            oopa = False
    
def main():
    global killsound,destroysound
    pm.init()

    killsound = pm.Sound(bundle.get_resource("kill.mp3"))
    destroysound = pm.Sound(bundle.get_resource("destroy.mp3"))

    if not os.path.exists(picklefilename):
        newgame()

    loadgame()

    print(f"\nHello, {userdata['username']}!")
    while oopa:
        gamemainmenu()
        #print("\033[H\033[J", end="") #clear the console
    
    pm.quit()

if __name__ == "__main__":
    main()
