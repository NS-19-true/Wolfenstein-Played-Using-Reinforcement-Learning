"""
Game Source Code Package

This package contains the core game engine implementation using raycasting,
providing the Wolfenstein 3D-like game environment:

Core Components:
- base: Constants and configuration (screen size, FOV, map scales)
- player: Player state variables (position, angle)
- enemy: Enemy/NPC entities with AI and collision
- screen: Pygame display initialization and management

Rendering & Assets:
- textures: Asset loading (walls, sprites, animations)
- font: UI text rendering for HUD
- game_utils: Helper functions for rendering and game logic

The game engine uses:
- Raycasting algorithm for 3D rendering (2D to pseudo-3D)
- Sprite drawing for enemies and objects
- Texture mapping for wall surfaces
- 320x200 VGA resolution matching original Wolfenstein 3D

All rendering operations target the shared pygame window surface and
coordinate with environment wrappers for RL integration.
"""
