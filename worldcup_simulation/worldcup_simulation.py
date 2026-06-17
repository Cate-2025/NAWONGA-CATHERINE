# World Cup 2026 Simulation
country = input("Enter your country's name: ")
attempts = 0

while True:
    action = input("Type 'play', 'skip', or 'quit': ").lower()
    attempts += 1

    if action == "quit":
        print(f"{country} withdrew after {attempts} attempts.")
        break  # Ends the loop completely

    elif action == "skip":
        print(f"{country} skipped this round.")
        continue  # Skips to the next iteration

    elif action == "play":
        print(f"{country} wins match {attempts}!")
        if attempts == 5:
            print(f"{country} wins the World Cup 2026!")
            break  # Ends when the goal is achieved

    else:
        pass  # Ignores invalid input silently
