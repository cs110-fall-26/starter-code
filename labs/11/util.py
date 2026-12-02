import json
from user import User
from todolist import TodoList 
from todo import Todo

def encrypt(string, shift):
    new_string = ""
    for char in string:
        new_string += chr(ord(char) + shift)
    return new_string

def load_file(filename):
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_file(contents, filename):
    with open(filename, 'w') as f:
        json.dump(contents, f)

def generate_users(contents):
    users = []
    for user in contents:
        users.append(User(user[0], user[1])) 
    return users

def find_user(username, users):
    for user in users:
        if user.get_username() == username:
            return user
    return None

def load_todos(users, todolists):
    for todolist in todolists:
        owner = todolist.get("owner")
        name = todolist.get("listname")
        todos = todolist.get("todos")
        new_list = TodoList(name)
        for todo in todos:
            new_list.add(Todo(todo.get("title"), todo.get("description"), todo.get("completed") == "True"))
        user = find_user(owner, users)
        user.add_todolist(new_list)
    return todolists

def login(users, username, password):
    for user in users:
        if user.get_username() == username and user.get_password() == encrypt(password, 2):
            return (True, user)
    return (False, None)

def signup(users, username, password):
    for user in users:
        if user.get_username() == username:
            print("Username in use already!")
            return (False, None)
    user = User(username, encrypt(password, 2))
    users.append(user)
    users_list = []
    for user in users:
        users_list.append([user.get_username(), user.get_password()])
    save_file(users_list, "users.json")
    return (True, user)

def range_input(prompt, min=1, max=5):
    while True:
        try:
            user = int(input(prompt))
            if user < min or user > max:
                raise IndexError
            return user
        except ValueError:
            print("Not a number")
        except IndexError:
            print("Out of range")

def save_todos(users):
    todolists = []
    for user in users:
        owner = user.get_username()
        for todolist in user.get_all_lists():
            listname = todolist.get_name()
            todos = []
            for todo in todolist.get_todos():
                todos.append({"title": todo.get_title(), "description": todo.get_description(), "completed": str(todo.get_completed())})
            todolists.append({"listname": listname, "owner": owner, "todos": todos})
    save_file(todolists, "todos.json")

