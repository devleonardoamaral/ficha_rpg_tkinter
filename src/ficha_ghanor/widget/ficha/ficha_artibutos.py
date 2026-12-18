from typing import Any, Callable

from customtkinter import (
    CTkFrame,
    CTkEntry,
    CTkLabel,
    CTkOptionMenu,
    CTkCheckBox,
    StringVar,
    BooleanVar,
)

from ficha_ghanor.widget.ficha.ficha_base import FichaBase
from ficha_ghanor.widget.variavel import Box, Variavel
from ficha_ghanor.widget.scrollableframe import ScrollableFrame

from enum import Enum

from ficha_ghanor.widget.textbox import Textbox
from ficha_ghanor.widget.utils import converter_int, valida_int_parcial


class Atributo(Enum):
    FOR = "FOR"
    DES = "DES"
    CON = "CON"
    INT = "INT"
    SAB = "SAB"
    CAR = "CAR"


class Pericia(Enum):
    ACROBACIA = "Acrobacia"
    ADESTRAMENTO = "Adestramento"
    ATLETISMO = "Atletismo"
    ATUACAO = "Atuação"
    CAVALGAR = "Cavalgar"
    CONHECIMENTO = "Conhecimento"
    CURA = "Cura"
    DIPLOMACIA = "Diplomacia"
    ENGANACAO = "Enganação"
    FORTITUDE = "Fortitude"
    FURTIVIDADE = "Furtividade"
    GUERRA = "Guerra"
    INICIATIVA = "Iniciativa"
    INTIMIDACAO = "Intimidação"
    INTUICAO = "Intuição"
    INVESTIGACAO = "Investigação"
    LADINAGEM = "Ladinagem"
    LUTA = "Luta"
    MISTICISMO = "Misticismo"
    NOBREZA = "Nobreza"
    OFICIO1 = "Ofício1"
    OFICIO2 = "Ofício2"
    PERCEPCAO = "Percepção"
    PONTARIA = "Pontaria"
    REFLEXOS = "Reflexos"
    RELIGIAO = "Religião"
    SOBREVIVENCIA = "Sobrevivência"
    VONTADE = "Vontade"


ATRIBUTOS_PERICIAS = {
    Pericia.ACROBACIA: Atributo.DES,
    Pericia.ADESTRAMENTO: Atributo.CAR,
    Pericia.ATLETISMO: Atributo.FOR,
    Pericia.ATUACAO: Atributo.CAR,
    Pericia.CAVALGAR: Atributo.DES,
    Pericia.CONHECIMENTO: Atributo.INT,
    Pericia.CURA: Atributo.SAB,
    Pericia.DIPLOMACIA: Atributo.CAR,
    Pericia.ENGANACAO: Atributo.CAR,
    Pericia.FORTITUDE: Atributo.CON,
    Pericia.FURTIVIDADE: Atributo.DES,
    Pericia.GUERRA: Atributo.INT,
    Pericia.INICIATIVA: Atributo.DES,
    Pericia.INTIMIDACAO: Atributo.CAR,
    Pericia.INTUICAO: Atributo.SAB,
    Pericia.INVESTIGACAO: Atributo.INT,
    Pericia.LADINAGEM: Atributo.DES,
    Pericia.LUTA: Atributo.FOR,
    Pericia.MISTICISMO: Atributo.INT,
    Pericia.NOBREZA: Atributo.INT,
    Pericia.OFICIO1: Atributo.INT,
    Pericia.OFICIO2: Atributo.INT,
    Pericia.PERCEPCAO: Atributo.SAB,
    Pericia.PONTARIA: Atributo.DES,
    Pericia.REFLEXOS: Atributo.DES,
    Pericia.RELIGIAO: Atributo.SAB,
    Pericia.SOBREVIVENCIA: Atributo.SAB,
    Pericia.VONTADE: Atributo.SAB,
}

