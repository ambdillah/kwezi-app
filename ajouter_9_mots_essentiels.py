#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour ajouter 9 mots essentiels manquants
Application Kwezi - Préparation au déploiement
"""

import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# Connexion MongoDB
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URL)
db = client["mayotte_app"]
words_collection = db["words"]

# 9 mots essentiels à ajouter
# Note: Les traductions seront ajoutées sans audio pour l'instant
# L'utilisateur pourra ajouter les audios plus tard
nouveaux_mots = [
    # SALUTATIONS (5 mots)
    {
        "french": "Bonsoir",
        "shimaore": "Bariza ya haoueri",  # À confirmer avec l'utilisateur
        "kibouchi": "Tsara hariva",  # À confirmer avec l'utilisateur
        "category": "salutations",
        "difficulty": 1,
        "emoji": "🌙",
        "has_audio": False,
        "dual_audio_system": False,
        "shimoare_has_audio": False,
        "kibouchi_has_audio": False,
        "shimoare_audio_filename": None,
        "kibouchi_audio_filename": None
    },
    {
        "french": "À bientôt",
        "shimaore": "Taratibu",  # À confirmer avec l'utilisateur
        "kibouchi": "Ambeni mangni",  # À confirmer avec l'utilisateur
        "category": "salutations",
        "difficulty": 1,
        "emoji": "👋",
        "has_audio": False,
        "dual_audio_system": False,
        "shimoare_has_audio": False,
        "kibouchi_has_audio": False,
        "shimoare_audio_filename": None,
        "kibouchi_audio_filename": None
    },
    {
        "french": "Pardon",
        "shimaore": "Soimahani",
        "kibouchi": "Miala tsaw",  # À confirmer avec l'utilisateur
        "category": "salutations",
        "difficulty": 1,
        "emoji": "🙏",
        "has_audio": False,
        "dual_audio_system": False,
        "shimoare_has_audio": False,
        "kibouchi_has_audio": False,
        "shimoare_audio_filename": None,
        "kibouchi_audio_filename": None
    },
    {
        "french": "Comment vas-tu",
        "shimaore": "Ojé udjé",  # À confirmer avec l'utilisateur
        "kibouchi": "Akori anaou",  # À confirmer avec l'utilisateur
        "category": "salutations",
        "difficulty": 1,
        "emoji": "💬",
        "has_audio": False,
        "dual_audio_system": False,
        "shimoare_has_audio": False,
        "kibouchi_has_audio": False,
        "shimoare_audio_filename": None,
        "kibouchi_audio_filename": None
    },
    {
        "french": "De rien",
        "shimaore": "Tsena kya hiri",  # À confirmer avec l'utilisateur
        "kibouchi": "Tra mahaw",  # À confirmer avec l'utilisateur
        "category": "salutations",
        "difficulty": 1,
        "emoji": "😊",
        "has_audio": False,
        "dual_audio_system": False,
        "shimoare_has_audio": False,
        "kibouchi_has_audio": False,
        "shimoare_audio_filename": None,
        "kibouchi_audio_filename": None
    },
    
    # NOMBRES (3 mots)
    {
        "french": "Zéro",
        "shimaore": "Safou",
        "kibouchi": "Safou",
        "category": "nombres",
        "difficulty": 1,
        "emoji": "0️⃣",
        "has_audio": False,
        "dual_audio_system": False,
        "shimoare_has_audio": False,
        "kibouchi_has_audio": False,
        "shimoare_audio_filename": None,
        "kibouchi_audio_filename": None
    },
    {
        "french": "Mille",
        "shimaore": "Alfu",
        "kibouchi": "Alfu",
        "category": "nombres",
        "difficulty": 2,
        "emoji": "💯",
        "has_audio": False,
        "dual_audio_system": False,
        "shimoare_has_audio": False,
        "kibouchi_has_audio": False,
        "shimoare_audio_filename": None,
        "kibouchi_audio_filename": None
    },
    
    # EXPRESSIONS / QUANTITÉS (2 mots)
    {
        "french": "Beaucoup",
        "shimaore": "Vindji",
        "kibouchi": "Marivo",
        "category": "expressions",
        "difficulty": 1,
        "emoji": "➕",
        "has_audio": False,
        "dual_audio_system": False,
        "shimoare_has_audio": False,
        "kibouchi_has_audio": False,
        "shimoare_audio_filename": None,
        "kibouchi_audio_filename": None
    },
    {
        "french": "Peu",
        "shimaore": "Tsi vindji",
        "kibouchi": "Keli keli",  # À confirmer avec l'utilisateur
        "category": "expressions",
        "difficulty": 1,
        "emoji": "➖",
        "has_audio": False,
        "dual_audio_system": False,
        "shimoare_has_audio": False,
        "kibouchi_has_audio": False,
        "shimoare_audio_filename": None,
        "kibouchi_audio_filename": None
    }
]

def ajouter_mots():
    """Ajoute les 9 mots essentiels à la base de données"""
    print("🚀 Ajout de 9 mots essentiels à la base de données...\n")
    
    # Compter les mots actuels
    total_avant = words_collection.count_documents({})
    print(f"📊 Nombre de mots AVANT l'ajout : {total_avant}")
    
    mots_ajoutes = 0
    mots_existants = 0
    
    for mot in nouveaux_mots:
        # Vérifier si le mot existe déjà
        existant = words_collection.find_one({"french": mot["french"]})
        
        if existant:
            print(f"⚠️  '{mot['french']}' existe déjà - ignoré")
            mots_existants += 1
        else:
            # Ajouter le nouveau mot
            result = words_collection.insert_one(mot)
            print(f"✅ '{mot['french']}' ajouté avec succès")
            print(f"   - Shimaoré: {mot['shimaore']}")
            print(f"   - Kibouchi: {mot['kibouchi']}")
            print(f"   - Catégorie: {mot['category']}")
            print()
            mots_ajoutes += 1
    
    # Compter les mots après l'ajout
    total_apres = words_collection.count_documents({})
    
    print("\n" + "="*60)
    print("📊 RÉSUMÉ DE L'AJOUT")
    print("="*60)
    print(f"✅ Mots ajoutés : {mots_ajoutes}/9")
    print(f"⚠️  Mots déjà existants : {mots_existants}/9")
    print(f"📈 Total AVANT : {total_avant} mots")
    print(f"📈 Total APRÈS : {total_apres} mots")
    print(f"➕ Différence : +{total_apres - total_avant} mots")
    print("="*60)
    
    # Statistiques par catégorie
    print("\n📊 RÉPARTITION PAR CATÉGORIE :")
    categories = words_collection.distinct("category")
    for cat in sorted(categories):
        count = words_collection.count_documents({"category": cat})
        print(f"   - {cat.capitalize()}: {count} mots")
    
    print("\n✅ Opération terminée avec succès!")
    print("\n⚠️  NOTE IMPORTANTE:")
    print("   Les traductions ont été ajoutées sans audio.")
    print("   Vous devrez enregistrer les audios et les ajouter ultérieurement.")
    print("   Les traductions marquées 'À confirmer' doivent être vérifiées.")

if __name__ == "__main__":
    try:
        ajouter_mots()
    except Exception as e:
        print(f"\n❌ ERREUR : {e}")
        raise
