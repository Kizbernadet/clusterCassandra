from gevent import monkey
monkey.patch_all() # Doit être AVANT l'import de cassandra

from cassandra.cluster import Cluster

try:
    # Connexion à localhost
    cluster = Cluster(['127.0.0.1'], port=9042)
    session = cluster.connect()
    
    row = session.execute("SELECT cluster_name FROM system.local").one()
    print(f"Connexion réussie au cluster : {row.cluster_name}")
    
    cluster.shutdown()
except Exception as e:
    print(f"Erreur de connexion : {e}")