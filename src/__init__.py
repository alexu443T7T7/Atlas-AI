"""
Atlas-AI - Système d'automatisation pour macOS
Utilise Spotlight pour ouvrir des applications et contrôler la souris
"""

__version__ = "1.0.0"
__author__ = "Atlas-AI"

from .spotlight_launcher import SpotlightLauncher
from .mouse_controller import MouseController

__all__ = ['SpotlightLauncher', 'MouseController']
