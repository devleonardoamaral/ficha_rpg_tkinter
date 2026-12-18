from customtkinter import CTkFrame, CTkButton

from typing import Any, Callable, Iterable
from dataclasses import dataclass


_LARGURA_BOTAO = 100
_ALTURA_BOTAO = 30


@dataclass
class Botao:
    nome: str
    comando: Callable[[], Any]


class ItemBotao(CTkButton):
    def __init__(
        self,
        master,
        text: str,
        command: Callable[[], Any] | None = None,
    ):
        super().__init__(
            master,
            width=_LARGURA_BOTAO,
            height=_ALTURA_BOTAO,
            text=text,
            fg_color="gray20",
            hover=True,
            corner_radius=0,
            command=command,
        )


class ItemMenu(CTkButton):
    INTERVALO_VERIFICACAO = 50

    def __init__(
        self,
        master,
        text: str,
        opcoes: Iterable[Botao],
    ):
        super().__init__(
            master,
            width=_LARGURA_BOTAO + 10,
            height=_ALTURA_BOTAO,
            text=text,
            fg_color="transparent",
            corner_radius=0,
        )

        opcoes = list(opcoes)

        self.janela = self.winfo_toplevel()
        self._after_id = None

        altura = len(opcoes) * _ALTURA_BOTAO

        self.menu_suspenso = CTkFrame(
            self.janela,
            width=_LARGURA_BOTAO + 10,
            height=altura,
            fg_color="transparent",
        )

        self.menu_suspenso.pack_propagate(False)

        for opcao in opcoes:
            botao = ItemBotao(
                self.menu_suspenso,
                text=opcao.nome,
                command=lambda cmd=opcao.comando: self.executar_opcao(cmd),
            )

            botao.pack(fill="x", pady=0)

        self.configure(command=self.alternar_menu)

    def executar_opcao(self, comando: Callable[[], None]) -> None:
        self.fechar_menu()
        comando()

    def mouse_dentro(self, widget) -> bool:
        x = self.winfo_pointerx()
        y = self.winfo_pointery()

        wx = widget.winfo_rootx()
        wy = widget.winfo_rooty()

        return (
            wx <= x < wx + widget.winfo_width() and wy <= y < wy + widget.winfo_height()
        )

    def iniciar_verificacao(self) -> None:
        self.cancelar_verificacao()

        self._after_id = self.after(
            self.INTERVALO_VERIFICACAO,
            self.verificar_saida,
        )

    def cancelar_verificacao(self) -> None:
        if self._after_id is not None:
            self.after_cancel(self._after_id)
            self._after_id = None

    def verificar_saida(self) -> None:
        self._after_id = None

        if not self.menu_suspenso.winfo_ismapped():
            return

        dentro_botao = self.mouse_dentro(self)
        dentro_menu = self.mouse_dentro(self.menu_suspenso)

        if not dentro_botao and not dentro_menu:
            self.fechar_menu()
            return

        self._after_id = self.after(
            self.INTERVALO_VERIFICACAO,
            self.verificar_saida,
        )

    def abrir_menu(self) -> None:
        self.janela.update_idletasks()

        x = self.winfo_rootx() - self.janela.winfo_rootx()
        y = self.winfo_rooty() - self.janela.winfo_rooty() + self.winfo_height()

        self.menu_suspenso.place(x=x, y=y)
        self.menu_suspenso.lift()

        self.iniciar_verificacao()

    def fechar_menu(self) -> None:
        self.cancelar_verificacao()
        self.menu_suspenso.place_forget()

    def alternar_menu(self) -> None:
        if self.menu_suspenso.winfo_manager():
            self.fechar_menu()
        else:
            self.abrir_menu()


class Menu(CTkFrame):
    def __init__(self, master):
        super().__init__(
            master,
            width=_LARGURA_BOTAO + 10,
            height=_ALTURA_BOTAO,
        )

        self.items: list[ItemMenu] = []

    def adicionar(
        self,
        nome: str,
        opcoes: Iterable[Botao],
    ) -> None:
        item = ItemMenu(self, nome, opcoes)
        item.pack(side="left")

        self.items.append(item)

    def pack(self, **kwargs):
        kwargs.setdefault("side", "top")
        kwargs.setdefault("fill", "x")
        kwargs.setdefault("expand", False)
        kwargs.setdefault("anchor", "n")

        return super().pack(**kwargs)
