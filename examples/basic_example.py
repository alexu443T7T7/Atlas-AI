#!/usr/bin/env python3
"""
Exemple basique: Ouvrir une application avec Spotlight et utiliser la souris
"""

import sys
import os
import time

# Ajouter le répertoire parent au path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.spotlight_launcher import SpotlightLauncher
from src.mouse_controller import MouseController, ClickType


def main():
    """Exemple basique d'utilisation"""

    print("=" * 60)
    print("🚀 EXEMPLE BASIQUE - ATLAS-AI")
    print("=" * 60)

    # Initialiser les contrôleurs
    launcher = SpotlightLauncher(delay=0.5)
    mouse = MouseController(move_duration=0.5)

    # Étape 1: Ouvrir Safari avec Spotlight
    app_name = "Safari"
    print(f"\n📱 Lancement de {app_name}...")

    if launcher.launch_app(app_name, wait_time=3.0):
        print(f"✅ {app_name} est maintenant ouvert!")

        # Étape 2: Attendre que l'application se charge
        time.sleep(2)

        # Étape 3: Utiliser la souris pour interagir
        print("\n🖱️  Interaction avec la souris...")

        # Obtenir le centre de l'écran
        center_x, center_y = mouse.get_screen_center()

        # Cliquer au centre de l'écran
        mouse.click_at(center_x, center_y)

        # Taper une URL
        print("\n🌐 Saisie d'une URL...")
        mouse.hotkey('command', 'l')  # Sélectionner la barre d'adresse
        time.sleep(0.5)

        url = "https://www.apple.com"
        mouse.type_text(url)
        mouse.press_key('enter')

        # Attendre le chargement de la page
        time.sleep(3)

        # Faire défiler la page
        print("\n📜 Défilement de la page...")
        mouse.scroll(-5)  # Défiler vers le bas
        time.sleep(1)
        mouse.scroll(5)   # Défiler vers le haut

        print("\n✅ Exemple terminé avec succès!")

    else:
        print(f"❌ Impossible d'ouvrir {app_name}")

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
