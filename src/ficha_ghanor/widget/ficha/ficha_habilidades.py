from typing import Callable

from customtkinter import CTkFrame, CTkLabel, StringVar

from ficha_ghanor.widget.ficha.ficha_base import FichaBase
from ficha_ghanor.widget.textbox import Textbox
from ficha_ghanor.widget.variavel import Variavel


class FichaHabilidades(CTkFrame, FichaBase):
    def __init__(self, master, modified_callback: Callable[..., None] | None = None):
        CTkFrame.__init__(self, master)
        FichaBase.__init__(self, modified_callback=modified_callback)

        CTkFrame.configure(self, fg_color=self.master.cget("fg_color"))

        self.PADDING = 5
        self.IPADDING = 2

        self._data = {
            "ataques_fisicos": Variavel(
                StringVar(self, "", "ataques_fisicos"),
                lambda data: data.get(),
                lambda data, valor: data.set(str(valor)),
            ),
            "habilidades_magias": Variavel(
                StringVar(self, "", "habilidades_magias"),
                lambda data: data.get(),
                lambda data, valor: data.set(str(valor)),
            ),
            "proficiencias": Variavel(
                StringVar(self, "", "proficiencias"),
                lambda data: data.get(),
                lambda data, valor: data.set(str(valor)),
            ),
        }

        frame_ataques_fisicos = CTkFrame(self, width=1, height=1, fg_color="transparent")
        frame_ataques_fisicos.pack(side="top", fill="both", expand=True, pady=(0, self.PADDING))
        frame_ataques_fisicos.propagate(False)

        CTkLabel(
            frame_ataques_fisicos, text="Ataques Físicos", anchor="w"
        ).pack(side="top", fill="x", anchor="n", padx=self.PADDING)

        textbox_ataques_fisicos = Textbox(
            frame_ataques_fisicos, textvariable=self._data["ataques_fisicos"].data
        )
        textbox_ataques_fisicos.pack(
            side="top", fill="both", expand=True, padx=self.PADDING, pady=(0, self.PADDING)
        )

        frame_habilidades_magias = CTkFrame(self, width=1, height=1, fg_color="transparent")
        frame_habilidades_magias.pack(side="top", fill="both", expand=True, pady=(0, self.PADDING))
        frame_habilidades_magias.propagate(False)

        CTkLabel(
            frame_habilidades_magias, text="Habilidades e Magias", anchor="w"
        ).pack(side="top", fill="x", anchor="n", padx=self.PADDING)

        textbox_habilidades_magias = Textbox(
            frame_habilidades_magias, textvariable=self._data["habilidades_magias"].data
        )
        textbox_habilidades_magias.pack(
            side="top", fill="both", expand=True, padx=self.PADDING, pady=(0, self.PADDING)
        )

        frame_proficiencias = CTkFrame(self, width=1, height=1, fg_color="transparent")
        frame_proficiencias.pack(side="top", fill="both", expand=True, pady=(0, self.PADDING))
        frame_proficiencias.propagate(False)

        CTkLabel(
            frame_proficiencias, text="Proficiências", anchor="w"
        ).pack(side="top", fill="x", anchor="n", padx=self.PADDING)

        textbox_proficiencias = Textbox(
            frame_proficiencias, textvariable=self._data["proficiencias"].data
        )
        textbox_proficiencias.pack(
            side="top", fill="both", expand=True, padx=self.PADDING, pady=(0, self.PADDING)
        )