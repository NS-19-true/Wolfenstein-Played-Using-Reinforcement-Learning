"""
Game Environments Package

This package contains OpenAI Gym compatible environment implementations for
the Wolfenstein 3D reinforcement learning project:

- basic: BasicEnv - Simple navigation and combat level
- defend: DefendEnv - Central position defense level
- deadly: DeadlyEnv - Complex corridor navigation with difficulty tiers

All environments implement the Gym interface:
- reset(): Initialize episode and return initial observation
- step(action): Execute action and return (obs, reward, done, info)
- render(): Display game view
- close(): Clean up resources

Observation Space: Box(84, 84, 1) - Grayscale 84x84 rendered frames
Action Space: Discrete(5) - Move forward, backward, strafe left/right, shoot

Each environment includes:
- Raycasting-based 3D rendering
- Enemy AI and pathfinding
- Reward shaping for learning efficiency
- Frame preprocessing and stacking
"""
