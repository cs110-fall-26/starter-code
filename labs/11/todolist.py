class TodoList:
    def __init__(self, name):
        self.name = name 
        self.todos = []

    def add(self, todo):
        self.todos.append(todo)

    def get_todos(self):
        return self.todos 

    def get_todo_by_title(self, title):
        # TODO Implement me 
        return

    def get_name(self):
        return self.name

    def set_name(self, name):
        self.name = name

    def __repr__(self):
        str = f"{self.name}\n"
        str += "Items: \n"
        for todo in self.todos:
            str += f"- {todo}\n"
        str += "\n"
        return str

    def __eq__(self, other):
        return self.name == other.name and self.todos == other.todos

