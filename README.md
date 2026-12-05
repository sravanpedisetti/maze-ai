# Maze AI - Reinforecement Learning

A Python-based maze navigation project that uses Q-Learning to train an agent to reach a goal

## Features:
Maze environment with start, goal, paths, and walls

- Q-Learning-based agent training

- Exploration and exploitation using epsilon-greedy action selection

- Graphical visualization using Tkinter

- Training performance graphs using Matplotlib

- Agent movement and reset functionality

### Technologies Used:
- Python 
- Q-learning
- Tkinter
- Matplotlib

How to Run
1. Install Python
2. Install Matplotlib: 
    **pip install matplotlib**
3. Run the program: 
    **python maze.py**
4. Enter the maze dimensions and maze layout when prompted

## Maze Symbols
| Symbol | Meaning |
|:---:|---|
| 'S' | Starting position |
| 'G' | Goal position |
| '.' | Open path |
| '#' | Wall |

#### Learning Method
The agent uses Q-learning to learn which actions are useful in each maze position through repeated training episodes.
