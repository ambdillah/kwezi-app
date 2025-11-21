# ⚡ DÉPLOIEMENT RAPIDE - KWEZI

## 🎯 EN 3 ÉTAPES

### ÉTAPE 1 : MongoDB Atlas (5 minutes)

1. **Créer un compte** : https://www.mongodb.com/cloud/atlas/register
2. **Créer un cluster M0 gratuit** (Europe)
3. **Configurer** :
   - Network Access : `0.0.0.0/0` (Allow All)
   - Database User : `kwezi_admin` / `[MOT_DE_PASSE]`
4. **Obtenir la connection string** :
   ```
   mongodb+srv://kwezi_admin:MOT_DE_PASSE@kwezi-cluster.xxxxx.mongodb.net/mayotte_app?retryWrites=true&w=majority
   ```
5. **Importer les données** :
   - Télécharger : `/app/mongodb_export_json/` ou `/app/kwezi_mongodb_export.tar.gz`
   - Utiliser MongoDB Compass pour importer les fichiers JSON

---

### ÉTAPE 2 : Render - Backend (10 minutes)

1. **Créer un compte** : https://render.com
2. **New Web Service** → Connecter GitHub
3. **Configuration** :
   ```
   Name: kwezi-backend
   Build Command: pip install -r requirements.txt
   Start Command: uvicorn server:app --host 0.0.0.0 --port $PORT
   ```
4. **Variable d'environnement** :
   ```
   MONGO_URL = mongodb+srv://kwezi_admin:MOT_DE_PASSE@...
   ```
5. **Déployer** → Noter l'URL : `https://kwezi-backend.onrender.com`

---

### ÉTAPE 3 : Vercel - Frontend (10 minutes)

1. **Créer un compte** : https://vercel.com
2. **New Project** → Connecter GitHub
3. **Configuration** :
   ```
   Build Command: npx expo export -p web
   Output Directory: dist
   ```
4. **Variable d'environnement** :
   ```
   EXPO_PUBLIC_BACKEND_URL = https://kwezi-backend.onrender.com
   ```
5. **Déployer** → Noter l'URL : `https://kwezi-frontend.vercel.app`

---

## ✅ VÉRIFICATION

**Test Backend** :
```bash
curl https://kwezi-backend.onrender.com/api/words | jq length
# Devrait retourner: 627
```

**Test Frontend** :
Ouvrir `https://kwezi-frontend.vercel.app` dans le navigateur

---

## 📦 FICHIERS À TÉLÉCHARGER

### Données MongoDB
- **Format JSON** : `/app/mongodb_export_json/`
  - `words.json` (627 mots)
  - `sentences.json` (72 phrases)
  - `exercises.json` (12 exercices)

- **Archive compressée** : `/app/kwezi_mongodb_export.tar.gz` (43 KB)

### Code Source
- **Backend** : `/app/backend/`
  - Pousser sur GitHub : `kwezi-backend`
  
- **Frontend** : `/app/kwezi-app/`
  - Pousser sur GitHub : `kwezi-frontend`

---

## 🆘 BESOIN D'AIDE ?

**MongoDB Atlas** :
- Docs : https://docs.atlas.mongodb.com/
- Support : https://support.mongodb.com/

**Render** :
- Docs : https://render.com/docs
- Support : support@render.com

**Vercel** :
- Docs : https://vercel.com/docs
- Support : https://vercel.com/support

---

## 🎉 C'EST TERMINÉ !

Votre application est maintenant en ligne ! 🚀

**Prochaines étapes** :
1. Tester toutes les fonctionnalités
2. Configurer un domaine personnalisé
3. Ajouter Google Analytics
4. Préparer le déploiement mobile (Play Store / App Store)

---

*Guide créé le 21 Novembre 2025*
