"""
Player State Variables for Game World

This module defines the initial state variables for the player/agent in the
game world:

Player Attributes:
- player_x: X coordinate in world space
- player_y: Y coordinate in world space  
- player_angle: Viewing angle in radians (0 = East, π/2 = North, etc.)

These variables are modified during gameplay to track player position and
orientation. They are reset to these default values at the start of each
episode to ensure consistent initial conditions.

Default Starting Position: (86.0, 160.0)
Default Viewing Angle: 1.55 radians ≈ 89 degrees (nearly facing north)
"""

# player coordinates and view angle
player_x: float = 86.0
player_y: float = 160.0
player_angle: float = 1.55
