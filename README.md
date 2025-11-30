# Atlas-AI 🚀

**Système d'automatisation macOS avancé** utilisant Spotlight pour ouvrir des applications et contrôler la souris pour interagir avec elles.

## 📋 Fonctionnalités

### 🔍 Spotlight Launcher
- ✅ Ouverture d'applications via Spotlight (Cmd+Space)
- ✅ Saisie automatique du nom de l'application
- ✅ Appui sur Entrée pour lancer
- ✅ Support multi-applications
- ✅ Délais configurables

### 🖱️ Mouse Controller
- ✅ Contrôle complet de la souris
- ✅ Déplacement absolu et relatif
- ✅ Clics (gauche, droit, double-clic)
- ✅ Glisser-déposer
- ✅ Défilement (vertical et horizontal)
- ✅ Contrôle du clavier
- ✅ Captures d'écran
- ✅ Détection d'images à l'écran

## 🛠️ Installation

### Prérequis
- macOS (Catalina 10.15 ou supérieur)
- Python 3.8+
- Accès aux autorisations d'accessibilité

### Étapes d'installation

1. **Cloner le dépôt**
```bash
git clone https://github.com/votre-username/Atlas-AI.git
cd Atlas-AI
```

2. **Créer un environnement virtuel**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configurer les autorisations macOS**

⚠️ **IMPORTANT**: Vous devez autoriser votre Terminal dans les Préférences Système :

1. Ouvrez **Préférences Système** → **Sécurité et confidentialité** → **Confidentialité**
2. Sélectionnez **Accessibilité** dans la liste de gauche
3. Cliquez sur le cadenas 🔒 pour déverrouiller
4. Ajoutez votre **Terminal** (ou **iTerm2**) à la liste
5. Cochez la case pour l'activer

## 🚀 Utilisation

### Script Principal

```bash
# Ouvrir une application
python main.py --app Safari

# Ouvrir une application avec une URL
python main.py --app Safari --url https://www.apple.com

# Ouvrir plusieurs applications
python main.py --apps Safari Notes Calendar

# Mode interactif
python main.py --interactive
```

### Exemples

#### 1. Exemple Basique
Ouvre Safari et navigue vers un site web:

```bash
python examples/basic_example.py
```

#### 2. Ouvrir Plusieurs Applications
Lance plusieurs applications en séquence:

```bash
python examples/open_multiple_apps.py
```

#### 3. Automatisation de Navigateur
Ouvre plusieurs sites web dans différents onglets:

```bash
python examples/browser_automation.py
```

#### 4. Contrôle Avancé de la Souris
Démonstration complète des fonctionnalités de la souris:

```bash
python examples/advanced_mouse_control.py
```

## 📚 Utilisation Programmatique

### Ouvrir une Application

```python
from src.spotlight_launcher import SpotlightLauncher

# Initialiser
launcher = SpotlightLauncher(delay=0.5)

# Lancer Safari
launcher.launch_app("Safari", wait_time=3.0)
```

### Contrôler la Souris

```python
from src.mouse_controller import MouseController, ClickType

# Initialiser
mouse = MouseController(move_duration=0.5)

# Obtenir la position actuelle
x, y = mouse.get_current_position()
print(f"Position: ({x}, {y})")

# Déplacer la souris
center_x, center_y = mouse.get_screen_center()
mouse.move_to(center_x, center_y)

# Cliquer
mouse.click(click_type=ClickType.LEFT)

# Faire défiler
mouse.scroll(-5)  # Vers le bas
mouse.scroll(5)   # Vers le haut
```

### Workflow Complet

```python
from src.spotlight_launcher import SpotlightLauncher
from src.mouse_controller import MouseController
import time

# Initialiser
launcher = SpotlightLauncher()
mouse = MouseController()

# 1. Ouvrir Safari
launcher.launch_app("Safari", wait_time=3.0)

# 2. Sélectionner la barre d'adresse
mouse.hotkey('command', 'l')
time.sleep(0.5)

# 3. Taper une URL
mouse.type_text("https://www.github.com")
mouse.press_key('enter')

# 4. Attendre le chargement
time.sleep(3)

# 5. Interagir avec la page
center_x, center_y = mouse.get_screen_center()
mouse.click_at(center_x, center_y)
mouse.scroll(-5)
```

## 🎯 Cas d'Utilisation

### 1. Automatisation de Tests
```python
# Ouvrir une application et tester l'interface
launcher.launch_app("YourApp")
mouse.click_at(100, 200)
mouse.type_text("test input")
mouse.screenshot(filename="test_result.png")
```

### 2. Workflow Quotidien
```python
# Ouvrir toutes vos applications du matin
apps = ["Mail", "Calendar", "Slack", "Safari"]
launcher.launch_multiple_apps(apps, delay_between=2.0)
```

### 3. Navigation Web Automatisée
```python
# Ouvrir plusieurs sites de recherche
websites = [
    "https://www.google.com",
    "https://www.github.com",
    "https://stackoverflow.com"
]

launcher.launch_app("Safari", wait_time=3.0)

for url in websites:
    mouse.hotkey('command', 't')  # Nouvel onglet
    time.sleep(0.5)
    mouse.hotkey('command', 'l')  # Barre d'adresse
    mouse.type_text(url)
    mouse.press_key('enter')
    time.sleep(2)
```

