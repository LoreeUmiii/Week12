from Pratiche.database.DB_connect import DBConnect
from Pratiche.model.fase import Fase
from Pratiche.model.transizione import Transizione

class DAO:
    @staticmethod
    def getAllFasi():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT id_fase, nome FROM fasi ORDER BY nome")
            result = []
            for row in cursor:
                fase = Fase(**row)
                result.append(fase)
            return result
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def getNode(office_number, dict_fasi):
        result = []
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        try:
            query = """SELECT f.id_fase, COUNT(DISTINCT(t.id_ufficio)) AS num
                        FROM transizioni t, fasi f
                        WHERE t.id_fase_origine = f.id_fase OR t.id_fase_destinazione = f.id_fase
                        GROUP BY f.id_fase
                        HAVING num > %s"""
            cursor.execute(query, (office_number, ))
            for row in cursor:
                fase = dict_fasi[row["id_fase"]]
                result.append(fase)
        except Exception as e:
            print(f"Errore nell'esecuzione della query: {e}")
        finally:
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def getArches():
        result = []
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        try:
            query = """SELECT id_fase_origine, id_fase_destinazione, MAX(tempo_ore) AS tempo_max
                        FROM transizioni
                        GROUP BY id_fase_origine, id_fase_destinazione"""
            cursor.execute(query)
            for row in cursor:
                transizione = Transizione(**row)
                result.append(transizione)
        except Exception as e:
            print(f"Errore nell'esecuzione della query: {e}")
        finally:
            cursor.close()
            cnx.close()
        return result