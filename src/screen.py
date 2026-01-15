"""
Pygame Screen and Display Initialization

This module handles pygame initialization and provides the main display
surface and clock objects for the game loop.

Exports:
- window: Main pygame Surface for rendering (320x200)
- clock: Pygame Clock object for frame rate control

Configuration:
- Window title: "Wolfenstein 3D"
- Resolution: 320x200 (classic VGA ratio)
- Display mode: Windowed

The window is shared across all game modules for rendering the first-person
view and HUD elements. The clock is used to maintain consistent frame timing.
"""

import pygame
from pygame import Surface
from pygame.time import Clock
from src.base import WIDTH, HEIGHT

# init pygame
pygame.init()
pygame.display.init()

pygame.display.set_caption("Wolfenstein 3D")
# pygame.mouse.set_visible(False)

window: Surface = pygame.display.set_mode((WIDTH, HEIGHT))
clock: Clock = Clock()
