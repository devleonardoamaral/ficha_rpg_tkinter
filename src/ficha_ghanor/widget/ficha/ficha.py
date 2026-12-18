from pathlib import Path

import customtkinter as ctk
from customtkinter import (
    CTkButton,
    CTkFrame,
    CTkScrollableFrame,
)

from ficha_ghanor.widget.abas import Aba
from ficha_ghanor.widget.ficha.ficha_anotacoes import FichaAnotacoes
from ficha_ghanor.widget.ficha.ficha_artibutos import FichaAtributos
from ficha_ghanor.widget.ficha.ficha_habilidades import FichaHabilidades
from ficha_ghanor.widget.ficha.ficha_inventario import FichaInventario
from ficha_ghanor.widget.ficha.ficha_personagem import FichaPersonagem


class Ficha(CTkFrame):
    ENTRY_HEIGHT = 35

    def __init__(self, master, aba: Aba, arquivo: Path, dados: dict | None = None):
        super().__init__(master)
        self._aba = aba
        self._arquivo = arquivo
        self._modificado = False

        self.configure(fg_color="transparent")

        self.abas = CTkFrame(self, height=40, corner_radius=5, fg_color="transparent")
        self.abas.pack(side="top", pady=(5, 10))

        self.personagem = FichaPersonagem(self, lambda: self._dados_modificados())
        self.atributos = FichaAtributos(self, lambda: self._dados_modificados())
        self.habilidades = FichaHabilidades(self, lambda: self._dados_modificados())
        self.inventario = FichaInventario(self, lambda: self._dados_modificados())
        self.anotacoes = FichaAnotacoes(self, lambda: self._dados_modificados())

        self.personagem.registrar_rastreamento()
        self.atributos.registrar_rastreamento()
        self.habilidades.registrar_rastreamento()
        self.inventario.registrar_rastreamento()
        self.anotacoes.registrar_rastreamento()

        self.aba_btns: dict[CTkFrame | CTkScrollableFrame, CTkButton] = {}

        btns = [
            (
                "Personagem",
                lambda: self.alterar_aba(self.personagem),
                self.personagem,
            ),
            ("Atributos", lambda: self.alterar_aba(self.atributos), self.atributos),
            (
                "Habilidades",
                lambda: self.alterar_aba(self.habilidades),
                self.habilidades,
            ),
            ("Inventário", lambda: self.alterar_aba(self.inventario), self.inventario),
            ("Anotações", lambda: self.alterar_aba(self.anotacoes), self.anotacoes),
        ]

        for i, (btn_nome, btn_callback, aba) in enumerate(btns):
            btn = CTkButton(
                self.abas,
                width=100,
                height=self.ENTRY_HEIGHT,
                fg_color="transparent",
                text=btn_nome,
                corner_radius=10,
                command=btn_callback,
            )
            btn.grid(row=0, column=i, padx=5, pady=5)
            self.aba_btns[aba] = btn

        if dados:
            self.carregar(dados)

        self.aba_atual = self.personagem
        self.alterar_aba(self.personagem)

        self.bind("<Control-s>", lambda event: self._dados_salvos(), True)
        self.bind("<Control-S>", lambda event: self._dados_salvos(), True)

    @property
    def arquivo(self) -> Path:
        return self._arquivo

    def carregar(self, dados: dict) -> None:
        self.personagem.carregar(dados.get("personagem", {}))
        self.atributos.carregar(dados.get("atributos", {}))
        self.habilidades.carregar(dados.get("habilidades", {}))
        self.inventario.carregar(dados.get("inventario", {}))
        self.anotacoes.carregar(dados.get("anotacoes", {}))
        self._dados_salvos()

    def to_dict(self) -> dict:
        return {
            "personagem": self.personagem.to_dict(),
            "atributos": self.atributos.to_dict(),
            "habilidades": self.habilidades.to_dict(),
            "inventario": self.inventario.to_dict(),
            "anotacoes": self.anotacoes.to_dict(),
        }

    def exibir_aba(self, aba: CTkFrame | CTkScrollableFrame) -> None:
        aba.pack(side="bottom", fill="both", expand=True, padx=5, pady=(0, 5))

    def alterar_aba(self, aba: CTkFrame | CTkScrollableFrame) -> None:
        abas = [
            self.personagem,
            self.atributos,
            self.habilidades,
            self.inventario,
            self.anotacoes,
        ]

        abas.pop(abas.index(aba))

        self.aba_atual.pack_forget()
        self.aba_btns[self.aba_atual].configure(fg_color="transparent")
        self.aba_atual = aba

        self.exibir_aba(self.aba_atual)
        self.aba_btns[self.aba_atual].configure(
            fg_color=ctk.ThemeManager.theme["CTkButton"]["fg_color"]
        )
        self.abas.lift()

    def _dados_salvos(self) -> None:
        if not self._modificado:
            return

        self._modificado = False

        if self._aba.titulo.endswith("*"):
            self._aba.titulo = f"{self._aba.titulo[:-1]}"

    def _dados_modificados(self):
        if self._modificado:
            return

        if not self._aba.winfo_exists():
            return

        self._modificado = True
        self._aba.titulo = f"{self._aba.titulo}*"
