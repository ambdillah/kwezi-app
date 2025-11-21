# 🚀 Comment Pousser le Frontend sur GitHub

## Méthode 1 : GitHub CLI (Recommandé si installé)

```bash
# Dans le dossier kwezi-app/
gh repo create kwezi-frontend --public --source=. --remote=origin
git init
git add .
git commit -m "Initial commit - Kwezi Frontend Expo"
git push -u origin main
```

## Méthode 2 : Git + GitHub Web

```bash
# 1. Créer un nouveau repo sur GitHub.com : kwezi-frontend

# 2. Dans le dossier kwezi-app/
git init
git add .
git commit -m "Initial commit - Kwezi Frontend Expo"
git branch -M main
git remote add origin https://github.com/VOTRE_USERNAME/kwezi-frontend.git
git push -u origin main
```

## Méthode 3 : GitHub Desktop (Le Plus Simple)

1. Ouvrir GitHub Desktop
2. File → Add Local Repository → Choisir le dossier `kwezi-app/`
3. Créer un commit : "Initial commit"
4. Publish repository → Nom : `kwezi-frontend`
5. Push to origin

## Méthode 4 : Upload Direct via GitHub Web

1. Aller sur https://github.com/new
2. Nom du repo : `kwezi-frontend`
3. Créer le repository
4. Cliquer sur "uploading an existing file"
5. Glisser-déposer tous les fichiers du dossier `kwezi-app/`
6. Commit!

---

**Note** : Le `.gitignore` est déjà présent dans le projet
