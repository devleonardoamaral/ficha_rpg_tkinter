from typing import Callable

from customtkinter import CTkFrame, CTkLabel, StringVar

from ficha_ghanor.widget.ficha.ficha_base import FichaBase
from ficha_ghanor.widget.textbox import Textbox
from ficha_ghanor.widget.variavel import Variavel


class FichaAnotacoes(CTkFrame, FichaBase):
    def __init__(self, master, modified_callback: Callable[..., None] | None = None):
        CTkFrame.__init__(self, master)
        FichaBase.__init__(self, modified_callback=modified_callback)

        CTkFrame.configure(self, fg_color=self.master.cget("fg_color"))

        self.PADDING = 5
        self.IPADDING = 2

        self._data = {
            "anotacoes": Variavel(
                StringVar(self, "", "anotacoes"),
                lambda data: data.get(),
                lambda data, valor: data.set(str(valor)),
            )
        }

        frame_anotacoes = CTkFrame(self, width=1, height=1, fg_color="transparent")
        
        frame_anotacoes.pack(side="top", fill="both", expand=True, pady=(0, self.PADDING))

        CTkLabel(
            frame_anotacoes, text="Anotações", anchor="w"
        ).pack(side="top", fill="x", anchor="n", padx=self.PADDING)

        textbox_anotacoes = Textbox(
            frame_anotacoes, textvariable=self._data["anotacoes"].data
        )
        textbox_anotacoes.pack(
            side="top", fill="both", expand=True, padx=self.PADDING, pady=(0, self.PADDING)
        )
