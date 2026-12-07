# Lab 13: GUI

Welcome to the GUI Lab. In this lab, we will explore creating our own Graphical User Interface (GUI for short) to allow the user to interact with an interface, without having to always use the command line.

## Technology

- PySimpleGUI

## Setup

- In your terminal, type in `pip3 install pysimplegui`. If you're on Windows, use `pip install pysimplegui`.

## What is it?

PySimpleGUI is a module that we can install and import that gives us access to creating graphical user interfaces. These graphical user interfaces allow the user to interact with buttons, text inputs, and different graphical elements. Most applications you use probably use a graphical user interface instead of the terminal. These graphical user interfaces are more accessible to users than the terminal.

PySimpleGUI provides different functions and elements to help us create our interface. There are generally two parts of building a GUI. The first part is the graphical interface, the second part is the logical portion. Without the logical portion, we have a GUI that doesn't do anything. Without the graphical interface, we have the current programs we've written throughout the semester, where the user must use the command-line/terminal to interact with the program.

## Starter Code

In the code provided, we have four functions.

The first converts a value into a float. If it cannot convert it, it simply returns 0.0. This is useful for our change calculator below.

The second function takes in the cost and how much was paid. This function breaks up the difference between the paid amount and the cost into the possible denominations, finding the amount of each denomination required.

The third function simply formats the change to show it in how many dollars and cents are required.

The fourth function is the key function in developing the User Interface. Our interface is comprised of two main sections. The first is the layout of the window. This is a 2D Array/List, with each row being a list of PySimpleGUI Elements. These elements come from the `gui`. These elements are `Text`, `Input`, and `Button`. Below, we also have the window itself that comes from the `gui.Window` where we pass in the name of the window, the layout developed above, and some properties to change the appearance.

Each element has some information given to it.

For the `Text` element, the text to show must be given as the first argument. From there, we have some additional arguments. For example, we have the `justification` argument that takes in `left`, `right`, `center` to justify the text. If there's an `expand_x`, the text box will expand across horizontally. We can also provide the `key` for the text box. This can be used to change the content in the textbox programmatically.

For the `Input` element, notice that we have a `key` argument. This ensures that we can retrieve the value from this given input box from the key.

For the `Button` element, we have the text to show as the first argument. We then also have a `key` and an `enable_events` toggle. This toggle ensures that when we press this button, it fires off an event for the bottom loop to process. We have one last argument here, `bind_return_key`, which will ensure that when we press the `enter` or `return` key, this button is pressed. This makes using the interface easier and more straightforward as you can just press enter instead of having to press the button each time.

After we establish the window, we create an infinite `while True` loop. This will read the window for events (`evts`) and values (`vals`). The events are read when we press a button or enter an input. The values are the values given by the input boxes.

Our first condition checks if the window has been closed. If it has, we end our loop.

Our second condition checks if the `calculate` button has been pressed. If it does, it pulls out the name from the `name` input box. It then updates the text of the Text box with a key of `text_name` using the `window['text_name'].update(f"Hi {name}")`.

Next we have the portion that you will add to. We will pull out the cost from the values, convert it into a floating point, then pass that into our calculate function. The returning value from our calculate function is formatted, then passed in to the update function of the text box with the key of `change`.

## Task

As an introduction to creating Graphical User Interfaces using PySimpleGUI, we will be creating a simple change calculator application. The program will ask the user to enter how much something costs, how much they paid, and output the change required.

If you run it as is, you'll notice that there is an interface loaded. It currently includes a textbox to enter your name and a paid box at the bottom. If you press the calculate button, it will show "Hi " and the value entered in the `name` textbox. We will add the cost portion and have it calculate the change when some cost is paid by some amount of money.

### User Interface

Go to the `layout` portion in the `main` function. At the **TODO**, add a new list with `gui.Text("Cost:"), gui.Input(key="cost", enable_events=True)`. This will add a row between the "Hi " name row and the "How much was paid" row.

### Logic

Go to the `while True` loop at the bottom and set `cost` to `to_float(vals['cost'])`. This will pull out the value from the 'cost' input, turn it into a float, and store it into the 'cost' variable. It will then use it in the bottom to calculate the change required.

### Extras

- Explore changing the theme at [https://docs.pysimplegui.com/en/latest/documentation/module/themes/](https://docs.pysimplegui.com/en/latest/documentation/module/themes/).
- Explore the different elements at [https://docs.pysimplegui.com/en/latest/call_reference/tkinter/](https://docs.pysimplegui.com/en/latest/call_reference/tkinter/) and look at the "Elements" portion.
- Checkout other examples at [https://docs.pysimplegui.com/en/latest/cookbook/ecookbook/elements/custom_buttons_with_mouseover_highlighting/](https://docs.pysimplegui.com/en/latest/cookbook/ecookbook/elements/custom_buttons_with_mouseover_highlighting/).

