# 🚀 GUIDE DE DÉPLOIEMENT - APPLICATION KWEZI

**Date** : 21 Novembre 2025  
**Version** : 1.0.0

---

## 📋 PRÉ-REQUIS

### Comptes Nécessaires
- [ ] Compte MongoDB Atlas (gratuit)
- [ ] Compte Render (gratuit)
- [ ] Compte Vercel (gratuit)
- [ ] Compte GitHub (pour le code source)

### Fichiers Exportés
- ✅ `/app/mongodb_export/` - Dump BSON complet
- ✅ `/app/mongodb_export_json/` - Export JSON lisible

---

## ÉTAPE 1 : MONGODB ATLAS (Base de Données)

### 1.1 Créer un Cluster MongoDB Atlas

1. **Aller sur** : https://www.mongodb.com/cloud/atlas/register
2. **S'inscrire** avec email ou Google
3. **Créer un nouveau cluster** :
   - Choisir : **M0 Free**
   - Provider : **AWS**
   - Region : **Europe (Irlande)** ou **Paris**
   - Nom du cluster : `kwezi-cluster`

### 1.2 Configurer l'Accès Réseau

1. **Dans MongoDB Atlas** → Security → Network Access
2. **Cliquer sur** "Add IP Address"
3. **Choisir** "Allow Access from Anywhere" (0.0.0.0/0)
   - ⚠️ Pour la production, il est recommandé de restreindre aux IPs de Render
4. **Confirmer**

### 1.3 Créer un Utilisateur de Base de Données

1. **Dans MongoDB Atlas** → Security → Database Access
2. **Cliquer sur** "Add New Database User"
3. **Remplir** :
   - Username : `kwezi_admin`
   - Password : `[GÉNÉRER UN MOT DE PASSE FORT]` (noter ce mot de passe !)
   - Built-in Role : **Read and write to any database**
4. **Confirmer**

### 1.4 Obtenir la Connection String

1. **Dans MongoDB Atlas** → Databases → Connect
2. **Choisir** "Connect your application"
3. **Driver** : Python, Version : 3.12 or later
4. **Copier** la connection string :
   ```
   mongodb+srv://kwezi_admin:<password>@kwezi-cluster.xxxxx.mongodb.net/?retryWrites=true&w=majority
   ```
5. **Remplacer** `<password>` par votre mot de passe
6. **Ajouter** le nom de la base à la fin : `mayotte_app`
   ```
   mongodb+srv://kwezi_admin:VOTRE_MOT_DE_PASSE@kwezi-cluster.xxxxx.mongodb.net/mayotte_app?retryWrites=true&w=majority
   ```

### 1.5 Importer les Données

**Option A : Avec MongoDB Compass (Recommandé)**

1. **Télécharger** MongoDB Compass : https://www.mongodb.com/try/download/compass
2. **Se connecter** avec la connection string MongoDB Atlas
3. **Créer la base** : `mayotte_app`
4. **Pour chaque collection** (words, sentences, exercises) :
   - Créer la collection
   - Cliquer sur "Add Data" → "Import JSON or CSV file"
   - Sélectionner le fichier depuis `/app/mongodb_export_json/`
   - Importer

**Option B : Avec mongorestore (Ligne de commande)**

```bash
# Sur votre machine locale, après avoir téléchargé /app/mongodb_export/
mongorestore --uri="mongodb+srv://kwezi_admin:VOTRE_MOT_DE_PASSE@kwezi-cluster.xxxxx.mongodb.net/mayotte_app" mongodb_export/mayotte_app/
```

### 1.6 Vérifier l'Import

1. **Dans MongoDB Atlas** → Databases → Browse Collections
2. **Vérifier** :
   - `mayotte_app.words` : 627 documents ✅
   - `mayotte_app.sentences` : 72 documents ✅
   - `mayotte_app.exercises` : 12 documents ✅

---

## ÉTAPE 2 : RENDER (Backend FastAPI)

### 2.1 Pousser le Code sur GitHub

**Si vous n'avez pas encore de repository GitHub :**

