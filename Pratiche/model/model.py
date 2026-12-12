from Pratiche.database.DAO import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._lista_fasi = []
        self._dict_fasi = {}
        self._graph = None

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
