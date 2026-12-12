from Pratiche.database.DAO import DAO

dao = DAO()

lista_t = dao.getArches()
for row in lista_t:
    print(row)

fasi = dao.getAllFasi()
for fase in fasi:
    print(fase)