### 4. Captures d'Écran Automatiques
```python
# Ouvrir une app et capturer l'écran
launcher.launch_app("Preview")
time.sleep(2)

# Capture complète
mouse.screenshot(filename="full_screen.png")

# Capture d'une région
mouse.screenshot(
    region=(100, 100, 800, 600),
    filename="region.png"
)
```

## 📖 API Documentation

### SpotlightLauncher

| Méthode | Description | Paramètres |
|---------|-------------|------------|
| `open_spotlight()` | Ouvre Spotlight | - |
| `type_app_name(app_name)` | Tape le nom de l'app | `app_name: str` |
| `press_enter()` | Appuie sur Entrée | - |
| `launch_app(app_name, wait_time)` | Workflow complet | `app_name: str, wait_time: float` |
| `launch_multiple_apps(app_names, delay_between)` | Lance plusieurs apps | `app_names: List[str], delay_between: float` |
| `close_spotlight()` | Ferme Spotlight | - |

### MouseController

| Méthode | Description | Paramètres |
|---------|-------------|------------|
| `get_current_position()` | Position actuelle | - |
| `move_to(x, y, duration)` | Déplacement absolu | `x: int, y: int, duration: float` |
| `move_relative(dx, dy, duration)` | Déplacement relatif | `dx: int, dy: int, duration: float` |
| `click(x, y, click_type, clicks)` | Clic | `x: int, y: int, click_type: ClickType, clicks: int` |
| `click_at(x, y, click_type)` | Déplace et clique | `x: int, y: int, click_type: ClickType` |
| `drag_to(x, y, duration, button)` | Glisser-déposer | `x: int, y: int, duration: float, button: str` |
| `scroll(amount, direction)` | Défilement | `amount: int, direction: str` |
| `type_text(text, interval)` | Tape du texte | `text: str, interval: float` |
| `press_key(key, presses)` | Appuie sur une touche | `key: str, presses: int` |
| `hotkey(*keys)` | Combinaison de touches | `*keys: str` |
| `screenshot(region, filename)` | Capture d'écran | `region: Tuple, filename: str` |
| `locate_on_screen(image_path, confidence)` | Trouve une image | `image_path: str, confidence: float` |
| `click_on_image(image_path, confidence)` | Clique sur une image | `image_path: str, confidence: float` |

## ⚙️ Configuration

### Ajuster les Délais

```python
# Délai plus long pour les applications lentes
launcher = SpotlightLauncher(delay=1.0)

# Mouvement de souris plus rapide
mouse = MouseController(move_duration=0.2)
```

### Sécurité

PyAutoGUI inclut une fonction de sécurité FAILSAFE :
- **Déplacez la souris dans le coin supérieur gauche** pour arrêter immédiatement le script
- Personnalisable via `pyautogui.FAILSAFE = True/False`

## 🐛 Résolution de Problèmes

### "Permissions refusées"
➜ Vérifiez que votre Terminal a l'accès Accessibilité dans les Préférences Système

### "L'application ne s'ouvre pas"
➜ Vérifiez l'orthographe exacte du nom de l'application
➜ Augmentez le `wait_time` pour les applications lentes

### "La souris ne bouge pas"
➜ Assurez-vous que PyAutoGUI est bien installé
➜ Vérifiez que vous êtes bien sur macOS

### "Module non trouvé"
➜ Activez votre environnement virtuel: `source venv/bin/activate`
➜ Réinstallez les dépendances: `pip install -r requirements.txt`

## 📦 Structure du Projet

```
Atlas-AI/
├── src/
│   ├── __init__.py
│   ├── spotlight_launcher.py    # Module Spotlight
│   └── mouse_controller.py      # Module Souris
├── examples/
│   ├── basic_example.py         # Exemple basique
│   ├── open_multiple_apps.py    # Plusieurs apps
│   ├── browser_automation.py    # Navigation web
│   └── advanced_mouse_control.py # Contrôle avancé
├── main.py                      # Script principal
├── requirements.txt             # Dépendances
├── .gitignore
└── README.md
```

## 🔒 Sécurité

⚠️ **Avertissement de Sécurité**:
- Ne partagez jamais de scripts contenant des informations sensibles
- Testez toujours dans un environnement sûr
- Utilisez FAILSAFE pour arrêter les scripts en cas de problème
- Soyez prudent avec les scripts d'automatisation

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit vos changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📝 Licence

Ce projet est sous licence MIT - voir le fichier LICENSE pour plus de détails.

## 🙏 Remerciements

- [PyAutoGUI](https://pyautogui.readthedocs.io/) - Automatisation GUI
- [PyObjC](https://pyobjc.readthedocs.io/) - Bridge Python-Objective-C pour macOS

## 📧 Contact

Pour toute question ou suggestion, n'hésitez pas à ouvrir une issue sur GitHub.

---

**Fait avec ❤️ pour l'automatisation macOS**
