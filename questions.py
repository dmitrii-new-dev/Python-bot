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
#Cars quiz questions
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
#Cars correct quiz answers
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
#Game loop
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
