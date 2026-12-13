name = input("what do i call you?: ")
print(f"Hello, {name}")
proceed = input("do you wish to proceed woth the program?(y/n): ")
if proceed == "y":
    print("loading....")
else:
    print("terminating program...")
    exit()
while True:
    print("\n====================================")
    print("       PYTHON FUNDAMENTALS")
    print("         INTERACTIVE MENU")
    print("====================================")
    print("[1] Print Statements")
    print("[2] Variables")
    print("[3] Operators")
    print("[4] Conditionals")
    print("[5] Loops")
    print("[6] Lists")
    print("[7] Functions")
    print("[8] User-Defined Programs")
    print("[9] Exit")
    print("====================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\nYou selected Print Statements.")
        while True:
            print("\n====================================")
            print("        PRINT STATEMENTS")
            print("====================================")
            print("[1] Basic Print Statement")
            print("[2] Printing Multiple Statements")
            print("[3] Printing Text and Numbers")
            print("[4] New Line Character (\\n)")
            print("[5] Tab Character (\\t)")
            print("[6] Using Quotation Marks (\\\")")
            print("[7] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
                print("\n--- BASIC PRINT STATEMENT ---")

                print("hello, world")

                print("Explanation: The print() function displays text or information on the screen. Text must be placed inside quotation marks.")

            elif sub_choice == "2":
                print("\n--- PRINTING MULTIPLE STATEMENTS ---")

                print("My name is AJ.")
                print("I am a BSIT student.")
                print("I am learning Python.")

                print("Explanation: Using multiple print() statements displays each statement on a separate line.")

            elif sub_choice == "3":
                print("\n--- PRINTING TEXT AND NUMBERS ---")

                print("My age is", 18)
                print("My favorite number is", 7)

                print("Explanation: The print() function can display both text and numbers. A comma separates the values.")

            elif sub_choice == "4":
                print("\n--- NEW LINE CHARACTER ---")

                print("My name is AJ,\nI am a BSIT student,\nI am 18 years old.")

                print("Explanation: The \\n escape character moves the following text to a new line without using multipe print function.")

            elif sub_choice == "5":
                print("\n--- TAB CHARACTER ---")

                print("\tMy name is AJ.")
                print("\tThe pogi programmer.")

                print("Explanation: The \\t escape character adds a tab space before the text.")

            elif sub_choice == "6":
                print("\n--- USING QUOTATION MARKS ---")

                print("\"Poging Programmer\"")

                print("Explanation: The backslash (\\) allows quotation marks to appear inside a string.")

            elif sub_choice == "7":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice! Please select from 1-7.")


    elif choice == "2":
        print("\nYou selected Variables.")
        while True:         
            print("\n====================================")
            print("             VARIABLES")
            print("====================================")
            print("[1] String Variables")
            print("[2] Integer Variables")
            print("[3] Float Variables")
            print("[4] Multiple Variables")
            print("[5] Changing Variable Values")
            print("[6] User Input Variables")
            print("[7] Checking Data Types")
            print("[8] String Concatenation")
            print("[9] Updating Variable Values")
            print("[10] Return to Main Menu")
            print("====================================")


            sub_choice = input("Enter your choice: ")

            
            if sub_choice == "1":
                print("\n--- STRING VARIABLES ---")

                name = "AJ"
                country = "Philippines"
                school = "DLL"

                print("Name:", name)
                print("Country:", country)
                print("School:", school)

                print("Explanation: A string variable stores text or characters inside quotation marks.")

            elif sub_choice == "2":
                print("\n--- INTEGER VARIABLES ---")

                age = 18
                cash = 2000
                year = 2026

                print("Age:", age)
                print("Cash:", cash)
                print("Year:", year)

                print("Explanation: An integer variable stores whole numbers without decimal places.")

            elif sub_choice == "3":
                print("\n--- FLOAT VARIABLES ---")

                money = 1000.2
                height = 162.5
                weight = 78.5

                print("Money:", money)
                print("Height:", height)
                print("Weight:", weight)

                print("Explanation: A float variable stores numbers with decimal places.")

            elif sub_choice == "4":
                print("\n--- MULTIPLE VARIABLES ---")

                name = "AJ"
                age = 18
                course = "BSIT"
                cash = 2000

                print("Name:", name)
                print("Age:", age)
                print("Course:", course)
                print("Cash:", cash)

                print("Explanation: A program can use multiple variables to store different information.")

            elif sub_choice == "5":
                print("\n--- CHANGING VARIABLE VALUES ---")

                money = 1000
                print("Original Money:", money)

                money = 1500
                print("Updated Money:", money)

                print("Explanation: You can change a variable's value by assigning a new value to it.")

            elif sub_choice == "6":
                print("\n--- USER INPUT VARIABLES ---")

                name = input("Enter your name: ")
                print("Hello,", name)

                print("Explanation: The input() function allows the user to enter information, which can be stored in a variable.")

            elif sub_choice == "7":
                print("\n--- CHECKING DATA TYPES ---")

                name = "AJ"
                age = 18
                money = 1000.2

                print("Name:", name)
                print("Data Type:", type(name))

                print("Age:", age)
                print("Data Type:", type(age))

                print("Money:", money)
                print("Data Type:", type(money))

                print("Explanation: The type() function identifies the data type stored in a variable.")

            elif sub_choice == "8":
                print("\n--- STRING CONCATENATION ---")

                hobbies = ""

                first = input("What are your hobbies?: ")
                hobbies += first + ", "

                second = input("What else?: ")
                hobbies += second + ", "

                third = input("What else?: ")
                hobbies += third

                print("Your hobbies are:", hobbies)

                print("Explanation: String concatenation joins text together using the + operator.")

            elif sub_choice == "9":
                print("\n--- UPDATING VARIABLE VALUES ---")

                total = 0

                for i in range(3):
                    number = float(input("Enter a number: "))
                    total += number

                print("Current Total:", total)

                print("Explanation: The += operator adds a value to the existing value of a variable.")

            elif sub_choice == "10":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice! Please select from 1-10.")


    elif choice == "3":
        print("\nYou selected Operators.")
        while True:
            print("\n====================================")
            print("             OPERATORS")
            print("====================================")
            print("[1] Addition and Subtraction")
            print("[2] Multiplication and Division")
            print("[3] Floor Division")
            print("[4] Modulus Operator")
            print("[5] Exponentiation Operator")
            print("[6] Comparing Numbers")
            print("[7] Comparing Strings")
            print("[8] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            
            if sub_choice == "1":
                print("\n--- ADDITION AND SUBTRACTION ---")

                a = 9
                b = 9

                print("First Number:", a)
                print("Second Number:", b)
                print("Addition:", a + b)
                print("Subtraction:", a - b)

                print("Explanation: The + operator adds two numbers, while the - operator subtracts them.")

            elif sub_choice == "2":
                print("\n--- MULTIPLICATION AND DIVISION ---")

                a = 9
                b = 9

                print("First Number:", a)
                print("Second Number:", b)
                print("Multiplication:", a * b)
                print("Division:", a / b)

                print("Explanation: The * operator multiplies two numbers, while the / operator divides them.")

            elif sub_choice == "3":
                print("\n--- FLOOR DIVISION ---")

                a = 17
                b = 5

                print("First Number:", a)
                print("Second Number:", b)
                print("Floor Division:", a // b)

                print("Explanation: The // operator divides two numbers and removes the decimal part by rounding down.")

            elif sub_choice == "4":
                print("\n--- MODULUS OPERATOR ---")

                a = 10
                b = 3

                print("First Number:", a)
                print("Second Number:", b)
                print("Remainder:", a % b)

                print("Explanation: The % operator gives the remainder after division.")

            elif sub_choice == "5":
                print("\n--- EXPONENTIATION OPERATOR ---")

                a = 2
                b = 3

                print("Base:", a)
                print("Exponent:", b)
                print("Result:", a ** b)

                print("Explanation: The ** operator raises a number to a power. For example, 2 ** 3 means 2 x 2 x 2.")

            elif sub_choice == "6":
                print("\n--- COMPARING NUMBERS ---")

                x = 5
                y = 23

                print("X:", x)
                print("Y:", y)

                print("X < Y:", x < y)
                print("X > Y:", x > y)
                print("X <= Y:", x <= y)
                print("X >= Y:", x >= y)

                print("Explanation: Relational operators compare two numbers and return True or False.")

            elif sub_choice == "7":
                print("\n--- COMPARING STRINGS ---")

                pass1 = "pogi123"
                pass2 = "pogi123"

                print("First Password:", pass1)
                print("Second Password:", pass2)

                print("Equal:", pass1 == pass2)
                print("Not Equal:", pass1 != pass2)

                print("Explanation: The == operator checks if two strings have the same value, while != checks if they are different.")

            elif sub_choice == "8":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice! Please select from 1-8.")



    elif choice == "4":
        print("\nYou selected Conditionals.")
        while True:
            print("\n====================================")
            print("            CONDITIONALS")
            print("====================================")
            print("[1] Basic If Statement")
            print("[2] If-Else Statement")
            print("[3] If-Elif-Else Statement")
            print("[4] Nested If Statements")
            print("[5] Login Using Getpass")
            print("[6] Return to Main Menu")
            print("====================================")
            

            sub_choice = input("Enter your choice: ")


            if sub_choice == "1":
                print("\n--- BASIC IF STATEMENT ---")
            
                age = int(input("Enter your age: "))
            
                if age >= 18:
                    print("You are an adult.")
            
                print("Explanation: An if statement runs its code only when its condition is True.")
            
            elif sub_choice == "2":
                print("\n--- IF-ELSE STATEMENT ---")
            
                username = "user1"
                password = "pogi123"
            
                user = input("Enter username: ")
                pas = input("Enter password: ")
            
                if user == username and pas == password:
                    result = "Correct username and password."
                else:
                    result = "Access denied. Try again."
            
                print(result)
            
                print("Explanation: The if-else statement chooses between two possible results depending on whether the condition is True or False.")
            
            elif sub_choice == "3":
                print("\n--- IF-ELIF-ELSE STATEMENT ---")
            
                age = int(input("Enter your age: "))
            
                if age >= 0 and age <= 5:
                    result = "You are an INFANT"
                elif age >= 6 and age <= 12:
                    result = "You are a KID"
                elif age >= 13 and age <= 15:
                    result = "You are a PRE TEEN"
                elif age >= 16 and age <= 18:
                    result = "You are a TEENAGER"
                elif age >= 19 and age <= 29:
                    result = "You are in EARLY ADULTHOOD"
                elif age >= 30 and age <= 58:
                    result = "You are an ADULT"
                elif age >= 59 and age <= 150:
                    result = "You are a SENIOR"
                else:
                    result = "Invalid age!"
            
                print(result)
            
                print("Explanation: The elif statement checks additional conditions when the previous conditions are False. The else statement handles any remaining cases.")
            
            elif sub_choice == "4":
                print("\n--- NESTED IF STATEMENTS ---")
            
                age = int(input("Enter your age: "))
                employed = input("Are you employed? (y/n): ").lower()
                credit_score = int(input("Enter your credit score: "))
                income = float(input("Enter your yearly income: "))
                collateral = input("Do you have collateral? (y/n): ").lower()
            
                if age >= 21 and employed == "y":
                    if credit_score >= 750:
                        if income >= 100000:
                            product = "APPROVED at 4.5% interest"
                        else:
                            product = "APPROVED at 5.0% interest"
            
                    elif credit_score > 600 and credit_score < 750:
                        if income <= 40000:
                            product = "APPROVED at 9.5% interest"
                        elif collateral == "y":
                            product = "APPROVED at 7.0% interest"
                        else:
                            product = "APPROVED at 8.0% interest"
            
                    else:
                        product = "Rejected: credit score too low"
            
                else:
                    product = "Denied: failed baseline criteria"
            
                print(product)
            
                print("Explanation: A nested if statement is an if statement placed inside another if or else statement. It allows a program to check several conditions step by step.")
            
            elif sub_choice == "5":
                print("\n--- LOGIN USING GETPASS ---")
            
                import getpass
            
                username = "user1"
                password = "pogi123"
            
                user = input("Enter username: ")
                pas = getpass.getpass("Enter password: ")
            
                if user == username and pas == password:
                    result = "Correct username and password."
                else:
                    result = "Access denied. Try again."
            
                print(result)
            
                print("Explanation: The getpass module allows the user to enter a password without displaying the characters on the screen.")
            
            elif sub_choice == "6":
                print("\nReturning to Main Menu...")
                break
            
            else:
                print("\nInvalid choice! Please select from 1-6.")
            


    elif choice == "5":
        print("\nYou selected Loops.")
        while True:
            print("\n====================================")
            print("               LOOPS")
            print("====================================")
            print("[1] Basic For Loop")
            print("[2] Counter Loop")
            print("[3] Nested For Loops")
            print("[4] Star Pattern Using Loops")
            print("[5] Basic While Loop")
            print("[6] Break and Continue")
            print("[7] Login Attempts Using While Loop")
            print("[8] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")


            if sub_choice == "1":
                print("\n--- BASIC FOR LOOP ---")
            
                for x in range(5):
                    print("Pogi ako")
            
                print("Explanation: A for loop repeats a block of code for a specific number of times. The range(5) function repeats the statement five times.")
            
            elif sub_choice == "2":
                print("\n--- COUNTER LOOP ---")
            
                for x in range(1, 10):
                    print("Count:", x)
            
                print("Explanation: A counter loop uses a variable to keep track of each repetition. In this example, x starts at 1 and ends at 9.")
            
            elif sub_choice == "3":
                print("\n--- NESTED FOR LOOPS ---")
            
                for x in range(1, 6):
                    for y in range(1, 5):
                        print("Pogi ako", end=" - ")
                    print()
            
                print("Explanation: A nested loop is a loop inside another loop. The inner loop finishes all its repetitions before the outer loop moves to its next repetition.")
            
            elif sub_choice == "4":
                print("\n--- STAR PATTERN USING LOOPS ---")
            
                for x in range(1, 10):
                    for y in range(1, x + 1):
                        print("*", end="")
                    print()
            
                print("Explanation: Nested loops can create patterns. The outer loop controls the rows, while the inner loop controls how many stars appear in each row.")
            
            elif sub_choice == "5":
                print("\n--- BASIC WHILE LOOP ---")
            
                password = "pogi123"
            
                while True:
                    user_password = input("Enter password: ")
            
                    if user_password == password:
                        print("Welcome!")
                        break
                    else:
                        print("Wrong password. Try again.")
            
                print("Explanation: A while loop repeats code while a condition is True. The loop continues until the correct password is entered.")
            
            elif sub_choice == "6":
                print("\n--- BREAK AND CONTINUE ---")
            
                for x in range(1, 6):
                    if x == 3:
                        continue
            
                    if x == 5:
                        break
            
                    print("Number:", x)
            
                print("Explanation: The continue statement skips the current repetition, while break immediately stops the loop.")
            
            elif sub_choice == "7":
                print("\n--- LOGIN ATTEMPTS USING WHILE LOOP ---")
            
                from getpass import getpass
            
                islogin = False
                loginattempt = 0
            
                username_correct = "pogi"
                password_correct = "pogi123"
            
                while islogin == False:
                    username = input("Enter username: ")
                    password = getpass("Enter password: ")
            
                    if username == username_correct and password == password_correct:
                        print("Login successful!")
                        print("Total login attempts:", loginattempt)
                        islogin = True
                    else:
                        print("Incorrect username or password.")
                        loginattempt += 1
                        print("Total login attempts:", loginattempt)
            
                print("Explanation: A while loop can keep a program running until a condition is met. Here, the login process repeats until the correct username and password are entered.")
            
            elif sub_choice == "8":
                print("\nReturning to Main Menu...")
                break
            
            else:
                print("\nInvalid choice! Please select from 1-8.")
            


    elif choice == "6":
        print("\nYou selected Lists.")
        while True:
            print("\n====================================")
            print("                LISTS")
            print("====================================")
            print("[1] Creating a List")
            print("[2] Accessing List Elements")
            print("[3] List Slicing")
            print("[4] Adding Items to a List")
            print("[5] Removing Items from a List")
            print("[6] List Methods and Checking Items")
            print("[7] Interactive List Management")
            print("[8] Return to Main Menu")
            print("====================================")
            

            sub_choice = input("Enter your choice: ")

            
            if sub_choice == "1":
                print("\n--- CREATING A LIST ---")

                fruits = ["saging", "mangga", "kanin"]

                print("Fruits:", fruits)

                print("Explanation: A list stores multiple values in one variable. Items are separated by commas and placed inside square brackets.")

            elif sub_choice == "2":
                print("\n--- ACCESSING LIST ELEMENTS ---")

                fruits = ["saging", "mangga", "kanin"]

                print("Complete List:", fruits)
                print("First Item:", fruits[0])
                print("Second Item:", fruits[1])
                print("Third Item:", fruits[2])
                print("Last Item:", fruits[-1])

                print("Explanation: Each item has an index. Python starts counting at 0, while negative indexes access items from the end.")

            elif sub_choice == "3":
                print("\n--- LIST SLICING ---")

                fruits = ["saging", "mangga", "kanin", "niyog", "papaya"]

                print("Complete List:", fruits)
                print("First Three Items:", fruits[0:3])
                print("Last Three Items:", fruits[-3:])
                print("All Except Last Two:", fruits[:-2])

                print("Explanation: List slicing allows you to get a portion of a list. The ending index is not included in the result.")

            elif sub_choice == "4":
                print("\n--- ADDING ITEMS TO A LIST ---")

                fruits = ["saging", "mangga", "kanin"]

                print("Original List:", fruits)

                fruits.append("niyog")
                print("After Append:", fruits)

                fruits.insert(1, "kamatis")
                print("After Insert:", fruits)

                print("Explanation: The append() method adds an item to the end of a list, while insert() adds an item at a chosen index.")

            elif sub_choice == "5":
                print("\n--- REMOVING ITEMS FROM A LIST ---")

                passenger = ["ana", "ben", "carla", "dan"]

                print("Original Passengers:", passenger)

                passenger.remove("ben")
                print("After Remove:", passenger)

                removed = passenger.pop()
                print("Removed Last Passenger:", removed)
                print("Updated List:", passenger)

                removed = passenger.pop(0)
                print("Removed First Passenger:", removed)
                print("Updated List:", passenger)

                print("Explanation: The remove() method deletes an item by its value. The pop() method removes an item using its index, or removes the last item if no index is given.")

            elif sub_choice == "6":
                print("\n--- LIST METHODS AND CHECKING ITEMS ---")

                passenger = ["ana", "ben", "carla", "dan"]

                print("Passengers:", passenger)
                print("Number of Passengers:", len(passenger))
                print("Is Ana Onboard?", "ana" in passenger)

                passenger.reverse()
                print("Reversed List:", passenger)

                print("Explanation: The len() function counts the items in a list. The in operator checks if an item exists, while reverse() reverses the order of the list.")

            elif sub_choice == "7":
                print("\n--- INTERACTIVE LIST MANAGEMENT ---")

                games = []

                answer = input("Do you know any games? (yes/no): ").lower()

                if answer == "yes":
                    while True:
                        game = input("Game name: ")
                        games.append(game)

                        tuloy = input("Continue? (yes/no): ").lower()

                        if tuloy != "yes":
                            break

                print("Your Games:", games)

                print("Explanation: A list can store information entered by the user. This program uses append() to add game names and a while loop to allow repeated entries.")

            elif sub_choice == "8":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice! Please select from 1-8.")



    elif choice == "7":
        print("\nYou selected Functions.")
        while True:
            print("\n====================================")
            print("              FUNCTIONS")
            print("====================================")
            print("[1] Defining and Calling Functions")
            print("[2] Functions with Parameters")
            print("[3] Functions with Return Values")
            print("[4] Functions with Loops")
            print("[5] Functions with Calculations")
            print("[6] Using Multiple Functions in a Program")
            print("[7] Return to Main Menu")
            print("====================================")
            

            sub_choice = input("Enter your choice: ")


            if sub_choice == "1":
                print("\n--- DEFINING AND CALLING FUNCTIONS ---")
            
                def greet():
                    print("Hello! Welcome to Python.")
            
                greet()
            
                print("Explanation: A function is a reusable block of code. The def keyword creates a function, and writing its name followed by parentheses calls it.")
            
            elif sub_choice == "2":
                print("\n--- FUNCTIONS WITH PARAMETERS ---")
            
                def greet(name):
                    message = "Hello " + name + ", pogi mo po"
                    return message
            
                name = input("What's your name? ")
                print(greet(name))
            
                print("Explanation: A parameter is a variable written inside the function definition. An argument is the actual value passed when calling the function.")
            
            elif sub_choice == "3":
                print("\n--- FUNCTIONS WITH RETURN VALUES ---")
            
                def greet(name):
                    message = "Hello " + name + ", pogi mo po"
                    return message
            
                name = input("What's your name? ")
                result = greet(name)
            
                print(result)
            
                print("Explanation: The return statement sends a value back to the part of the program that called the function.")
            
            elif sub_choice == "4":
                print("\n--- FUNCTIONS WITH LOOPS ---")
            
                def box(number):
                    for x in range(number):
                        for y in range(number):
                            if x == 0 or y == 0 or x == number - 1 or y == number - 1:
                                print("*", end=" ")
                            else:
                                print(" ", end=" ")
                        print()
            
                box_size = int(input("Enter box size: "))
                box(box_size)
            
                print("Explanation: A function can contain loops. This function uses nested for loops to create a box pattern.")
            
            elif sub_choice == "5":
                print("\n--- FUNCTIONS WITH CALCULATIONS ---")
            
                def factorial(number):
                    result = 1
            
                    for i in range(1, number + 1):
                        result *= i
            
                    return result
            
                factorial_number = int(input("Enter a number for factorial: "))
                print("Factorial:", factorial(factorial_number))
            
                print("Explanation: A function can perform calculations and return the result. Factorial means multiplying a positive whole number by all the whole numbers below it down to 1.")
            
            elif sub_choice == "6":
                print("\n--- USING MULTIPLE FUNCTIONS IN A PROGRAM ---")
            
                anime = {
                    "One Piece": {
                        "Luffy": ["Captain of the Straw Hat Pirates", "Gum-Gum Fruit"],
                        "Zoro": ["Swordsman of the Straw Hat crew", "Three-Sword Style"]
                    },
                    "Naruto": {
                        "Naruto": ["Ninja who dreams of becoming Hokage", "Shadow Clone Jutsu"],
                        "Sasuke": ["Last of the Uchiha clan", "Sharingan"]
                    }
                }
            
                def show_character(name, info):
                    print("Character:", name)
                    print("Description:", info[0])
                    print("Power:", info[1])
            
                def search_character(search):
                    found = False
            
                    for title, characters in anime.items():
                        if search in characters:
                            print("Found in:", title)
                            show_character(search, characters[search])
                            found = True
            
                    if found == False:
                        print(search, "not found.")
            
                character_name = input("Enter character name to search: ")
                search_character(character_name)
            
                print("Explanation: A program can use several functions that work together. Each function handles a specific task, making the program easier to organize and understand.")
            
            elif sub_choice == "7":
                print("\nReturning to Main Menu...")
                break
            
            else:
                print("\nInvalid choice! Please select from 1-7.")
            
    elif choice == "8":
        print("\nYou selected User-Defined Programs.")
        while True:

            print("\n====================================")
            print("       USER-DEFINED PROGRAMS")
            print("====================================")
            print("[1] Games List Program")
            print("[2] Jeepney Passenger Management")
            print("[3] Anime Character Selector")
            print("[4] Box Pattern and Factorial")
            print("[5] Anime Database System")
            print("[6] Run Your Own Program")
            print("[7] View Instructions")
            print("[8] Return to Main Menu")
            print("====================================")
            
            sub_choice = input("Enter your choice: ")


            if sub_choice == "1":
                print("\n--- GAMES LIST PROGRAM ---")
            
                games = []
            
                answer = input("Do you know any games? (yes/no): ").lower()
            
                if answer == "yes":
                    while True:
                        game = input("Game name: ")
                        games.append(game)
            
                        tuloy = input("Continue? (yes/no): ").lower()
            
                        if tuloy != "yes":
                            break
            
                print("Your Games:", games)
            
                print("Explanation: This program uses a list to store game names. It also uses a while loop to allow the user to enter multiple games.")
            
            elif sub_choice == "2":
                print("\n--- JEEPNEY PASSENGER MANAGEMENT ---")
            
                passengers = []
                seats = 6
                fare = 13
                total = 0
            
                while True:
                    print("\nPassengers:", passengers)
                    print(len(passengers), "of", seats, "seats")
                    print("[1] Sakay")
                    print("[2] Priority Seat")
                    print("[3] Para po!")
                    print("[4] Baba sa likod")
                    print("[5] Baba sa harap")
                    print("[6] Seat Check")
                    print("[7] Exit")
            
                    choice = input("Choice: ")
            
                    if choice == "1":
                        if len(passengers) == seats:
                            print("Puno na!")
                        else:
                            name = input("Name: ")
                            passengers.append(name)
                            total += fare
                            print(name, "sumakay sa likod")
            
                    elif choice == "2":
                        if len(passengers) == seats:
                            print("Puno na!")
                        else:
                            name = input("Name: ")
                            passengers.insert(0, name)
                            total += fare
                            print(name, "took the priority seat")
            
                    elif choice == "3":
                        name = input("Who got off?: ")
                        if name in passengers:
                            passengers.remove(name)
                            print(name, "got off")
                        else:
                            print(name, "is not on this jeep.")
            
                    elif choice == "4":
                        if len(passengers) == 0:
                            print("No passengers onboard.")
                        else:
                            left = passengers.pop()
                            print(left, "got off at the back")
            
                    elif choice == "5":
                        if len(passengers) == 0:
                            print("No passengers onboard.")
                        else:
                            front = passengers.pop(0)
                            print(front, "got off at the front")
            
                    elif choice == "6":
                        for i in range(len(passengers)):
                            print("Seat", i + 1, passengers[i])
            
                    elif choice == "7":
                        print("Total fare:", total)
                        break
            
                    else:
                        print("Invalid choice.")
            
                print("Explanation: This program uses lists to manage passengers, conditionals to process choices, and loops to keep the menu running.")
            
            elif sub_choice == "3":
                print("\n--- ANIME CHARACTER SELECTOR ---")
            
                anime = {
                    "1": {
                        "1": {
                            "1": ["Tanjiro", "Sun Breathing"],
                            "2": ["Zenitsu", "Thunder Breathing"],
                            "3": ["Inosuke", "Beast Breathing"]
                        },
                        "2": {
                            "1": ["Goku", "Ultra Instinct"],
                            "2": ["Vegeta", "Ultra Ego"],
                            "3": ["Broly", "Legendary Super Saiyan"]
                        }
                    },
                    "2": {
                        "1": {
                            "1": ["Rudeus", "Water Emperor"],
                            "2": ["Sylphie", "Water Saint"],
                            "3": ["Eris", "Sword King"]
                        },
                        "2": {
                            "1": ["Ainz", "Magic Caster"],
                            "2": ["Albedo", "Magic Caster"],
                            "3": ["Shaltear", "Vampire Powers"]
                        }
                    }
                }
            
                genres = {"1": "Shonen", "2": "Isekai"}
            
                titles = {
                    "1": {"1": "Demon Slayer", "2": "Dragon Ball"},
                    "2": {"1": "Mushoku Tensei", "2": "Overlord"}
                }
            
                print("[1] Shonen")
                print("[2] Isekai")
                genre = input("Choose a genre: ")
            
                if genre in genres:
                    print("Selected:", genres[genre])
            
                    for key, title in titles[genre].items():
                        print("[" + key + "]", title)
            
                    title = input("Choose an anime: ")
            
                    if title in anime[genre]:
                        print("Selected:", titles[genre][title])
            
                        for key, character in anime[genre][title].items():
                            print("[" + key + "]", character[0])
            
                        character = input("Choose a character: ")
            
                        if character in anime[genre][title]:
                            details = anime[genre][title][character]
                            print("Character:", details[0])
                            print("Power:", details[1])
                        else:
                            print("Invalid character choice.")
                    else:
                        print("Invalid anime choice.")
                else:
                    print("Invalid genre choice.")
            
                print("Explanation: This program uses nested dictionaries to organize anime, characters, and their information. Conditional statements check the user's selections.")
            
            elif sub_choice == "4":
                print("\n--- BOX PATTERN AND FACTORIAL ---")
            
                def box(number):
                    for x in range(number):
                        for y in range(number):
                            if x == 0 or y == 0 or x == number - 1 or y == number - 1:
                                print("*", end=" ")
                            else:
                                print(" ", end=" ")
                        print()
            
                def factorial(number):
                    result = 1
            
                    for i in range(1, number + 1):
                        result *= i
            
                    return result
            
                box_size = int(input("Enter box size: "))
                box(box_size)
            
                factorial_number = int(input("Enter a number for factorial: "))
            
                if factorial_number < 0:
                    print("Factorial is not defined for negative numbers.")
                else:
                    print("Factorial:", factorial(factorial_number))
            
                print("Explanation: This program uses functions to organize two tasks. Nested loops create the box pattern, while a loop calculates the factorial.")
            
            elif sub_choice == "5":
                print("\n--- ANIME DATABASE SYSTEM ---")
            
                anime = {
                    "Old Anime": {
                        "One Piece": {
                            "Luffy": ["Captain of the Straw Hat Pirates", "Gum-Gum Fruit"],
                            "Zoro": ["Swordsman of the Straw Hat crew", "Three-Sword Style"],
                            "Nami": ["Navigator of the Straw Hat crew", "Clima-Tact"]
                        },
                        "Naruto": {
                            "Naruto": ["Ninja who dreams of becoming Hokage", "Shadow Clone Jutsu"],
                            "Sasuke": ["Last of the Uchiha clan", "Sharingan"]
                        }
                    },
                    "New Anime": {
                        "Re:Zero": {
                            "Subaru": ["Boy summoned to another world", "Return by Death"],
                            "Rem": ["Oni maid", "Oni power"]
                        },
                        "Slime": {
                            "Rimuru": ["Reincarnated as a slime", "Predator and Great Sage"]
                        }
                    }
                }
            
                def show_character(name, info):
                    print("Character:", name)
                    print("Description:", info[0])
                    print("Power:", info[1])
            
                def visit_anime():
                    categories = list(anime.keys())
            
                    for i in range(len(categories)):
                        print(i + 1, categories[i])
            
                    category_choice = input("Choose a category: ")
            
                    if category_choice.isdigit():
                        number = int(category_choice)
            
                        if 1 <= number <= len(categories):
                            category = categories[number - 1]
                            titles = list(anime[category].keys())
            
                            for i in range(len(titles)):
                                print(i + 1, titles[i])
            
                            title_choice = input("Choose an anime: ")
            
                            if title_choice.isdigit():
                                number = int(title_choice)
            
                                if 1 <= number <= len(titles):
                                    title = titles[number - 1]
                                    characters = anime[category][title]
                                    names = list(characters.keys())
            
                                    for i in range(len(names)):
                                        print(i + 1, names[i])
            
                                    character_choice = input("Choose a character: ")
            
                                    if character_choice.isdigit():
                                        number = int(character_choice)
            
                                        if 1 <= number <= len(names):
                                            name = names[number - 1]
                                            show_character(name, characters[name])
                                        else:
                                            print("Invalid character choice.")
                                    else:
                                        print("Please enter a number.")
                                else:
                                    print("Invalid anime choice.")
                            else:
                                print("Please enter a number.")
                        else:
                            print("Invalid category choice.")
                    else:
                        print("Please enter a number.")
            
                def show_all():
                    for category, titles in anime.items():
                        print("\n", category)
            
                        for title, characters in titles.items():
                            print(" ", title)
            
                            for name, info in characters.items():
                                show_character(name, info)
            
                def search_character(search):
                    found = False
            
                    for category, titles in anime.items():
                        for title, characters in titles.items():
                            if search in characters:
                                print("Found in:", title, "(" + category + ")")
                                show_character(search, characters[search])
                                found = True
            
                    if found == False:
                        print(search, "not found.")
            
                def add_character():
                    category = input("Enter category: ")
                    title = input("Enter anime title: ")
                    name = input("Character name: ")
                    description = input("Description: ")
                    power = input("Power: ")
            
                    if category not in anime:
                        anime[category] = {}
            
                    if title not in anime[category]:
                        anime[category][title] = {}
            
                    anime[category][title][name] = [description, power]
            
                    print(name, "was successfully added.")
            
                def count_characters():
                    count = 0
            
                    for titles in anime.values():
                        for characters in titles.values():
                            count += len(characters)
            
                    return count
            
                while True:
                    print("\n===== ANIME DATABASE =====")
                    print("[1] Visit an Anime")
                    print("[2] Show Everything")
                    print("[3] Search a Character")
                    print("[4] Add a Character")
                    print("[5] Count Characters")
                    print("[6] Exit")
            
                    choice = input("Choice: ")
            
                    if choice == "1":
                        visit_anime()
                    elif choice == "2":
                        show_all()
                    elif choice == "3":
                        name = input("Character name: ")
                        search_character(name)
                    elif choice == "4":
                        add_character()
                    elif choice == "5":
                        print("Total Characters:", count_characters())
                    elif choice == "6":
                        print("Exiting Anime Database...")
                        break
                    else:
                        print("Invalid choice.")
            
                print("Explanation: This program combines nested dictionaries, functions, loops, searching, and adding records to create an anime database.")
            
            elif sub_choice == "6":
                print("\n--- RUN YOUR OWN PROGRAM ---")
                print("Enter your Python code below.")
                print("Press ENTER on an empty line to execute.")
                print("------------------------------------")
            
                user_code = ""
            
                while True:
                    code_line = input()
            
                    if code_line == "":
                        break
            
                    user_code += code_line + "\n"
            
                if user_code.strip() == "":
                    print("No code was entered.")
                else:
                    print("\n--- PROGRAM OUTPUT ---")
            
                    try:
                        exec(user_code)
                    except Exception as error:
                        print("Error:", error)
            
                    print("\n--- PROGRAM FINISHED ---")
            
            elif sub_choice == "7":
                print("\n--- USER INSTRUCTIONS ---")
                print("1. Select a program from options 1-5 to view and run an activity.")
                print("2. Select Run Your Own Program to enter custom Python code.")
                print("3. Type your code one line at a time.")
                print("4. Press ENTER on an empty line to execute your code.")
                print("5. The program output will appear on the screen.")
            
            elif sub_choice == "8":
                print("\nReturning to Main Menu...")
                break
            
            else:
                print("\nInvalid choice! Please select from 1-8.")
            
    elif choice == "9":
        print("\nThank you for using Python Fundamentals!")
        break

    else:
        print("\nInvalid choice! Please select from 1-9.")
