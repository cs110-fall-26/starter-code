class User:
    def __init__(self, username, password):
        self.username = username 
        self.password = password
        self.todolists = []

    def get_username(self):
        return self.username 

    def get_password(self):
        return self.password

    def add_todolist(self, todolist):
        self.todolists.append(todolist)

    def get_all_lists(self):
        return self.todolists

    def get_list_names(self):
        str = "Lists:\n"
        for todolist in self.todolists:
            str += f"- {todolist.get_name()}\n"
        return str

    def get_list(self, name):
        # TODO Implement me
        return ""

    def __repr__(self):
        # TODO Implement me
        return ""
