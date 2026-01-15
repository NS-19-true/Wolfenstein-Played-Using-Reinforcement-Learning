"""
Font Management for UI Text Rendering

This module initializes and provides a pygame font object for rendering
text on the game screen. Used for displaying:
- Health information
- Ammo counts
- Score/reward values
- Debug information

The font is configured with:
- Family: Verdana
- Size: 18 pixels
- Suitable for readable HUD elements at 320x200 resolution
"""

import pygame
from pygame.font import SysFont

pygame.font.init()

font = SysFont("Verdana", 18)
