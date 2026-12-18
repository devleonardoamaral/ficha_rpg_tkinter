import io
import base64
from typing import Any, Callable

from PIL import Image, ImageOps

from customtkinter import (
    CTkFrame,
    CTkLabel,
    CTkEntry,
    CTkImage,
    filedialog,
    StringVar,
)

from ficha_ghanor.widget.ficha.ficha_base import FichaBase
from ficha_ghanor.widget.variavel import Box, Variavel
from ficha_ghanor.widget.textbox import Textbox
from ficha_ghanor.widget.utils import valida_numero


class FichaPersonagem(CTkFrame, FichaBase):
    PADDING = 5
    IPADDING = 2

    LABEL_HEIGHT = 15
    ENTRY_HEIGHT = 25

    def __init__(self, master, modified_callback: Callable[..., None] | None = None):
        CTkFrame.__init__(self, master)
        FichaBase.__init__(self, modified_callback=modified_callback)

        self.cor_fundo = self.master.cget("fg_color")

        self._data: dict[str, Variavel[Any, Any]] = {
            nome: Variavel(
                StringVar(self, "", nome),
                lambda var: var.get(),
                lambda var, valor: var.set(str(valor)),
            )
            for nome in ("jogador", "nome", "raca", "classe", "origem")
        }

        self._data["idade"] = Variavel(
            StringVar(self, "", "idade"),
            lambda var: int(var.get() or "0"),
            lambda var, valor: var.set(str(valor)),
        )

        self._data["altura"] = Variavel(
            StringVar(self, "", "altura"),
            lambda var: float(var.get() or "0.0"),
            lambda var, valor: var.set(str(valor)),
        )

        self._data["imagem"] = Variavel(
            io.BytesIO(),
            lambda var: base64.b64encode(var.getvalue()).decode("ascii"),
            lambda var, valor: var.write(base64.b64decode(valor)) if valor else None,
        )

        self._data["historia"] = Variavel(
            Box(str()),
            lambda var: var.get(),
            lambda var, valor: var.set(valor),
        )

        comando_valida_numero = (self.register(valida_numero), "%P")

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=100)

        frame_top = CTkFrame(
            self, fg_color=self.cor_fundo, width=1, height=1, corner_radius=0
        )
        frame_top.grid(row=0, column=0, sticky="nsew")

        frame_left = CTkFrame(
            frame_top, fg_color=self.cor_fundo, width=250, height=300, corner_radius=0
        )
        frame_left.pack(side="left", anchor="n", fill="x", expand=True, padx=(0, 20))
        frame_left.pack_propagate(False)

        frame_right = CTkFrame(
            frame_top,
            fg_color=self.cor_fundo,
            width=300,
            height=300,
            cursor="hand2",
            corner_radius=0,
        )
        frame_right.pack(
            side="right",
            fill="x",
            anchor="n",
            padx=self.PADDING,
            pady=(self.LABEL_HEIGHT + self.PADDING * 2, 0),
        )
        frame_right.pack_propagate(False)

        frame_bottom = CTkFrame(
            self, fg_color=self.cor_fundo, width=800, height=800, corner_radius=0
        )
        frame_bottom.grid(row=1, column=0, sticky="nsew")

        frame_left_top = CTkFrame(
            frame_left, fg_color=self.cor_fundo, width=1, height=1, corner_radius=0
        )
        frame_left_top.pack(side="top", fill="both")

        frame_left_bottom = CTkFrame(
            frame_left, fg_color=self.cor_fundo, width=1, height=1, corner_radius=5
        )
        frame_left_bottom.grid_columnconfigure(0, weight=1)
        frame_left_bottom.grid_columnconfigure(1, weight=1)
        frame_left_bottom.pack(side="top", fill="x")

        CTkLabel(frame_left_top, text="Jogador", height=self.LABEL_HEIGHT).pack(
            side="top",
            anchor="w",
            padx=self.PADDING,
            pady=(self.PADDING, self.IPADDING),
        )
        CTkEntry(
            frame_left_top,
            height=self.ENTRY_HEIGHT,
            textvariable=self._data["jogador"].data,
        ).pack(side="top", fill="x", anchor="w", padx=self.PADDING, pady=self.IPADDING)
        CTkLabel(frame_left_top, text="Nome", height=self.LABEL_HEIGHT).pack(
            side="top", anchor="w", padx=self.PADDING, pady=self.IPADDING
        )
        CTkEntry(
            frame_left_top,
            height=self.ENTRY_HEIGHT,
            textvariable=self._data["nome"].data,
        ).pack(side="top", fill="x", anchor="w", padx=self.PADDING, pady=self.IPADDING)
        CTkLabel(frame_left_top, text="Raça", height=self.LABEL_HEIGHT).pack(
            side="top", anchor="w", padx=self.PADDING, pady=self.IPADDING
        )
        CTkEntry(
            frame_left_top,
            height=self.ENTRY_HEIGHT,
            textvariable=self._data["raca"].data,
        ).pack(side="top", fill="x", anchor="w", padx=self.PADDING, pady=self.IPADDING)
        CTkLabel(frame_left_top, text="Classe", height=self.LABEL_HEIGHT).pack(
            side="top", anchor="w", padx=self.PADDING, pady=self.IPADDING
        )
        CTkEntry(
            frame_left_top,
            height=self.ENTRY_HEIGHT,
            textvariable=self._data["classe"].data,
        ).pack(side="top", fill="x", anchor="w", padx=self.PADDING, pady=self.IPADDING)
        CTkLabel(frame_left_top, text="Origem", height=self.LABEL_HEIGHT).pack(
            side="top", anchor="w", padx=self.PADDING, pady=self.IPADDING
        )
        CTkEntry(
            frame_left_top,
            height=self.ENTRY_HEIGHT,
            textvariable=self._data["origem"].data,
        ).pack(side="top", fill="x", anchor="w", padx=self.PADDING, pady=self.IPADDING)

        CTkLabel(frame_left_bottom, text="Idade", height=self.LABEL_HEIGHT).grid(
            row=0,
            column=0,
            sticky="w",
            padx=(self.PADDING, self.PADDING),
            pady=self.IPADDING,
        )

        entry_idade = CTkEntry(
            frame_left_bottom,
            height=self.ENTRY_HEIGHT,
            textvariable=self._data["idade"].data,
        )
        entry_idade.configure(validate="key", validatecommand=comando_valida_numero)
        entry_idade.grid(
            row=1,
            column=0,
            sticky="we",
            padx=(self.PADDING, self.PADDING),
            pady=self.IPADDING,
        )
        CTkLabel(frame_left_bottom, text="Altura", height=self.LABEL_HEIGHT).grid(
            row=0,
            column=1,
            sticky="w",
            padx=(self.PADDING, self.PADDING),
            pady=self.IPADDING,
        )
        entry_altura = CTkEntry(
            frame_left_bottom,
            height=self.ENTRY_HEIGHT,
            textvariable=self._data["altura"].data,
        )
        entry_altura.configure(validate="key", validatecommand=comando_valida_numero)
        entry_altura.grid(
            row=1,
            column=1,
            sticky="we",
            padx=(self.PADDING, self.PADDING),
            pady=self.IPADDING,
        )
        debug = CTkLabel(frame_bottom, text="História", height=self.LABEL_HEIGHT)
        debug.pack(
            side="top",
            anchor="w",
            padx=self.PADDING,
            pady=(self.PADDING, self.IPADDING),
        )
        debug.bind("<Button-1>", self.to_dict)

        self.imagem_label = CTkLabel(
            frame_right, text="Adicionar Imagem", width=300, height=300, cursor="hand2"
        )
        self.imagem_label.bind("<Button-1>", self.carregar_imagem)
        self.imagem_label.pack(side="top", expand=False)

        self.historia_textbox = Textbox(frame_bottom, self._data["historia"])
        self.historia_textbox.pack(
            side="top",
            fill="both",
            expand=True,
            padx=self.PADDING,
            pady=(0, self.PADDING),
        )

    def carregar(self, dados: dict) -> None:
        FichaBase.carregar(self, dados)
        self._carregar_historia()
        self._exibir_imagem(self._data["imagem"].data)

    def _carregar_historia(self) -> None:
        self.historia_textbox.set(self._data["historia"].get())

    def _exibir_imagem(self, imagem_bytes: io.BytesIO) -> None:
        if not imagem_bytes.getvalue():
            return

        imagem_bytes.seek(0)

        with Image.open(imagem_bytes) as imagem_original:
            imagem_recortada = ImageOps.fit(
                imagem_original,
                (300, 300),
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.5),
            )

        self._imagem_ctk = CTkImage(
            light_image=imagem_recortada,
            dark_image=imagem_recortada,
            size=(300, 300),
        )

        self.imagem_label.configure(
            text="",
            image=self._imagem_ctk,
            fg_color=self.cor_fundo,
        )

    def carregar_imagem(self, *args, **kwargs) -> None:
        caminho = filedialog.askopenfilename(
            filetypes=[("Imagens", "*.png *.jpg *.jpeg *.webp")]
        )

        if not caminho:
            return

        buffer = self._data["imagem"].data
        buffer.seek(0)
        buffer.truncate(0)

        with Image.open(caminho) as imagem:
            imagem.save(buffer, format="PNG")

        self._exibir_imagem(buffer)
