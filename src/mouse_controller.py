"""
Module pour contrôler la souris et interagir avec les applications
"""

import pyautogui
import time
from typing import Tuple, Optional, List
from enum import Enum


class ClickType(Enum):
    """Types de clics disponibles"""
    LEFT = "left"
    RIGHT = "right"
    MIDDLE = "middle"
    DOUBLE = "double"


class MouseController:
    """
    Classe pour gérer le contrôle de la souris sur macOS
    """

    def __init__(self, move_duration: float = 0.5):
        """
        Initialise le contrôleur de souris

        Args:
            move_duration: Durée du mouvement de la souris (par défaut 0.5)
        """
        self.move_duration = move_duration

        # Configuration de sécurité PyAutoGUI
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.1

        # Obtenir la taille de l'écran
        self.screen_width, self.screen_height = pyautogui.size()
        print(f"📺 Résolution de l'écran: {self.screen_width}x{self.screen_height}")

    def get_current_position(self) -> Tuple[int, int]:
        """
        Obtient la position actuelle de la souris

        Returns:
            Tuple[int, int]: Position (x, y) de la souris
        """
        position = pyautogui.position()
        return position.x, position.y

    def move_to(self, x: int, y: int, duration: Optional[float] = None) -> bool:
        """
        Déplace la souris à une position spécifique

        Args:
            x: Coordonnée X
            y: Coordonnée Y
            duration: Durée du mouvement (utilise move_duration par défaut)

        Returns:
            bool: True si succès, False sinon
        """
        try:
            duration = duration or self.move_duration
            print(f"🖱️  Déplacement de la souris vers ({x}, {y})...")
            pyautogui.moveTo(x, y, duration=duration)
            return True
        except Exception as e:
            print(f"❌ Erreur lors du déplacement: {e}")
            return False

    def move_relative(self, dx: int, dy: int, duration: Optional[float] = None) -> bool:
        """
        Déplace la souris de manière relative

        Args:
            dx: Déplacement en X
            dy: Déplacement en Y
            duration: Durée du mouvement

        Returns:
            bool: True si succès, False sinon
        """
        try:
            duration = duration or self.move_duration
            print(f"🖱️  Déplacement relatif de ({dx}, {dy})...")
            pyautogui.move(dx, dy, duration=duration)
            return True
        except Exception as e:
            print(f"❌ Erreur lors du déplacement relatif: {e}")
            return False

    def click(self, x: Optional[int] = None, y: Optional[int] = None,
              click_type: ClickType = ClickType.LEFT, clicks: int = 1) -> bool:
        """
        Effectue un clic à la position actuelle ou spécifiée

        Args:
            x: Coordonnée X (optionnel, position actuelle si None)
            y: Coordonnée Y (optionnel, position actuelle si None)
            click_type: Type de clic (LEFT, RIGHT, MIDDLE, DOUBLE)
            clicks: Nombre de clics (par défaut 1)

        Returns:
            bool: True si succès, False sinon
        """
        try:
            if click_type == ClickType.DOUBLE:
                print(f"🖱️  Double-clic...")
                if x is not None and y is not None:
                    pyautogui.doubleClick(x, y)
                else:
                    pyautogui.doubleClick()
            else:
                button = click_type.value
                if x is not None and y is not None:
                    print(f"🖱️  Clic {button} à ({x}, {y})...")
                    pyautogui.click(x, y, clicks=clicks, button=button)
                else:
                    pos = self.get_current_position()
                    print(f"🖱️  Clic {button} à la position actuelle {pos}...")
                    pyautogui.click(clicks=clicks, button=button)

            time.sleep(0.2)
            return True
        except Exception as e:
            print(f"❌ Erreur lors du clic: {e}")
            return False

    def click_at(self, x: int, y: int, click_type: ClickType = ClickType.LEFT) -> bool:
        """
        Déplace la souris et clique à une position spécifique

        Args:
            x: Coordonnée X
            y: Coordonnée Y
            click_type: Type de clic

        Returns:
            bool: True si succès, False sinon
        """
        if self.move_to(x, y):
            return self.click(click_type=click_type)
        return False

    def drag_to(self, x: int, y: int, duration: Optional[float] = None,
                button: str = 'left') -> bool:
        """
        Effectue un glisser-déposer vers une position

        Args:
            x: Coordonnée X de destination
            y: Coordonnée Y de destination
            duration: Durée du glissement
            button: Bouton à utiliser ('left', 'right', 'middle')

        Returns:
            bool: True si succès, False sinon
        """
        try:
            duration = duration or self.move_duration
            print(f"🖱️  Glisser-déposer vers ({x}, {y})...")
            pyautogui.dragTo(x, y, duration=duration, button=button)
            return True
        except Exception as e:
            print(f"❌ Erreur lors du glisser-déposer: {e}")
            return False

    def scroll(self, amount: int, direction: str = 'vertical') -> bool:
        """
        Fait défiler la page

        Args:
            amount: Quantité de défilement (positif = haut/droite, négatif = bas/gauche)
            direction: 'vertical' ou 'horizontal'

        Returns:
            bool: True si succès, False sinon
        """
        try:
            if direction == 'vertical':
                print(f"🖱️  Défilement vertical de {amount}...")
                pyautogui.scroll(amount)
            else:
                print(f"🖱️  Défilement horizontal de {amount}...")
                pyautogui.hscroll(amount)

            time.sleep(0.2)
            return True
        except Exception as e:
            print(f"❌ Erreur lors du défilement: {e}")
            return False

    def type_text(self, text: str, interval: float = 0.05) -> bool:
        """
        Tape du texte à la position actuelle du curseur

        Args:
            text: Texte à taper
            interval: Intervalle entre chaque caractère

        Returns:
            bool: True si succès, False sinon
        """
        try:
            print(f"⌨️  Saisie du texte: '{text}'...")
            pyautogui.write(text, interval=interval)
            return True
        except Exception as e:
            print(f"❌ Erreur lors de la saisie: {e}")
            return False

    def press_key(self, key: str, presses: int = 1) -> bool:
        """
        Appuie sur une touche

        Args:
            key: Nom de la touche (ex: 'enter', 'tab', 'escape')
            presses: Nombre d'appuis

        Returns:
            bool: True si succès, False sinon
        """
        try:
            print(f"⌨️  Appui sur '{key}' ({presses}x)...")
            pyautogui.press(key, presses=presses)
            return True
        except Exception as e:
            print(f"❌ Erreur lors de l'appui sur la touche: {e}")
            return False

    def hotkey(self, *keys: str) -> bool:
        """
        Effectue une combinaison de touches

        Args:
            *keys: Liste des touches à presser simultanément

        Returns:
            bool: True si succès, False sinon
        """
        try:
            keys_str = '+'.join(keys)
            print(f"⌨️  Combinaison de touches: {keys_str}...")
            pyautogui.hotkey(*keys)
            return True
        except Exception as e:
            print(f"❌ Erreur lors de la combinaison de touches: {e}")
            return False

    def screenshot(self, region: Optional[Tuple[int, int, int, int]] = None,
                   filename: Optional[str] = None) -> bool:
        """
        Prend une capture d'écran

        Args:
            region: Région à capturer (x, y, width, height)
            filename: Nom du fichier de sortie

        Returns:
            bool: True si succès, False sinon
        """
        try:
            if region:
                print(f"📸 Capture d'écran de la région {region}...")
                screenshot = pyautogui.screenshot(region=region)
            else:
                print("📸 Capture d'écran complète...")
                screenshot = pyautogui.screenshot()

            if filename:
                screenshot.save(filename)
                print(f"💾 Sauvegardé dans '{filename}'")

            return True
        except Exception as e:
            print(f"❌ Erreur lors de la capture d'écran: {e}")
            return False

    def locate_on_screen(self, image_path: str, confidence: float = 0.8) -> Optional[Tuple[int, int, int, int]]:
        """
        Localise une image sur l'écran

        Args:
            image_path: Chemin vers l'image à localiser
            confidence: Niveau de confiance (0.0 à 1.0)

        Returns:
            Optional[Tuple[int, int, int, int]]: Position (x, y, width, height) ou None
        """
        try:
            print(f"🔍 Recherche de l'image '{image_path}'...")
            location = pyautogui.locateOnScreen(image_path, confidence=confidence)

            if location:
                print(f"✅ Image trouvée à {location}")
                return location
            else:
                print("❌ Image non trouvée")
                return None
        except Exception as e:
            print(f"❌ Erreur lors de la recherche d'image: {e}")
            return None

    def click_on_image(self, image_path: str, confidence: float = 0.8) -> bool:
        """
        Clique sur une image si elle est trouvée à l'écran

        Args:
            image_path: Chemin vers l'image à cliquer
            confidence: Niveau de confiance

        Returns:
            bool: True si succès, False sinon
        """
        location = self.locate_on_screen(image_path, confidence)
        if location:
            center_x = location[0] + location[2] // 2
            center_y = location[1] + location[3] // 2
            return self.click_at(center_x, center_y)
        return False

    def wait_and_click(self, image_path: str, timeout: int = 10,
                       confidence: float = 0.8) -> bool:
        """
        Attend qu'une image apparaisse et clique dessus

        Args:
            image_path: Chemin vers l'image
            timeout: Temps d'attente maximum en secondes
            confidence: Niveau de confiance

        Returns:
            bool: True si trouvé et cliqué, False sinon
        """
        print(f"⏳ Attente de l'image '{image_path}' (timeout: {timeout}s)...")
        start_time = time.time()

        while time.time() - start_time < timeout:
            if self.click_on_image(image_path, confidence):
                return True
            time.sleep(0.5)

        print(f"⏱️  Timeout: image non trouvée après {timeout}s")
        return False

    def get_screen_center(self) -> Tuple[int, int]:
        """
        Obtient les coordonnées du centre de l'écran

        Returns:
            Tuple[int, int]: Position (x, y) du centre
        """
        return self.screen_width // 2, self.screen_height // 2
