# 📥 GUIDE : Téléchargement et Déploiement Complet

## 📦 ÉTAPE 1 : Télécharger les Fichiers (5 min)

### Fichiers à Télécharger depuis Emergent

Vous devez télécharger ces 3 fichiers depuis l'environnement Emergent vers votre ordinateur :

1. **`kwezi-backend-source.tar.gz`** (645 KB)
   - Chemin : `/app/kwezi-backend-source.tar.gz`
   - Contenu : Backend FastAPI avec audios

2. **`kwezi-frontend-source.tar.gz`** (2.4 MB)
   - Chemin : `/app/kwezi-frontend-source.tar.gz`
   - Contenu : Frontend Expo (sans node_modules)

3. **`mongodb_export_json/`** (dossier)
   - Chemin : `/app/mongodb_export_json/`
   - Contenu : Données JSON à importer dans MongoDB Atlas

### Comment Télécharger ?

**Dans Emergent**, il y a généralement un bouton de téléchargement de fichiers ou vous pouvez :
- Utiliser l'explorateur de fichiers Emergent
- Cliquer droit sur les fichiers → Télécharger

---

## 🔧 ÉTAPE 2 : Extraire les Fichiers sur Votre Ordinateur (2 min)

### Sur Windows :
1. Télécharger **7-Zip** : https://www.7-zip.org/
2. Clic droit sur `kwezi-backend-source.tar.gz` → 7-Zip → Extraire ici
3. Renommer le dossier `backend_clean` en `backend`
4. Clic droit sur `kwezi-frontend-source.tar.gz` → 7-Zip → Extraire ici
5. Renommer le dossier `kwezi-app` comme vous voulez (ou garder le nom)

### Sur Mac/Linux :
```bash
# Extraire le backend
tar -xzf kwezi-backend-source.tar.gz
mv backend_clean backend

# Extraire le frontend
tar -xzf kwezi-frontend-source.tar.gz
```

### Résultat :
Vous devriez avoir sur votre ordinateur :
```
📁 Téléchargements/
  📁 backend/           ← Backend complet
  📁 kwezi-app/         ← Frontend (sans node_modules)
  📁 mongodb_export_json/   ← Données MongoDB
```

---

## 📂 ÉTAPE 3 : Installer les Dépendances Frontend (5 min)

Le frontend n'a pas `node_modules` (trop lourd), vous devez les installer :

### Installation Node.js (si pas déjà installé)
- Télécharger : https://nodejs.org/ (version LTS)

### Installer les dépendances
```bash
# Ouvrir un terminal dans le dossier kwezi-app/
cd kwezi-app/

# Installer les dépendances
npm install
# OU
yarn install
```

⏳ **Cela prendra 2-3 minutes**

✅ **Frontend prêt !**

---

## 🐙 ÉTAPE 4 : Pousser sur GitHub avec GitHub Desktop (10 min)

### A. Backend

1. **Ouvrir GitHub Desktop**
2. **File** → **Add Local Repository**
3. **Choisir** le dossier `backend/` que vous avez extrait
4. **Cliquer** sur "create a repository here instead"
   - Nom : `kwezi-backend`
5. **Commit** : "Initial commit - Kwezi Backend"
6. **Publish repository** → Public → Publier

✅ **Backend sur GitHub !**
URL : `https://github.com/VOTRE_USERNAME/kwezi-backend`

### B. Frontend

1. **File** → **Add Local Repository**
2. **Choisir** le dossier `kwezi-app/`
3. **Cliquer** sur "create a repository here instead"
   - Nom : `kwezi-frontend`
4. **Commit** : "Initial commit - Kwezi Frontend"
5. **Publish repository** → Public → Publier

✅ **Frontend sur GitHub !**
URL : `https://github.com/VOTRE_USERNAME/kwezi-frontend`

---

## 🗄️ ÉTAPE 5 : MongoDB Atlas (10 min)

### 5.1 Créer le Cluster

1. **Aller sur** : https://www.mongodb.com/cloud/atlas/register
2. **Créer un compte**
3. **Créer un cluster M0 gratuit** :
   - Provider : AWS
   - Region : Europe (Frankfurt ou Paris)
   - Nom : `kwezi-cluster`

### 5.2 Configurer l'Accès

**Network Access** :
- Security → Network Access → Add IP Address
- Allow Access from Anywhere (0.0.0.0/0)

**Database User** :
- Security → Database Access → Add New Database User
- Username : `kwezi_admin`
- Password : `[GÉNÉRER ET NOTER]` ⚠️
- Role : Read and write to any database

### 5.3 Connection String

1. **Database** → **Connect** → "Connect your application"
2. **Copier** :
   ```
   mongodb+srv://kwezi_admin:<password>@kwezi-cluster.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```
