from Pratiche.database.DAO import DAO
import networkx as nx
import copy

class Model:
    def __init__(self):
        self._lista_fasi = []
        self._dict_fasi = {}
        self._graph = None
        # Popolati nel controller
        self._nodo_partenza = None
        self._nodo_arrivo = None


        self._best_weigth = -1
        self._soluzione_migliore = []

    # Crea il Grafo Orientato con il numero di uffici
    def createGraph(self, number_office):
        self._lista_fasi = DAO.getAllFasi()
        for fase in self._lista_fasi:
            self._dict_fasi[fase.id_fase] = fase

        self._graph = nx.DiGraph()

        lista_nodi = DAO.getNode(number_office, self._dict_fasi)

        self._graph.add_nodes_from(lista_nodi)

        lista_transition = DAO.getArches()
        for transition in lista_transition:
            id_u = transition.id_fase_origine
            id_v = transition.id_fase_destinazione

            u = self._dict_fasi[id_u]
            v = self._dict_fasi[id_v]

            weigth = transition.tempo_max
            if u in self._graph and v in self._graph:
                self._graph.add_edge(u,v, weigth=weigth)

        return self._graph

    def calcola_cammino_massimo_ricorsione(self,  max_passaggi):
        self._best_weigth = -1
        self._soluzione_migliore = []

        parziale = [self._nodo_partenza]
        self._ricorsione(parziale, max_passaggi)

        return self._best_weigth, self._soluzione_migliore


    def _ricorsione(self, parziale,max_passaggi):
        if parziale[-1] == self._nodo_arrivo:
            peso = self.calcola_peso(parziale)
            if not self._soluzione_migliore and peso > self._best_weigth:
                self._best_weigth = peso
                self._soluzione_migliore = copy.deepcopy(parziale)

        # Controllo sui passaggi
        if len(parziale) == max_passaggi + 1:
            return

        for vicino in self._graph.successors(parziale[-1]):
            if vicino not in parziale:
                parziale.append(vicino)
                self._ricorsione(parziale, max_passaggi)
                parziale.pop()

    # Sempre così bene o male
    def calcola_peso(self, parziale, ):
        peso = 0
        for i in range(len(parziale) - 1):
            nodo_partenza = parziale[i]
            nodo_arrivo = parziale[i+1]
            peso += self._graph[nodo_partenza][nodo_arrivo]["weigth"]
        return peso
