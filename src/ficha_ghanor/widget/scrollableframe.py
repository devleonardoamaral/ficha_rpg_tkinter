from customtkinter import CTkScrollableFrame


class ScrollableFrame(CTkScrollableFrame):
    def __init__(self, master, show_scrollbar: bool = True, *args, **kwargs):
        super().__init__(master, *args, **kwargs)

        self.bind_all("<MouseWheel>", self.on_scroll, add="+")
        if not show_scrollbar:
            self._scrollbar.grid_remove()

    def on_scroll(self, event):
        widget = self.winfo_containing(event.x_root, event.y_root)

        while widget is not None:
            if widget == self:
                match self._orientation:
                    case "horizontal":
                        view = self._parent_canvas.xview()
                        method = self._parent_canvas.xview_scroll

                    case "vertical":
                        view = self._parent_canvas.yview()
                        method = self._parent_canvas.yview_scroll

                delta = int(-event.delta / 120)

                if delta < 0 and view[0] <= 0:
                    return "break"

                if delta > 0 and view[1] >= 1:
                    return "break"

                method(delta, "units")
                return "break"

            widget = getattr(widget, "master", None)
