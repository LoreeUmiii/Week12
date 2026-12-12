import flet as ft

class View:
    def __init__(self, page):
        self._page = page
        self._page.title = "Sentieri - grafo e visite"
        self._page.scroll = ft.ScrollMode.AUTO
        self._controller = None
        self._dd_luogo_partenza = ft.Dropdown(label="Luogo di partenza", width=350, disabled = True)
        self._lst_results = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=False)
        self._dd_luogo_arrivo = ft.Dropdown(label="Luogo di arrivo", width=350, disabled = True)

    def set_controller(self, controller):
        self._controller = controller

    def load_interface(self):
        self._btn_va = ft.Button("Visita in ampiezza", on_click=self._controller.handle_visita_ampiezza, disabled=True)
        self._btn_vp = ft.Button("Visita in profondità", on_click=self._controller.handle_visita_profondita, disabled=True)
        self._btn_cm = ft.Button("Cammino minimo", on_click=self._controller.handle_cammino_minimo, disabled=True)

        self._page.add(
            ft.Text("Rete dei sentieri", size=26, weight=ft.FontWeight.BOLD),
            ft.Text("Costruisci il grafo, scegli un luogo e visita i luoghi raggiungibili."),
            ft.Row([ft.Button("Crea grafo", on_click=self._controller.handle_crea_grafo)],
                   wrap=True),

            ft.Row([self._dd_luogo_partenza,
                    self._btn_va,
                    self._btn_vp],
                   wrap=True),

            # Riga contenete la parte nuova dei luoghi di arrivo
            ft.Row([self._dd_luogo_arrivo,
                    self._btn_cm],
                   wrap=True),

            self._lst_results)

        self._controller.populate_dropdown(self._dd_luogo_partenza)

        # Luogo Arrivo - In cui troviamo il punto di arrivo ed il cammino
        self._controller.populate_dropdown(self._dd_luogo_arrivo)

        self.update_page()

    def update_page(self):
        self._page.update()

    def alert(self, msg):
        self._page.open(ft.AlertDialog(title=ft.Text(msg)))