PERICIAS_TREINAMENTO = {
    Pericia.ACROBACIA: False,
    Pericia.ADESTRAMENTO: True,
    Pericia.ATLETISMO: False,
    Pericia.ATUACAO: True,
    Pericia.CAVALGAR: False,
    Pericia.CONHECIMENTO: True,
    Pericia.CURA: False,
    Pericia.DIPLOMACIA: False,
    Pericia.ENGANACAO: False,
    Pericia.FORTITUDE: False,
    Pericia.FURTIVIDADE: True,
    Pericia.GUERRA: True,
    Pericia.INICIATIVA: False,
    Pericia.INTIMIDACAO: False,
    Pericia.INTUICAO: False,
    Pericia.INVESTIGACAO: False,
    Pericia.LADINAGEM: True,
    Pericia.LUTA: False,
    Pericia.MISTICISMO: True,
    Pericia.NOBREZA: True,
    Pericia.OFICIO1: True,
    Pericia.OFICIO2: True,
    Pericia.PERCEPCAO: False,
    Pericia.PONTARIA: False,
    Pericia.REFLEXOS: False,
    Pericia.RELIGIAO: True,
    Pericia.SOBREVIVENCIA: False,
    Pericia.VONTADE: False,
}

PERICIAS_PENALIDADE = {
    Pericia.ACROBACIA: True,
    Pericia.ADESTRAMENTO: False,
    Pericia.ATLETISMO: False,
    Pericia.ATUACAO: False,
    Pericia.CAVALGAR: False,
    Pericia.CONHECIMENTO: False,
    Pericia.CURA: False,
    Pericia.DIPLOMACIA: False,
    Pericia.ENGANACAO: False,
    Pericia.FORTITUDE: False,
    Pericia.FURTIVIDADE: True,
    Pericia.GUERRA: False,
    Pericia.INICIATIVA: False,
    Pericia.INTIMIDACAO: False,
    Pericia.INTUICAO: False,
    Pericia.INVESTIGACAO: False,
    Pericia.LADINAGEM: True,
    Pericia.LUTA: False,
    Pericia.MISTICISMO: False,
    Pericia.NOBREZA: False,
    Pericia.OFICIO1: False,
    Pericia.OFICIO2: False,
    Pericia.PERCEPCAO: False,
    Pericia.PONTARIA: False,
    Pericia.REFLEXOS: False,
    Pericia.RELIGIAO: False,
    Pericia.SOBREVIVENCIA: False,
    Pericia.VONTADE: False,
}


