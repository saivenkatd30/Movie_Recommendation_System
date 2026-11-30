# 🎬 Movie Recommendation System Using Python

A simple, menu-driven command-line application that recommends movies based on the user's **age** and current **mood**. Built with core Python concepts: classes, lists, dictionaries, loops and conditional statements.

---

## 📌 Table of Contents

- [About the Project](#-about-the-project)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Tech Stack](#-tech-stack)
- [Getting Started](#-getting-started)
- [Sample Run](#-sample-run)
- [Project Structure](#-project-structure)
- [Code Overview](#-code-overview)
- [Movie Dataset](#-movie-dataset)
- [Limitations](#-limitations)
- [Future Enhancements](#-future-enhancements)
- [Author](#-author)

---

## 📖 About the Project

Choosing a movie can be difficult, and not every movie is suitable for every age group. This project solves that with a small program that asks for the user's name and age, lets them pick a mood, and then shows only the movies that match **both** the mood and the age.

It was developed as a college project to demonstrate practical use of Python programming concepts.

## ✨ Features

- 🎭 **Six mood categories:** Happy, Sad, Romantic, Bored, Angry and Scared
- 🔞 **Age-based filtering:** only movies whose minimum age is less than or equal to the user's age are shown
- 🎯 **Mood-based recommendations** from a predefined collection of 30 movies
- 🧱 **Object-Oriented Programming** using a `Movie` class
- 🔁 **Interactive menu** that runs inside a `while` loop
- 🚪 **Exit option** to quit the program
- ⚠️ **Invalid choice handling:** an incorrect menu option shows a message and asks again

## ⚙️ How It Works

```
Start
  │
  ▼
Enter name ──► Enter age
  │
  ▼
┌─► Display mood menu (1–6, or 7 to exit)
│        │
│        ▼
│   Select a mood
│        │
│        ▼
│   Filter movies by mood and minimum age
│        │
│        ▼
│   Display suitable movie names
│        │
└────────┘  (choose another mood)

Option 7 ──► Exit message ──► End
```

## 🛠️ Tech Stack

| Item     | Details                          |
|----------|----------------------------------|
| Language | Python 3                         |
| Libraries| None (uses only built-in features) |
| Interface| Command line (terminal)          |

## 🚀 Getting Started

### Prerequisites

- [Python 3](https://www.python.org/downloads/) installed on your system

Check your version:

```bash
python --version
```

### Installation and Run

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/<your-repository-name>.git
   ```

2. **Go to the project folder**

   ```bash
   cd <your-repository-name>
   ```

3. **Run the program**

   ```bash
   python project.py
   ```

   On some systems, use `python3 project.py` instead.

## 💻 Sample Run

The example below shows how a session looks for a user named Alice, aged 15, who selects the Happy mood and then exits:

```
===== MOVIE RECOMMENDER =====
Enter your name: Alice
Enter your age: 15

Welcome, Alice!
1. Happy
2. Sad
3. Romantic
4. Bored
5. Angry
6. Scared
7. Exit
Select your mood: 1

Alice (age 15), feeling Happy? Try these movies:
Inside Out
Paddington 2
Home Alone
The Mask
1. Happy
2. Sad
3. Romantic
4. Bored
5. Angry
6. Scared
7. Exit
Select your mood: 7
Thank you for using Movie Recommender!
```

## 📁 Project Structure

```
.
├── project.py    # Complete source code of the application
└── README.md     # Project documentation
```

## 🧩 Code Overview

| Section | Description |
|---------|-------------|
| `Movie` class | Stores `title`, `genre` and `min_age` in its constructor, and has a `display()` method that prints the title |
| Movie dataset | A list named `movies` containing 30 `Movie` objects (5 per mood) |
| User input | `input()` for the name and `int(input())` for the age |
| Mood dictionary | `moods` maps the menu choices `"1"` to `"6"` to mood names |
| Filtering logic | `movie.genre == moods[choice] and age >= movie.min_age` selects suitable movies |
| Main loop | `while True:` repeats the menu until the user enters `7`, which exits with `break` |
| Invalid input | The `else` branch prints "Invalid choice. Try again." |

## 🎞️ Movie Dataset

Each movie has a minimum age. Movies are shown only if the user's age is **greater than or equal to** that value.

| Mood | Movies (minimum age) |
|------|----------------------|
| 😊 Happy | Inside Out (0), Paddington 2 (0), Home Alone (0), The Mask (13), The Hangover (18) |
| 😢 Sad | Coco (0), Taare Zameen Par (0), The Pursuit of Happyness (13), The Green Mile (16), Manchester by the Sea (18) |
| 💕 Romantic | Enchanted (0), The Princess Bride (0), 10 Things I Hate About You (13), The Notebook (16), Titanic (16) |
| 😐 Bored | Finding Nemo (0), Jumanji (0), The Jungle Book (0), Life of Pi (13), Mad Max: Fury Road (18) |
| 😠 Angry | The Incredibles (0), Spider-Man: Homecoming (13), Black Panther (13), John Wick (18), Gladiator (18) |
| 😨 Scared | Monster House (0), Coraline (13), A Quiet Place (16), The Conjuring (18), Get Out (18) |

## ⚠️ Limitations

- Uses a predefined movie dataset
- No external movie API integration
- Does not display posters, ratings or descriptions
- Recommendations depend only on mood and age
- Does not store user preferences
- Entering a non-numeric age will cause an error, as the age is not validated

## 🔮 Future Enhancements

- [ ] Integrate the TMDB API for real-time movie information
- [ ] Display movie posters, ratings and descriptions
- [ ] Add language and genre filters
- [ ] Introduce user accounts and preference storage
- [ ] Implement advanced recommendation algorithms
- [ ] Develop a web-based application
- [ ] Provide personalised recommendations based on viewing history
- [ ] Add input validation for age

## 👤 Author

**Your Name**
GitHub: [saivenkatd30](https://github.com/saivenkatd30)