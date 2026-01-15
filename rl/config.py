"""
Configuration Module for PPO Training Parameters

This module contains hyperparameter configurations for the Proximal Policy
Optimization (PPO) algorithm used in different game environments:

- NORMAL_CONFIG: Used for basic and defend levels with standard learning rate
- DEADLY_CONFIG: Used for deadly corridor with fine-tuned hyperparameters

Hyperparameters can be adjusted here to optimize training performance for
different game difficulty levels and scenarios.
"""

NORMAL_CONFIG = {
    "learning_rate": 0.0001,
}

DEADLY_CONFIG = {
    "learning_rate": 0.00001,
    "clip_range": 0.1,
    "gamma": 0.95,
    "gae_lambda": 0.9,
}
