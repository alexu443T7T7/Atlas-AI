#!/usr/bin/env python3
"""
Exemple: Automatisation de navigateur - Ouvrir plusieurs sites web
"""

import sys
import os
import time

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.spotlight_launcher import SpotlightLauncher
from src.mouse_controller import MouseController


def open_website(launcher: SpotlightLauncher, mouse: MouseController, url: str):
    """
    Ouvre un site web dans Safari

    Args:
        launcher: Instance de SpotlightLauncher
        mouse: Instance de MouseController
        url: URL à ouvrir
    """
    print(f"\n🌐 Ouverture de {url}...")

    # Ouvrir un nouvel onglet
    mouse.hotkey('command', 't')
    time.sleep(0.5)

    # Sélectionner la barre d'adresse
    mouse.hotkey('command', 'l')
    time.sleep(0.3)

    # Taper l'URL
    mouse.type_text(url)
    mouse.press_key('enter')

    # Attendre le chargement
    time.sleep(2)

    print(f"✅ {url} chargé!")


def main():
    """Automatisation de navigation web"""

    print("=" * 60)
    print("🌐 AUTOMATISATION DE NAVIGATEUR WEB")
    print("=" * 60)

    launcher = SpotlightLauncher(delay=0.5)
    mouse = MouseController(move_duration=0.3)

    # Ouvrir Safari
    print("\n📱 Ouverture de Safari...")
    if not launcher.launch_app("Safari", wait_time=3.0):
        print("❌ Impossible d'ouvrir Safari")
        return

    # Liste des sites à ouvrir
    websites = [
        "https://www.apple.com",
        "https://www.github.com",
        "https://www.wikipedia.org",
    ]

    print(f"\n🌍 Ouverture de {len(websites)} sites web...\n")

    # Ouvrir chaque site dans un nouvel onglet
    for url in websites:
        open_website(launcher, mouse, url)
        time.sleep(1)

    print("\n✅ Tous les sites sont ouverts!")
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