```bash
# Sur votre machine locale
cd /app/backend
git init
git add .
git commit -m "Initial commit - Kwezi Backend"

# Créer un nouveau repository sur GitHub : kwezi-backend
git remote add origin https://github.com/VOTRE_USERNAME/kwezi-backend.git
git branch -M main
git push -u origin main
```

### 2.2 Déployer sur Render

1. **Aller sur** : https://render.com
2. **S'inscrire** / Se connecter
3. **Cliquer sur** "New +" → "Web Service"
4. **Connecter** votre repository GitHub `kwezi-backend`

### 2.3 Configuration du Service

**Paramètres du service :**
- **Name** : `kwezi-backend`
- **Region** : `Frankfurt (EU Central)`
- **Branch** : `main`
- **Root Directory** : *(laisser vide si le backend est à la racine)*
- **Runtime** : `Python 3`
- **Build Command** : `pip install -r requirements.txt`
- **Start Command** : `uvicorn server:app --host 0.0.0.0 --port $PORT`
- **Instance Type** : `Free`

### 2.4 Variables d'Environnement

**Dans Render** → Environment :

| Key | Value |
|-----|-------|
| `MONGO_URL` | `mongodb+srv://kwezi_admin:VOTRE_MOT_DE_PASSE@kwezi-cluster.xxxxx.mongodb.net/mayotte_app?retryWrites=true&w=majority` |

### 2.5 Déployer

1. **Cliquer sur** "Create Web Service"
2. **Attendre** le déploiement (2-5 minutes)
3. **Noter l'URL** : `https://kwezi-backend.onrender.com`

### 2.6 Tester l'API

```bash
# Tester l'endpoint words
curl https://kwezi-backend.onrender.com/api/words

# Devrait retourner 627 mots en JSON
```

---

## ÉTAPE 3 : VERCEL (Frontend Expo Web)

### 3.1 Préparer le Frontend

**Mettre à jour la variable d'environnement :**

Créer `/app/kwezi-app/.env.production` :
```
EXPO_PUBLIC_BACKEND_URL=https://kwezi-backend.onrender.com
```

### 3.2 Pousser le Code sur GitHub

```bash
# Sur votre machine locale
cd /app/kwezi-app
git init
git add .
git commit -m "Initial commit - Kwezi Frontend"

# Créer un nouveau repository sur GitHub : kwezi-frontend
git remote add origin https://github.com/VOTRE_USERNAME/kwezi-frontend.git
git branch -M main
git push -u origin main
```

### 3.3 Déployer sur Vercel

1. **Aller sur** : https://vercel.com
2. **S'inscrire** / Se connecter avec GitHub
3. **Cliquer sur** "Add New..." → "Project"
4. **Importer** le repository `kwezi-frontend`

### 3.4 Configuration du Projet

**Paramètres du projet :**
- **Framework Preset** : `Other`
- **Root Directory** : `./` (ou laisser vide)
- **Build Command** : `npx expo export -p web`
- **Output Directory** : `dist`
- **Install Command** : `npm install` (ou laisser par défaut)

### 3.5 Variables d'Environnement

**Dans Vercel** → Settings → Environment Variables :

| Key | Value | Environments |
|-----|-------|--------------|
| `EXPO_PUBLIC_BACKEND_URL` | `https://kwezi-backend.onrender.com` | Production, Preview, Development |

### 3.6 Déployer

1. **Cliquer sur** "Deploy"
2. **Attendre** le déploiement (3-8 minutes)
3. **Noter l'URL** : `https://kwezi-frontend.vercel.app` (ou votre domaine personnalisé)

---

## ÉTAPE 4 : VÉRIFICATION FINALE

### 4.1 Tester le Backend

```bash
# Test 1: Récupérer tous les mots
curl https://kwezi-backend.onrender.com/api/words | jq length
# Devrait retourner: 627

# Test 2: Filtrer par catégorie
curl "https://kwezi-backend.onrender.com/api/words?category=salutations" | jq length
# Devrait retourner: 12

# Test 3: Récupérer les phrases
curl https://kwezi-backend.onrender.com/api/sentences | jq length
# Devrait retourner: 72
```

