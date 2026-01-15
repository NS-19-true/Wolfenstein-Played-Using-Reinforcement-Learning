"""
Command-Line Argument Parser for Wolfenstein 3D RL

This module handles parsing and validation of command-line arguments for the
Wolfenstein 3D reinforcement learning project. Supported arguments include:

Game Level:
    --level {basic|defend|deadly}: Select the game level to train/test

Mode Selection:
    --train: Enter training mode
    --test: Enter testing mode
    --curr: Enable curriculum learning (deadly level only)

Skill Level (Deadly only):
    --skill {1|2|3}: Set difficulty (1=Easy, 2=Medium, 3=Hard)

Other Parameters:
    --seed: Random seed for reproducibility
    --steps: Number of environment steps for model loading
    --model_load: Steps to load for curriculum learning

Examples:
    python main.py --level basic --train
    python main.py --level deadly --train --skill 3 --curr
    python main.py --level deadly --test --skill 2 --steps 700000
"""

import sys
import argparse


def parse_args() -> argparse.Namespace:
    """Get all the parsed command line argument

    Returns:
        argparse.Namespace: CLI argument parser
    """
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        metavar="N",
        help="Random Seed (Default: 42)",
    )
    parser.add_argument(
        "--level",
        type=str,
        metavar="basic | defend | deadly",
        help="The Level For The Game",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--train", action="store_true", help="Initiate Training Mode")
    parser.add_argument(
        "--curr",
        action="store_true",
        help="Initiate Curriculum Learning Mode",
    )
    parser.add_argument(
        "--model-load",
        type=int,
        default=800000,
        help="Specifies the model load to use (default: %(default)s)",
        required=False,
        nargs="?",
        const=lambda x: x
        if args.curr
        else parser.error("--model-load cannot be used without --curr"),
    )
    mode.add_argument("--test", action="store_true", help="Initiate Testing Mode")
    parser.add_argument(
        "--skill",
        type=int,
        help="Specify Enemy Skill Level",
        required="--level" == "deadly",
    )
    parser.add_argument(
        "--steps",
        type=int,
        help="Specify a model to be loaded based on time-step",
        required="--test" in sys.argv,
    )

    args = parser.parse_args()
    return args
