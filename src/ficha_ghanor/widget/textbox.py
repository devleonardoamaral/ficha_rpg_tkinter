from customtkinter import CTkTextbox, END

from ficha_ghanor.widget.variavel import Variavel


class Textbox(CTkTextbox):
    def __init__(self, master, textvariable: Variavel | None = None, *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        self._textvariable = textvariable

        if self._textvariable is not None:
            self.bind("<<Modified>>", lambda *_: self._on_change())

    def get(self) -> str:
        return super().get("1.0", END)

    def set(self, text: str) -> None:
        self.delete("1.0", END)
        self.insert("1.0", text)

    def _on_change(self):
        if self.edit_modified():
            if self._textvariable is not None:
                self._textvariable.set(self.get())
            self.edit_modified(False)
