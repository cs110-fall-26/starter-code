import PySimpleGUI as gui

def to_float(value):
    try:
        return float(value)
    except ValueError:
        return 0.0

def calculate(cost, paid):
    difference = paid - cost
    denominations = {}
    possible_denoms = [100, 50, 20, 10, 5, 1, 0.25, 0.1, 0.05, 0.01]
    for possible_denom in possible_denoms:
        denominations[possible_denom] = difference // possible_denom
        difference -= possible_denom * denominations[possible_denom]
    change = {}
    for denomination, quantity in denominations.items():
        if quantity != 0.0:
            change[denomination] = quantity
    return change

def format_change(change):
    vals = []
    for key, value in change.items():
        if key >= 1.0:
            vals.append(f"{int(value)} ${key}")
        else:
            vals.append(f"{int(value)} ¢{int(key*100)}")
    return "Change:\n" + "\n".join(vals)

def main():
    gui.theme('Dark Amber')

    layout = [
        [
            gui.Text("Change Calculator", justification="center", expand_x=True)
        ],
        [
            gui.Text("Enter your name: "), gui.Input(key="name")
        ],
        [
            gui.Text("", key="text_name", justification="center")
        ],
        # TODO Add the Cost Text and the Input field
        [
            gui.Text("How much was paid:"), gui.Input(key="paid", enable_events=True)
        ],
        [
            gui.Button("Calculate", key="calculate", expand_x=True, enable_events=True, bind_return_key=True)
        ],
        [
            gui.Text("Change: ", key="change", expand_x=True, justification="center")
        ]
    ]

    window = gui.Window("Welcome", layout, font=("", 16))

    while True:
        evt, vals = window.read()
        if evt == gui.WIN_CLOSED or evt == "Exit":
            break
        if evt == "calculate":
            name = vals['name']
            window['text_name'].update(f"Hi {name}")


            # TODO pull cost from `vals['cost']` and use the `to_float` function to cast it into a floating point
            cost = 0.0
            paid = to_float(vals['paid'])
            window['change'].update(format_change(calculate(cost, paid)))



if __name__ == "__main__":
    main()
