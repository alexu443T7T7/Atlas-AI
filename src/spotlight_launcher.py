"""
Module pour ouvrir des applications via Spotlight sur macOS
"""

import pyautogui
import time
import platform
from typing import Optional, List


class SpotlightLauncher:
    """
    Classe pour gérer l'ouverture d'applications via Spotlight
    """

    def __init__(self, delay: float = 0.5):
        """
        Initialise le launcher Spotlight

        Args:
            delay: Délai en secondes entre les actions (par défaut 0.5)
        """
        self.delay = delay
        self._verify_macos()

        # Configuration de sécurité PyAutoGUI
        pyautogui.FAILSAFE = True  # Bouger la souris dans le coin arrête tout
        pyautogui.PAUSE = 0.1  # Pause entre chaque action

    def _verify_macos(self):
        """Vérifie que le système est macOS"""
        if platform.system() != 'Darwin':
            raise OSError("Ce module nécessite macOS")

    def open_spotlight(self) -> bool:
        """
        Ouvre Spotlight en utilisant Cmd+Space

        Returns:
            bool: True si succès, False sinon
        """
        try:
            print("🔍 Ouverture de Spotlight...")
            pyautogui.hotkey('command', 'space')
            time.sleep(self.delay)
            return True
        except Exception as e:
            print(f"❌ Erreur lors de l'ouverture de Spotlight: {e}")
            return False

    def type_app_name(self, app_name: str) -> bool:
        """
        Tape le nom de l'application dans Spotlight

        Args:
            app_name: Nom de l'application à rechercher

        Returns:
            bool: True si succès, False sinon
        """
        try:
            print(f"⌨️  Saisie de '{app_name}'...")
            pyautogui.write(app_name, interval=0.05)
            time.sleep(self.delay)
            return True
        except Exception as e:
            print(f"❌ Erreur lors de la saisie: {e}")
            return False

    def press_enter(self) -> bool:
        """
        Appuie sur Entrée pour lancer l'application

        Returns:
            bool: True si succès, False sinon
        """
        try:
            print("✅ Appui sur Entrée...")
            pyautogui.press('enter')
            time.sleep(self.delay * 2)  # Temps pour que l'app se lance
            return True
        except Exception as e:
            print(f"❌ Erreur lors de l'appui sur Entrée: {e}")
            return False

    def launch_app(self, app_name: str, wait_time: float = 2.0) -> bool:
        """
        Lance une application complète via Spotlight

        Args:
            app_name: Nom de l'application à lancer
            wait_time: Temps d'attente après le lancement (par défaut 2.0)

        Returns:
            bool: True si succès, False sinon
        """
        print(f"\n🚀 Lancement de '{app_name}'...")

        # Étape 1: Ouvrir Spotlight
        if not self.open_spotlight():
            return False

        # Étape 2: Taper le nom de l'application
        if not self.type_app_name(app_name):
            return False

        # Étape 3: Appuyer sur Entrée
        if not self.press_enter():
            return False

        # Étape 4: Attendre que l'application se lance
        print(f"⏳ Attente du lancement de l'application ({wait_time}s)...")
        time.sleep(wait_time)

        print(f"✅ '{app_name}' lancée avec succès!\n")
        return True

    def launch_multiple_apps(self, app_names: List[str], delay_between: float = 1.0) -> dict:
        """
        Lance plusieurs applications en séquence

        Args:
            app_names: Liste des noms d'applications à lancer
            delay_between: Délai entre chaque lancement (par défaut 1.0)

        Returns:
            dict: Dictionnaire avec les résultats pour chaque application
        """
        results = {}

        for app_name in app_names:
            results[app_name] = self.launch_app(app_name)
            if delay_between > 0:
                time.sleep(delay_between)

        return results

    def launch_app_with_search_term(self, app_name: str, search_term: str,
                                   wait_after_launch: float = 3.0) -> bool:
        """
        Lance une application et effectue une recherche
        Utile pour ouvrir un navigateur avec une URL ou une app avec un fichier

        Args:
            app_name: Nom de l'application à lancer
            search_term: Terme de recherche ou URL à ouvrir
            wait_after_launch: Temps d'attente après le lancement

        Returns:
            bool: True si succès, False sinon
        """
        # Lancer l'application
        if not self.launch_app(app_name, wait_time=wait_after_launch):
            return False

        # Taper le terme de recherche (par exemple une URL dans un navigateur)
        print(f"🔎 Saisie du terme: '{search_term}'...")
        pyautogui.write(search_term, interval=0.05)
        pyautogui.press('enter')
        time.sleep(1.0)

        return True

    def close_spotlight(self) -> bool:
        """
        Ferme Spotlight si ouvert (avec Escape)

        Returns:
            bool: True si succès, False sinon
        """
        try:
            pyautogui.press('escape')
            time.sleep(0.3)
            return True
        except Exception as e:
            print(f"❌ Erreur lors de la fermeture de Spotlight: {e}")
            return False
