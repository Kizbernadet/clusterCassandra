from gevent import monkey
monkey.patch_all()
from cassandra.cluster import Cluster

def setup_cluster_2_nodes():
    try:
        # Connexion via le nœud 1 (localhost:9042)
        cluster = Cluster(['127.0.0.1'], port=9042)
        session = cluster.connect()

        # Création du Keyspace adapté à vos 2 nœuds actifs
        print("Création du Keyspace 'mon_projet' (RF=2)...")
        session.execute("""
            CREATE KEYSPACE IF NOT EXISTS mon_projet 
            WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 2}
        """)

        session.set_keyspace('mon_projet')

        # Création de la table
        print("Création de la table 'utilisateurs'...")
        session.execute("""
            CREATE TABLE IF NOT EXISTS utilisateurs (
                user_id uuid PRIMARY KEY,
                nom text,
                email text,
                age int
            )
        """)
        
        print("Succès ! Votre cluster à 2 nœuds est prêt.")
        cluster.shutdown()
    except Exception as e:
        print(f"Erreur lors de la configuration : {e}")

if __name__ == "__main__":
    setup_cluster_2_nodes()