# Augmenting Self-Learning Agent in First-Person Shooter Game Using Reinforcement Learning

A comprehensive implementation of an intelligent agent trained with **Proximal Policy Optimization (PPO)** to play a Wolfenstein 3D-like game environment with multiple levels of increasing complexity.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Citation](#citation)
- [Authors](#authors)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Game Levels](#game-levels)
- [Results](#results)
- [Technical Details](#technical-details)
- [References](#references)
- [License](#license)

## Overview

This project demonstrates the effectiveness of utilizing Reinforcement Learning (RL) combined with the Proximal Policy Optimization (PPO) algorithm to train an agent capable of playing a Wolfenstein 3D-like game with multiple levels. The agent exhibits exceptional performance in relation to reward accumulation, time efficiency, and overall effectiveness across different game scenarios. The implementation showcases marked enhancements in reward curves, strategic navigation, and expeditious level completion through advanced techniques such as reward shaping and curriculum learning.

### Key Technologies

- **Reinforcement Learning Algorithm**: Proximal Policy Optimization (PPO)
- **Game Engine**: Custom Wolfenstein 3D-like implementation using Raycasting Algorithm
- **Deep Learning Framework**: PyTorch
- **Environment Standard**: OpenAI Gym API
- **Training Techniques**: Reward Shaping, Curriculum Learning, Generalized Advantage Estimation (GAE)

## Features

- ✅ Multi-level game environments with progressive difficulty
- ✅ PPO-based deep reinforcement learning implementation
- ✅ Curriculum learning for complex tasks
- ✅ Reward shaping for improved training convergence
- ✅ Both training and testing modes with customizable episodes
- ✅ Real-time performance visualization and metrics
- ✅ Modular architecture for extensibility

## Citation

If you use this project in your research or work, please cite it as follows:

```bibtex
@mastersthesis{singh_etal_2023,
  author = {Singh, Samrat and Neupane, Skein and Pandey, Sushant and Joshi, Yachu Raja},
  title = {Augmenting Self-Learning Agent in First-Person Shooter Game Using Reinforcement Learning},
  school = {Institute of Engineering, Tribhuvan University},
  year = {2023},
  month = {April}
}
```

**Reference**: Available at [Tribhuvan University E-Library](https://elibrary.tucl.edu.np/)

## Authors

- **Skein Neupane** (PUL075BEI037) - Institute of Engineering, Tribhuvan University
- **Samrat Singh** (PUL075BEI031) - Institute of Engineering, Tribhuvan University
- **Sushant Pandey** (PUL075BEI045) - Institute of Engineering, Tribhuvan University
- **Yachu Raja Joshi** (PUL075BEI048) - Institute of Engineering, Tribhuvan University

**Supervisor**: Assistant Professor Prakash Chandra Prasad, Department of Electronics and Computer Engineering, Pulchowk Campus, IOE, TU

## Requirements

- Python 3.7+
- PyTorch
- NumPy
- OpenAI Gym
- Pygame (for rendering)

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd wolfenstein-rl-main
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Game Levels

1. Basic
2. Defend The Center
3. Deadly Corridor

## Modes:

1. Train ( Training The Model )
2. Test ( Testing The Model )

## Deadly Skills:

1. Easy → 1
2. Medium → 2
3. Hard → 3

## Results:

### Basic Level:

![Basic Final Result](./gif/basic.gif)

### Defend Level:

![Defend Final Result](./gif/defend.gif)

### Deadly-Corridor Level w/ Sparse Reward:

![Sparse Reward Result](./gif/deadly-sparse.gif)

### Deadly-Corridor Level w/ Reward Shaping & Curriculum Learning:

![Deadly Final Result](./gif/deadly-final.gif)

## Plots:

### Basic

![Episode Reward Plot](./plot/basic-plot-1.png)

<p align=center>
    <em>Fig: Basic Level Episode Length & Reward Plot</em>
</p>

![Loss Plot](./plot/basic-plot-2.png)

<p align=center>
    <em>Fig: Basic Level Loss Plot</em>
</p>

### Defend

![Episode Reward Plot](./plot/defend-plot-1.png)

<p align=center>
    <em>Fig: Defend Level Episode Length & Reward Plot</em>
</p>

![Loss Plot](./plot/defend-plot-2.png)

<p align=center>
    <em>Fig: Defend Level Loss Plot</em>
</p>

### Deadly

![Episode Reward Plot](./plot/deadly-plot-1.png)

<p align=center>
    <em>Fig: Deadly Level Episode Length & Reward Plot</em>
</p>

![Loss Plot](./plot/deadly-plot-2.png)

<p align=center>
    <em>Fig: Deadly Level Loss Plot</em>
</p>

## Technical Details

### Background

Reinforcement Learning (RL) is a powerful machine learning technique in which an agent learns to solve a problem by interacting with its environment. Through a system of rewards and punishments, agents learn to make decisions that maximize rewards and minimize negative consequences. RL is rapidly becoming a prominent area of research, with a growing number of applications in a wide range of fields.

One area where RL has shown particular promise is in the development of first-person shooter (FPS) bot artificial intelligence. In FPS games, RL has the potential to create diverse behaviors without the need for explicit coding. Unlike traditional arcade games, FPS games offer a more realistic study environment for RL, with 3D graphics and partially viewable states.

Furthermore, FPS games directly simulate reality from a first-person perspective, presenting agents with new, competitive objectives like navigating and shooting. The ability to manage these objectives is highly desired for general intelligence. The availability of well-designed game environments also accelerates the development of RL algorithms.

### Problem Statement

Training agents to operate successfully in 3D games based on raw pixel inputs is a difficult task and a growing area of interest in AI research. Adding AI to games can improve Non-Player Character (NPC) intelligence and balance game complexity. This project focuses on training agents in a First-Person Shooting (FPS) game environment with three different levels, each with different objectives and finish conditions.

### Objectives

The objectives of this project are:

- Implement RL algorithm for FPS games
- Train an agent to navigate game environment and compete against human players or in-game agents
- Explore and compare different RL algorithms for optimization
- Evaluate and analyze agent's performance and behavior in various game scenarios
- Investigate the impact of different reward functions on the learning process and performance
- Investigate the use of curriculum learning to design a training curriculum that gradually increases task complexity

### Applications

This project has a wide range of applications in various fields:

- **Gaming**: Development of more advanced and engaging video games with smarter in-game agents
- **Security**: Potential to use intelligent agents for security and surveillance
- **VR/AR**: Use of intelligent agents in virtual reality and augmented reality applications for training and simulation
- **Autonomous Robots**: Development of autonomous robots that can learn and adapt to new environments
- **Real-World Problems**: Application of reinforcement learning to real-world problems beyond gaming, such as traffic management or financial trading
- **IEEE ViZDoom Competitions**: Agents trained in an FPS environment can compete in multiplayer death match FPS games

### Game Rendering Technique

The game uses the **Raycasting Algorithm**, a 2D-to-3D rendering technique popularized by games like Wolfenstein 3D. This technique creates a 3D first-person perspective view from a 2D top-down representation of the game world. The raycasting algorithm works by:

1. Casting rays from the player's position outward
2. Determining where each ray intersects with walls in the game world
3. Rendering vertical wall slices at each screen position based on the distance to the intersection point
4. Applying texture mapping to create realistic wall appearances

### Proximal Policy Optimization (PPO)

PPO is a state-of-the-art policy gradient method that is simpler to implement and tune compared to Trust Region Policy Optimization (TRPO). Key features include:

- **Clipped Objective**: Uses a clipped surrogate objective to prevent destructively large policy updates
- **Value Function**: Employs a separate value network for advantage estimation
- **Generalized Advantage Estimation (GAE)**: Uses GAE for variance reduction and efficient advantage computation
- **Actor-Critic Architecture**: Combines policy network (actor) and value network (critic) for stable training

### Reward Shaping

Reward shaping techniques are employed to improve training convergence:

- **Exploration Bonus**: Encourages the agent to explore the environment
- **Action Penalty**: Penalizes excessive or inefficient actions
- **Goal-Oriented Rewards**: Provides rewards for progress toward objectives
- **Sparse to Dense Reward Transition**: Gradually transitions from sparse to dense rewards

### Curriculum Learning

Curriculum learning is used to train on progressively harder tasks:

- **Easy Level**: Basic navigation and simple combat scenarios
- **Medium Level**: More complex navigation with moderate enemy difficulty
- **Hard Level**: Complex environments with challenging enemy interactions

## CLI Commands:

### Basic & Defend:

### 1. Train Model:

```bash
python3 ./main.py --level { basic | defend } --train
```

### 2. Test Model:

```bash
python3 ./main.py --level { basic | defend } --test --steps { steps }
```

### Deadly:

### Valid Skill Level:

1. Easy
2. Medium
3. Hard

### 1. Train Model w/o Curriculum Learning:

```bash
python3 ./main.py --level defend --train --skill { skill }
```

### 2. Train Model w/ Curriculum Learning:

```bash
python3 ./main.py --level defend --train --skill { skill } --curr
```

### 3. Testing Model:

```bash
python3 ./main.py --level defend --test --skill { skill } --steps { steps }
```

## Valid Level Mode Command:

1. --level basic --train
2. --level basic --test --steps { steps }
3. --level defend --train
4. --level defend --test --steps { steps }
5. --level deadly --train --skill { skill }
6. --level deadly --train --skill { skill } --curr
7. --level deadly --test --skill { skill } --steps { steps }

## Examples:

### 1. To _train_ the model on basic level:

```bash
python3 ./main.py --level basic --train
```

### 2. To _test_ the model trained for _200000_ steps on _DEFEND_ level:

```bash
python3 ./main.py --level defend --test --steps 200000
```

### 3. To _train_ the model on _DEADLY_ level on _medium_ mode w/o Curriculum Learning:

```bash
python3 ./main.py --level deadly --train --skill 2
```

### 4. To _train_ the model on _DEADLY_ level on _hard_ mode w/ Curriculum Learning:

```bash
python3 ./main.py --level deadly --train --skill 3 --curr
```

### 5. To _test_ the model trained for _70000_ steps on _DEADLY_ level on _EASY_ mode:

```bash
python3 ./main.py --level deadly --test --skill 1 --steps 700000
```

_Note: Curriculum Learning is only available if a model has been trained on the previous difficulty mode i.e. Curriculum Learning on Hard mode is only available if a model is available for Medium mode._

## References

[1] Schulman, J., Wolski, F., Dhariwal, P., Radford, A., & Klimov, O. (2017). Proximal Policy Optimization Algorithms. *arXiv preprint arXiv:1707.06347*.

[2] Mnih, V., Kavukcuoglu, K., & Silver, D. (2013). Playing Atari with Deep Reinforcement Learning. *arXiv preprint arXiv:1312.5602*.

[3] Watkins, C. J., & Dayan, P. (1992). Q-learning. *Machine learning*, 8(3-4), 279-292.

[4] Berner, C., Jaderberg, M., Lacoste, A., Hilton, J., Leibo, J. Z., Moreau, T., & Huszár, F. (2019). Emergent Tool Use From Multi-Agent Autocurricula. *arXiv preprint arXiv:1909.07528*.

[5] Sutton, R. S., & Barto, A. G. (2018). *Reinforcement learning: An introduction* (2nd ed.). MIT press.

[6] Van Hasselt, H., Guez, A., & Silver, D. (2016). Deep reinforcement learning with double Q-learning. In *AAAI* (pp. 2094-2100).

[7] Wang, Z., Schaul, T., Hessel, M., Hasselt, H., Lanctot, M., & Freitas, N. D. (2015). Dueling Network Architectures for Deep Reinforcement Learning. *arXiv preprint arXiv:1511.06581*.

[8] Hessel, M., Modayil, J., Van Hasselt, H., Schaul, T., Ostrovski, G., Dabney, W., ... & Singh, R. (2017). Rainbow: Combining Improvements in Deep Reinforcement Learning. *arXiv preprint arXiv:1710.02298*.

[9] Kempka, M., Wydmuch, M., Tychala, A., & Jaśkowski, W. (2016). Vizdoom: A doom-based AI research platform for visual reinforcement learning. In *2016 IEEE Conference on Computational Intelligence and Games (CIG)* (pp. 1-8). IEEE.

[10] OpenAI. (2016). OpenAI Gym. Retrieved from https://gym.openai.com/

[11] Plappert, M., Houthooft, R., Wang, J., Irpan, A., Ray, A., King, P., ... & Abbeel, P. (2016). Parameter Space Noise for Exploration. *arXiv preprint arXiv:1706.02405*.

[12] Espeholt, L., Soyer, H., Munos, R., Simonyan, K., Mnih, V., Ward, T., ... & Islam, R. (2018). IMPALA: Scalable distributed deep-RL with importance weighted actor-learner architectures. In *International Conference on Machine Learning* (pp. 1407-1416). PMLR.

## License

This project is available at [Tribhuvan University E-Library](https://elibrary.tucl.edu.np/) and is subject to institutional policies.

The code in this repository is provided for educational and research purposes. For any commercial use or distribution, please contact the authors and the Department of Electronics and Computer Engineering, Pulchowk Campus, Institute of Engineering, Tribhuvan University.

### Copyright Notice

The author has agreed that the Library, Department of Electronics and Computer Engineering, Pulchowk Campus, Institute of Engineering may make this report freely available for inspection. Moreover, the author has agreed that permission for extensive copying of this project report for scholarly purposes may be granted by the supervisors who supervised the project work recorded herein or, in their absence, by the Head of the Department wherein the project report was done. It is understood that the recognition will be given to the author of this report and to the Department of Electronics and Computer Engineering, Pulchowk Campus, Institute of Engineering in any use of the material of this project report.

Copying or publication or other use of this report for financial gain without approval of the Department of Electronics and Computer Engineering, Pulchowk Campus, Institute of Engineering and author's written permission is prohibited.

Request for permission to copy or to make any other use of the material in this report in whole or in part should be addressed to:

```
Head
Department of Electronics and Computer Engineering
Pulchowk Campus
Institute of Engineering
Tribhuvan University
Lalitpur, Nepal
```

## Project Structure

```
wolfenstein-rl-main/
├── main.py                 # Main entry point
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
│
├── rl/                    # Reinforcement Learning module
│   ├── __init__.py
│   ├── config.py          # Configuration settings
│   ├── train.py           # Training scripts
│   ├── test.py            # Testing scripts
│   │
│   ├── core/              # Core RL algorithms
│   │   ├── __init__.py
│   │   └── ppo.py         # PPO implementation
│   │
│   ├── env/               # Game environments
│   │   ├── __init__.py
│   │   ├── basic.py       # Basic level environment
│   │   ├── defend.py      # Defend the center environment
│   │   └── deadly.py      # Deadly corridor environment
│   │
│   └── common/            # Common utilities
│       ├── __init__.py
│       ├── callback.py    # Training callbacks
│       ├── rollout_buffer.py # Experience replay buffer
│       └── utils.py       # Utility functions
│
├── src/                   # Game source code
│   ├── __init__.py
│   ├── argsparser.py      # Command-line argument parsing
│   ├── base.py            # Base game classes
│   ├── enemy.py           # Enemy/NPC implementation
│   ├── font.py            # Font rendering
│   ├── game_utils.py      # Game utilities
│   ├── player.py          # Player character
│   ├── screen.py          # Screen rendering
│   └── textures.py        # Texture management
│
├── images/                # Image assets
│   ├── sprites/           # Sprite assets
│   └── textures/          # Texture assets
│
├── gif/                   # Result demonstrations
│   ├── basic.gif
│   ├── defend.gif
│   ├── deadly-sparse.gif
│   └── deadly-final.gif
│
└── plot/                  # Training result plots
    ├── basic-plot-1.png
    ├── basic-plot-2.png
    ├── defend-plot-1.png
    ├── defend-plot-2.png
    ├── deadly-plot-1.png
    └── deadly-plot-2.png
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## Acknowledgments

We extend our deepest gratitude to:

- Assistant Professor Prakash Chandra Prasad for his exceptional guidance and support
- Faculty members of the Department of Electronics and Computer Engineering for providing resources and facilities
- Colleagues and classmates for their valuable assistance
- Our families and friends for their unwavering support throughout this project

## Contact

For questions, suggestions, or contributions, please contact the authors through the Institute of Engineering, Tribhuvan University or through the project repository.

---

**Last Updated**: April 2023  
**Project Status**: Completed  
**Institution**: Institute of Engineering, Tribhuvan University
