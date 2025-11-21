# 📦 COMMENT POUSSER KWEZI SUR GITHUB

## 🎯 VUE D'ENSEMBLE

Vous devez créer **2 repositories GitHub** :
1. `kwezi-backend` (Backend FastAPI)
2. `kwezi-frontend` (Frontend Expo)

---

## ✅ MÉTHODE RECOMMANDÉE : GitHub Desktop

**C'est la méthode la plus simple si vous êtes sur ordinateur de travail !**

### Télécharger GitHub Desktop
https://desktop.github.com/

### Étape 1 : Backend

1. **Ouvrir GitHub Desktop**
2. **File** → **Add Local Repository**
3. **Choisir** le dossier `/app/backend/`
4. Si Git n'est pas initialisé :
   - Cliquer sur "create a repository"
   - Nom : `kwezi-backend`
5. **Faire un commit** :
   - Message : `Initial commit - Kwezi Backend`
   - Cliquer sur "Commit to main"
6. **Publier** :
   - Cliquer sur "Publish repository"
   - Nom : `kwezi-backend`
   - ✅ Public
   - Cliquer sur "Publish Repository"

### Étape 2 : Frontend

1. **Dans GitHub Desktop**
2. **File** → **Add Local Repository**
3. **Choisir** le dossier `/app/kwezi-app/`
4. Si Git n'est pas initialisé :
   - Cliquer sur "create a repository"
   - Nom : `kwezi-frontend`
5. **Faire un commit** :
   - Message : `Initial commit - Kwezi Frontend`
   - Cliquer sur "Commit to main"
6. **Publier** :
   - Cliquer sur "Publish repository"
   - Nom : `kwezi-frontend`
   - ✅ Public
   - Cliquer sur "Publish Repository"

**TERMINÉ !** ✅

---

## 🔄 ALTERNATIVE : Via Terminal

Si vous préférez utiliser le terminal :

### Backend
```bash
cd /app/backend
git init
git add .
git commit -m "Initial commit - Kwezi Backend"
git branch -M main
git remote add origin https://github.com/VOTRE_USERNAME/kwezi-backend.git
git push -u origin main
```

### Frontend
```bash
cd /app/kwezi-app
git init
git add .
git commit -m "Initial commit - Kwezi Frontend"
git branch -M main
git remote add origin https://github.com/VOTRE_USERNAME/kwezi-frontend.git
git push -u origin main
```

---

## 📱 ALTERNATIVE : Upload Web (Sans Git)

**Si Git ne fonctionne pas sur votre ordinateur de travail :**

### Backend

1. **Aller sur** : https://github.com/new
2. **Nom** : `kwezi-backend`
3. **Visibilité** : Public
4. **Créer le repository**
5. **Cliquer sur** "uploading an existing file"
6. **Glisser-déposer** tous les fichiers du dossier `/app/backend/`
   - ⚠️ Sauf `__pycache__` et `.env`
7. **Commit** : "Initial commit"

### Frontend

1. **Aller sur** : https://github.com/new
2. **Nom** : `kwezi-frontend`
3. **Visibilité** : Public
4. **Créer le repository**
5. **Cliquer sur** "uploading an existing file"
6. **Glisser-déposer** tous les fichiers du dossier `/app/kwezi-app/`
   - ⚠️ Sauf `node_modules` et `.expo`
7. **Commit** : "Initial commit"

---

## ⚠️ FICHIERS À NE PAS POUSSER

### Backend
- ❌ `__pycache__/` (fichiers Python temporaires)
- ❌ `.env` (contient des secrets)
- ❌ `*.pyc` (fichiers compilés)

### Frontend
- ❌ `node_modules/` (dépendances npm - trop volumineux)
- ❌ `.expo/` (fichiers temporaires Expo)
- ❌ `dist/` (build artifacts)
- ❌ `.env` (si présent)

**Note** : Les `.gitignore` sont déjà configurés pour ignorer ces fichiers automatiquement.

---

## ✅ VÉRIFICATION

Une fois poussé, vérifiez que vous avez :

**Backend (`kwezi-backend`)** :
- ✅ `server.py`
- ✅ `requirements.txt`
- ✅ `render.yaml`
- ✅ Dossiers `audio/`, `verbes/`, etc.
- ✅ `.gitignore`
- ❌ PAS de `__pycache__`
- ❌ PAS de `.env`

**Frontend (`kwezi-frontend`)** :
- ✅ Dossier `app/`
- ✅ `package.json`
- ✅ `app.json`
- ✅ `vercel.json`
- ✅ Dossiers `assets/`, `components/`, `contexts/`, etc.
- ✅ `.gitignore`
- ❌ PAS de `node_modules/`
- ❌ PAS de `.expo/`

---

## 🚀 PROCHAINE ÉTAPE

Une fois les 2 repositories créés sur GitHub :

1. ✅ Déployer le backend sur **Render** (connecter le repo `kwezi-backend`)
2. ✅ Déployer le frontend sur **Vercel** (connecter le repo `kwezi-frontend`)

Suivre le guide : `/app/GUIDE_DEPLOIEMENT.md`

---

## 🆘 PROBLÈMES COURANTS

### "Permission denied" ou "Authentication failed"

**Solution** :
- Si GitHub Desktop : Vous connecter à GitHub dans l'app
- Si Terminal : Configurer Git :
  ```bash
  git config --global user.name "Votre Nom"
  git config --global user.email "votre.email@example.com"
  ```
- Utiliser un Personal Access Token au lieu du mot de passe

### "Repository not found"

**Solution** :
- Vérifier que le repository existe sur GitHub
- Vérifier l'URL du remote : `git remote -v`

### Fichiers trop volumineux

**Solution** :
- S'assurer que `node_modules/` est ignoré (frontend)
- S'assurer que `.expo/` est ignoré (frontend)
- Vérifier que `.gitignore` est bien présent

---

**Bon courage ! 🚀**