### 4.2 Tester le Frontend

1. **Ouvrir** : `https://kwezi-frontend.vercel.app`
2. **Vérifier** :
   - [ ] Page d'accueil s'affiche correctement
   - [ ] Module "Apprendre" charge les mots
   - [ ] Lecture audio fonctionne
   - [ ] Filtres par catégorie fonctionnent
   - [ ] Module "Jeux" fonctionne
   - [ ] Module "Découverte" s'affiche

### 4.3 Tests de Performance

**Vérifier la vitesse de chargement :**
- **Frontend** : PageSpeed Insights
- **Backend** : Tester les temps de réponse API

---

## 🔧 DÉPANNAGE

### Problème : Backend ne démarre pas sur Render

**Solution** :
1. Vérifier les logs dans Render Dashboard
2. Vérifier que `requirements.txt` est complet
3. Vérifier la variable `MONGO_URL`

### Problème : Frontend ne charge pas les données

**Solution** :
1. Ouvrir la console du navigateur (F12)
2. Vérifier les requêtes réseau
3. S'assurer que `EXPO_PUBLIC_BACKEND_URL` est correct
4. Vérifier les CORS sur le backend

### Problème : Audio ne fonctionne pas

**Solution** :
1. Vérifier que les fichiers audio sont bien dans `/app/backend/audio/`
2. S'assurer que le dossier `audio` est dans le repository GitHub
3. Vérifier les logs backend pour les requêtes audio

### Problème : MongoDB Atlas - Connexion refusée

**Solution** :
1. Vérifier que l'IP 0.0.0.0/0 est autorisée dans Network Access
2. Vérifier le mot de passe de l'utilisateur
3. Vérifier que la connection string est correcte

---

## 📊 MONITORING

### Render (Backend)
- **Logs** : Render Dashboard → Logs
- **Métriques** : CPU, Memory usage
- **Alertes** : Configurer les notifications

### Vercel (Frontend)
- **Analytics** : Vercel Dashboard → Analytics
- **Vitals** : Performances des pages
- **Logs** : Erreurs et avertissements

### MongoDB Atlas
- **Metrics** : Connexions, Opérations/sec
- **Alerts** : Configurer pour l'espace disque

---

## 🔄 MISES À JOUR FUTURES

### Mettre à jour le Backend
```bash
git add .
git commit -m "Description des changements"
git push origin main
# Render déploie automatiquement
```

### Mettre à jour le Frontend
```bash
git add .
git commit -m "Description des changements"
git push origin main
# Vercel déploie automatiquement
```

### Mettre à jour la Base de Données
1. Se connecter à MongoDB Atlas via Compass
2. Modifier/ajouter des documents
3. Pas besoin de redéployer l'application

---

## 💰 COÛTS

### Gratuit (Tier Free)
- **MongoDB Atlas** : 512 MB gratuit (largement suffisant pour 627 mots)
- **Render** : 750 heures/mois gratuit
- **Vercel** : 100 GB bande passante/mois gratuit

### Limitations Tier Free
- **Render** : Le service "dort" après 15 min d'inactivité (redémarre au premier appel)
- **MongoDB Atlas** : 512 MB de stockage max
- **Vercel** : Pas de domaine personnalisé inclus

### Upgrade Recommandé (Production)
- **Render** : Starter ($7/mois) - Pas de sommeil
- **MongoDB Atlas** : M10 ($57/mois) - Plus de performances
- **Vercel** : Pro ($20/mois) - Domaine personnalisé + Analytics

---

## 🎉 FÉLICITATIONS !

Votre application Kwezi est maintenant déployée ! 🚀

**URLs de Production :**
- **Frontend** : https://kwezi-frontend.vercel.app
- **Backend API** : https://kwezi-backend.onrender.com
- **Base de données** : MongoDB Atlas

**Prochaines étapes :**
1. Configurer un nom de domaine personnalisé
2. Ajouter Google Analytics
3. Configurer les paiements Stripe
4. Déployer sur Play Store / App Store (mobile)

---

*Guide créé le 21 Novembre 2025*  
*Application Kwezi v1.0.0*
