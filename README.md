# Prêt pour former

Exemple minimal de complétion de chat avec l'API Mistral, via le SDK Python officiel (`mistralai`).

## Prérequis

- Python 3.8 ou plus récent
- Une clé API Mistral (gratuite pour commencer)

## 1. Installer le SDK

```bash
pip install mistralai
```

## 2. Générer une clé API dans Studio

1. Créez un compte ou connectez-vous sur [https://studio.mistral.ai](https://studio.mistral.ai).
2. Allez dans la section **API keys** (clés API).
3. Créez une nouvelle clé et copiez-la.

## 3. Définir la variable d'environnement `MISTRAL_API_KEY`

**macOS / Linux :**

```bash
export MISTRAL_API_KEY="votre_cle_api"
```

**Windows (PowerShell):**

```powershell
$env:MISTRAL_API_KEY="votre_cle_api"
```

**Windows (CMD):**

```cmd
set MISTRAL_API_KEY=votre_cle_api
```

## 4. Exécuter le programme

Depuis le dossier du projet :

```bash
python main.py
```

Le programme envoie une question au modèle `mistral-5-0-flash` et affiche sa réponse dans le terminal.