3. **Remplacer** `<password>` et **ajouter** `/mayotte_app` à la fin :
   ```
   mongodb+srv://kwezi_admin:VOTRE_MOT_DE_PASSE@kwezi-cluster.xxxxx.mongodb.net/mayotte_app?retryWrites=true&w=majority
   ```

⚠️ **SAUVEGARDER CETTE STRING !**

### 5.4 Importer les Données

**Avec MongoDB Compass** :
1. Télécharger : https://www.mongodb.com/try/download/compass
2. Se connecter avec la connection string
3. Créer base de données : `mayotte_app`
4. Pour chaque fichier JSON du dossier `mongodb_export_json/` :
   - Créer la collection (words, sentences, exercises)
   - Add Data → Import JSON file
   - Sélectionner le fichier
   - Import

✅ **Vérifier** :
- `words` : 627 documents
- `sentences` : 72 documents
- `exercises` : 12 documents

---

## 🚀 ÉTAPE 6 : Déployer sur Render (Backend) (10 min)

### 6.1 Créer le Service

1. **Aller sur** : https://render.com
2. **Créer un compte** (ou se connecter)
3. **Dashboard** → **New +** → **Web Service**
4. **Connect** votre compte GitHub
5. **Sélectionner** le repository `kwezi-backend`

### 6.2 Configuration

**Settings** :
- **Name** : `kwezi-backend`
- **Region** : Frankfurt (EU Central)
- **Branch** : `main`
- **Root Directory** : *(laisser vide)*
- **Runtime** : `Python 3`
- **Build Command** : `pip install -r requirements.txt`
- **Start Command** : `uvicorn server:app --host 0.0.0.0 --port $PORT`
- **Instance Type** : `Free`

### 6.3 Variables d'Environnement

**Environment** → **Add Environment Variable** :

| Key | Value |
|-----|-------|
| `MONGO_URL` | `mongodb+srv://kwezi_admin:VOTRE_MOT_DE_PASSE@kwezi-cluster.xxxxx.mongodb.net/mayotte_app?retryWrites=true&w=majority` |

### 6.4 Déployer

1. **Cliquer** sur "Create Web Service"
2. ⏳ **Attendre** 3-5 minutes
3. **Noter l'URL** : `https://kwezi-backend.onrender.com`

### 6.5 Tester

```bash
curl https://kwezi-backend.onrender.com/api/words
# Devrait retourner 627 mots
```

✅ **Backend déployé !**

---

## 🌐 ÉTAPE 7 : Déployer sur Vercel (Frontend) (10 min)

### 7.1 Importer le Projet

1. **Aller sur** : https://vercel.com
2. **Se connecter** (déjà fait ✅)
3. **Add New...** → **Project**
4. **Import** le repository `kwezi-frontend`

### 7.2 Configuration

**Settings** :
- **Framework Preset** : Other
- **Root Directory** : `./`
- **Build Command** : `npx expo export -p web`
- **Output Directory** : `dist`
- **Install Command** : *(par défaut)*

### 7.3 Variables d'Environnement

**Environment Variables** :

| Name | Value | Environment |
|------|-------|-------------|
| `EXPO_PUBLIC_BACKEND_URL` | `https://kwezi-backend.onrender.com` | Production, Preview, Development |

⚠️ **Important** : Utiliser l'URL Render de l'étape 6

### 7.4 Déployer

1. **Deploy**
2. ⏳ **Attendre** 3-5 minutes
3. **Noter l'URL** : `https://kwezi-frontend.vercel.app`

### 7.5 Tester

1. **Ouvrir** : `https://kwezi-frontend.vercel.app`
2. **Vérifier** :
   - ✅ Page d'accueil s'affiche
   - ✅ Module "Apprendre" charge les mots
   - ✅ Audio fonctionne
   - ✅ Jeux fonctionnent

✅ **Frontend déployé !**

---

## 🎉 TERMINÉ !

### Votre Application est En Ligne ! 🚀

**URLs** :
- **Frontend** : https://kwezi-frontend.vercel.app
- **Backend** : https://kwezi-backend.onrender.com
- **Database** : MongoDB Atlas

**Statistiques** :
- 627 mots avec audio
- 72 phrases
- 12 exercices
- 100% gratuit !

---

## 🔄 Mises à Jour Futures

### Modifier le Code

1. **Faire des modifications** localement
2. **Commit** avec GitHub Desktop
3. **Push** to origin
4. **Render et Vercel** redéploient automatiquement ! ✨

### Ajouter des Mots

1. **Se connecter** à MongoDB Atlas via Compass
2. **Modifier** la collection `words`
3. **Pas besoin de redéployer** !

---

## 🆘 Besoin d'Aide ?

**MongoDB** : https://docs.atlas.mongodb.com/  
**Render** : https://render.com/docs  
**Vercel** : https://vercel.com/docs

---

*Guide créé le 11 Décembre 2025*  
*Application Kwezi v1.0.0*
