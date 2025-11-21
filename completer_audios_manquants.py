#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour compléter les audios manquants en réutilisant des audios similaires
Application Kwezi
"""

import os
import shutil
from pymongo import MongoClient

# Connexion MongoDB
MONGO_URL = "mongodb://localhost:27017/"
client = MongoClient(MONGO_URL)
db = client["mayotte_app"]
words_collection = db["words"]

def completer_audios():
    """Complète les audios manquants en copiant des audios similaires"""
    print("🔄 Complétion des audios manquants...")
    print()
    
    # 1. Copier l'audio de "Excuse-moi/pardon" vers "Pardon"
    print("1. Pardon - Réutilisation de l'audio de 'Excuse-moi/pardon'")
    excuse_moi = words_collection.find_one({"french": "Excuse-moi/pardon"})
    pardon = words_collection.find_one({"french": "Pardon"})
    
    if excuse_moi and pardon:
        shimoare_audio = excuse_moi.get("shimoare_audio_filename")
        kibouchi_audio = excuse_moi.get("kibouchi_audio_filename")
        
        if shimoare_audio and kibouchi_audio:
            # Les fichiers sont déjà dans salutations, pas besoin de copier
            words_collection.update_one(
                {"_id": pardon["_id"]},
                {"$set": {
                    "shimoare_audio_filename": shimoare_audio,
                    "kibouchi_audio_filename": kibouchi_audio,
                    "shimoare_has_audio": True,
                    "kibouchi_has_audio": True,
                    "dual_audio_system": True,
                    "has_audio": True
                }}
            )
            print(f"   ✅ Audio ajouté: {shimoare_audio} / {kibouchi_audio}")
        else:
            print("   ⚠️  Audio source non trouvé")
    else:
        print("   ❌ Mots non trouvés")
    print()
    
    # 2. Pour "À bientôt" - utiliser "Oukou wa hairi" de "Bonne nuit"
    print("2. À bientôt - Ajout audio Shimaoré de 'Bonne nuit'")
    bonne_nuit = words_collection.find_one({"french": "Bonne nuit"})
    a_bientot = words_collection.find_one({"french": "À bientôt"})
    
    if bonne_nuit and a_bientot:
        shimoare_audio = bonne_nuit.get("shimoare_audio_filename")  # Oukou wa hairi.m4a
        
        if shimoare_audio:
            words_collection.update_one(
                {"_id": a_bientot["_id"]},
                {"$set": {
                    "shimoare_audio_filename": shimoare_audio,
                    "shimoare_has_audio": True
                }}
            )
            print(f"   ✅ Audio Shimaoré ajouté: {shimoare_audio}")
        else:
            print("   ⚠️  Audio source non trouvé")
    else:
        print("   ❌ Mots non trouvés")
    print()
    
    # 3. Pour "Bonsoir" - utiliser "Tsara" de "Ça va bien" pour Kibouchi
    print("3. Bonsoir - Tentative avec 'Tsara' de 'Ça va bien'")
    ca_va_bien = words_collection.find_one({"french": "Ça va bien"})
    bonsoir = words_collection.find_one({"french": "Bonsoir"})
    
    if ca_va_bien and bonsoir:
        kibouchi_audio = ca_va_bien.get("kibouchi_audio_filename")  # Tsara.m4a
        
        if kibouchi_audio:
            # Note: Cet audio est pour "tsara" seul, pas "tsara hariva"
            # C'est une solution temporaire
            words_collection.update_one(
                {"_id": bonsoir["_id"]},
                {"$set": {
                    "kibouchi_audio_filename": kibouchi_audio,
                    "kibouchi_has_audio": True,
                    "has_audio": True,
                    "dual_audio_system": False  # Pas dual car seulement Kibouchi
                }}
            )
            print(f"   ⚠️  Audio Kibouchi temporaire ajouté: {kibouchi_audio}")
            print(f"   Note: C'est 'Tsara' seul, pas 'Tsara hariva' complet")
        else:
            print("   ⚠️  Audio source non trouvé")
    else:
        print("   ❌ Mots non trouvés")
    print()
    
    print("="*60)
    print("📊 VÉRIFICATION FINALE")
    print("="*60)
    
    # Vérifier l'état final des 9 mots
    mots_essentiels = [
        "Bonsoir", "À bientôt", "Pardon", "Comment vas-tu", "De rien",
        "Zéro", "Mille", "Beaucoup", "Peu"
    ]
    
    total_avec_audio = 0
    for mot_fr in mots_essentiels:
        mot = words_collection.find_one({"french": mot_fr})
        if mot:
            has_audio = mot.get("has_audio", False) or mot.get("dual_audio_system", False)
            shimoare_audio = mot.get("shimoare_has_audio", False)
            kibouchi_audio = mot.get("kibouchi_has_audio", False)
            
            if has_audio:
                total_avec_audio += 1
            
            status = "✅" if has_audio else "❌"
            detail = []
            if shimoare_audio:
                detail.append("S")
            if kibouchi_audio:
                detail.append("K")
            
            detail_str = "+".join(detail) if detail else "Aucun"
            print(f"{status} {mot_fr:<20} [{detail_str}]")
    
    print("="*60)
    print(f"✅ TOTAL avec audio: {total_avec_audio}/9 mots")
    print(f"❌ TOTAL sans audio: {9 - total_avec_audio}/9 mots")
    print("="*60)

if __name__ == "__main__":
    try:
        completer_audios()
        print("\n✅ Opération terminée!")
    except Exception as e:
        print(f"\n❌ ERREUR : {e}")
        import traceback
        traceback.print_exc()
