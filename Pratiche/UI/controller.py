import flet as ft
import mysql.connector

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model

        self.grafo = None

    # Controlli per il grafo
    def handle_analizzaProcesso(self, e):
        try:
            number_office = int(self._view.txtNumUfficiMinimo.value)
        except ValueError as e:
            self._view.create_alert("Inserisci un valore numerico")
            return
        if number_office <= 0:
            self._view.create_alert("Inserisci un valore postivio diverso da 0")
            return

        self.grafo = self._model.createGraph(number_office)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(
            ft.Text(f"Numero nodi: {self.grafo.number_of_nodes()} - Numero Archi: {self.grafo.number_of_edges()}")
        )

        self.popola_dropdown(self._view.ddFasePartenza, self.grafo.nodes())
        self._view.ddFasePartenza.disabled = False
        self.popola_dropdown(self._view.ddFaseArrivo, self.grafo.nodes())
        self._view.ddFaseArrivo.disabled = False

        self._view.btnFasiSuccessive.disabled = False
        self._view.btnCercaIter.disabled = False
        self._view.txtNumPassaggiMassimo.disabled = False

        self._view.update_page()

    def popola_dropdown(self, drop_down, grafo):
        drop_down.options.clear()
        lista_ordinata = sorted(grafo, key=lambda x: x.nome)

        for element in lista_ordinata:
            nome_fase = ft.dropdown.Option(key=element.id_fase, text=str(element))
            drop_down.options.append(nome_fase)

    # Controllo delle fasi successive:
    def handle_fasiSuccessive(self, e):
        id_fase_partenza = self._view.ddFasePartenza.value
        if id_fase_partenza is None:
            self._view.create_alert("Scegli una fase di partenza")
            return
        fase_partenza = self._model._dict_fasi[int(id_fase_partenza)]
        #print(fase_partenza)
        lista_successivi = self.grafo.successors(fase_partenza)
        elementi = []
        for element in lista_successivi:
            elementi.append((element, self.grafo[fase_partenza][element]["weigth"]))
        elementi.sort(key=lambda x: x[1], reverse=True)

        for e in elementi:
            self._view.txt_result.controls.append(
                ft.Text(f"Nodo successivo: {e[0]} - peso: {e[1]}")
            )
        self._view.update_page()

    def handle_cercaIter(self, e):
        id_fase_partenza = self._view.ddFasePartenza.value
        id_fase_arrivo = self._view.ddFaseArrivo.value
        if id_fase_arrivo is None or id_fase_partenza is None:
            self._view.create_alert("Scegli una fase di arrivo")
            return

        self._model._nodo_partenza = self._model._dict_fasi[int(id_fase_partenza)]
        self._model._nodo_arrivo = self._model._dict_fasi[int(id_fase_arrivo)]
        if self._model._nodo_partenza == self._model._nodo_arrivo:
            self._view.create_alert("La fase di partenza deve essere diversa dalla fase di arrivo")
            return

        try:
            max_passaggi = int(self._view.txtNumPassaggiMassimo.value)
        except ValueError:
            self._view.create_alert("Inserisci un valore numerico!")
            return

        if max_passaggi <= 0:
            self._view.create_alert("Inserisci un valore intero o diverso da zero")
            return

        best_weigth, best_path = self._model.calcola_cammino_massimo_ricorsione(max_passaggi)
        self._view.txt_result.controls.clear()
        if not best_path:
            self._view.txt_result.controls.append(
                ft.Text(f"Non esiste un iter da: {self._model._nodo_partenza} a {self._model._nodo_arrivo}"
                        f"con al massimo {max_passaggi}")
            )
        self._view.txt_result.controls.append(
            ft.Text(f"Iter con percorso massimo: ")
        )
        self._view.txt_result.controls.append(
            ft.Text(f"{str(best_path[0])}")
        )
        for i in range(1, len(best_path)):
            inizio = best_path[i - 1]
            fine = best_path[i]
            ore = self._model._graph[inizio][fine]["weigth"]
            self._view.txt_result.controls.append(
                ft.Text(f"{fine} - {ore} ore")
            )
        self._view.txt_result.controls.append(
            ft.Text(f"Durata totale di: {best_weigth}")
        )
        self._view.update_page()
