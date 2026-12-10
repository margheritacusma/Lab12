from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    @staticmethod
    def seleziona_magazzini(anno):
        conn= DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query= '''SELECT DISTINCT M.*
                          FROM magazzino M, rotta R
                          WHERE (M.id=R.id_magazzino1 OR M.id= R.id_magazzino2) AND anno <= %s
                          '''
                cursor.execute(query, (anno, ))
                result= []
                for row in cursor:
                    magazzino= Magazzino(row['id'], row['nome'], row['citta'], row['superficie'], row['capienza'], row['attivo'])
                    result.append(magazzino)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def seleziona_rotta(anno):
        conn= DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query= '''SELECT DISTINCT *
                          FROM rotta R
                          WHERE anno <= %s
                          '''
                cursor.execute(query, (anno, ))
                result= []
                for row in cursor:
                    rotta= Rotta(row['id'], row['id_magazzino1'], row['id_magazzino2'], row['distanza'], row['tipo_strada'], row['durata'], row['anno'])
                    result.append(rotta)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()