from textual.app import App
from textual.widgets import Footer, Static, Input
from textual.containers import VerticalScroll

class TodoText(Static):
    def __init__(self, text, **kwargs):
        super().__init__(text, **kwargs)
        self.todo_text = text

    def on_click(self):
        if self.has_class("todo_done"):
            self.app.todos.remove(self.todo_text)
            self.remove()
        else:
            self.add_class("todo_done")

class TodoList(App):
    CSS_PATH = "style.tcss"
    AUTO_FOCUS = "#input_box"
    BINDINGS = [
        ("q", "exit_app", "Exit"),
        ("i", "focus_todo", "Focus todo"),
        ("escape", "unfocus", "Unfocus input")
    ]

    def __init__(self):
        super().__init__()
        self.todos = []

    def compose(self):
        static_title = Static("Todo List", id="main_title")
        yield static_title

        with VerticalScroll(id="todo_list"):
            for todo in self.todos:
                yield TodoText(self.todo, classes="todo_undone")

        input_box = Input(placeholder="Enter to do", id="input_box")
        yield input_box

        yield Footer()

    def on_mount(self):
        pass

    def on_input_submitted(self, event):
        text = event.value.strip()
        if not text:
            return
        self.todos.append(text)
        event.input.value = ""
        todo_list = self.query_one("#todo_list", VerticalScroll)
        todo_list.mount(TodoText(text, classes="todo_undone"))

    def action_exit_app(self):
        self.exit()

    def action_focus_todo(self):
        self.query_one("#input_box", Input).focus()

    def action_unfocus(self):
        self.set_focus(None)


if __name__ == "__main__":
    app = TodoList()
    app.run()