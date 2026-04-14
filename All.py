import datetime
import random
import math
import string
import time
import json
true_password = "1234"
password = input("Please enter your password: ")
while password != true_password:
        print("Wrong password")
        password = input("Try again: ")
print("Correct password: 1234, login completed")
name = input("What is your name? ")
print("Nice to meet you", name)
bot_name = input("How will you call me? ")
print(bot_name,"that is a nice name! Thanks! ")
print("Now for me to know more about you I need more information")
hobbies = input("What are your hobbies? ")
games = input("And your favourite games? ")
print("Ok so you are", name)
print("Your hobbies are", hobbies)
print("And your favorite games are", games)
while True:
    print("Hello what you want to know or do?")
    print("1 - I want to know the date")
    print("2 - I want to know the time")
    print("3 - I want to play GUESS A NUMBER game")
    print("4 - I want to ask the MAGIC GLOBE")
    print("5 - I want to know some news, about my friend")
    print("6 - I want to play the ROCK, PAPER, SCISSORS game")
    print("7 - I want to play HANGMAN game")
    print("8 - I want you to do my math homework")
    print("9 - I want to count the letters in my text")
    print("10 - I want to count the words in my text")
    print("11 - I want to refresh the multiplication table")
    print("12 - I want to try hacking")
    print("13 - I want to try Quiz")
    print("14 - I want to take notes")
    print("0 - Credits")
    menu_answer = int(input("Choose what do you want to do: "))
    if menu_answer == 1:
        date_time = datetime.datetime.now()
        print("The current date is", date_time.date())
    if menu_answer == 2:
        date_time = datetime.datetime.now()
        print(f"The current time is {date_time.time()}")
    if menu_answer == 3:
        tries = 7
        random_num = random.randint(1, 100)
        while tries != 0:
            user_guess = int(input(f"Guess a number between 1 and 100 (you have {tries} tries left): "))
            if user_guess < random_num:
                tries -= 1
                print("The number is too low!, try again")
            elif user_guess > random_num:
                tries -= 1
                print("The number is too high!, try again")
            else:
                print("You guessed right! Well done! ;)")
                break
        else:
            print("You lost all tries! :(")
    if menu_answer == 4:
        magic_globe_question = input( f"Ok {name.title()}, do you want to know if something will happen today? Ask your question and i will answer: ")
        globe_answer = ["Yes", "No", "Maybe", "Definitely", "Never", "Certainly", "Unclear", "Doubtful", "Most likely",
                        "Soon", "Very possible", "Don't count on it", "Later", "Unknown"]
        magic_globe_answer = random.randint(0, len(globe_answer) - 1)
        print(globe_answer[magic_globe_answer])
    if menu_answer == 5:
        name2 = input("Want to know more about your friend? If yes put his name: ")
        fake_news = [
            f"It’s a little-known fact that {name2.title()} has the ability to understand and converse with animals. {name2.title()} once had a two-hour chat with a pigeon about world politics, and the bird had some very interesting points.",
            f"During a sudden earthquake, {name2.title()} was the only one who managed to rig a makeshift device to stabilize the city's main power grid, preventing a full blackout. Experts are still trying to figure out how {name2.title()} did it.",
            f"In a bizarre twist of fate, {name2.title()} had the idea for the internet back in the '90s but accidentally left the plans on a bus. By the time {name2.title()} got home, the idea had already been “invented” by someone else.",
            f"In an unprecedented move, {name2.title()} won the Nobel Prize for a poem {name2.title()} wrote in under a minute: “Blue sky, red shoes, I’m going to the zoo, soon.” Critics called it “minimalist genius,” and it changed the course of modern poetry.",
            f"For the past 12 months, {name2.title()} has been quietly running a tiny, undiscovered country in the middle of the Pacific Ocean. No one knows about it, though—mostly because they don’t have a passport or official documents. It's a very low-key operation.",
            f"After a week-long competition, {name2.title()} was crowned the unofficial World Champion of Extreme Napping. Experts say {name2.title()} can fall asleep in less than 10 seconds, no matter the environment.",
            f"Not many know this, but {name2.title()} is the secret inventor of the world's first self-folding laundry machine. The prototype is still top secret, but {name2.title()} insists that it will revolutionize household chores.",
            f"{name2.title()} once accidentally invented a new color while experimenting with different shades of blue. The color was so unique that it briefly became the hottest trend in fashion, before it mysteriously vanished overnight.",
            f"At the age of 15, {name2.title()} solved the world’s longest-standing Rubik's Cube puzzle in 3.4 seconds. The discovery of the pattern was so advanced that mathematicians are still trying to figure out how it works.",
            f"{name2.title()} has secretly been living as a double agent for a global spy organization. {name2.title()} is so convincing that even their closest friends have no idea about their undercover work, which involves infiltrating high-level secret meetings and global events."
        ]

        news = random.randint(0, len(fake_news) - 1)
        print(fake_news[news])
    if menu_answer == 6:
        options = ["Rock", "Paper", "Scissors"]
        print("Welcome to rock paper scissors!")
        print("Chose one of the options")
        print(f"1 - {options[0]} \n 2 - {options[1]} \n 3 - {options[2]}")
        user = int(input("You chose: "))
        user = options[user - 1]
        print(f"You choose: {user}")
        bot = random.randint(1, 3)
        bot = options[bot - 1]
        print(f"Bot choose: {bot}")
        if user == bot:
            print("It's a draw :O")
        elif (
                (user == "Rock" and bot == "Scissors") or
                (user == "Paper" and bot == "Rock") or
                (user == "Scissors" and bot == "Paper")
        ):
            print("You won :)")
        else:
            print("You lost :(")
    if menu_answer == 7:
        print("Don't forget that this hangman is about video games, and the video game name needs to be in upper case.")

        video_game_words = [
            "Minecraft", "Fortnite", "Tetris", "Zelda", "Pokemon", "Doom", "Overwatch", "Halo",
            "Roblox", "Skyrim", "Valorant", "Apex", "Diablo", "Metroid", "Elden Ring", "Mario",
            "respawn", "checkpoint", "mission", "quest", "combo", "stealth", "speedrun", "sandbox",
            "platformer", "rpg", "shooter", "inventory", "powerup", "upgrade", "cooldown",
            "cutscene", "crafting", "grind", "minigame", "bossfight",
            "enemy", "boss", "npc", "avatar", "teammate", "health", "armor", "shield", "loot", "weapon",
            "controller", "joystick", "pixels", "arcade", "multiplayer"
        ]

        word = random.choice(video_game_words)
        guessed_letters = []
        attempts = 6

        print("Welcome to Hangman!")

        while attempts > 0:
            display = [letter if letter in guessed_letters else "_" for letter in word]
            print("Word:", " ".join(display))

            if "_" not in display:
                print(":) Congratulations! You guessed the word:", word)
                break

            guess = input("Enter a letter: ").lower()

            if guess in guessed_letters:
                print("You've already tried that letter.")
                continue

            guessed_letters.append(guess)

            if guess not in word:
                attempts -= 1
                print(f"❌ Wrong! You have {attempts} attempts left.")

        if attempts == 0:
            print(":( Game over. The word was:", word)
    if menu_answer == 8:
        while True:
            print("1 - Sum 2 numbers")
            print("2 - Subtract 2 numbers")
            print("3 - Multiply 2 numbers")
            print("4 - Divide 2 numbers")
            print("5 - Sum 3 numbers")
            print("6 - Subtract 3 numbers")
            print("7 - Multiply 3 numbers")
            print("8 - Calculate the area of a square")
            print("9 - Calculate the area of a triangle")
            print("10 - Calculate the area of a rectangle")
            print("11 - Calculate the area of a circle")
            print("12 - Calculate the area of a figure that have more than 4 sides")
            print("13 - Calculate the total area, volume or/and lateral area of a prism")
            print("14 - Calculate the total area, volume or/and lateral area of a pyramid")
            print("15 - Calculate the total area, volume or/and lateral area of a cylinder")
            print("16 - Calculate the total area, volume or/and lateral area of a cone")
            print("17 - Calculate the total area or/and volume of a sphere")
            print("18 - Go back to main menu")
            math_answer = int(input("Which one you want to know: "))
            if math_answer == 1:
                num1 = int(input("What is the first number? "))
                num2 = int(input("What is the second number? "))
                print("Sum =", num1 + num2)
            if math_answer == 2:
                num3 = int(input("What is the first number? "))
                num4 = int(input("What is the second number? "))
                print("Subtraction =", num3 - num4)
            if math_answer == 3:
                num5 = int(input("What is the first number? "))
                num6 = int(input("What is the second number? "))
                print("Multiplication =", num5 * num6)
            if math_answer == 4:
                num7 = int(input("What is the first number? "))
                num8 = int(input("What is the second number? "))
                print("Division =", num7 / num8)
            if math_answer == 5:
                num9 = int(input("What is the first number? "))
                num10 = int(input("What is the second number? "))
                num11 = int(input("What is the third number? "))
                print("Sum =", num10 + num11 + num9)
            if math_answer == 6:
                print("Remember the numbers will subtract like this: first number - (second number - third number)")
                num12 = int(input("What is the first number? "))
                num13 = int(input("What is the second number? "))
                num14 = int(input("What is the third number? "))
                print("Subtraction =", num12 - (num13 - num14))
            if math_answer == 7:
                num15 = int(input("What is the first number? "))
                num16 = int(input("What is the second number? "))
                num17 = int(input("What is the third number? "))
                print("Multiplication =", num15 * num16 * num17)
            if math_answer == 8:
                side_square = int(input("What is the length of one side? "))
                print("Area of the square =", side_square * side_square)
            if math_answer == 9:
                base_triangle = int(input("What is the length of the base? "))
                height_triangle = int(input("What is the height of the triangle? "))
                print("Area of the triangle =", (height_triangle * base_triangle) / 2)
            if math_answer == 10:
                side_rectangle = int(input("What is the length of one side? "))
                side_rectangle2 = int(input("What is the length of another side? "))
                print("Area of the rectangle =", (side_rectangle * side_rectangle2))
            if math_answer == 11:
                radius_circle = int(input("What is the length of the radius? "))
                num_pi = int(input("Put num pi (not all the digits): "))
                print("Area of the circle =", (radius_circle * radius_circle) * num_pi)
            if math_answer == 12:
                length_side = int(input("What is the length of one side? "))
                sides_of_figure = int(input("How many sides your figure have? "))
                ap = int(input("What is the length of the apothema of the base in your figure? "))
                perimeter_prism = length_side * sides_of_figure
                print(f"Area of the prism of {sides_of_figure} sides = ", (perimeter_prism * ap) / 2)
            if math_answer == 13:
                print("1 - Volume of the prism")
                print("2 - Lateral area of the prism")
                print("3 - Total area of the prism")
                prism_anw = int(input("Which one do you want to know? "))
                if prism_anw == 1:
                    area_base_prism = int(input("What is the area of the base? "))
                    height_prism = int(input("What is the height of the prism? "))
                    print("The volume of the prism =", area_base_prism * height_prism)
                if prism_anw == 2:
                    p_base_prism = int(input("What is the perimeter of the base of the prism? "))
                    height_prism2 = int(input("What is the height of the prism? "))
                    print("The lateral area of the prism =", p_base_prism * height_prism2)
                if prism_anw == 3:
                    p_base_prism = int(input("What is the perimeter of the base of the prism? "))
                    height_prism2 = int(input("What is the height of the prism? "))
                    area_base_prism2 = int(input("What is the area of the base? "))
                    al_prism = int(p_base_prism * height_prism2)
                    print("The total area of the prism =", al_prism + (2 * p_base_prism))
            if math_answer == 14:
                print("1 - Volume of the pyramid")
                print("2 - Lateral area of the pyramid")
                print("3 - Total area of the pyramid")
                pyramid_anw = int(input("Which one do you want to know? "))
                if pyramid_anw == 1:
                    base_pyramid = int(input("What is the area of the base? "))
                    height_pyramid = int(input("What is the height of the pyramid? "))
                    print("The volume of the pyramid =", (base_pyramid * height_pyramid) / height_pyramid)
                if pyramid_anw == 2:
                    number_sides_pyramid = int(input("How many sides your pyramid has? "))
                    height_pyramid = int(input("What is the height of the pyramid? "))
                    base_pyramid = int(input("What is the area of the base? "))
                    side_base_pyramid = int(input("What is the length of one side of the base? "))
                    apothema_pyramid = math.sqrt((height_pyramid * height_pyramid + base_pyramid * base_pyramid))
                    lateral_area_pyramid = apothema_pyramid * side_base_pyramid * number_sides_pyramid
                    print("The lateral area of the pyramid =", lateral_area_pyramid)
                if pyramid_anw == 3:
                    number_sides_pyramid = int(input("How many sides your pyramid has? "))
                    height_pyramid = int(input("What is the height of the pyramid? "))
                    side_base_pyramid = int(input("What is the length of one side of the base? "))
                    base_pyramid = int(input("What is the area of the base? "))
                    apothema_pyramid = math.sqrt((height_pyramid * height_pyramid + base_pyramid * base_pyramid))
                    lateral_area_pyramid = apothema_pyramid * side_base_pyramid * number_sides_pyramid
                    total_area_pyramid = lateral_area_pyramid + base_pyramid
                    print("The total area of the pyramid =", total_area_pyramid)
            if math_answer == 15:
                print("1 - Volume of the cylinder")
                print("2 - Lateral area of the cylinder")
                print("3 - Total area of the cylinder")
                cylinder_anw = int(input("Which one do you want to know? "))
                if cylinder_anw == 1:
                    height_cylinder = int(input("What is the height of the cylinder? "))
                    radius_cylinder = int(input("What is the radius of the cylinder? "))
                    num_pi = str(input("Put num pi (not all the digits): "))
                    print("The volume of the cylinder =",
                          (radius_cylinder * radius_cylinder) * height_cylinder * num_pi)
                if cylinder_anw == 2:
                    radius_cylinder = int(input("What is the radius of the cylinder? "))
                    num_pi = str(input("Put num pi (not all the digits): "))
                    height_cylinder = int(input("What is the height of the cylinder? "))
                    print("The lateral area of the cylinder =", 2 * num_pi * radius_cylinder * height_cylinder)
                if cylinder_anw == 3:
                    radius_cylinder = int(input("What is the radius of the cylinder? "))
                    num_pi = str(input("Put num pi (not all the digits): "))
                    height_cylinder = int(input("What is the height of the cylinder? "))
                    base_area_cylinder = int((radius_cylinder * radius_cylinder) * num_pi)
                    lateral_area_cylinder = int(2 * num_pi * radius_cylinder * height_cylinder)
                    print("The total area of the cylinder =", lateral_area_cylinder + (2 * base_area_cylinder))
            if math_answer == 16:
                print("1 - Volume of the cone")
                print("2 - Lateral area of the cone")
                print("3 - Total area of the cone")
                cone_anw = int(input("Which one do you want to know? "))
                if cone_anw == 1:
                    height_cone = int(input("Which is the height of the cone? "))
                    radius_cone = int(input("What is the radius of the cone? "))
                    num_pi = str(input("Put num pi (not all the digits): "))
                    base_area_cone = int((radius_cone * radius_cone) * num_pi)
                    print("The cone volume is = ", (height_cone * base_area_cone) / 2)
                if cone_anw == 2:
                    radius_cone = int(input("What is the radius of the cone? "))
                    num_pi = str(input("Put number pi (not all the digits): "))
                    height_cone = int(input("What is the height of the cone? "))
                    g = math.sqrt(((height_cone * height_cone) + (radius_cone * radius_cone)))
                    lateral_area_cone = int(radius_cone * num_pi * g)
                    print("The lateral area of the cone =", lateral_area_cone)
                if cone_anw == 3:
                    radius_cone = int(input("What is the radius of the cone? "))
                    num_pi = str(input("Put number pi (not all the digits): "))
                    height_cone = int(input("What is the height of the cone? "))
                    g2 = int((height_cone * height_cone) + (radius_cone * radius_cone))
                    g = math.sqrt(g2)
                    base_area_cone = int((radius_cone * radius_cone) * num_pi)
                    lateral_area_cone = int(radius_cone * num_pi * g)
                    print("The total area of the cone =", base_area_cone + lateral_area_cone)
            if math_answer == 17:
                print("1 - Volume of the sphere")
                print("2 - Total area of the sphere")
                sphere_anw = int(input("Which one do you want to know? "))
                if sphere_anw == 1:
                    num_pi = str(input("Put num pi (not all the digits): "))
                    radius_sphere = int(input("What is the radius of the sphere? "))
                    volume_sphere = int((num_pi * (radius_sphere * radius_sphere)))
                    volume_sphere2 = int((4 * volume_sphere) / 3)
                    print("The volume of the sphere =", volume_sphere2)
                if sphere_anw == 2:
                    num_pi = str(input("Put num pi (not all the digits): "))
                    radius_sphere = int(input("What is the radius of the sphere? "))
                    total_area_sphere = int(num_pi * (radius_sphere * radius_sphere))
                    total_area_sphere2 = int(4 * total_area_sphere)
                    print("The total area of the sphere =", total_area_sphere2)
            if math_answer == 18:
                break
    if menu_answer == 9:
        def count_letters(text):
            text = text.lower()

            text = ''.join(c for c in text if c.isalpha())

            total_letters = len(text)

            return total_letters


        if __name__ == "__main__":
            text = input("Enter a text to count the letters: ")
            total_letters = count_letters(text)

            print(f"Total letters: {total_letters}")
    if menu_answer == 10:
        text = input("Enter your text: ")

        words = text.strip().lower().split()
        cleaned_words = [word.strip(string.punctuation) for word in words]
        word_count = len(cleaned_words)

        print(f"Total number of words: {word_count}")
    if menu_answer == 11:
        for num1 in range(2, 10):
            for num2 in range(2, 10):
                print(f"{num1} * {num2} = {num1 * num2}")
            print("------------")
    if menu_answer == 12:
        actions = ["Hacking the software... ",
                   "Importing files... ",
                   "Using chat Gtp... ",
                   "Uploading the virus to the home page... ",
                   "Getting help from the world government... ",
                   "Overloading all their servers... ",
                   "Hacking the satellites... ",
                   "Decrypting their most guarded passwords... ",
                   "Erasing all digital footprints... ",
                   "Finishing the command... "]
        for action in actions:
            print(action + random.choice(["✔", "✘"]))
            time.sleep(random.randint(1, 2, ))
        print("Hacking is not allowed!!! ",
              "Error")
    if menu_answer == 13:
        print("1 - Video games QUIZ")
        print("2 - Countries QUIZ")
        print("3 - Cars QUIZ")
        quiz_quest = input("Which Quiz do you want to play: ")

        if quiz_quest == 1:
            python_coins = 0
            lvl = 1
            # Video games quiz questions
            questions = {
                "What does 'RPG' stand for in video games?": {
                    'A': 'Role-Playing Game',
                    'B': 'Realistic Player Game',
                    'C': 'Random Play Game',
                    'D': 'Reactive Point Guide'
                },
                "What does 'NPC' stand for?": {
                    'A': 'New Player Combatant',
                    'B': 'Non-Playable Character',
                    'C': 'Network Player Controller',
                    'D': 'Non-Primary Champion'
                },
                "In gaming, what is a 'boss'?": {
                    'A': 'A strong enemy at the end of a level',
                    'B': 'A player’s mentor',
                    'C': 'A power-up',
                    'D': 'A person who designed the game'
                },
                "What does 'co-op' refer to in video games?": {
                    'A': 'Competing offline',
                    'B': 'Cooperative play',
                    'C': 'Combat-only play',
                    'D': 'Console-only play'
                },
                "What is a 'cooldown' in games?": {
                    'A': 'Downtime between games or in lobby',
                    'B': 'Time before an ability or power up can be used again',
                    'C': 'Low game temperature',
                    'D': 'Time to beat a level or beat a boss'
                },
                "What does 'PvP' stand for?": {
                    'A': 'Player versus Player',
                    'B': 'Party versus Party',
                    'C': 'Player versus Puzzle',
                    'D': 'Private versus Public'
                },
                "What’s the term for in-game money used to buy items?": {
                    'A': 'Bars',
                    'B': 'Tokens',
                    'C': 'Currency',
                    'D': 'Loot'
                },
                "What does 'FPS' typically stand for in gaming?": {
                    'A': 'First Person Shooter',
                    'B': 'Fast Performance Speed',
                    'C': 'Frame per Scene',
                    'D': 'Full Power System'
                },
                "In games, what does 'grinding' refer to?": {
                    'A': 'Upgrading graphics',
                    'B': 'Winning without playing',
                    'C': 'Repeating actions to earn rewards',
                    'D': 'Skipping story scenes'
                },
                "What is a platformer game mainly focused on?": {
                    'A': 'Fighting',
                    'B': 'Jumping and movement across levels',
                    'C': 'Strategic planning',
                    'D': 'Solving word puzzles'
                },
                "Which of these is commonly used to control a video game?": {
                    'A': 'Joystick',
                    'B': 'Webcam',
                    'C': 'Printer',
                    'D': 'Scanner'
                },
                "What is a 'patch' in gaming?": {
                    'A': 'A software update to fix or improve a game',
                    'B': 'A second game version',
                    'C': 'A piece of equipment',
                    'D': 'A downloadable game demo'
                },
                "What type of game is 'The Sims' an example of?": {
                    'A': 'Puzzle',
                    'B': 'Simulation',
                    'C': 'Racing',
                    'D': 'Fighting'
                },
                "What does 'MMO' stand for in online games?": {
                    'A': 'Multiple Missions Overload',
                    'B': 'Minimal Match Option',
                    'C': 'Major Multiplayer Only',
                    'D': 'Massively Multiplayer Online'
                },
                "What’s the name for someone who plays professionally?": {
                    'A': 'eSports athlete',
                    'B': 'Streamer',
                    'C': 'Dev tester',
                    'D': 'Caster'
                },
                "What is 'lag' in video games?": {
                    'A': 'A bonus level',
                    'B': 'A delay between input and response',
                    'C': 'A character with low power',
                    'D': 'A secret achievement'
                }
            }
            # Video games quiz answers
            correct_answers = {
                "What does 'RPG' stand for in video games?": 'A',
                "What does 'NPC' stand for?": 'B',
                "In gaming, what is a 'boss'?": 'A',
                "What does 'co-op' refer to in video games?": 'B',
                "What is a 'cooldown' in games?": 'B',
                "What does 'PvP' stand for?": 'A',
                "What’s the term for in-game money used to buy items?": 'C',
                "What does 'FPS' typically stand for in gaming?": 'A',
                "In games, what does 'grinding' refer to?": 'C',
                "What is a platformer game mainly focused on?": 'B',
                "Which of these is commonly used to control a video game?": 'A',
                "What is a 'patch' in gaming?": 'A',
                "What type of game is 'The Sims' an example of?": 'B',
                "What does 'MMO' stand for in online games?": 'D',
                "What’s the name for someone who plays professionally?": 'A',
                "What is 'lag' in video games?": 'B'
            }
            # Game loop
            for question, answers in questions.items():
                print(question)
                for num, ans in answers.items():
                    print(f"{num}: {ans}")
                user_answer = input("Your answer (A/B/C/D): ").upper()
                if user_answer == correct_answers[question]:
                    print("Correct! :)")
                    python_coins += 134 * lvl
                    print(f"You have {python_coins} Python coins.")
                    lvl += 1
                else:
                    print(f" Incorrect! The correct answer was {correct_answers[question]}.")
                    print("Game Over! :(")
                    break

            print(f" Final Score: {python_coins} Python coins.")

        if quiz_quest == 2:
            python_coins = 0
            lvl = 1
            # Countries quiz questions
            questions = {
                "What is the capital of Argentina?": {
                    'A': 'Buenos Aires',
                    'B': 'Lima',
                    'C': 'Santiago',
                    'D': 'Montevideo'
                },
                "Which country shares the longest border with the USA?": {
                    'A': 'Mexico',
                    'B': 'Canada',
                    'C': 'Russia',
                    'D': 'Brazil'
                },
                "Which country has the highest population in Africa?": {
                    'A': 'Kenya',
                    'B': 'South Africa',
                    'C': 'Ethiopia',
                    'D': 'Nigeria'
                },
                "What is the capital of South Korea?": {
                    'A': 'Busan',
                    'B': 'Seoul',
                    'C': 'Incheon',
                    'D': 'Daegu'
                },
                "Which country is completely surrounded by South Africa?": {
                    'A': 'Botswana',
                    'B': 'Lesotho',
                    'C': 'Eswatini',
                    'D': 'Namibia'
                },
                "Which country is known for the Taj Mahal?": {
                    'A': 'India',
                    'B': 'Pakistan',
                    'C': 'Nepal',
                    'D': 'Bangladesh'
                },
                "Which country has the city of Marrakech?": {
                    'A': 'Morocco',
                    'B': 'Algeria',
                    'C': 'Tunisia',
                    'D': 'Egypt'
                },
                "Which country is made up of over 17,000 islands?": {
                    'A': 'Philippines',
                    'B': 'Japan',
                    'C': 'Indonesia',
                    'D': 'Maldives'
                },
                "What is the capital of Norway?": {
                    'A': 'Copenhagen',
                    'B': 'Oslo',
                    'C': 'Stockholm',
                    'D': 'Helsinki'
                },
                "Which country borders both the Atlantic and Pacific Oceans?": {
                    'A': 'Chile',
                    'B': 'Colombia',
                    'C': 'Peru',
                    'D': 'Panama'
                },
                "Which country is famous for tulips and windmills?": {
                    'A': 'Belgium',
                    'B': 'Netherlands',
                    'C': 'Denmark',
                    'D': 'Austria'
                },
                "What is the capital of Thailand?": {
                    'A': 'Phuket',
                    'B': 'Bangkok',
                    'C': 'Chiang Mai',
                    'D': 'Hanoi'
                },
                "Which country has the city of Zurich?": {
                    'A': 'Austria',
                    'B': 'Germany',
                    'C': 'Switzerland',
                    'D': 'France'
                },
                "Which country is the smallest in the world by area?": {
                    'A': 'Monaco',
                    'B': 'Malta',
                    'C': 'San Marino',
                    'D': 'Vatican City'
                },
                "Which country’s flag has a red circle on a white background?": {
                    'A': 'Japan',
                    'B': 'Turkey',
                    'C': 'Indonesia',
                    'D': 'South Korea'
                },
                "Which country is known for fjords?": {
                    'A': 'Norway',
                    'B': 'Sweden',
                    'C': 'Finland',
                    'D': 'Iceland'
                }
            }
            # Countries quiz answers
            correct_answers = {
                "What is the capital of Argentina?": 'A',
                "Which country shares the longest border with the USA?": 'B',
                "Which country has the highest population in Africa?": 'D',
                "What is the capital of South Korea?": 'B',
                "Which country is completely surrounded by South Africa?": 'B',
                "Which country is known for the Taj Mahal?": 'A',
                "Which country has the city of Marrakech?": 'A',
                "Which country is made up of over 17,000 islands?": 'C',
                "What is the capital of Norway?": 'B',
                "Which country borders both the Atlantic and Pacific Oceans?": 'B',
                "Which country is famous for tulips and windmills?": 'B',
                "What is the capital of Thailand?": 'B',
                "Which country has the city of Zurich?": 'C',
                "Which country is the smallest in the world by area?": 'D',
                "Which country’s flag has a red circle on a white background?": 'A',
                "Which country is known for fjords?": 'A'
            }
            # Game loop
            for question, answers in questions.items():
                print(question)
                for num, ans in answers.items():
                    print(f"{num}: {ans}")
                user_answer = input("Your answer (A/B/C/D): ").upper()
                if user_answer == correct_answers[question]:
                    print("Correct! :)")
                    python_coins += 134 * lvl
                    print(f"You have {python_coins} Python coins.")
                    lvl += 1
                else:
                    print(f" Incorrect! The correct answer was {correct_answers[question]}.")
                    print("Game Over!")
                    break

            print(f" Final Score: {python_coins} Python coins.")

        if quiz_quest == 3:
            python_coins = 0
            lvl = 1
            # Cars quiz questions
            questions = {
                "Which country is home to the car brand Ferrari?": {
                    'A': 'France',
                    'B': 'Germany',
                    'C': 'Italy',
                    'D': 'Spain'
                },
                "Which company produces the Mustang?": {
                    'A': 'Chevrolet',
                    'B': 'Dodge',
                    'C': 'Ford',
                    'D': 'Tesla'
                },
                "Which car logo features a bull?": {
                    'A': 'Lamborghini',
                    'B': 'Porsche',
                    'C': 'Ferrari',
                    'D': 'Bugatti'
                },
                "What does 'SUV' stand for?": {
                    'A': 'Street Utility Vehicle',
                    'B': 'Standard Urban Van',
                    'C': 'Sport Utility Vehicle',
                    'D': 'Super Upgraded Van'
                },
                "Which brand is known for its luxury and the Spirit of Ecstasy ornament?": {
                    'A': 'Rolls-Royce',
                    'B': 'Bentley',
                    'C': 'Jaguar',
                    'D': 'Mercedes-Benz'
                },
                "Which German carmaker owns Audi, Porsche, and Bugatti?": {
                    'A': 'Volkswagen',
                    'B': 'BMW',
                    'C': 'Opel',
                    'D': 'Mercedes'
                },
                "Which company makes the hybrid car Prius?": {
                    'A': 'Toyota',
                    'B': 'Honda',
                    'C': 'Nissan',
                    'D': 'Hyundai'
                },
                "What type of engine does a Tesla use?": {
                    'A': 'Hybrid',
                    'B': 'Gasoline',
                    'C': 'Electric',
                    'D': 'Diesel'
                },
                "Which country manufactures Volvo cars?": {
                    'A': 'Norway',
                    'B': 'Sweden',
                    'C': 'Denmark',
                    'D': 'Germany'
                },
                "What is the term for the distance a car has driven?": {
                    'A': 'Mileage',
                    'B': 'Torque',
                    'C': 'Horsepower',
                    'D': 'RPM'
                },
                "Which of these is NOT an electric car brand?": {
                    'A': 'Tesla',
                    'B': 'Rivian',
                    'C': 'Lucid',
                    'D': 'Mazda'
                },
                "What does ABS stand for in vehicles?": {
                    'A': 'Automatic Brake System',
                    'B': 'Anti-lock Braking System',
                    'C': 'Advanced Braking Setup',
                    'D': 'All-wheel Brake Safety'
                },
                "What type of car is the Jeep Wrangler?": {
                    'A': 'Sedan',
                    'B': 'Coupe',
                    'C': 'Convertible',
                    'D': 'SUV'
                },
                "Which car brand uses a 3-pointed star as a logo?": {
                    'A': 'Peugeot',
                    'B': 'Subaru',
                    'C': 'Mercedes-Benz',
                    'D': 'Lexus'
                },
                "What is horsepower a measure of?": {
                    'A': 'Acceleration',
                    'B': 'Top speed',
                    'C': 'Engine power',
                    'D': 'Fuel efficiency'
                },
                "Which Japanese car company also makes musical instruments?": {
                    'A': 'Yamaha',
                    'B': 'Honda',
                    'C': 'Toyota',
                    'D': 'Mazda'
                }
            }
            # Cars correct quiz answers
            correct_answers = {
                "Which country is home to the car brand Ferrari?": 'C',
                "Which company produces the Mustang?": 'C',
                "Which car logo features a bull?": 'A',
                "What does 'SUV' stand for?": 'C',
                "Which brand is known for its luxury and the Spirit of Ecstasy ornament?": 'A',
                "Which German carmaker owns Audi, Porsche, and Bugatti?": 'A',
                "Which company makes the hybrid car Prius?": 'A',
                "What type of engine does a Tesla use?": 'C',
                "Which country manufactures Volvo cars?": 'B',
                "What is the term for the distance a car has driven?": 'A',
                "Which of these is NOT an electric car brand?": 'D',
                "What does ABS stand for in vehicles?": 'B',
                "What type of car is the Jeep Wrangler?": 'D',
                "Which car brand uses a 3-pointed star as a logo?": 'C',
                "What is horsepower a measure of?": 'C',
                "Which Japanese car company also makes musical instruments?": 'A'
            }
            # Game loop
            for question, answers in questions.items():
                print(question)
                for num, ans in answers.items():
                    print(f"{num}: {ans}")
                user_answer = input("Your answer (A/B/C/D): ").upper()
                if user_answer == correct_answers[question]:
                    print("Correct! :)")
                    python_coins += 134 * lvl
                    print(f"You have {python_coins} Python coins.")
                    lvl += 1
                else:
                    print(f" Incorrect! The correct answer was {correct_answers[question]}.")
                    print("Game Over! :(")
                    break

            print(f" Final Score: {python_coins} Python coins.")
    if menu_answer == 14:
        notes = dict()

        def add_note(title, text):
            notes[title] = text
            print("Note successfully added!")


        def update_notes():
            global notes
            with open('notes.json', 'r') as json_file:
                notes = json.load(json_file)


        def display_notes():
            update_notes()
            if len(notes) == 0:
                print("No notes yet.")
            else:
                for title, text in notes.items():
                    print(f"{title}: {text}")


        def delete_note(title):
            if title in notes.keys():
                del notes[title]
                print(f'Note "{title}" deleted')
            else:
                print('Note does not exist')


        def save_notes():
            with open("notes.json", "w") as file:
                json.dump(notes, file)


        def main():
            while True:
                print("1. Add a note\n2. View all notes\n3. Delete note\n4. Back to main menu")
                choice = input("Choose an option: ")
                if choice == "1":
                    note_title = input("Enter the note title: ")
                    note_text = input("Enter the note text: ")
                    add_note(note_title, note_text)
                    save_notes()
                elif choice == "2":
                    display_notes()
                elif choice == "3":
                    update_notes()
                    for title in notes.keys():
                        print(title)
                    title_to_del = input('Enter the title of the note to delete: ')
                    delete_note(title_to_del)
                    save_notes()
                elif choice == "4":
                    break
                else:
                    print("Invalid input. Please try again.")


        main()
    if menu_answer == 0:
        program_info = {
            "Creator": "Dmitrii Onoprienko",
            "When the creation started": "29 of April, 2025",
            "Feed back (telegram)": "@hakidima",
            "Helpers": "RTS school"
            }
        print("Program information:\n",
                "Creator\n",
                "When the creation started\n",
                "Feed back (telegram)\n",
                "Helpers")
        program_info_answer = input("Which one you want to know? ")
        print(program_info[program_info_answer])