#!/usr/bin/env python3
"""
Atlas-AI - Script principal
Automatisation macOS avec Spotlight et contrôle de la souris
"""

import sys
import argparse
import time
from src.spotlight_launcher import SpotlightLauncher
from src.mouse_controller import MouseController, ClickType


def launch_app_workflow(app_name: str, url: str = None):
    """
    Workflow complet: Ouvrir une app avec Spotlight et optionnel contrôle souris

    Args:
        app_name: Nom de l'application à lancer
        url: URL optionnelle à ouvrir (pour navigateurs)
    """
    print("=" * 60)
    print("🚀 ATLAS-AI - WORKFLOW COMPLET")
    print("=" * 60)

    # Initialiser les contrôleurs
    launcher = SpotlightLauncher(delay=0.5)
    mouse = MouseController(move_duration=0.5)

    # Étape 1: Ouvrir l'application avec Spotlight
    print(f"\n📱 Lancement de '{app_name}' via Spotlight...")
    if not launcher.launch_app(app_name, wait_time=3.0):
        print(f"❌ Échec du lancement de '{app_name}'")
        return False

    print(f"✅ '{app_name}' ouvert avec succès!")

    # Étape 2: Si une URL est fournie, l'ouvrir
    if url:
        print(f"\n🌐 Ouverture de l'URL: {url}")
        time.sleep(1)

        # Sélectionner la barre d'adresse (Cmd+L)
        mouse.hotkey('command', 'l')
        time.sleep(0.5)

        # Taper l'URL
        mouse.type_text(url)
        mouse.press_key('enter')

        # Attendre le chargement
        time.sleep(2)
        print("✅ Page chargée!")

        # Étape 3: Interaction avec la souris
        print("\n🖱️  Interaction avec la souris...")

        # Obtenir la position du centre
        center_x, center_y = mouse.get_screen_center()

        # Cliquer au centre
        mouse.click_at(center_x, center_y + 100)
        time.sleep(0.5)

        # Faire défiler la page
        print("📜 Défilement de la page...")
        mouse.scroll(-5)  # Vers le bas
        time.sleep(1)
        mouse.scroll(3)   # Vers le haut
        time.sleep(0.5)

    print("\n✅ Workflow terminé avec succès!")
    print("=" * 60)
    return True


def interactive_mode():
    """Mode interactif pour tester les fonctionnalités"""

    print("=" * 60)
    print("🎮 ATLAS-AI - MODE INTERACTIF")
    print("=" * 60)

    launcher = SpotlightLauncher(delay=0.5)
    mouse = MouseController(move_duration=0.5)

    while True:
        print("\n" + "=" * 60)
        print("OPTIONS:")
        print("1. Ouvrir une application")
        print("2. Contrôler la souris")
        print("3. Taper du texte")
        print("4. Faire défiler")
        print("5. Prendre une capture d'écran")
        print("6. Quitter")
        print("=" * 60)

        choice = input("\nChoisissez une option (1-6): ").strip()

        if choice == "1":
            app_name = input("Nom de l'application: ").strip()
            if app_name:
                launcher.launch_app(app_name)

        elif choice == "2":
            print("\nPosition actuelle:", mouse.get_current_position())
            x = input("X (ou vide pour centre): ").strip()
            y = input("Y (ou vide pour centre): ").strip()

            if x and y:
                mouse.click_at(int(x), int(y))
            else:
                center_x, center_y = mouse.get_screen_center()
                mouse.click_at(center_x, center_y)

        elif choice == "3":
            text = input("Texte à taper: ").strip()
            if text:
                mouse.type_text(text)

        elif choice == "4":
            amount = input("Montant (+ haut, - bas): ").strip()
            if amount:
                mouse.scroll(int(amount))

        elif choice == "5":
            filename = input("Nom du fichier (ou vide): ").strip() or None
            mouse.screenshot(filename=filename)

        elif choice == "6":
            print("\n👋 Au revoir!")
            break

        else:
            print("❌ Option invalide")


def main():
    """Point d'entrée principal"""

    parser = argparse.ArgumentParser(
        description="Atlas-AI - Automatisation macOS avec Spotlight et souris",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples d'utilisation:
  # Ouvrir Safari
  python main.py --app Safari

  # Ouvrir Safari avec une URL
  python main.py --app Safari --url https://www.apple.com

  # Mode interactif
  python main.py --interactive

  # Ouvrir plusieurs applications
  python main.py --apps Safari Notes Calendar
        """
    )

    parser.add_argument(
        '--app',
        type=str,
        help='Nom de l\'application à lancer'
    )

    parser.add_argument(
        '--apps',
        nargs='+',
        help='Plusieurs applications à lancer'
    )

    parser.add_argument(
        '--url',
        type=str,
        help='URL à ouvrir (pour navigateurs)'
    )

    parser.add_argument(
        '--interactive',
        action='store_true',
        help='Lancer en mode interactif'
    )

    args = parser.parse_args()

    try:
        if args.interactive:
            interactive_mode()

        elif args.apps:
            # Lancer plusieurs applications
            launcher = SpotlightLauncher()
            launcher.launch_multiple_apps(args.apps)

        elif args.app:
            # Lancer une application avec workflow complet
            launch_app_workflow(args.app, args.url)

        else:
            # Afficher l'aide si aucun argument
            parser.print_help()

    except KeyboardInterrupt:
        print("\n\n⚠️  Programme interrompu par l'utilisateur")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
