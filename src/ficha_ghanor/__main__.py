import json
import webbrowser
from pathlib import Path
from typing import Callable

from customtkinter import CTk
from customtkinter import filedialog

from ficha_ghanor.__version__ import VERSION
from ficha_ghanor.widget.menu import Menu, Botao
from ficha_ghanor.widget.abas import FrameAbas
from ficha_ghanor.widget.ficha.ficha import Ficha


class App(CTk):
    def __init__(self):
        super().__init__()

        self.dados = {}

        self.title("A Lenda de Ghanor")
        self.geometry(
            f"{600}x{700}\
                +{self.winfo_screenwidth() // 2 - 300}\
                +{self.winfo_screenheight() // 2 - 350}"
        )
        self.resizable(True, True)

        self.menu = Menu(self)
        self.menu.adicionar(
            "Arquivo",
            [
                Botao("Novo", self.novo),
                Botao("Abrir", self.abrir),
                Botao("Salvar", self.salvar),
                Botao("Salvar Como", self.salvar_como),
            ],
        )
        self.menu.adicionar("Sobre", [Botao("GitHub", lambda: webbrowser.open("https://github.com/devleonardoamaral/ficha_rpg_tkinter"))])
        self.menu.pack()

        self.frame_abas = FrameAbas(self, fg_color="transparent", corner_radius=5)
        self.frame_abas.pack(padx=5, pady=5, expand=True)

        self.bind("<Control-s>", lambda event: self.salvar(), add="+")
        self.bind("<Control-S>", lambda event: self.salvar(), add="+")


    def solicitar_arquivo(self, chamada: Callable) -> Path | None:
        arquivo = chamada(
            filetypes=[
                ("Arquivos JSON", "*.json"),
                ("Todos os arquivos", "*.*"),
            ]
        )
        if arquivo is None:
            return None
        return Path(arquivo.name)

    def novo(self) -> None:
        caminho = self.solicitar_arquivo(filedialog.asksaveasfile)
        if caminho is None:
            return
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump({"version": VERSION}, f, indent=4, ensure_ascii=False)
        self.frame_abas.adicionar(
            titulo=f"{caminho.name}", arquivo=caminho, tipo_conteudo=Ficha
        )

    def abrir(self):
        caminho = self.solicitar_arquivo(filedialog.askopenfile)
        if caminho is None:
            return
        with open(caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)
            dados["version"] = VERSION
        self.frame_abas.adicionar(
            titulo=f"{caminho.name}", arquivo=caminho, tipo_conteudo=Ficha, dados=dados
        )

    def salvar(self) -> None:
        if self.frame_abas.selecionada is None:
            return

        if self.frame_abas.selecionada.conteudo is not None:
            with open(
                self.frame_abas.selecionada.conteudo.arquivo, "w", encoding="utf-8"
            ) as f:
                dados = self.frame_abas.selecionada.conteudo.to_dict()
                dados["version"] = VERSION
                json.dump(
                    dados,
                    f,
                    indent=4,
                    ensure_ascii=False,
                )
            self.frame_abas.selecionada.conteudo._dados_salvos()

    def salvar_como(self) -> None:
        if self.frame_abas.selecionada is None:
            return

        if self.frame_abas.selecionada.conteudo is not None:
            dados = self.frame_abas.selecionada.conteudo.to_dict()
            dados["version"] = VERSION
            caminho = self.solicitar_arquivo(filedialog.asksaveasfile)
            if caminho is None:
                return
            with open(caminho, "w", encoding="utf-8") as f:
                json.dump(dados, f, indent=4, ensure_ascii=False)
            self.frame_abas.adicionar(
                titulo=f"{caminho.name}",
                arquivo=caminho,
                tipo_conteudo=Ficha,
                dados=dados,
            )


if __name__ == "__main__":
    app = App()
    app.mainloop()
