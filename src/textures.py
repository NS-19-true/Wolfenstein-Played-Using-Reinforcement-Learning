"""
Texture and Sprite Asset Management

This module loads and manages all visual assets used in the game rendering:

Textures:
- background: Full-screen background for ceiling/floor
- walls: Tileset containing wall textures (single 64x64 stone wall)

Sprites:
- enemy: Enemy soldier sprite for rendering
- flag: Exit flag sprite (128x128) for level completion marker
- gun: Weapon sprites including idle and firing animations

Asset Details:
- All textures use PNG format with alpha channel where needed
- Wall textures: 64x64 pixel tiles
- Sprites: Variable size, pre-scaled for rendering
- Gun animation: 4-frame sequence for shooting feedback

Assets are loaded at module import time for fast runtime access during
raycasting rendering and sprite drawing operations.
"""

import pygame

# textures
background = pygame.image.load("./images/textures/background.png").convert()
walls = pygame.image.load("./images/textures/walls.png").convert()
textures = {
    "S": walls.subsurface(0, 0, 64, 64),
}

# sprites
flag = pygame.transform.scale(
    pygame.image.load("./images/sprites/flag.png").convert_alpha(), (128, 128)
)
enemy = pygame.image.load("./images/sprites/enemy.png").convert_alpha()

# gun
gun = {
    "default": pygame.image.load("./images/sprites/gun_0.png").convert_alpha(),
    "shot": [
        pygame.image.load("./images/sprites/gun_0.png").convert_alpha(),
        pygame.image.load("./images/sprites/gun_1.png").convert_alpha(),
        pygame.image.load("./images/sprites/gun_2.png").convert_alpha(),
        pygame.image.load("./images/sprites/gun_2.png").convert_alpha(),
    ],
    "shot_count": 0,
    "animation": False,
}
