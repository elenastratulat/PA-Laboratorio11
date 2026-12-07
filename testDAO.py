from database.dao import DAO

stazioni = DAO.get_stazioni()
print(len(stazioni), "stazioni")
tratte = DAO.get_tratte_fino_a(1960)
print(len(tratte), "tratte fino al 1960")