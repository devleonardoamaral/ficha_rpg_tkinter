import unicodedata
from typing import Any, Callable

from customtkinter import CTkEntry, CTkFrame, CTkLabel, StringVar

from ficha_ghanor.widget.ficha.ficha_base import FichaBase
from ficha_ghanor.widget.scrollableframe import ScrollableFrame
from ficha_ghanor.widget.textbox import Textbox
from ficha_ghanor.widget.utils import normalizar_texto
from ficha_ghanor.widget.variavel import Variavel


class FichaInventario(CTkFrame, FichaBase):
    def __init__(self, master, modified_callback: Callable[..., None] | None = None):
        CTkFrame.__init__(self, master)
        FichaBase.__init__(self, modified_callback=modified_callback)

        CTkFrame.configure(self, fg_color=self.master.cget("fg_color"))

        self.PADDING = 5
        self.IPADDING = 2

        FONT_FRAME_TITLE = ("Arial", 14, "bold")

        self._data = {
            "equipamento": Variavel(
                StringVar(self, "", "equipamento"),
                lambda data: data.get(),
                lambda data, valor: data.set(str(valor)),
            ),
            "inventario": Variavel(
                StringVar(self, "", "inventario"),
                lambda data: data.get(),
                lambda data, valor: data.set(str(valor)),
            ),
        }

        frame_equipamento = CTkFrame(self, width=1, height=1, fg_color="transparent")
        frame_inventario = CTkFrame(self, width=1, height=1, fg_color="transparent")
        
        frame_equipamento.pack(side="top", fill="both", expand=True, pady=(0, self.PADDING))
        frame_inventario.pack(side="top", fill="both", expand=True, pady=(0, self.PADDING))


        CTkLabel(
            frame_equipamento, text="Equipamento", anchor="w"
        ).pack(side="top", fill="x", anchor="n", padx=self.PADDING)

        textbox_equipamento = Textbox(
            frame_equipamento, textvariable=self._data["equipamento"].data
        )
        textbox_equipamento.pack(
            side="top", fill="both", expand=True, padx=self.PADDING, pady=(0, self.PADDING)
        )


        CTkLabel(
            frame_inventario, text="Inventário", anchor="w"
        ).pack(side="top", fill="x", anchor="n", padx=self.PADDING)

        textbox_inventario = Textbox(
            frame_inventario, textvariable=self._data["equipamento"].data
        )
        textbox_inventario.pack(
            side="top", fill="both", expand=True, padx=self.PADDING, pady=(0, self.PADDING)
        )


        # frame_items = CTkFrame(self, width=1, height=1, fg_color="green")
        # CTkLabel(
        #     frame_items, text="Items", font=FONT_FRAME_TITLE, anchor="w"
        # ).pack(side="top", fill="x", expand=True, padx=self.PADDING)

        # frame_items_botoes = CTkFrame(frame_items, width=1, height=1, fg_color="purple")

        # CTkLabel(
        #     frame_items_botoes, height=28, text="Pesquisar:", anchor="w"
        # ).grid(row=0, column=0, sticky="w", padx=self.PADDING, pady=self.PADDING)

        # var_entry_search_item = StringVar(frame_items_botoes, "", "entry_search_item")
        # var_entry_search_item.trace_add("write", lambda *_args: self._filtrar_items(var_entry_search_item))
        # entry_search_item = CTkEntry(frame_items_botoes, height=28, textvariable=var_entry_search_item)
        # entry_search_item.grid(row=0, column=1, sticky="w", padx=self.PADDING, pady=self.PADDING)

        # frame_items_botoes.pack(side="top", fill="x", expand=True, padx=self.PADDING, pady=self.PADDING)

        # self.frame_items_lista = CTkFrame(
        #     frame_items, width=1, height=100, fg_color="black"
        # )
        # self.frame_items_lista.pack(
        #     side="top", fill="x", expand=True, padx=self.PADDING, pady=(0, self.PADDING)
        # )
        # frame_items.pack(side="top", fill="x", expand=True)

        # for l in [
        #     "Arroz", "Batata", "Feijão", "Suco", "Refrigerante", "Água", "Gato", "Cachorro", "Papagaio"
        # ]:
        #     self._adicionar_item(nome=l)

    # def carregar(self, data: dict) -> None:
    #     FichaBase.carregar(self, data)

    # def _filtrar_items(self, filtro: StringVar) -> None:
    #     termo = normalizar_texto(filtro.get().strip().lower())

    #     self._items.sort(key=lambda item: normalizar_texto(item["nome"]))

    #     for item in self._items:
    #         frame = item["frame"]
    #         nome = item["nome"].lower()

    #         frame.pack_forget()

    #         if termo == "" or termo in nome:
    #             frame.pack(
    #                 fill="x",
    #                 expand=True,
    #                 padx=self.PADDING,
    #                 pady=(self.PADDING, 0),
    #             )

    # def _adicionar_item(self, nome: str) -> None:
    #     item_frame = CTkFrame(self.frame_items_lista, width=1, height=30)

    #     CTkLabel(item_frame, text=nome).pack(
    #         side="left",
    #         padx=self.PADDING
    #     )

    #     item_frame.pack(
    #         fill="x",
    #         expand=True,
    #         padx=self.PADDING,
    #         pady=(self.PADDING, 0),
    #     )

    #     self._items.append({
    #         "nome": nome,
    #         "frame": item_frame,
    #     })
