import copy

import networkx as nx

from database.DAO import DAO
from networkx.exception import NetworkXNoPath


class Model:
    def __init__(self):
        self.lista_luoghi = None
        self.dizionario_luoghi = {}
        self.lista_sentieri = None
        self.dizionario_sentieri = {}
        self.grafo = None

        # Parte nuova, non era dichiarati:
        self._luogo_partenza = None
        self._luogo_arrivo = None

    def get_luoghi(self):
        # Leggo i luoghi dal DAO, se non già letti
        if self.lista_luoghi is None:
            self.lista_luoghi = DAO.read_all_luoghi()
        # Mi costruisco il dizionario
        for luogo in self.lista_luoghi:
            self.dizionario_luoghi[luogo.id] = luogo
        return self.lista_luoghi


    def get_sentieri(self):
        # Leggo i sentieri dal DAO, se non già letti
        if self.lista_sentieri is None:
            self.lista_sentieri = DAO.read_all_sentieri()
        for sentiero in self.lista_sentieri:
            self.dizionario_sentieri[sentiero.id] = sentiero
        return self.lista_sentieri

    # Costruzione di un multi-grafo in cui il peso degli archi è la lunghezza in
    # chilometri moltiplicata per un fattore di difficoltà (1 per T, 1,5 per E)

    def crea_grafo(self):
        if self.grafo is None:
            #self.grafo = nx.MultiGraph() # Ammette più archi tra due nodi
            self.grafo = nx.Graph()
        if self.grafo.number_of_nodes()>0:
            return

        nodi = self.get_luoghi()
        self.grafo.add_nodes_from(nodi)

        # Mantenuta solo la modalità aggiunta degli archi che utilizza la funzione del DAO
        # con la query SQL per la lettura di tutti i sentieri in un colpo solo

        sentieri = self.get_sentieri()
        for sentiero in sentieri:
            u = self.dizionario_luoghi[sentiero.id_luogo_1]
            v = self.dizionario_luoghi[sentiero.id_luogo_2]
            if sentiero.difficolta == "T":
                peso_calcolato = float(sentiero.lunghezza_km)
            else:
                peso_calcolato = float(sentiero.lunghezza_km)*1.5

            # Tolgo gli archi multipli facendo i controlli sul peso minimo
            if self.grafo.has_edge(u, v):
                peso_precedente = self.grafo[u][v]["peso"]
                if peso_calcolato>peso_precedente:
                    self.grafo[u][v]["peso"] = peso_calcolato
            else:
                self.grafo.add_edge(u, v, peso = peso_calcolato)

            """
            for u, v, data in self.grafo.edges(data=True):
                print(f"{u} - {v} - {data['peso']}")
            """

    def calcola_cammino_minimo(self):

        try:
            costo, percorso = nx.single_source_dijkstra(self.grafo, self._luogo_partenza, self._luogo_arrivo, weight="peso")

        except NetworkXNoPath:
            costo, percorso = (0, None)

        return costo, percorso


    def calcola_cammino_minimo_ricorsione(self):

        self._pesoMigliore = float("inf") # Variabile inizializzata a infinito
        self._soluzioneMigliore = None

        parziale = [self._luogo_partenza]
        self.ricorsione(parziale)

        if self._soluzioneMigliore is None:
            return None, None

        return self._pesoMigliore, self._soluzioneMigliore

    def ricorsione(self, parziale):
        # Caso base: il cammino ha raggiunto la destinazione
        if parziale[-1] == self._luogo_arrivo:
            peso = 0

            peso = self.calcolaPeso(parziale)

            if peso < self._pesoMigliore:
                self._pesoMigliore = peso
                self._soluzioneMigliore = copy.deepcopy(parziale)

            return

        # Altrimenti esploro i vicini dell'ultimo luogo
        for vicino in self.grafo.neighbors(parziale[-1]):
            if vicino not in parziale:
                parziale.append(vicino)
                self.ricorsione(parziale)
                parziale.pop()


    def calcolaPeso(self, cammino):
        peso = 0

        for i in range(len(cammino) - 1):
            luogo1 = cammino[i]
            luogo2 = cammino[i + 1]
            peso += self.grafo[luogo1][luogo2]["peso"]

        return peso