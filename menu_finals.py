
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

    elif choice == "3":
        print("\nYou selected Operators.")

    elif choice == "4":
        print("\nYou selected Conditionals.")

    elif choice == "5":
        print("\nYou selected Loops.")

    elif choice == "6":
        print("\nYou selected Lists.")

    elif choice == "7":
        print("\nYou selected Functions.")

    elif choice == "8":
        print("\nYou selected User-Defined Programs.")

    elif choice == "9":
        print("\nThank you for using Python Fundamentals!")
        break

    else:
        print("\nInvalid choice! Please select from 1-9.")