class FichaAtributos(ScrollableFrame, FichaBase):
    def __init__(self, master, modified_callback: Callable[..., None] | None = None):
        ScrollableFrame.__init__(self, master)
        FichaBase.__init__(self, modified_callback=modified_callback)

        LABEL_HEIGHT = 25
        ENTRY_HEIGHT = 25

        EXTPADDING = 15
        PADDING = 5
        IPADDING = 2
        FRAME_PADDING = 2

        BIG_ENTRY_SIZE = 50

        FONT_BOLD = ("Arial", 12, "bold")
        FONT_BIG_BOLD = ("Arial", 20, "bold")

        cmd_validar_int = (
            self.register(lambda v: v in ("", "-") or valida_int_parcial(v)),
            "%P",
        )

        self._data: dict[str, Any] = {
            "nivel": Variavel(
                StringVar(self, "0", "nivel"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "pv_atual": Variavel(
                StringVar(self, "0", "pv_atual"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "pv_temp": Variavel(
                StringVar(self, "0", "pv_temp"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "pv_max": Variavel(
                StringVar(self, "0", "pv_max"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "pm_atual": Variavel(
                StringVar(self, "0", "pm_atual"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "pm_temp": Variavel(
                StringVar(self, "0", "pm_temp"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "pm_max": Variavel(
                StringVar(self, "0", "pm_max"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "cd_atual": Variavel(
                StringVar(self, "0", "cd_atual"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "cd_tipo": Variavel(
                StringVar(self, "DES", "cd_tipo"),
                lambda v: v.get(),
                lambda v, x: v.set(str(x)),
            ),
            "cd_atributo": Variavel(
                StringVar(self, "0", "cd_atributo"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "cd_armadura": Variavel(
                StringVar(self, "0", "cd_armadura"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "cd_outros": Variavel(
                StringVar(self, "0", "cd_outros"),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            ),
            "cd_observacoes": Variavel(
                StringVar(self, "", "cd_observacoes"),
                lambda v: v.get(),
                lambda v, x: v.set(str(x)),
            ),
        }

        self._data["pericia"] = {
            pericia.value: {
                "total": Variavel(
                    StringVar(self, "0", f"{pericia.value}_total"),
                    lambda v: int(int(v.get() or "0")),
                    lambda v, x: v.set(str(x)),
                ),
                "nivel": Variavel(
                    StringVar(self, "0", f"{pericia.value}_nivel"),
                    lambda v: int(int(v.get() or "0")),
                    lambda v, x: v.set(str(x)),
                ),
                "tipo": Variavel(
                    StringVar(
                        self,
                        ATRIBUTOS_PERICIAS[pericia].value,
                        f"{pericia.value}_tipo",
                    ),
                    lambda v: v.get(),
                    lambda v, x: v.set(str(x)),
                ),
                "atributo": Variavel(
                    StringVar(self, "0", f"{pericia.value}_atributo"),
                    lambda v: int(int(v.get() or "0")),
                    lambda v, x: v.set(str(x)),
                ),
                "treino": Variavel(
                    StringVar(self, "0", f"{pericia.value}_treino"),
                    lambda v: int(int(v.get() or "0")),
                    lambda v, x: v.set(str(x)),
                ),
                "treinada": Variavel(
                    BooleanVar(self, False, f"{pericia.value}_treinada"),
                    lambda v: v.get(),
                    lambda v, x: v.set(bool(x)),
                ),
                "outros": Variavel(
                    StringVar(self, "0", f"{pericia.value}_outros"),
                    lambda v: int(int(v.get() or "0")),
                    lambda v, x: v.set(str(x)),
                ),
                "observacao": Variavel(
                    StringVar(self, "", f"{pericia.value}_observacao"),
                    lambda v: v.get(),
                    lambda v, x: v.set(str(x)),
                ),
            }
            for pericia in Pericia
        }

        self._data["pericia"][Pericia.OFICIO1.value]["oficio"] = Variavel(
            StringVar(self, "", f"{Pericia.OFICIO1.value}_oficio"),
            lambda v: v.get(),
            lambda v, x: v.set(str(x)),
        )
        self._data["pericia"][Pericia.OFICIO2.value]["oficio"] = Variavel(
            StringVar(self, "", f"{Pericia.OFICIO2.value}_oficio"),
            lambda v: v.get(),
            lambda v, x: v.set(str(x)),
        )

        self._data["atributo"] = {
            atributo.value: Variavel(
                StringVar(self, "0", atributo.value),
                lambda v: converter_int(v.get()),
                lambda v, x: v.set(str(x)),
            )
            for atributo in Atributo
        }

        frame_top = CTkFrame(self, width=1, height=1)
        frame_top.rowconfigure(0, weight=1)
        frame_top.columnconfigure(0, weight=4)
        frame_top.columnconfigure(1, weight=1)

        frame_atributos = CTkFrame(frame_top, width=1, height=1)
        frame_atributos.rowconfigure(0, weight=1)
        frame_atributos.rowconfigure(1, weight=4)

        frame_nivel = CTkFrame(frame_top, width=1, height=1)
        frame_nivel.rowconfigure(0, weight=1)
        frame_nivel.rowconfigure(1, weight=4)
        frame_nivel.columnconfigure(0, weight=1)

        frame_top.pack(side="top", fill="x")
        frame_atributos.grid(
            row=0, column=0, sticky="we", padx=FRAME_PADDING, pady=FRAME_PADDING
        )
        frame_nivel.grid(
            row=0, column=1, sticky="we", padx=FRAME_PADDING, pady=FRAME_PADDING
        )

        CTkLabel(
            frame_nivel, height=LABEL_HEIGHT, text="Nível", font=FONT_BOLD, anchor="s"
        ).grid(row=0, column=0, sticky="we", padx=PADDING, pady=(PADDING, IPADDING))
        entry_nivel = CTkEntry(
            frame_nivel,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=0,
            justify="center",
            textvariable=self._data["nivel"].data,
        )
        entry_nivel.set("1")
        entry_nivel.configure(validate="key", validatecommand=cmd_validar_int)
        entry_nivel.grid(
            row=1, column=0, sticky="n", padx=PADDING, pady=(0, EXTPADDING)
        )
        self._data["nivel"].data.trace_add(
            "write", lambda *_args: self._atualizar_todas_pericias()
        )

        for i, atributo in enumerate(Atributo):
            frame_atributos.columnconfigure(i, weight=1)

            CTkLabel(
                frame_atributos,
                height=LABEL_HEIGHT,
                text=atributo.value,
                font=FONT_BOLD,
                anchor="s",
            ).grid(row=0, column=i, sticky="we", pady=(PADDING, IPADDING))

            entry = CTkEntry(
                frame_atributos,
                font=FONT_BIG_BOLD,
                width=BIG_ENTRY_SIZE,
                height=BIG_ENTRY_SIZE,
                fg_color="transparent",
                border_width=1,
                justify="center",
                textvariable=self._data["atributo"][atributo.value].data,
            )
            entry.set("0")
            entry.configure(validate="key", validatecommand=cmd_validar_int)
            entry.grid(row=1, column=i, sticky="n", pady=(0, EXTPADDING))
            self._data["atributo"][atributo.value].data.trace_add(
                "write", lambda *_args, attr=atributo: self._atributo_alterado(attr)
            )
            self._data["atributo"][atributo.value].data.trace_add(
                "write", lambda *_args: self._atualizar_todas_pericias()
            )

        frame_estado = CTkFrame(self, width=1, height=1)
        frame_estado.rowconfigure((0, 1, 2), weight=1)
        frame_estado.columnconfigure((0, 1), weight=1)
        frame_estado.pack(side="top", fill="x")

        frame_pv = CTkFrame(frame_estado, width=1, height=1)
        frame_pv.rowconfigure(0, weight=1)
        frame_pv.rowconfigure(1, weight=4)
        frame_pv.columnconfigure(0, weight=1)
        frame_pv.columnconfigure((1, 2), weight=3)
        frame_pv.grid(
            row=0, column=0, sticky="nsew", padx=FRAME_PADDING, pady=FRAME_PADDING
        )

        CTkLabel(frame_pv, text="PV Máx.", font=FONT_BOLD, anchor="s").grid(
            row=0,
            column=0,
            sticky="n",
            padx=(EXTPADDING, IPADDING),
            pady=(PADDING, IPADDING),
        )
        entry_pv_max = CTkEntry(
            frame_pv,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=0,
            justify="center",
            textvariable=self._data["pv_max"].data,
        )
        entry_pv_max.set("0")
        entry_pv_max.configure(validate="key", validatecommand=cmd_validar_int)
        entry_pv_max.grid(
            row=1,
            column=0,
            sticky="n",
            padx=(EXTPADDING, IPADDING),
            pady=(0, EXTPADDING),
        )

        CTkLabel(frame_pv, text="PV Atual", font=FONT_BOLD, anchor="s").grid(
            row=0, column=1, sticky="n", padx=PADDING, pady=(PADDING, IPADDING)
        )
        entry_pv_atual = CTkEntry(
            frame_pv,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE * 2,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=1,
            justify="center",
            textvariable=self._data["pv_atual"].data,
        )
        entry_pv_atual.set("0")
        entry_pv_atual.configure(validate="key", validatecommand=cmd_validar_int)
        entry_pv_atual.grid(
            row=1, column=1, sticky="n", padx=PADDING, pady=(0, EXTPADDING)
        )

        CTkLabel(frame_pv, text="PV Temp.", font=FONT_BOLD, anchor="s").grid(
            row=0,
            column=2,
            sticky="n",
            padx=(IPADDING, EXTPADDING),
            pady=(PADDING, IPADDING),
        )
        entry_pv_temp = CTkEntry(
            frame_pv,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE * 2,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=1,
            justify="center",
            textvariable=self._data["pv_temp"].data,
        )
        entry_pv_temp.set("0")
        entry_pv_temp.configure(validate="key", validatecommand=cmd_validar_int)
        entry_pv_temp.grid(
            row=1,
            column=2,
            sticky="n",
            padx=(IPADDING, EXTPADDING),
            pady=(0, EXTPADDING),
        )

        frame_pm = CTkFrame(frame_estado, width=1, height=1)
        frame_pm.rowconfigure(0, weight=1)
        frame_pm.rowconfigure(1, weight=4)
        frame_pm.columnconfigure(0, weight=1)
        frame_pm.columnconfigure((1, 2), weight=3)
        frame_pm.grid(
            row=0, column=1, sticky="nsew", padx=FRAME_PADDING, pady=FRAME_PADDING
        )

        CTkLabel(frame_pm, text="PM Máx.", font=FONT_BOLD, anchor="s").grid(
            row=0,
            column=0,
            sticky="n",
            padx=(EXTPADDING, IPADDING),
            pady=(PADDING, IPADDING),
        )

        entry_pm_max = CTkEntry(
            frame_pm,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=0,
            justify="center",
            textvariable=self._data["pm_max"].data,
        )
        entry_pm_max.set("0")
        entry_pm_max.configure(validate="key", validatecommand=cmd_validar_int)
        entry_pm_max.grid(
            row=1,
            column=0,
            sticky="n",
            padx=(EXTPADDING, IPADDING),
            pady=(0, EXTPADDING),
        )

        CTkLabel(frame_pm, text="PM Atual", font=FONT_BOLD, anchor="s").grid(
            row=0, column=1, sticky="n", padx=IPADDING, pady=(PADDING, IPADDING)
        )

        entry_pm_atual = CTkEntry(
            frame_pm,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE * 2,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=1,
            justify="center",
            textvariable=self._data["pm_atual"].data,
        )
        entry_pm_atual.set("0")
        entry_pm_atual.configure(validate="key", validatecommand=cmd_validar_int)
        entry_pm_atual.grid(
            row=1, column=1, sticky="n", padx=IPADDING, pady=(0, EXTPADDING)
        )

        CTkLabel(frame_pm, text="PM Temp.", font=FONT_BOLD, anchor="s").grid(
            row=0,
            column=2,
            sticky="n",
            padx=(IPADDING, EXTPADDING),
            pady=(PADDING, IPADDING),
        )

        entry_pm_temp = CTkEntry(
            frame_pm,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE * 2,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=1,
            justify="center",
            textvariable=self._data["pm_temp"].data,
        )
        entry_pm_temp.set("0")
        entry_pm_temp.configure(validate="key", validatecommand=cmd_validar_int)
        entry_pm_temp.grid(
            row=1,
            column=2,
            sticky="n",
            padx=(IPADDING, EXTPADDING),
            pady=(0, EXTPADDING),
        )

        frame_cd = CTkFrame(frame_estado, width=1, height=1)
        frame_cd.rowconfigure(0, weight=1)
        frame_cd.rowconfigure(1, weight=4)
        frame_cd.columnconfigure((0, 1, 2, 3, 4), weight=2)
        frame_cd.columnconfigure(5, weight=3)
        frame_cd.grid(
            row=2,
            column=0,
            columns=2,
            sticky="we",
            padx=FRAME_PADDING,
            pady=FRAME_PADDING,
        )

        CTkLabel(frame_cd, text="CD Atual", font=FONT_BOLD, anchor="s").grid(
            row=0,
            column=0,
            sticky="n",
            padx=(PADDING, IPADDING),
            pady=(PADDING, IPADDING),
        )

        entry_cd_atual = CTkEntry(
            frame_cd,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=0,
            justify="center",
            textvariable=self._data["cd_atual"].data,
            state="readonly",
        )
        entry_cd_atual.configure(validate="key", validatecommand=cmd_validar_int)
        entry_cd_atual.grid(
            row=1, column=0, sticky="n", padx=(PADDING, IPADDING), pady=(0, EXTPADDING)
        )

        CTkLabel(frame_cd, text="Atributo", font=FONT_BOLD, anchor="s").grid(
            row=0,
            column=1,
            columns=2,
            sticky="n",
            padx=IPADDING,
            pady=(PADDING, IPADDING),
        )

        entry_cd_atributo = CTkEntry(
            frame_cd,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=0,
            justify="center",
            textvariable=self._data["cd_atributo"].data,
            state="readonly",
        )
        entry_cd_atributo.configure(validate="key", validatecommand=cmd_validar_int)
        entry_cd_atributo.grid(
            row=1, column=1, sticky="n", padx=IPADDING, pady=(0, EXTPADDING)
        )
        self._data["cd_atributo"].data.trace_add(
            "write", lambda *_: self._atualizar_cd()
        )

        optionmenu_cd_tipo = CTkOptionMenu(
            frame_cd,
            font=FONT_BIG_BOLD,
            width=70,
            height=ENTRY_HEIGHT,
            fg_color="gray20",
            button_color="gray20",
            values=[at.value for at in Atributo],
            variable=self._data["cd_tipo"].data,
        )
        optionmenu_cd_tipo.grid(
            row=1,
            column=2,
            sticky="n",
            padx=IPADDING,
            pady=(BIG_ENTRY_SIZE // 2 - ENTRY_HEIGHT // 2, IPADDING),
        )
        optionmenu_cd_tipo.set(Atributo.DES.value)
        self._data["cd_tipo"].data.trace_add("write", lambda *_: self._atualizar_cd())

        CTkLabel(frame_cd, text="Armadura", font=FONT_BOLD, anchor="s").grid(
            row=0, column=3, sticky="n", padx=IPADDING, pady=(PADDING, IPADDING)
        )

        entry_cd_armadura = CTkEntry(
            frame_cd,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=1,
            justify="center",
            textvariable=self._data["cd_armadura"].data,
        )
        entry_cd_armadura.set("0")
        entry_cd_armadura.configure(validate="key", validatecommand=cmd_validar_int)
        entry_cd_armadura.grid(
            row=1, column=3, sticky="n", padx=IPADDING, pady=(0, EXTPADDING)
        )
        self._data["cd_armadura"].data.trace_add(
            "write", lambda *_: self._atualizar_cd()
        )

        CTkLabel(frame_cd, text="Outros", font=FONT_BOLD, anchor="s").grid(
            row=0, column=4, sticky="n", padx=IPADDING, pady=(PADDING, 0)
        )

        entry_cd_outros = CTkEntry(
            frame_cd,
            font=FONT_BIG_BOLD,
            width=BIG_ENTRY_SIZE,
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=1,
            justify="center",
            textvariable=self._data["cd_outros"].data,
        )
        entry_cd_outros.set("0")
        entry_cd_outros.configure(validate="key", validatecommand=cmd_validar_int)
        entry_cd_outros.grid(
            row=1, column=4, sticky="n", padx=IPADDING, pady=(0, EXTPADDING)
        )
        self._data["cd_outros"].data.trace_add("write", lambda *_: self._atualizar_cd())

        CTkLabel(frame_cd, text="Observação", font=FONT_BOLD, anchor="s").grid(
            row=0, column=5, sticky="n", padx=(IPADDING, PADDING), pady=(PADDING, 0)
        )

        entry_cd_observ = Textbox(frame_cd, textvariable=self._data["cd_observacoes"].data)
        entry_cd_observ.configure(
            height=BIG_ENTRY_SIZE,
            fg_color="transparent",
            border_width=1,
        )
        entry_cd_observ.set("")
        entry_cd_observ.grid(
            row=1,
            column=5,
            sticky="nwe",
            padx=(IPADDING, PADDING),
            pady=(0, EXTPADDING),
        )

        frame_pericias_ext = CTkFrame(self, width=1, height=1)

        frame_pericias = CTkFrame(frame_pericias_ext, width=1, height=1)
        frame_pericias.rowconfigure(tuple(i for i in range(len(Pericia) + 1)), weight=1)
        frame_pericias.columnconfigure(tuple(i for i in range(13)), weight=1)

        CTkLabel(
            frame_pericias,
            text="Pericia",
            font=FONT_BOLD,
            height=LABEL_HEIGHT,
            anchor="s",
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=(PADDING, IPADDING),
            pady=(PADDING, IPADDING),
        )
        CTkLabel(
            frame_pericias,
            text="Total",
            font=FONT_BOLD,
            height=LABEL_HEIGHT,
            anchor="s",
        ).grid(
            row=0,
            column=2,
            sticky="n",
            padx=(IPADDING, IPADDING),
            pady=(PADDING, IPADDING),
        )
        CTkLabel(
            frame_pericias,
            text="1/2 Nível",
            font=FONT_BOLD,
            height=LABEL_HEIGHT,
            anchor="s",
        ).grid(
            row=0,
            column=3,
            sticky="n",
            padx=(IPADDING, IPADDING),
            pady=(PADDING, IPADDING),
        )
        CTkLabel(
            frame_pericias,
            text="Atributo",
            font=FONT_BOLD,
            height=LABEL_HEIGHT,
            anchor="s",
        ).grid(
            row=0,
            column=4,
            columns=2,
            sticky="n",
            padx=(IPADDING, IPADDING),
            pady=(PADDING, IPADDING),
        )
        CTkLabel(
            frame_pericias,
            text="Treino",
            font=FONT_BOLD,
            height=LABEL_HEIGHT,
            anchor="s",
        ).grid(
            row=0,
            column=6,
            columns=2,
            sticky="n",
            padx=(IPADDING, IPADDING),
            pady=(PADDING, IPADDING),
        )
        CTkLabel(
            frame_pericias,
            text="Outros",
            font=FONT_BOLD,
            height=LABEL_HEIGHT,
            anchor="s",
        ).grid(
            row=0,
            column=8,
            sticky="n",
            padx=(IPADDING, IPADDING),
            pady=(PADDING, IPADDING),
        )
        CTkLabel(
            frame_pericias,
            text="Observação",
            font=FONT_BOLD,
            height=LABEL_HEIGHT,
            anchor="s",
        ).grid(
            row=0,
            column=9,
            sticky="n",
            padx=(IPADDING, PADDING),
            pady=(PADDING, IPADDING),
        )

        for i, pericia in enumerate(Pericia):
            row = i + 1
            sufixo = " "

            if PERICIAS_TREINAMENTO[pericia]:
                sufixo += "✯"
            if PERICIAS_PENALIDADE[pericia]:
                sufixo += "✠"

            CTkLabel(
                frame_pericias,
                text=f"{pericia.value}{sufixo}",
                height=LABEL_HEIGHT,
                anchor="w",
            ).grid(
                row=row,
                column=0,
                sticky="w",
                padx=(PADDING, IPADDING),
                pady=(IPADDING, IPADDING),
            )

            if pericia in [Pericia.OFICIO1, Pericia.OFICIO2]:
                entry_oficio = CTkEntry(
                    frame_pericias,
                    height=ENTRY_HEIGHT,
                    width=60,
                    fg_color="transparent",
                    textvariable=self._data["pericia"][pericia.value]["oficio"].data,
                )
                entry_oficio.grid(
                    row=row, column=1, sticky="", padx=IPADDING, pady=IPADDING
                )

            entry_total = CTkEntry(
                frame_pericias,
                height=ENTRY_HEIGHT,
                width=35,
                fg_color="transparent",
                justify="center",
                textvariable=self._data["pericia"][pericia.value]["total"].data,
                border_width=0,
                state="readonly",
            )
            entry_total.configure(validate="key", validatecommand=cmd_validar_int)
            entry_total.grid(row=row, column=2, padx=IPADDING, pady=IPADDING)

            entry_nivel = CTkEntry(
                frame_pericias,
                height=ENTRY_HEIGHT,
                width=35,
                fg_color="transparent",
                justify="center",
                textvariable=self._data["pericia"][pericia.value]["nivel"].data,
                border_width=0,
                state="readonly",
            )
            entry_nivel.configure(validate="key", validatecommand=cmd_validar_int)
            entry_nivel.grid(row=row, column=3, padx=IPADDING, pady=IPADDING)

            optionmenu_pericia = CTkOptionMenu(
                frame_pericias,
                width=70,
                height=ENTRY_HEIGHT,
                fg_color="gray20",
                button_color="gray20",
                values=[at.value for at in Atributo],
                variable=self._data["pericia"][pericia.value]["tipo"].data,
            )
            optionmenu_pericia.grid(
                row=row,
                column=4,
                sticky="",
                padx=IPADDING,
                pady=IPADDING,
            )
            optionmenu_pericia.set(ATRIBUTOS_PERICIAS[pericia].value)

            entry_atributo = CTkEntry(
                frame_pericias,
                height=ENTRY_HEIGHT,
                width=35,
                fg_color="transparent",
                justify="center",
                textvariable=self._data["pericia"][pericia.value]["atributo"].data,
                border_width=0,
                state="readonly",
            )
            entry_atributo.configure(validate="key", validatecommand=cmd_validar_int)
            entry_atributo.grid(row=row, column=5, padx=IPADDING, pady=IPADDING)

            entry_treino = CTkEntry(
                frame_pericias,
                height=ENTRY_HEIGHT,
                width=35,
                fg_color="transparent",
                justify="center",
                textvariable=self._data["pericia"][pericia.value]["treino"].data,
                border_width=0,
                state="readonly",
            )
            entry_treino.configure(validate="key", validatecommand=cmd_validar_int)
            entry_treino.grid(row=row, column=6, padx=IPADDING, pady=IPADDING)

            checkbox_treino = CTkCheckBox(
                frame_pericias,
                text="",
                width=25,
                height=LABEL_HEIGHT,
                checkbox_width=20,
                checkbox_height=20,
                variable=self._data["pericia"][pericia.value]["treinada"].data,
            )
            checkbox_treino.grid(row=row, column=7, padx=IPADDING, pady=IPADDING)

            entry_outros = CTkEntry(
                frame_pericias,
                height=ENTRY_HEIGHT,
                width=35,
                fg_color="transparent",
                justify="center",
                textvariable=self._data["pericia"][pericia.value]["outros"].data,
            )
            entry_outros.configure(validate="key", validatecommand=cmd_validar_int)
            entry_outros.grid(row=row, column=8, padx=IPADDING, pady=IPADDING)

            entry_observacao = CTkEntry(
                frame_pericias,
                width=70,
                height=ENTRY_HEIGHT,
                fg_color="transparent",
                textvariable=self._data["pericia"][pericia.value]["observacao"].data,
            )
            entry_observacao.grid(row=row, column=9, padx=IPADDING, pady=IPADDING)

            self._data["pericia"][pericia.value]["tipo"].data.trace_add(
                "write",
                lambda *_args, pericia=pericia: self._atualizar_pericia(pericia),
            )

            self._data["pericia"][pericia.value]["outros"].data.trace_add(
                "write",
                lambda *_args, pericia=pericia: self._atualizar_pericia(pericia),
            )

            self._data["pericia"][pericia.value]["treinada"].data.trace_add(
                "write",
                lambda *_args, pericia=pericia: self._atualizar_pericia(pericia),
            )

            # self._atualizar_pericia(pericia)

        frame_pericias.pack(
            side="top", fill="both", expand=True, padx=FRAME_PADDING, pady=FRAME_PADDING
        )
        frame_pericias_ext.pack(side="top", fill="both", expand=True)

        self._atualizar_cd()

    def _atributo_alterado(self, atributo: Atributo) -> None:
        self._atualizar_cd()

    def _atualizar_cd(self) -> None:
        self._data["cd_atributo"].set(
            self._data["atributo"][self._data["cd_tipo"].get()].get()
        )
        self._data["cd_atual"].set(
            10
            + self._data["cd_atributo"].get()
            + self._data["cd_armadura"].get()
            + self._data["cd_outros"].get()
        )

    def _atualizar_todas_pericias(self) -> None:
        for pericia in Pericia:
            self._atualizar_pericia(pericia)

    def _atualizar_pericia(self, pericia: Pericia) -> None:
        personagem_nivel = self._data["nivel"].get()

        dados = self._data["pericia"][pericia.value]

        nivel = personagem_nivel // 2
        atributo = self._data["atributo"][dados["tipo"].get()].get()
        treinada = dados["treinada"].get()

        treino = (
            (2 if personagem_nivel < 7 else 4 if personagem_nivel < 15 else 6)
            if treinada
            else 0
        )

        outros = dados["outros"].get()

        dados["nivel"].set(nivel)
        dados["atributo"].set(atributo)
        dados["treino"].set(treino)
        dados["total"].set(nivel + atributo + treino + outros)
