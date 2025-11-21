#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour associer les audios aux 9 mots essentiels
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

# Mapping des fichiers audio aux mots essentiels
# Note: Certains audios correspondent mais les traductions en DB sont différentes
mapping_audio = {
    # Salutations
    "Comment vas-tu": {
        "french": "Comment vas-tu",
        "category": "salutations",
        "shimaore_audio": "Akori hali.m4a",
        "kibouchi_audio": "Akori hali.m4a",
        "note": "Audio 'Akori hali' correspond mieux que 'jéjé' en DB"
    },
    "À bientôt": {
        "french": "À bientôt",
        "category": "salutations",
        "shimaore_audio": None,  # Pas trouvé audio pour "oukou wa hairi"
        "kibouchi_audio": "Samandri mfoha.m4a",
        "note": "Audio Samandri mfoha disponible pour Kibouchi"
    },
    "De rien": {
        "french": "De rien",
        "category": "salutations",
        "shimaore_audio": "Stéréhi.m4a",
        "kibouchi_audio": "Tsissi toianbou.m4a",
        "note": "Audios correspondent aux traductions DB"
    },
    "Pardon": {
        "french": "Pardon",
        "category": "salutations",
        "shimaore_audio": None,
        "kibouchi_audio": None,
        "note": "Pas d'audio fourni pour 'soimahani'"
    },
    "Bonsoir": {
        "french": "Bonsoir",
        "category": "salutations",
        "shimaore_audio": None,  # Pas trouvé pour "Bariza ya haoueri"
        "kibouchi_audio": None,  # Pas trouvé pour "Tsara hariva"
        "note": "Fichier Farani.m4a présent mais ne correspond pas"
    },
    
    # Nombres
    "Mille": {
        "french": "Mille",
        "category": "nombres",
        "shimaore_audio": "Alfou.m4a",
        "kibouchi_audio": "Arivou.m4a",
        "note": "Audios correspondent aux traductions DB"
    },
    "Zéro": {
        "french": "Zéro",
        "category": "nombres",
        "shimaore_audio": None,
        "kibouchi_audio": None,
        "note": "Pas d'audio fourni pour 'Safou'"
    },
    
    # Adjectifs
    "Beaucoup": {
        "french": "Beaucoup",
        "category": "adjectifs",
        "shimaore_audio": "Gnégui.m4a",
        "kibouchi_audio": "Marou.m4a",
        "note": "Audios correspondent aux traductions DB"
    },
    "Peu": {
        "french": "Peu",
        "category": "adjectifs",
        "shimaore_audio": "Chachi.m4a",
        "kibouchi_audio": "Chachi.m4a",
        "note": "Même audio pour les 2 langues"
    }
}

def copier_et_associer_audios():
    """Copie les audios et met à jour la base de données"""
    print("🎵 Association des audios aux 9 mots essentiels...")
    print()
    
    mots_mis_a_jour = 0
    audios_ajoutes = 0
    
    for mot_info in mapping_audio.values():
        mot_fr = mot_info["french"]
        category = mot_info["category"]
        
        # Récupérer le mot de la DB
        mot = words_collection.find_one({"french": mot_fr})
        
        if not mot:
            print(f"⚠️  '{mot_fr}' non trouvé dans la base")
            continue
        
        print(f"📝 {mot_fr} ({category})")
        print(f"   Note: {mot_info['note']}")
        
        # Préparer les mises à jour
        has_shimaore_audio = mot_info["shimaore_audio"] is not None
        has_kibouchi_audio = mot_info["kibouchi_audio"] is not None
        
        if has_shimaore_audio or has_kibouchi_audio:
            # Copier les fichiers audio
            dest_dir = f"/app/backend/audio/{category}"
            os.makedirs(dest_dir, exist_ok=True)
            
            update_data = {}
            
            if has_shimaore_audio:
                src = f"/app/{mot_info['shimaore_audio']}"
                if os.path.exists(src):
                    dest = f"{dest_dir}/{mot_info['shimaore_audio']}"
                    shutil.copy2(src, dest)
                    update_data["shimoare_audio_filename"] = mot_info['shimaore_audio']
                    update_data["shimoare_has_audio"] = True
                    print(f"   ✅ Shimaoré: {mot_info['shimaore_audio']}")
                    audios_ajoutes += 1
            else:
                print(f"   ❌ Shimaoré: Pas d'audio")
            
            if has_kibouchi_audio:
                src = f"/app/{mot_info['kibouchi_audio']}"
                if os.path.exists(src):
                    dest = f"{dest_dir}/{mot_info['kibouchi_audio']}"
                    shutil.copy2(src, dest)
                    update_data["kibouchi_audio_filename"] = mot_info['kibouchi_audio']
                    update_data["kibouchi_has_audio"] = True
                    print(f"   ✅ Kibouchi: {mot_info['kibouchi_audio']}")
                    audios_ajoutes += 1
            else:
                print(f"   ❌ Kibouchi: Pas d'audio")
            
            # Mettre à jour la DB si on a au moins un audio
            if update_data:
                update_data["dual_audio_system"] = True
                update_data["has_audio"] = True
                
                words_collection.update_one(
                    {"_id": mot["_id"]},
                    {"$set": update_data}
                )
                mots_mis_a_jour += 1
        else:
            print(f"   ❌ Aucun audio disponible")
        
        print()
    
    print("="*60)
    print("📊 RÉSUMÉ")
    print("="*60)
    print(f"✅ Mots mis à jour : {mots_mis_a_jour}/9")
    print(f"🎵 Fichiers audio ajoutés : {audios_ajoutes}")
    print("="*60)
    print()
    
    # Statistiques finales
    print("📊 STATISTIQUES PAR MOT :")
    print("-"*60)
    
    for mot_fr in mapping_audio.keys():
        mot = words_collection.find_one({"french": mot_fr})
        if mot:
            has_audio = mot.get("has_audio", False) or mot.get("dual_audio_system", False)
            shimoare_audio = mot.get("shimoare_has_audio", False)
            kibouchi_audio = mot.get("kibouchi_has_audio", False)
            
            status = "✅" if has_audio else "❌"
            detail = []
            if shimoare_audio:
                detail.append("Shimaoré")
            if kibouchi_audio:
                detail.append("Kibouchi")
            
            detail_str = " + ".join(detail) if detail else "Aucun"
            print(f"{status} {mot_fr:<20} Audio: {detail_str}")
    
    print("-"*60)

if __name__ == "__main__":
    try:
        copier_et_associer_audios()
        print("\n✅ Opération terminée avec succès!")
    except Exception as e:
        print(f"\n❌ ERREUR : {e}")
        import traceback
        traceback.print_exc()
