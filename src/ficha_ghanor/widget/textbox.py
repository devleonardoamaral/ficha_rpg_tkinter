from customtkinter import CTkTextbox, END, StringVar


class Textbox(CTkTextbox):

    def __init__(
        self,
        master,
        textvariable: StringVar,
        *args,
        **kwargs
    ):
        super().__init__(master, *args, **kwargs)
        self._textvariable = textvariable

        self.bind("<<Modified>>", self._on_change)
        self._trace_id = self._textvariable.trace_add(
            "write",
            self._on_variable_changed
        )

        self.set(self._textvariable.get())

    def get(self) -> str:
        return super().get("1.0", "end-1c")

    def set(self, text: str) -> None:
        self.delete("1.0", END)
        self.insert("1.0", text)
        self.edit_modified(False)

    def _on_change(self, event=None):
        if not self.edit_modified():
            return

        self.edit_modified(False)
        self._textvariable.set(self.get())

    def _on_variable_changed(self, *_):
        self.set(self._textvariable.get())

    def destroy(self):
        if self._textvariable is not None:
            if self._trace_id is not None:
                self._textvariable.trace_remove(
                    "write",
                    self._trace_id
                )
                self._trace_id = None

        super().destroy()