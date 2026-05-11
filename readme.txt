GoMeowKu! 🐾
15-112 Final Project | Carnegie Mellon University
Created by Brian Wu

============================================================
PROJECT OVERVIEW
============================================================

GoMeowKu! is a cat-themed implementation of the classic board game Gomoku,
developed as the final project for Carnegie Mellon University’s 15-112:
Principles of Imperative Computation course.

This project was developed in an intensive 2-week sprint as part of the
course’s final deliverable, where students were expected to independently
design, architect, and implement a fully functional interactive application
using Python.

The goal was to create a polished game experience that demonstrates core
computer science concepts learned throughout the semester, including:

- Object-Oriented Programming
- Algorithmic Problem Solving
- Event-Driven Programming
- State Management
- Animation Systems
- AI Decision Making
- Data Structures
- User Interface Design

Rather than building a traditional Gomoku clone, this project reimagines
the game with a playful cat-themed aesthetic, player profiles, animated
gameplay interactions, and multiple AI difficulty levels.

============================================================
GAME FEATURES
============================================================

CORE GAMEPLAY
-------------
- Full 19x19 Gomoku board implementation
- Standard 5-in-a-row win detection
- Turn-based player interaction
- Hover move preview
- Stone placement animations
- Per-turn countdown timers
- Total game time tracking
- Move counting system
- Winner screen with game summary

AI DIFFICULTIES
---------------
Easy AI:
- Random move placement
- Simple casual opponent

Medium AI:
- Strategic scoring-based decision making
- Evaluates offensive and defensive opportunities
- Prioritizes blocking and expansion

Hard AI:
- Minimax algorithm with alpha-beta pruning
- Immediate win detection
- Defensive threat blocking
- Open-three prevention logic
- Positional heuristics
- Center-priority optimization

PLAYER PROFILE SYSTEM
---------------------
- Custom username input
- Persistent player profile tracking
- Win/loss statistics
- Level progression system
- Win/loss ratio calculation

UI FEATURES
-----------
- Custom cat-themed branding
- Animated title screen
- Hover-responsive buttons
- Minecraft-inspired splash text
- Settings page
- Opponent difficulty selection screen
- Winner page
- Return-to-main-menu functionality

============================================================
TECHNICAL IMPLEMENTATION
============================================================

LANGUAGE
--------
Python 3

LIBRARY
-------
cmu_graphics

CONCEPTS USED
-------------
- Classes and Objects
- Lists
- Sets
- Dictionaries
- Nested Loops
- Event Handlers
- State Machines
- Recursive Search
- Heuristic Evaluation
- Minimax Search
- Alpha-Beta Pruning
- Collision Detection
- Animation Timing
- Grid Coordinate Mapping

============================================================
PROJECT STRUCTURE
============================================================

Main Components:
- Start Page System
- Settings/Profile System
- Opponent Selection System
- Game Board Rendering
- AI Logic Engine
- Timer Management
- Move Validation
- Win Detection
- Winner Screen
- Game Reset / Replay System

Key Functions:
--------------
onAppStart()
Handles initialization of all game systems.

gameStartPageDraw()
Renders the main menu.

settingsPageDraw()
Handles player profile customization.

opponentPageDraw()
Displays AI difficulty selection.

gameBoardDraw()
Renders the full interactive board.

makeEasyAIMove()
Random AI logic.

makeMediumAIMove()
Scoring-based AI logic.

makeHardAIMove()
Minimax-based advanced AI.

checkWin()
Detects 5-in-a-row victories.

updateKittenStats()
Tracks player progression.

resetGame()
Resets game state for rematches.

============================================================
DESIGN DECISIONS
============================================================

Several design decisions were intentionally made:

1. CAT THEME
------------
The project uses a playful cat aesthetic to make the experience feel more
personal and memorable rather than creating a generic board game clone.

2. MULTIPLE AI LEVELS
---------------------
Difficulty scaling allows both casual and experienced players to enjoy the
game.

3. HARD AI STRATEGY
-------------------
The hardest AI uses a combination of:
- Minimax search
- Threat detection
- Defensive blocking
- Positional scoring

This makes gameplay significantly more challenging while remaining performant
within the constraints of Python and a course project timeline.

4. PROFILE TRACKING
-------------------
Adding persistent player stats creates replay value and a sense of progression.

============================================================
CHALLENGES FACED
============================================================

This project was developed under a strict 2-week sprint timeline, creating
multiple technical challenges:

- Designing a full event-driven game architecture
- Implementing multiple AI systems
- Debugging board coordinate logic
- Managing multiple app states cleanly
- Building timer systems
- Handling animation timing
- Implementing winner transitions
- Maintaining game reset functionality

One planned feature that was partially explored but ultimately not fully
implemented was animated cat sprite idle animations due to compatibility
issues between image handling and CMU Graphics timing systems.

============================================================
HOW TO RUN
============================================================

Requirements:
- Python 3
- cmu_graphics installed

Install:
pip install cmu-graphics

Run:
python main.py

============================================================
CONTROLS
============================================================

Mouse:
------
- Click buttons to navigate menus
- Click board cells to place stones

Keyboard:
---------
SPACE:
- Start from title screen

S:
- Open settings menu

ENTER:
- Confirm username in settings

BACKSPACE:
- Delete characters while typing username

============================================================
ACADEMIC CONTEXT
============================================================

This project was created as the final project for:

Carnegie Mellon University
15-112: Principles of Imperative Computation

15-112 is an introductory computer science course emphasizing:
- computational problem solving
- abstraction
- algorithm design
- program correctness
- debugging
- software design principles

This final project served as a culmination of those concepts through the
independent design and implementation of a complete software application.

============================================================
AUTHOR
============================================================

Brian Wu
Carnegie Mellon University
Information Systems

============================================================
FINAL NOTE
============================================================

GoMeowKu! was built as both a technical challenge and a creative exercise.

While developed within a fast-paced 2-week academic sprint, the project
demonstrates interactive game design, AI logic implementation, and software
engineering principles learned throughout 15-112.

Thanks for playing. 🐾
