import random
import datetime
import getpass

# ---------------- ADMIN CREDENTIALS ---------------- #
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "1234"

# ---------------- DATA ---------------- #
categories = {
    "Sports": {
        "subjects": ["Virat Kohli", "Local football team"],
        "actions": ["wins", "destroys", "launches"],
        "places": ["the stadium", "during live match"]
    },
    "Campus": {
        "subjects": ["University student", "CSE department"],
        "actions": ["cancels", "organizes", "forgets"],
        "places": ["the final exam", "inside classroom"]
    }
}

generated_headlines = set()

# ---------------- FUNCTIONS ---------------- #

def admin_login():
    attempts = 3
    while attempts > 0:
        username = input("Enter username: ")
        password = getpass.getpass("Enter password: ")

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            print("Login successful!\n")
            return True
        else:
            attempts -= 1
            print(f"Wrong credentials! Attempts left: {attempts}")

    print("Access denied. Too many failed attempts.")
    return False


def generate_headline(category_name):
    data = categories[category_name]
    subject = random.choice(data["subjects"])
    action = random.choice(data["actions"])
    place = random.choice(data["places"])
    return f"BREAKING NEWS: {subject} {action} {place}!"


def save_to_file(headline):
    time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("fake_news.txt", "a") as file:
        file.write(f"[{time}] {headline}\n")


def view_saved_news():
    try:
        with open("fake_news.txt", "r") as file:
            print("\n---- Saved Headlines ----")
            print(file.read())
    except FileNotFoundError:
        print("No saved headlines found.")


def clear_file():
    open("fake_news.txt", "w").close()
    print("All saved headlines cleared.")


def show_menu():
    print("\n📰 ADMIN PANEL")
    print("1. Generate News")
    print("2. View Saved News")
    print("3. Clear Saved News")
    print("4. Logout")


# ---------------- MAIN PROGRAM ----- LOKNATH 73----------- #

if admin_login():

    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            print("\nSelect Category:")
            for i, category in enumerate(categories.keys(), 1):
                print(f"{i}. {category}")

            try:
                cat_choice = int(input("Choose category number: "))
                category_name = list(categories.keys())[cat_choice - 1]
            except:
                print("Invalid category!")
                continue

            headline = generate_headline(category_name)

            if headline in generated_headlines:
                print("Duplicate headline generated. Try again.")
            else:
                generated_headlines.add(headline)
                print("\n" + headline)
                save_to_file(headline)

        elif choice == "2":
            view_saved_news()

        elif choice == "3":
            clear_file()

        elif choice == "4":
            print("Logging out...")
            break

        else:
            print("Invalid choice.")
