import random

POINTS = {
    "Raja": 1000,
    "Mantri": 800,
    "Sipahi": 500,
    "Chor": 0
}

def take_names():
    names = []
    print("Enter names of 4 players:")
    while len(names) < 4:
        name = input(f"Player {len(names) + 1}: ").strip()
        if name:
            names.append(name)
    return names

def give_roles(names):
    roles = ["Raja", "Mantri", "Chor", "Sipahi"]
    random.shuffle(roles)

    players = {}
    for i in range(4):
        players[names[i]] = {
            "role": roles[i],
            "points": POINTS[roles[i]]
        }
    return players

def show_roles(players):
    print("\nRoles are assigned.")
    print("You can check your role privately.")

    while True:
        name = input("Enter your name (or press Enter to continue): ").strip()
        if name == "":
            break
        if name in players:
            print(f"{name}, your role is {players[name]['role']}")
        else:
            print("That name is not in the game.")

def play_game(players):
    mantri = next(name for name in players if players[name]["role"] == "Mantri")
    chor = next(name for name in players if players[name]["role"] == "Chor")

    print(f"\nMantri is {mantri}.")
    print("Mantri, try to guess who the Chor is.")

    guess = ""
    while guess not in players:
        guess = input("Enter the name of the Chor: ").strip()

    if guess == chor:
        print("\nGood job! The Mantri guessed correctly.")
    else:
        print("\nWrong guess. The Chor gets the Mantri's points.")
        stolen = players[mantri]["points"]
        players[mantri]["points"] = 0
        players[chor]["points"] += stolen

    print("\nFinal results:")
    for name, info in players.items():
        print(f"{name} | Role: {info['role']} | Points: {info['points']}")

def main():
    print("Welcome to Raja-Mantri-Chor-Sipahi Game\n")
    names = take_names()
    players = give_roles(names)
    show_roles(players)
    play_game(players)
    print("\nGame over. Thanks for playing.")

main()