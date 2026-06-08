# Snake Water Gun Pro

A feature-rich command-line implementation of the classic Snake-Water-Gun game built with Python. This project extends the traditional game by incorporating intelligent AI behavior, persistent player statistics, achievement tracking, and detailed match analytics.

---

## Overview

Snake Water Gun Pro is designed to demonstrate core Python programming concepts including:

* Object-oriented thinking and modular design
* File handling and JSON data storage
* Algorithmic game logic
* User input validation
* Statistical analysis
* AI-based decision making
* Data persistence across sessions

The application provides an engaging gameplay experience while maintaining clean and scalable code architecture.

---

## Key Features

### Intelligent Gameplay

* Classic Snake-Water-Gun mechanics
* Configurable number of rounds
* Dynamic scoring system
* Match result evaluation

### Difficulty Levels

#### Easy Mode

Computer selects moves randomly.

#### Medium Mode

Computer analyzes player move history and predicts the most likely next move, then chooses an optimal counter strategy.

### Persistent Player Profiles

Player data is automatically stored and loaded using JSON.

Tracked statistics include:

* Total matches played
* Wins
* Losses
* Draws
* Win percentage

### Achievement System

Players unlock achievements based on total wins.

| Achievement | Requirement |
| ----------- | ----------- |
| Beginner    | 0–9 Wins    |
| Challenger  | 10+ Wins    |
| Warrior     | 20+ Wins    |
| Champion    | 50+ Wins    |
| Legend      | 100+ Wins   |

### Match Analytics

Every round records:

* Player choice
* Computer choice
* Round outcome

At the end of each match, a complete summary is displayed.

### Automatic Data Saving

Player progress is automatically saved after every completed match, ensuring no statistics are lost between sessions.

---

## Technology Stack

| Technology      | Purpose                   |
| --------------- | ------------------------- |
| Python 3        | Core Programming Language |
| JSON            | Persistent Data Storage   |
| Random Module   | Computer Move Generation  |
| Datetime Module | Timestamp Generation      |
| OS Module       | File Management           |

---

## Project Structure

```text
Snake-Water-Gun-Pro/
│
├── main.py
├── players.json
├── README.md
│
└── assets/
    └── screenshots/
```

---

## Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/snake-water-gun-pro.git
```

### Navigate to the Project Directory

```bash
cd snake-water-gun-pro
```

### Run the Application

```bash
python main.py
```

---

## Game Rules

| Scenario       | Result     |
| -------------- | ---------- |
| Snake vs Water | Snake Wins |
| Water vs Gun   | Water Wins |
| Gun vs Snake   | Gun Wins   |
| Same Choice    | Draw       |

---

## Sample Gameplay

```text
========================================
SNAKE WATER GUN PRO
========================================

Enter your name: Adya

Difficulty Levels
1. Easy
2. Medium

Choose difficulty (1/2): 2

Number of rounds: 3

----- Round 1 -----
Choose Snake(s), Water(w), Gun(g): s

You      : Snake
Computer : Water

You Win!
```

---

## AI Strategy

The Medium AI mode introduces predictive gameplay by analyzing the player's move history.

Example:

```text
Player History:
s, s, g, s, w, s

Most Frequent Move:
Snake

Computer Counter:
Gun
```

This creates a more competitive experience compared to random move selection.

---

## Future Enhancements

Planned improvements include:

* Hard Difficulty (Machine Learning Based)
* Global Leaderboard System
* Multiplayer Mode
* Graphical User Interface (Tkinter/PyQt)
* Sound Effects and Animations
* SQLite Database Integration
* User Authentication
* Online Multiplayer Support
* Tournament and Ranking System

---

## Learning Outcomes

This project demonstrates practical knowledge of:

* Python Functions
* Dictionaries and Lists
* Conditional Logic
* Exception Handling
* JSON Serialization
* File Operations
* Data Analysis
* Algorithm Design
* Basic Artificial Intelligence Concepts

---

## Contributing

Contributions are welcome.

To contribute:

1. Fork the repository
2. Create a new feature branch
3. Commit your changes
4. Push the branch
5. Submit a Pull Request

---

## License

This project is released under the MIT License.

---

## Author

**Adyashit**

Python Developer | Software Engineering Enthusiast

If you found this project useful, consider giving it a ⭐ on GitHub.
