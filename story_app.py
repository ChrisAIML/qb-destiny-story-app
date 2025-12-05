import time

print("Welcome to the QB Destiny Story App!")
print("In this interactive story, your choices will shape the outcome of a high school quarterback's biggest game.")
print("I will ask you a few questions to customize the story. After typing your answer, press Enter.")

keepGoing = "y"

while keepGoing.lower() == "y":

    # --------------------------
    # USER INPUT WITH VALIDATION
    # --------------------------

    qbName = input("\nWhat is the quarterback's name? ")
    while len(qbName.strip()) == 0:
        qbName = input("Name cannot be blank! Please enter the quarterback's name: ")

    teamName = input("\nWhat is the name of the quarterback’s high school team? ")
    while len(teamName.strip()) == 0:
        teamName = input("Value cannot be blank! Please enter the team name: ")

    rivalTeam = input("\nWhat is the name of the rival team? ")
    while len(rivalTeam.strip()) == 0:
        rivalTeam = input("Value cannot be blank! Please enter the rival team name: ")

    city = input("\nWhat city is the championship game taking place in? ")
    while len(city.strip()) == 0:
        city = input("City cannot be blank! Please enter a valid city: ")

    state = input("\nWhat state is the championship game taking place in? ")
    while len(state.strip()) == 0:
        state = input("State cannot be blank! Please enter a valid state: ")

    qbAttribute = input("\nWhat is the quarterback's greatest attribute? ")
    while len(qbAttribute.strip()) == 0:
        qbAttribute = input("Attribute cannot be blank! Please enter an attribute: ")

    # --------------------------
    # STORY INTRO (NO EARLY DELAY)
    # --------------------------

    print("\n" + "-" * 60)
    print("QB DESTINY: A CHAMPIONSHIP STORY")
    print("-" * 60)

    print(f"\nThe stadium lights glow over {city}, {state}.")
    print(f"Tonight, the entire community gathers to watch {qbName},")
    print(f"the quarterback for {teamName}, in the State Championship game.")

    print(f"\nKnown for {qbAttribute}, {qbName} has led {teamName} through an unforgettable season.")
    print(f"But now, they face their toughest opponent: {rivalTeam}.")

    print("\nThe scoreboard flashes: STATE CHAMPIONSHIP")
    print(f"Time: 4th Quarter | Score: {teamName} is DOWN by 3 points.")

    print(f"\n{qbName} jogs onto the field, the weight of {city} on his shoulders.")
    print("This is the moment that could define his legacy.")

    # --------------------------
    # DECISION 1 (NO DELAY BEFORE)
    # --------------------------

    print("\n" + "-" * 60)
    print("DECISION 1: THE DEEP PASS")
    print("-" * 60)

    print(f"\nThe ball is snapped. {qbName} drops back to pass.")
    print("Downfield, a receiver breaks free on a deep route.")

    decision1 = input("\nShould the quarterback throw a deep pass? (yes/no): ")
    while decision1.lower() not in ["yes", "no"]:
        decision1 = input("Invalid input! Please enter yes or no: ")

    # Delay begins ONLY AFTER decision
    if decision1.lower() == "yes":
        print(f"\n{qbName} launches the ball deep down the field...")
        time.sleep(1.5)
        print("The stadium rises as the ball spirals toward the end zone...")
        time.sleep(1.5)
        print("TOUCHDOWN!")
        time.sleep(1)
        print(f"{teamName} takes the lead!")
        d1_result = "yes"
    else:
        print(f"\n{qbName} keeps the ball and runs upfield...")
        time.sleep(1.5)
        print("He gains 15 yards, but—")
        time.sleep(1)
        print("THE BALL IS STRIPPED!")
        print(f"{rivalTeam} recovers the fumble!")
        d1_result = "no"

    # --------------------------
    # DECISION 2 (NO DELAY BEFORE)
    # --------------------------

    print("\n" + "-" * 60)
    print("DECISION 2: THE PLAY-ACTION CALL")
    print("-" * 60)

    print(f"\n{qbName} steps to the line and sees the defense showing blitz.")
    print("He must decide quickly—play-action or run?")

    decision2 = input("\nShould the quarterback call a play-action pass? (yes/no): ")
    while decision2.lower() not in ["yes", "no"]:
        decision2 = input("Invalid input! Please enter yes or no: ")

    # Delay begins ONLY AFTER decision
    if decision2.lower() == "yes":
        print(f"\n{qbName} fakes the handoff...")
        time.sleep(1.5)
        print("The defense bites!")
        time.sleep(1)
        print("He fires to the end zone...")
        time.sleep(1)
        print("TOUCHDOWN " + teamName + "!")
        d2_result = "yes"
    else:
        print(f"\n{qbName} hands the ball off to the running back...")
        time.sleep(1.5)
        print("But the defense collapses immediately.")
        time.sleep(1)
        print("Tackled for a loss.")
        d2_result = "no"

    # --------------------------
    # FINAL ENDINGS
    # --------------------------

    print("\n" + "-" * 60)
    print("FINAL OUTCOME")
    print("-" * 60)
    time.sleep(1.5)

    if d1_result == "yes" and d2_result == "yes":
        print(f"\n{qbName}'s courage and {qbAttribute} shine in the biggest moments.")
        print(f"{teamName} wins their FIRST-EVER State Championship!")
        print("They earn home-field advantage in the National Playoff Bracket.")
    elif d1_result == "no" and d2_result == "no":
        print(f"\nTurnovers and missed chances cost {teamName} the championship.")
        print(f"{rivalTeam} secures the victory.")
        print("They will not advance to the National Playoff Bracket.")
    else:
        print(f"\n{teamName} falls short but still qualifies for the National Playoff Bracket.")
        print("They move forward—just without home-field advantage.")

    print("\n" + "-" * 60)
    print("END OF STORY")
    print("-" * 60)

    keepGoing = input("\nDo you want to play again? (y/n): ")
    while keepGoing.lower() not in ["y", "n"]:
        keepGoing = input("Invalid value! Enter y or n: ")

print("\nThank you for playing the QB Destiny Story App!")