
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
            print("[1] Display a Simple Text")
            print("[2] Display Multiple Lines")
            print("[3] Display Numbers")
            print("[4] Combine Text and Numbers")
            print("[5] Use Special Characters")
            print("[6] Use End Parameter")
            print("[7] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
                print("\n--- DISPLAY A SIMPLE TEXT ---")
                print("Hello World!")
                print("Explanation: The print() function displays text on the screen.")

            elif sub_choice == "2":
                print("\n--- DISPLAY MULTIPLE LINES ---")
                print("Welcome to Python!")
                print("This is a Print Statement.")
                print("Enjoy Learning!")
                print("Explanation: Multiple print() statements display text on separate lines.")

            elif sub_choice == "3":
                print("\n--- DISPLAY NUMBERS ---")
                print(100)
                print(250)
                print(500)
                print("Explanation: The print() function can also display numerical values.")

            elif sub_choice == "4":
                print("\n--- COMBINE TEXT AND NUMBERS ---")
                print("My age is", 19)
                print("My favorite number is", 7)
                print("Explanation: A comma allows us to display text and numbers together.")

            elif sub_choice == "5":
                print("\n--- SPECIAL CHARACTERS ---")
                print("Hello\nWorld!")
                print("Name:\tJuan")
                print("Explanation: \\n creates a new line, while \\t adds a tab space.")

            elif sub_choice == "6":
                print("\n--- END PARAMETER ---")
                print("Hello", end=" ")
                print("World!")
                print("Explanation: The end parameter changes what appears at the end of a print statement.")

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
            print("[7] Variables in Calculations")
            print("[8] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
                print("\n--- STRING VARIABLES ---")

                name = "Juan"
                print("Name:", name)

                print("Explanation: A string variable stores text or characters using double qoutation.")

            elif sub_choice == "2":
                print("\n--- INTEGER VARIABLES ---")

                age = 19
                year = 2026

                print("Age:", age)
                print("Year:", year)

                print("Explanation: An integer variable stores whole numbers.")

            elif sub_choice == "3":
                print("\n--- FLOAT VARIABLES ---")

                height = 1.75
                weight = 65.5

                print("Height:", height)
                print("Weight:", weight)

                print("Explanation: A float variable stores decimal numbers.")

            elif sub_choice == "4":
                print("\n--- MULTIPLE VARIABLES ---")

                name = "Juan"
                age = 19
                course = "BSIT"

                print("Name:", name)
                print("Age:", age)
                print("Course:", course)

                print("Explanation: Multiple variables can store different values.")

            elif sub_choice == "5":
                print("\n--- CHANGING VARIABLE VALUES ---")

                score = 50
                print("Original Score:", score)

                score = 95
                print("Updated Score:", score)

                print("Explanation: A variable's value can be changed by assigning a new value.")

            elif sub_choice == "6":
                print("\n--- USER INPUT VARIABLES ---")

                name = input("Enter your name: ")
                age = input("Enter your age: ")

                print("\nYour Name:", name)
                print("Your Age:", age)

                print("Explanation: Variables can store information entered by the user.")

            elif sub_choice == "7":
                print("\n--- VARIABLES IN CALCULATIONS ---")

                num1 = 20
                num2 = 10

                total = num1 + num2

                print("First Number:", num1)
                print("Second Number:", num2)
                print("Total:", total)

                print("Explanation: Variables can be used in mathematical operations.")

            elif sub_choice == "8":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice! Please select from 1-8.")


    elif choice == "3":
        print("\nYou selected Operators.")
        while True:
            print("\n====================================")
            print("              OPERATORS")
            print("====================================")
            print("[1] Arithmetic Operators")
            print("[2] Modulus Operator")
            print("[3] Exponentiation Operator")
            print("[4] Comparison Operators")
            print("[5] Logical Operators")
            print("[6] Assignment Operators")
            print("[7] Floor Division")
            print("[8] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
                print("\n--- ARITHMETIC OPERATORS ---")

                num1 = 20
                num2 = 10

                print("Addition:", num1 + num2)
                print("Subtraction:", num1 - num2)
                print("Multiplication:", num1 * num2)
                print("Division:", num1 / num2)

                print("Explanation: Arithmetic operators perform basic mathematical operations.")

            elif sub_choice == "2":
                print("\n--- MODULUS OPERATOR ---")

                num1 = 10
                num2 = 3

                print("Remainder:", num1 % num2)

                print("Explanation: The modulus operator (%) returns the remainder after division.")

            elif sub_choice == "3":
                print("\n--- EXPONENTIATION OPERATOR ---")

                num1 = 2
                num2 = 3

                print("Result:", num1 ** num2)

                print("Explanation: The exponentiation operator (**) raises a number to a power.")

            elif sub_choice == "4":
                print("\n--- COMPARISON OPERATORS ---")

                num1 = 10
                num2 = 5

                print("Equal:", num1 == num2)
                print("Not Equal:", num1 != num2)
                print("Greater Than:", num1 > num2)
                print("Less Than:", num1 < num2)
                print("Greater Than or Equal:", num1 >= num2)
                print("Less Than or Equal:", num1 <= num2)

                print("Explanation: Comparison operators compare two values and return True or False.")

            elif sub_choice == "5":
                print("\n--- LOGICAL OPERATORS ---")

                age = 20
                has_id = True

                print("AND:", age >= 18 and has_id == True)
                print("OR:", age >= 18 or has_id == False)
                print("NOT:", not has_id)

                print("Explanation: Logical operators combine or reverse conditions.")

            elif sub_choice == "6":
                print("\n--- ASSIGNMENT OPERATORS ---")

                number = 10
                print("Original Value:", number)

                number += 5
                print("After += 5:", number)

                number -= 3
                print("After -= 3:", number)

                number *= 2
                print("After *= 2:", number)

                print("Explanation: Assignment operators update the value of a variable.")

            elif sub_choice == "7":
                print("\n--- FLOOR DIVISION ---")

                num1 = 17
                num2 = 5

                print("Floor Division:", num1 // num2)

                print("Explanation: Floor division (//) divides two numbers and rounds the result down to a whole number.")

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
            print("[1] Simple If Statement")
            print("[2] If-Else Statement")
            print("[3] If-Elif-Else Statement")
            print("[4] Nested If Statement")
            print("[5] Even or Odd Checker")
            print("[6] Positive, Negative, or Zero")
            print("[7] Age Eligibility Checker")
            print("[8] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
                print("\n--- SIMPLE IF STATEMENT ---")

                age = 20

                if age >= 18:
                    print("You are eligible.")

                print("Explanation: An if statement executes code only when its condition is True.")

            elif sub_choice == "2":
                print("\n--- IF-ELSE STATEMENT ---")

                age = int(input("Enter your age: "))

                if age >= 18:
                    print("You are an adult.")
                else:
                    print("You are a minor.")

                print("Explanation: If-else provides two possible outcomes depending on the condition.")

            elif sub_choice == "3":
                print("\n--- IF-ELIF-ELSE STATEMENT ---")

                score = int(input("Enter your score: "))

                if score >= 90:
                    print("Grade: Excellent")
                elif score >= 80:
                    print("Grade: Very Good")
                elif score >= 75:
                    print("Grade: Passed")
                else:
                    print("Grade: Failed")

                print("Explanation: Elif allows Python to check multiple conditions.")

            elif sub_choice == "4":
                print("\n--- NESTED IF STATEMENT ---")

                age = int(input("Enter your age: "))
                has_id = input("Do you have an ID? (yes/no): ")

                if age >= 18:
                    if has_id == "yes":
                        print("You are allowed to enter.")
                    else:
                        print("You need an ID.")
                else:
                    print("You are not old enough.")

                print("Explanation: A nested if is an if statement placed inside another if statement.")

            elif sub_choice == "5":
                print("\n--- EVEN OR ODD CHECKER ---")

                number = int(input("Enter a number: "))

                if number % 2 == 0:
                    print("The number is EVEN.")
                else:
                    print("The number is ODD.")

                print("Explanation: The modulus operator checks the remainder when divided by 2.")

            elif sub_choice == "6":
                print("\n--- POSITIVE, NEGATIVE, OR ZERO ---")

                number = int(input("Enter a number: "))

                if number > 0:
                    print("The number is POSITIVE.")
                elif number < 0:
                    print("The number is NEGATIVE.")
                else:
                    print("The number is ZERO.")

                print("Explanation: Conditional statements compare the number to zero.")

            elif sub_choice == "7":
                print("\n--- AGE ELIGIBILITY CHECKER ---")

                age = int(input("Enter your age: "))

                if age >= 18:
                    print("You are eligible to vote.")
                else:
                    print("You are not yet eligible to vote.")

                print("Explanation: The program checks whether the user's age meets the requirement.")

            elif sub_choice == "8":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice! Please select from 1-8.")


    elif choice == "5":
        print("\nYou selected Loops.")
        while True:
            print("\n====================================")
            print("               LOOPS")
            print("====================================")
            print("[1] Basic For Loop")
            print("[2] Basic While Loop")
            print("[3] Using Range()")
            print("[4] Counting Numbers")
            print("[5] Countdown")
            print("[6] Nested For Loop")
            print("[7] Multiplication Table")
            print("[8] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
                print("\n--- BASIC FOR LOOP ---")

                for i in range(5):
                    print("Hello World!")

                print("Explanation: A for loop repeats a block of code a specific number of times.")

            elif sub_choice == "2":
                print("\n--- BASIC WHILE LOOP ---")

                count = 1

                while count <= 5:
                    print("Count:", count)
                    count += 1

                print("Explanation: A while loop repeats as long as its condition is True.")

            elif sub_choice == "3":
                print("\n--- USING RANGE() ---")

                for i in range(1, 6):
                    print(i)

                print("Explanation: range() generates a sequence of numbers for the loop.")

            elif sub_choice == "4":
                print("\n--- COUNTING NUMBERS ---")

                for i in range(1, 11):
                    print(i)

                print("Explanation: The for loop counts from 1 to 10.")

            elif sub_choice == "5":
                print("\n--- COUNTDOWN ---")

                for i in range(10, 0, -1):
                    print(i)

                print("START!")

                print("Explanation: A negative step makes the loop count backward.")

            elif sub_choice == "6":
                print("\n--- NESTED FOR LOOP ---")

                for i in range(1, 4):
                    for j in range(1, 4):
                        print("*", end=" ")
                    print()

                print("Explanation: A nested loop is a loop inside another loop.")

            elif sub_choice == "7":
                print("\n--- MULTIPLICATION TABLE ---")

                number = int(input("Enter a number: "))

                for i in range(1, 11):
                    print(number, "x", i, "=", number * i)

                print("Explanation: A loop can perform repeated calculations.")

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
            print("[3] Changing List Elements")
            print("[4] Adding Items to a List")
            print("[5] Removing Items from a List")
            print("[6] Finding List Length")
            print("[7] Looping Through a List")
            print("[8] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
                print("\n--- CREATING A LIST ---")

                fruits = ["Apple", "Banana", "Orange", "Mango"]

                print("Fruits:", fruits)

                print("Explanation: A list stores multiple items in a single variable.")

            elif sub_choice == "2":
                print("\n--- ACCESSING LIST ELEMENTS ---")

                fruits = ["Apple", "Banana", "Orange", "Mango"]

                print("First Fruit:", fruits[0])
                print("Second Fruit:", fruits[1])
                print("Third Fruit:", fruits[2])

                print("Explanation: List indexes start at 0. Each item has its own position.")

            elif sub_choice == "3":
                print("\n--- CHANGING LIST ELEMENTS ---")

                fruits = ["Apple", "Banana", "Orange"]

                print("Original List:", fruits)

                fruits[1] = "Grapes"

                print("Updated List:", fruits)

                print("Explanation: You can change an item by assigning a new value to its index.")

            elif sub_choice == "4":
                print("\n--- ADDING ITEMS TO A LIST ---")

                fruits = ["Apple", "Banana"]

                print("Original List:", fruits)

                fruits.append("Orange")
                print("After Append:", fruits)

                fruits.insert(1, "Mango")
                print("After Insert:", fruits)

                print("Explanation: append() adds an item at the end, while insert() adds an item at a specific position.")

            elif sub_choice == "5":
                print("\n--- REMOVING ITEMS FROM A LIST ---")

                fruits = ["Apple", "Banana", "Orange", "Mango"]

                print("Original List:", fruits)

                fruits.remove("Banana")
                print("After Remove:", fruits)

                fruits.pop()
                print("After Pop:", fruits)

                print("Explanation: remove() deletes a specific value, while pop() removes an item using its index or the last item by default.")

            elif sub_choice == "6":
                print("\n--- FINDING LIST LENGTH ---")

                fruits = ["Apple", "Banana", "Orange", "Mango"]

                print("Fruits:", fruits)
                print("Number of Fruits:", len(fruits))

                print("Explanation: len() counts how many items are inside a list.")

            elif sub_choice == "7":
                print("\n--- LOOPING THROUGH A LIST ---")

                fruits = ["Apple", "Banana", "Orange", "Mango"]

                for fruit in fruits:
                    print(fruit)

                print("Explanation: A for loop can display every item in a list.")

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
            print("[1] Defining a Function")
            print("[2] Calling a Function")
            print("[3] Functions with Parameters")
            print("[4] Multiple Parameters")
            print("[5] Functions with Return")
            print("[6] Functions with User Input")
            print("[7] Simple Calculator Function")
            print("[8] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
                print("\n--- DEFINING A FUNCTION ---")

                def greet():
                    print("Hello! Welcome to Python.")

                greet()

                print("Explanation: The def keyword is used to create a function.")

            elif sub_choice == "2":
                print("\n--- CALLING A FUNCTION ---")

                def welcome():
                    print("Welcome to our programming project!")

                welcome()
                welcome()

                print("Explanation: A function is called by writing its name followed by parentheses.")

            elif sub_choice == "3":
                print("\n--- FUNCTIONS WITH PARAMETERS ---")

                def greet(name):
                    print("Hello,", name)

                greet("Juan")

                print("Explanation: Parameters allow functions to receive information.")

            elif sub_choice == "4":
                print("\n--- MULTIPLE PARAMETERS ---")

                def student_info(name, age):
                    print("Name:", name)
                    print("Age:", age)

                student_info("Juan", 19)

                print("Explanation: A function can accept multiple parameters.")

            elif sub_choice == "5":
                print("\n--- FUNCTIONS WITH RETURN ---")

                def addition(num1, num2):
                    return num1 + num2

                result = addition(10, 20)

                print("Result:", result)

                print("Explanation: The return statement sends a value back to the function caller.")

            elif sub_choice == "6":
                print("\n--- FUNCTIONS WITH USER INPUT ---")

                def introduce():
                    name = input("Enter your name: ")
                    print("Hello,", name)
                    print("Welcome to Python programming!")

                introduce()

                print("Explanation: Functions can contain input statements to receive information from users.")

            elif sub_choice == "7":
                print("\n--- SIMPLE CALCULATOR FUNCTION ---")

                def calculator(num1, num2):
                    print("Addition:", num1 + num2)
                    print("Subtraction:", num1 - num2)
                    print("Multiplication:", num1 * num2)
                    print("Division:", num1 / num2)

                number1 = float(input("Enter first number: "))
                number2 = float(input("Enter second number: "))

                if number2 != 0:
                    calculator(number1, number2)
                else:
                    print("Cannot divide by zero.")

                print("Explanation: Functions can organize multiple operations into one reusable block of code.")

            elif sub_choice == "8":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice! Please select from 1-8.")


    elif choice == "8":
        print("\nYou selected User-Defined Programs.")
        while True:
            print("\n====================================")
            print("       USER-DEFINED PROGRAMS")
            print("====================================")
            print("[1] Run Your Own Program")
            print("[2] View Instructions")
            print("[3] Return to Main Menu")
            print("====================================")

            sub_choice = input("Enter your choice: ")

            if sub_choice == "1":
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

            elif sub_choice == "2":
                print("\n--- USER INSTRUCTIONS ---")
                print("1. Select Run Your Own Program.")
                print("2. Type your Python code.")
                print("3. Press ENTER on an empty line.")
                print("4. Your program will execute.")
                print("5. The output will appear on the screen.")

                print("\nExample:")
                print('print("Hello World!")')

            elif sub_choice == "3":
                print("\nReturning to Main Menu...")
                break

            else:
                print("\nInvalid choice! Please select from 1-3.")


    elif choice == "9":
        print("\nThank you for using Python Fundamentals!")
        break

    else:
        print("\nInvalid choice! Please select from 1-9.")
