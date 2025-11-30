#!/usr/bin/env python3
"""
Exemple avancé: Contrôle complet de la souris
"""

import sys
import os
import time

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.spotlight_launcher import SpotlightLauncher
from src.mouse_controller import MouseController, ClickType


def demo_mouse_movements(mouse: MouseController):
    """Démonstration des mouvements de souris"""

    print("\n🖱️  DÉMONSTRATION DES MOUVEMENTS")
    print("-" * 60)

    # Position actuelle
    current_x, current_y = mouse.get_current_position()
    print(f"Position actuelle: ({current_x}, {current_y})")

    # Centre de l'écran
    center_x, center_y = mouse.get_screen_center()
    print(f"Centre de l'écran: ({center_x}, {center_y})")

    # Déplacement vers le centre
    mouse.move_to(center_x, center_y)
    time.sleep(0.5)

    # Déplacements relatifs (dessiner un carré)
    print("\n📐 Dessin d'un carré avec la souris...")
    size = 200
    mouse.move_relative(size, 0, duration=0.3)  # Droite
    mouse.move_relative(0, size, duration=0.3)  # Bas
    mouse.move_relative(-size, 0, duration=0.3) # Gauche
    mouse.move_relative(0, -size, duration=0.3) # Haut


def demo_clicks(mouse: MouseController):
    """Démonstration des différents types de clics"""

    print("\n🖱️  DÉMONSTRATION DES CLICS")
    print("-" * 60)

    center_x, center_y = mouse.get_screen_center()

    # Clic gauche
    print("\nClic gauche...")
    mouse.move_to(center_x, center_y)
    mouse.click(click_type=ClickType.LEFT)
    time.sleep(0.5)

    # Clic droit
    print("\nClic droit...")
    mouse.click(click_type=ClickType.RIGHT)
    time.sleep(0.5)
    mouse.press_key('escape')  # Fermer le menu contextuel

    # Double-clic
    print("\nDouble-clic...")
    mouse.click(click_type=ClickType.DOUBLE)
    time.sleep(0.5)


def demo_drag_and_drop(mouse: MouseController):
    """Démonstration du glisser-déposer"""

    print("\n🖱️  DÉMONSTRATION DU GLISSER-DÉPOSER")
    print("-" * 60)

    center_x, center_y = mouse.get_screen_center()

    # Déplacer vers le point de départ
    start_x = center_x - 100
    start_y = center_y - 100
    mouse.move_to(start_x, start_y)
    time.sleep(0.5)

    # Glisser vers une nouvelle position
    end_x = center_x + 100
    end_y = center_y + 100
    print(f"Glisser de ({start_x}, {start_y}) vers ({end_x}, {end_y})...")
    mouse.drag_to(end_x, end_y, duration=1.0)


def demo_scrolling(mouse: MouseController):
    """Démonstration du défilement"""

    print("\n🖱️  DÉMONSTRATION DU DÉFILEMENT")
    print("-" * 60)

    # Défilement vertical
    print("Défilement vertical vers le bas...")
    mouse.scroll(-5)
    time.sleep(1)

    print("Défilement vertical vers le haut...")
    mouse.scroll(5)
    time.sleep(1)


def demo_keyboard(mouse: MouseController):
    """Démonstration du contrôle clavier"""

    print("\n⌨️  DÉMONSTRATION DU CLAVIER")
    print("-" * 60)

    # Ouvrir Spotlight
    print("Ouverture de Spotlight...")
    mouse.hotkey('command', 'space')
    time.sleep(0.5)

    # Taper du texte
    mouse.type_text("TextEdit")
    time.sleep(0.5)

    # Fermer Spotlight
    mouse.press_key('escape')


def main():
    """Exemple avancé de contrôle de la souris"""

    print("=" * 60)
    print("🖱️  CONTRÔLE AVANCÉ DE LA SOURIS")
    print("=" * 60)

    mouse = MouseController(move_duration=0.5)
    launcher = SpotlightLauncher(delay=0.5)

    # Ouvrir TextEdit pour avoir une fenêtre active
    print("\n📱 Ouverture de TextEdit...")
    launcher.launch_app("TextEdit", wait_time=2.0)

    # Différentes démonstrations
    demo_mouse_movements(mouse)
    time.sleep(1)

    demo_clicks(mouse)
    time.sleep(1)

    demo_scrolling(mouse)
    time.sleep(1)

    demo_keyboard(mouse)
    time.sleep(1)

    print("\n✅ Démonstration terminée!")
    print("\n" + "=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Programme interrompu par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
