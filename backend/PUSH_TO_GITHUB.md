# 🚀 Comment Pousser le Backend sur GitHub

## Méthode 1 : GitHub CLI (Recommandé si installé)

```bash
# Dans le dossier backend/
gh repo create kwezi-backend --public --source=. --remote=origin
git init
git add .
git commit -m "Initial commit - Kwezi Backend API"
git push -u origin main
```

## Méthode 2 : Git + GitHub Web

```bash
# 1. Créer un nouveau repo sur GitHub.com : kwezi-backend

# 2. Dans le dossier backend/
git init
git add .
git commit -m "Initial commit - Kwezi Backend API"
git branch -M main
git remote add origin https://github.com/VOTRE_USERNAME/kwezi-backend.git
git push -u origin main
```

## Méthode 3 : GitHub Desktop (Le Plus Simple)

1. Ouvrir GitHub Desktop
2. File → Add Local Repository → Choisir le dossier `backend/`
3. Créer un commit : "Initial commit"
4. Publish repository → Nom : `kwezi-backend`
5. Push to origin

## Méthode 4 : Upload Direct via GitHub Web

1. Aller sur https://github.com/new
2. Nom du repo : `kwezi-backend`
3. Créer le repository
4. Cliquer sur "uploading an existing file"
5. Glisser-déposer tous les fichiers du dossier `backend/`
6. Commit!

---

**Note** : N'oubliez pas d'ajouter un `.gitignore` :
```
__pycache__/
*.pyc
*.pyo
.env
.DS_Store
```
