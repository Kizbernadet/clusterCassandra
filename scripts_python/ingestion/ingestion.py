from gevent import monkey
monkey.patch_all()  # INDISPENSABLE : Toujours en première ligne

import uuid
from cassandra.cluster import Cluster
from faker import Faker

def ingestion_massive(nombre_lignes=200):
    fake = Faker()
    
    try:
        # 1. Connexion au cluster (via le nœud cassandra-1)
        # Le driver va détecter les autres nœuds (cassandra-3) automatiquement
        cluster = Cluster(['127.0.0.1'], port=9042)
        session = cluster.connect('mon_projet')
        
        print(f"✅ Connexion établie au cluster.")
        print(f"🚀 Début de l'ingestion de {nombre_lignes} utilisateurs...")

        # 2. Préparation de la requête (plus performant pour le volume)
        query = session.prepare("""
            INSERT INTO utilisateurs (user_id, nom, email, age)
            VALUES (?, ?, ?, ?)
        """)

        # 3. Boucle d'ingestion
        for i in range(nombre_lignes):
            user_id = uuid.uuid4()
            nom = fake.name()
            email = fake.email()
            age = fake.random_int(min=18, max=80)
            
            session.execute(query, (user_id, nom, email, age))
            
            if (i + 1) % 50 == 0:
                print(f"📦 Progression : {i + 1} lignes insérées...")

        print("\n✨ Ingestion terminée avec succès !")

    except Exception as e:
        print(f"❌ Erreur lors de l'ingestion : {e}")
    
    finally:
        cluster.shutdown()

if __name__ == "__main__":
    ingestion_massive(200)