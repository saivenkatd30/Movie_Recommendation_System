class Movie:
    def __init__(self, title, genre, min_age):
        self.title = title
        self.genre = genre
        self.min_age = min_age

    def display(self):
        print(self.title)


movies = [
    # Happy
    Movie("Inside Out", "Happy", 0),
    Movie("Paddington 2", "Happy", 0),
    Movie("Home Alone", "Happy", 0),
    Movie("The Mask", "Happy", 13),
    Movie("The Hangover", "Happy", 18),

    # Sad
    Movie("Coco", "Sad", 0),
    Movie("Taare Zameen Par", "Sad", 0),
    Movie("The Pursuit of Happyness", "Sad", 13),
    Movie("The Green Mile", "Sad", 16),
    Movie("Manchester by the Sea", "Sad", 18),

    # Romantic
    Movie("Enchanted", "Romantic", 0),
    Movie("The Princess Bride", "Romantic", 0),
    Movie("10 Things I Hate About You", "Romantic", 13),
    Movie("The Notebook", "Romantic", 16),
    Movie("Titanic", "Romantic", 16),

    # Bored
    Movie("Finding Nemo", "Bored", 0),
    Movie("Jumanji", "Bored", 0),
    Movie("The Jungle Book", "Bored", 0),
    Movie("Life of Pi", "Bored", 13),
    Movie("Mad Max: Fury Road", "Bored", 18),

    # Angry
    Movie("The Incredibles", "Angry", 0),
    Movie("Spider-Man: Homecoming", "Angry", 13),
    Movie("Black Panther", "Angry", 13),
    Movie("John Wick", "Angry", 18),
    Movie("Gladiator", "Angry", 18),

    # Scared
    Movie("Monster House", "Scared", 0),
    Movie("Coraline", "Scared", 13),
    Movie("A Quiet Place", "Scared", 16),
    Movie("The Conjuring", "Scared", 18),
    Movie("Get Out", "Scared", 18)
]
print("\n===== MOVIE RECOMMENDER =====")
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print(f"\nWelcome, {name}!")

while True:
    
    print("1. Happy")
    print("2. Sad")
    print("3. Romantic")
    print("4. Bored")
    print("5. Angry")
    print("6. Scared")
    print("7. Exit")

    choice = input("Select your mood: ")

    moods = {
        "1": "Happy",
        "2": "Sad",
        "3": "Romantic",
        "4": "Bored",
        "5": "Angry",
        "6": "Scared"
    }

    if choice == "7":
        print("Thank you for using Movie Recommender!")
        break

    elif choice in moods:
        found = False

        print(f"\n{name} (age {age}), feeling {moods[choice]}? Try these movies:")
       
        for movie in movies:
            if movie.genre == moods[choice] and age >= movie.min_age:
                movie.display()
                found = True

        if found == False:
            print("No movies found for your age.")

    else:
        print("Invalid choice. Try again.")
