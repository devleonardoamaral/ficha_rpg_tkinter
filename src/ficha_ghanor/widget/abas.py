from typing import Callable, Any

import tkinter as tk
import customtkinter as ctk
from customtkinter import CTkFrame, CTkButton, CTkLabel, CTkFont

from ficha_ghanor.widget.scrollableframe import ScrollableFrame


class Aba[T: CTkFrame](CTkFrame):
    def __init__(
        self,
        master,
        titulo: str,
        *,
        selecionar_callback: Callable[[tk.Event], None],
        fechar_callback: Callable[[], None],
    ):
        super().__init__(master)
        self.label_titulo = CTkLabel(self, width=120, text=titulo)
        self.botao_fechar = CTkButton(
            self,
            width=10,
            height=10,
            text="X",
            fg_color="transparent",
            hover_color="#AA0000",
            command=fechar_callback,
            font=CTkFont(size=10),
        )
        self._conteudo: T

        self.label_titulo.pack(side="left", padx=5)
        self.label_titulo.bind("<Button-1>", selecionar_callback)
        self.botao_fechar.pack(side="right", padx=5)

    @property
    def titulo(self) -> str:
        return str(self.label_titulo.cget("text"))

    @titulo.setter
    def titulo(self, valor: str) -> None:
        if self.label_titulo:
            self.label_titulo.configure(text=valor)

    @property
    def conteudo(self) -> T | None:
        if hasattr(self, "_conteudo"):
            return self._conteudo
        else:
            return None

    @conteudo.setter
    def conteudo(self, conteudo: T) -> None:
        self._conteudo = conteudo

    def destruir(self):
        if self.conteudo is not None:
            self.conteudo.destroy()
        super().destroy()


class FrameAbas(CTkFrame):
    def __init__(self, master, *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        self.cor_fundo = self.cget("fg_color")

        self.frame_conteudo = CTkFrame(self)
        self.frame_abas = ScrollableFrame(
            self,
            show_scrollbar=False,
            height=30,
            orientation="horizontal",
            corner_radius=5,
        )
        self.abas: list[Aba[Any]] = []
        self._selecionada: Aba[Any] | None = None
        self.frame_abas.pack(side="top", fill="x")
        self.frame_conteudo.pack(side="top", fill="both", expand=True, pady=5)

    @property
    def selecionada(self) -> Aba[Any] | None:
        return self._selecionada

    def adicionar[T: CTkFrame](
        self, titulo: str, tipo_conteudo: type[T], *args, **kwargs
    ) -> Aba[T]:
        aba = Aba(
            self.frame_abas,
            titulo,
            selecionar_callback=lambda _: self.selecionar(aba),
            fechar_callback=lambda: self.remover(aba),
        )
        aba.conteudo = tipo_conteudo(self.frame_conteudo, aba=aba, *args, **kwargs)
        self.abas.append(aba)
        aba.pack(side="left")
        self.selecionar(aba)

        return aba

    def remover(self, aba: Aba[Any]) -> None:
        if aba not in self.abas:
            return

        index = self.abas.index(aba)
        era_selecionada = self._selecionada is aba

        self.abas.remove(aba)
        aba.destruir()

        if era_selecionada:
            self._selecionada = None

            if self.abas:
                self.selecionar(self.abas[min(index, len(self.abas) - 1)])

    def selecionar(self, aba: Aba[Any]) -> None:
        if aba not in self.abas:
            return

        if self._selecionada is aba:
            return

        if self._selecionada is not None:
            self._selecionada.configure(
                fg_color=ctk.ThemeManager.theme["CTkFrame"]["fg_color"]
            )
            if self._selecionada.conteudo is not None:
                self._selecionada.conteudo.pack_forget()

        self._selecionada = aba
        aba.configure(fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"])
        if aba.conteudo is not None:
            aba.conteudo.pack(fill="both", expand=True)

    def pack(self, **kwargs):
        kwargs.setdefault("fill", "both")
        kwargs.setdefault("expand", True)
        kwargs.setdefault("padx", 5)
        kwargs.setdefault("pady", 5)

        return super().pack(**kwargs)
