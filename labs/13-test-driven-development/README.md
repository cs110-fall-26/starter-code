# Lab 13: Test Driven Development

In this lab, you will explore a method of developing code where we focus on test cases before writing our code. This is important as it allows us to develop our code, keeping in mind what the code should do. These tests are run to ensure our code meet these requirements. 

Test Driven Development is incredibly important in software development as it ensures a standard for how the code should behave and operate before we publish the code for the public to use.

## Technology

- unittests
- object oriented programming

## What is it?

Test Driven Development requires us to develop the tests first. These tests are **assertions** where we provide what the code should do when certain values are used. These tests check if the functions are written and execute in the way intended.

## Example given

In the `tests.py` file, we have a class called `TestDivide`. There are parenthesis to the class where we give in `unittest.TestCase`. Don't worry too much about this as this expands on Object Oriented Programming and uses a concept called Inheritance. You may research it more but this is covered in CS112.

In the `TestDivide` class, we have a few functions. The first is called `test_round_down`. This has an **assertion**. This assertion checks if the function `div(3,2)` gives us `1`. If it gives us a 1, this assertion will be true and this test is passed.
The second function is called `test_equal`. This assertion checks if the function `div(2,2)` gives us `1`. If it does, the assertion will be true and the test is passed.
The third function is called `test_avoid_error`. This should check if the `div(3,0)` returns 0 instead of crashing with a `ZeroDivisionError`. If it successfully returns 0, it means the `div` function correctly handled the `ZeroDivisionError`.
The fourth function is called `test_no_raise_error`. This will try to run `div(1, 0)`. If the function raises a `ZeroDivisionError`, it will toggle a flag called `raised` to `True`, then `assertFalse` on `raised`. This checks if the `raised` variable is still False. If it became True, it means the ZeroDivisionError wasn't handled and the code can still crash with a ZeroDivisionError.
The fifth function is called `test_raise_type_error`. This will check if a TypeError is raised when we try to divide a number by a string. Notice that the `assertRaises` is different than the other assertion functions. This function takes in the error first, the function itself, then the arguments for the function. This is because it is running the function with the arguments and checking if the exception is raised, instead of the other cases where we're simply checking if the returned value is what we want it to be.

## Tasks

You have two tasks. The first is in the `functions.py` file, while the second is in the `tests.py` file.

### Get Factors

Now that the outline of the `TestDivide` class is explained, it's your turn to try this. Go to the `functions.py` file. You will implement a function called `get_factors`. This function takes in a given number `n` and returns a sorted list of the factors of n. Each factor should only appear once in the list of factors. Be sure to remove duplicates and keep it in a sorted order.

For example, `get_factors(12)` should return the list of `[1,2,3,4,6,12]`.

### Test Cases

Once you have finished writing the function, return to the `tests.py` file. You will implement **5** test cases in the `class TestFactors` after the `test_10` function.

## Running the Code

`python3 tests.py`

