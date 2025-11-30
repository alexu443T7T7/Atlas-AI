# 🚀 Guide de Démarrage Rapide - Atlas-AI

## Installation en 3 Minutes ⏱️

### 1. Installer les Dépendances

```bash
# Cloner le projet
git clone https://github.com/votre-username/Atlas-AI.git
cd Atlas-AI

# Créer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate

# Installer les packages
pip install -r requirements.txt
```

### 2. Configurer les Permissions macOS

⚠️ **Étape Critique** - Sans cela, le code ne fonctionnera pas!

1. **Préférences Système** → **Sécurité et confidentialité** → **Confidentialité**
2. Sélectionnez **Accessibilité**
3. Cliquez sur 🔒 pour déverrouiller
4. Ajoutez votre **Terminal** ou **iTerm2**
5. ✅ Cochez la case

### 3. Lancer Votre Premier Script

```bash
# Test simple - Ouvrir Safari
python main.py --app Safari

# Ouvrir Safari avec une URL
python main.py --app Safari --url https://www.apple.com
```

## 🎯 Exemples Rapides

### Exemple 1: Ouvrir une Application

```python
from src.spotlight_launcher import SpotlightLauncher

launcher = SpotlightLauncher()
launcher.launch_app("Safari")
```

### Exemple 2: Contrôler la Souris

```python
from src.mouse_controller import MouseController

mouse = MouseController()
mouse.move_to(500, 500)  # Déplacer
mouse.click()            # Cliquer
mouse.scroll(-5)         # Défiler
```

### Exemple 3: Workflow Complet

```python
from src.spotlight_launcher import SpotlightLauncher
from src.mouse_controller import MouseController
import time

# 1. Ouvrir Safari
launcher = SpotlightLauncher()
launcher.launch_app("Safari", wait_time=3.0)

# 2. Naviguer vers un site
mouse = MouseController()
mouse.hotkey('command', 'l')
time.sleep(0.5)
mouse.type_text("https://www.github.com")
mouse.press_key('enter')

# 3. Interagir
time.sleep(3)
mouse.scroll(-5)
```

## 📝 Scripts de Démonstration

Testez les exemples fournis :

```bash
# Exemple basique
python examples/basic_example.py

# Ouvrir plusieurs applications
python examples/open_multiple_apps.py

# Automatisation de navigateur
python examples/browser_automation.py

# Contrôle avancé de la souris
python examples/advanced_mouse_control.py
```

## 🎮 Mode Interactif

Pour tester interactivement :

```bash
python main.py --interactive
```

Vous pouvez ensuite :
- Ouvrir des applications
- Contrôler la souris
- Taper du texte
- Faire défiler
- Prendre des captures d'écran

## ⚡ Commandes Utiles

```bash
# Une application
python main.py --app Safari

# Plusieurs applications
python main.py --apps Safari Notes Calendar

# Application + URL
python main.py --app "Google Chrome" --url https://www.google.com

# Mode interactif
python main.py --interactive
```

## 🐛 Problèmes Courants

### ❌ "Permission denied"
**Solution**: Vérifiez les autorisations d'accessibilité (voir étape 2)

### ❌ "Module not found"
**Solution**:
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### ❌ "L'application ne s'ouvre pas"
**Solutions**:
- Vérifiez l'orthographe du nom
- Utilisez le nom exact affiché dans Spotlight
- Augmentez le `wait_time`

### ❌ "La souris ne bouge pas"
**Solution**: Assurez-vous d'être sur macOS et d'avoir les bonnes permissions

## 🎓 Prochaines Étapes

1. ✅ Testez les exemples de base
2. ✅ Lisez la documentation complète dans `README.md`
3. ✅ Créez vos propres scripts d'automatisation
4. ✅ Explorez l'API complète

## 💡 Astuces

### Sécurité FAILSAFE
Bougez la souris dans le coin supérieur gauche pour arrêter n'importe quel script !

### Délais Personnalisables
```python
# Pour applications lentes
launcher = SpotlightLauncher(delay=1.0)

# Pour souris rapide
mouse = MouseController(move_duration=0.2)
```

### Debug
Tous les modules affichent des messages de progression avec des emojis pour faciliter le débogage !

## 📚 Ressources

- **README.md** - Documentation complète
- **examples/** - Scripts d'exemple
- **src/** - Code source avec docstrings

---

**Prêt à automatiser votre Mac ! 🎉**
