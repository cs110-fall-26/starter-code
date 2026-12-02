from util import encrypt, load_file, save_file, generate_users, login, signup, range_input, load_todos, save_todos
from todolist import TodoList 
from todo import Todo 

def menu():
    print(f"""
Options:
[1] New To Do List 
[2] View To Do Lists
[3] View Todos in List
[4] New Todo
[5] Mark Todo as completed
[6] Mark Todo as incomplete
[7] Exit
    """)

def main():
    users = generate_users(load_file("users.json"))
    todos = load_todos(users, load_file("todos.json"))

    logged_in = False
    user = None

    initial_choice = input("Would you like to [login] or [signup]? ")
    while initial_choice != "login" and initial_choice != "signup":
        initial_choice = input("Would you like to [login] or [signup]? ")
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if initial_choice == "login":
        logged_in, user = login(users, username, password)
    elif initial_choice == "signup":
        logged_in, user = signup(users, username, password)

    if not logged_in:
        print("Failed authentication!")
        return 
    while True:
        menu()
        choice = range_input(">> ", 1, 7)
        if choice == 1:
            todolist_name = input("Enter the name for the todo list: ")
            user.add_todolist(TodoList(todolist_name))
            print(f"Created {todolist_name} for {user.get_username()}")
        elif choice == 2:
            print(user.get_list_names())
        elif choice == 3:
            print(user.get_list_names())
            todolist_name = input("Enter the name of the list to view: ")
            print(user.get_list(todolist_name))
        elif choice == 4:
            print(user.get_list_names())
            todolist_name = input("Enter the list to add to: ")
            todo_name = input("Enter the title of the todo item: ")
            todo_description = input("Enter the description of the todo item: ")
            user.get_list(todolist_name).add(Todo(todo_name, todo_description, False))
            print(f"Added {todo_name} to {todolist_name}")
        elif choice == 5:
            print(user.get_list_names())
            todolist_name = input("Enter the list where the todo resides: ")
            todolist = user.get_list(todolist_name)
            if todolist is None:
                print("Invalid list name")
                continue
            for todo in todolist.get_todos():
                print(f"- {todo.get_title()}")
            todo_name = input("Enter the title of the todo item to mark completed: ")
            todo = todolist.get_todo_by_title(todo_name)
            if todo is None:
                print("Invalid todo name")
                continue
            todo.mark_completed()
        elif choice == 6:
            print(user.get_list_names())
            todolist_name = input("Enter the list where the todo resides: ")
            todolist = user.get_list(todolist_name)
            if todolist is None:
                print("Invalid list name")
                continue
            for todo in todolist.get_todos():
                print(f"- {todo.get_title()}")
            todo_name = input("Enter the title of the todo item to mark incomplete: ")
            todo = todolist.get_todo_by_title(todo_name)
            if todo is None:
                print("Invalid todo name")
                continue
            todo.mark_incomplete()
        elif choice == 7:
            save_todos(users)
            return


if __name__ == "__main__":
    main()
