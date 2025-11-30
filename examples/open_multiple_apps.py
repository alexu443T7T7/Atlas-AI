#!/usr/bin/env python3
"""
Exemple: Ouvrir plusieurs applications en séquence
"""

import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.spotlight_launcher import SpotlightLauncher


def main():
    """Ouvrir plusieurs applications"""

    print("=" * 60)
    print("🚀 OUVRIR PLUSIEURS APPLICATIONS")
    print("=" * 60)

    launcher = SpotlightLauncher(delay=0.5)

    # Liste des applications à ouvrir
    apps = [
        "Safari",
        "Notes",
        "Calendar",
    ]

    print(f"\n📱 Lancement de {len(apps)} applications...\n")

    # Lancer toutes les applications
    results = launcher.launch_multiple_apps(apps, delay_between=2.0)

    # Afficher les résultats
    print("\n" + "=" * 60)
    print("📊 RÉSULTATS:")
    print("=" * 60)

    for app_name, success in results.items():
        status = "✅ Succès" if success else "❌ Échec"
        print(f"{app_name}: {status}")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Programme interrompu par l'utilisateur")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
