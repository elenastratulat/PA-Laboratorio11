from database.DB_connect import DBConnect
from model.stazione import Stazione


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_stazioni():
        """
        Restituisce un dizionario {id: Stazione}.
        """
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("Connessione fallita")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM stazione"
        cursor.execute(query)
        for row in cursor:
            result[row["id"]] = Stazione(**row)

        cursor.close()
        cnx.close()
        return result

    @staticmethod
    def get_tratte_fino_a(year: int):
        """
        Restituisce le tratte con anno <= year (id_stazione1, id_stazione2).
        """
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("Connessione fallita")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """
                    SELECT id_stazione1, id_stazione2
                    FROM tratta
                    WHERE anno <= %s
                    """
        cursor.execute(query, (year,))
        for row in cursor:
            result.append(row)

        cursor.close()
        cnx.close()
        return result


