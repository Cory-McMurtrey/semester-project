# semester-project
Pong Game – Python & Pygame
Overview

This project is a recreation of the classic arcade game Pong, developed using Python and the Pygame library.

The goal of this project was to build an interactive game while applying object-oriented programming concepts, including classes, inheritance, encapsulation, and modular code organization.

The game supports both single-player mode against an AI opponent and local two-player mode.

Features
Single-Player Mode: Play against a computer-controlled AI opponent.
Two-Player Mode: Play locally with another person.
AI Opponent: The computer paddle tracks the ball's vertical position to attempt to return it.
Ball Physics: The ball bounces off walls and paddles, with its vertical direction changing based on where it hits the paddle.
Scoreboard: Keeps track of both players' scores.
Winning Condition: The first player to reach 3 points wins.
Game States: Includes a main menu, active gameplay, and a game-over screen.
Rematch Option: Restart a match without closing the application.

Technologies Used
Python
Pygame
Object-Oriented Programming (OOP)

Installation and Setup
1. Clone the Repository
git clone YOUR_GITHUB_REPOSITORY_URL
2. Navigate to the Project Folder
cd YOUR_PROJECT_FOLDER
3. Install Pygame
pip install pygame
4. Run the Game
python main.py

Replace main.py with the name of your Python file if it is different.

How to Play
Main Menu

When the game launches, select a game mode:

Key	Game Mode
1	Single Player (W/S vs AI)
2	Two Players (W/S vs Up/Down Arrow Keys)
Controls

Player 1

W – Move Up
S – Move Down

Player 2

Up Arrow – Move Up
Down Arrow – Move Down

Game Rules
Return the ball using your paddle.
Prevent the ball from passing your side of the screen.
Score a point when your opponent misses the ball.
First player to reach 3 points wins.

Game Over
SPACE – Start a rematch.
M – Return to the main menu.

Code Structure
The project uses object-oriented programming to organize the different components of the game.

Class	Responsibility
GameSprite	Base class for game objects and shared sprite properties.
BasePaddle	Parent class containing shared paddle functionality and screen boundary restrictions.
HumanPaddle	Handles keyboard-controlled paddle movement.
AIPaddle	Handles computer-controlled paddle movement.
Ball	Controls ball movement, wall collisions, paddle collisions, and scoring detection.
Scoreboard	Tracks player scores, checks winning conditions, and displays scores.
PongGame	Manages the game window, game states, events, updates, rendering, and main game loop.
Object-Oriented Programming

One of the main goals of this project was to practice object-oriented programming.

Inheritance: HumanPaddle and AIPaddle inherit shared functionality from BasePaddle, which itself inherits from GameSprite.

Encapsulation: Each class manages its own responsibilities. For example, the Ball class handles ball movement and collisions, while the Scoreboard manages scoring.

Polymorphism: Both paddle classes implement their own update() methods, allowing them to have different movement behaviors while sharing a common parent class.

Future Improvements

Some features that could be added in future versions include:

Increasing ball speed as the match progresses.
Adding sound effects for collisions and scoring.
Adding additional difficulty settings for the AI.
Improving the game's visual design and animations.
Adding a pause menu.

Author
Cory McMurtrey
Developed as an individual semester project for a programming course.

Project: Pong Game
Language: Python
Library: Pygame
