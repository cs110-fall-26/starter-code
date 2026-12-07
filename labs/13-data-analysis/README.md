# Lab 13: Data Analysis

**Time:** about 60 minutes
**You will need:** Python 3, a code editor, and the three files listed below.
**No pandas experience needed.** This lab walks you through it step by step.

## What you will do

You will explore a real-looking dataset of 1,000 students and their grades. You will ask questions of the data, such as *Which course has the highest average? How many students failed?*, and use pandas to answer them.

By the end you will be able to:

- Load a CSV file into a pandas DataFrame
- Look at a dataset (first rows, size, counts)
- Filter rows with a condition
- Create a new column from an existing one
- Summarize data with `mean()` and `groupby()`

## How this lab works

Each part follows the same rhythm:

1. **The idea:** a short explanation of the new concept.
2. **Try it:** code to type into `starter.py` and run.
3. **What to notice:** things to look for in the output.
4. **Your turn:** tasks where you write the code, with hints.
5. **Explore:** optional questions to poke at on your own.

A few habits will make this go smoothly:

- **Run your code after every step.** Add a few lines, save, run, and look at the output before moving on. Small steps make mistakes easy to find.
- **Predict first.** Before you run a step, guess what you'll see. Being wrong is useful: it's how you learn how pandas works.
- **Use `print()`.** If you've used Jupyter notebooks, you know that the last line shows automatically. In a `.py` file, **nothing is shown unless you `print()` it.**
- **Output can be long.** For big tables, pandas shows the first and last few rows with `...` in the middle. That's normal, and your data is not missing.
- **Read the last line of an error.** It usually names the problem (like `KeyError: 'gpa_points'`). See **Troubleshooting** at the bottom.
- **Your numbers matter, not the examples'.** Examples in this README show the shape of the output. Trust what your own program prints.

## Files

| File          | What it is                                      |
| ------------- | ----------------------------------------------- |
| `README.md`   | These instructions                              |
| `starter.py`  | Your starter code. **You will edit this file.** |
| `classes.csv` | The data (1,000 students)                       |

Keep all three files **in the same folder**.

---

## Part 0: Set up pandas

pandas is a library that does not come with Python, so you need to install it once.

### 1. Check your Python version

Open a terminal (Terminal on macOS/Linux, Command Prompt or PowerShell on Windows) and run:

```
python --version
```

On macOS and Linux you may need `python3 --version` instead. You should see Python 3.10 or newer.

> **Tip:** In VS Code you can open a terminal with **Terminal > New Terminal**.

### 2. Install pandas

```
python -m pip install pandas
```

If `python` doesn't work, try one of these instead:

```
python3 -m pip install pandas
py -m pip install pandas
```

(`py` is common on Windows.) Whichever command works for you, use that same one for the rest of the lab.

### 3. Check that it worked

```
python -c "import pandas; print(pandas.__version__)"
```

If this prints a version number (like `2.2.3`), you are ready. If you see `ModuleNotFoundError`, see **Troubleshooting** at the bottom.

### 4. Run the starter file

In your terminal, move into the lab folder and run the file:

```
cd path/to/pandas-grades-lab
python starter.py
```

You can also click the **Run** button in your editor. Just make sure your editor is opened on the lab folder, so that `classes.csv` can be found.

The first run will print a long table for the CS480 students. That is the worked example from Part 2, and it's supposed to be there.

---

## About the data

`classes.csv` has one row per student enrollment:

| Column       | Meaning                                              | Example           |
| ------------ | ---------------------------------------------------- | ----------------- |
| `id`         | Unique number for the row                            | `1`               |
| `first_name` | Student's first name                                 | `Gabriel`         |
| `last_name`  | Student's last name                                  | `Gilbert`         |
| `course`     | Course code                                          | `CS221`           |
| `grade`      | Letter grade, from `A` down to `F`, with `+` and `-` | `A`, `B+`, `C-`   |

The first few rows of the file look like this:

```
id,first_name,last_name,course,grade
1,Gabriel,Gilbert,CS221,A
2,Marc,Howell,CS111,B
3,Lura,Ray,CS272,A-
```

## Words you will see

| Word          | Meaning                                                                                  |
| ------------- | ---------------------------------------------------------------------------------------- |
| **DataFrame** | A table of data with rows and columns, like a spreadsheet inside Python. Our `df`.       |
| **Series**    | One column of a DataFrame.                                                               |
| **Index**     | The row labels on the far left (0, 1, 2, ...). pandas adds these; they aren't in the CSV.|
| **Filter**    | Keeping only the rows that match a condition.                                            |
| **NaN**       | "Not a number", pandas' way of marking a missing value.                                  |

---

## Part 1: Meet the data (about 10 minutes)

### The idea

The top of `starter.py` already runs this line for you:

```python
df = pd.read_csv("classes.csv")
```

It reads the file and stores it as a **DataFrame** in the variable `df`. Before you analyze any data, look at it first. What columns are there? How big is it? What do the values look like?

### Try it: 1.1 The first rows

Under the comment for **1.1** in `starter.py`, add:

```python
print(df.head())
```

Save and run. You should see something like this (spacing may differ slightly):

```
   id first_name last_name course grade
0   1    Gabriel   Gilbert  CS221     A
1   2       Marc    Howell  CS111     B
2   3       Lura       Ray  CS272    A-
3   4    Timothy    Hudson  CS110    B+
4   5      Barry    Horton  CS221    D-
```

**What to notice:**
- The five columns match the header of the CSV file.
- The numbers 0 to 4 on the left are the **index**. Python counts from 0, so the first row is row 0.
- `head()` shows only the first 5 rows by default.

**Explore:** What happens if you change it to `df.head(10)`? What does `df.tail()` show?

### Try it: 1.2 How big is it?

```python
print(df.shape)
```

You should see `(1000, 5)`: 1,000 rows and 5 columns.

**What to notice:** `shape` has **no parentheses** after it, but `head()` does. Functions like `head()` *do something* and need `()`. `shape` is just a fact stored in the DataFrame, so it doesn't.

### Try it: 1.3 Pull out one column

```python
print(df["course"])
```

Expect output that starts like this:

```
0      CS221
1      CS111
2      CS272
3      CS110
4      CS221
       ...
Name: course, Length: 1000, dtype: object
```

(Depending on your pandas version, `dtype` may say `str` instead of `object`. Both are fine.)

**What to notice:**
- Square brackets with the column name **in quotes** pull out one column. That column is a **Series**.
- The `...` in the middle is pandas shortening a long output.

### Your turn: 1.4 Count the courses

You have a column of 1,000 course codes. How many students are in each course? pandas can count how often each value appears:

```python
df["course"].value_counts()
```

Add a `print()` around it and run it.

**Predict first:** how many different courses do you think there are?

**Checkpoint:** you should see 9 course codes, each with a count, and the counts should add up to 1,000.

### Your turn: 1.5 Count the grades

Do the same for the `grade` column. The code is almost identical to 1.4.

**What to notice:** the grades are not listed in order from `A` to `F`. `value_counts()` sorts by *how common* each value is, with the biggest count first. Which grade is the most common? Anything that surprises you?

### Explore: 1.6 Look around

Try a few of these (one at a time, with `print()`), and write one thing you noticed in a comment:

- `df.columns`
- `df.dtypes`
- `df["last_name"].value_counts()`

---

## Part 2: Filter (about 15 minutes)

### The idea

Often you want only *some* of the rows: just one course, or just the students who earned an A. This is called **filtering**, and it works in two steps. Let's do them one at a time.

### Try it: Step A, ask a question about every row

```python
print(df["course"] == "CS480")
```

You get a `True` or `False` for every one of the 1,000 rows:

```
0      False
1      False
2      False
3      False
4      False
       ...
Name: course, Length: 1000, dtype: bool
```

`True` means "this row is in CS480." (The first five rows are in other courses, so they are `False`.)

**What to notice:** `==` (two equals signs) means *"is this equal to?"* A single `=` means *"store this in a variable."* Mixing them up is the most common beginner mistake.

### Try it: Step B, keep only the `True` rows

Put that question inside `df[ ... ]`:

```python
cs480 = df[df["course"] == "CS480"]
print(cs480)
```

Read it out loud as: **"df, but only the rows where course equals CS480."**

- The **inner** part, `df["course"] == "CS480"`, asks the question.
- The **outer** `df[...]` keeps only the rows where the answer was `True`.

This worked example is already in `starter.py`, so you saw it run in Part 0. Look back at the output: does every row say `CS480` in the `course` column?

### Your turn: 2.1 One course

Make a new DataFrame with only the students in **CS110**, and print it. Use the CS480 example as your pattern, changing only what you need.

**Checkpoint:** every row in your output should say `CS110` in the course column.

### Your turn: 2.2 Pick certain columns

Sometimes you don't want every column. Use a **list** of column names inside the brackets (so there are *two* sets of square brackets):

```python
print(df[["first_name", "last_name"]].head())
```

Now combine that with a filter. Show only the **first name, last name, and course** of every student who earned an **A**.

**Hint:** filter first and save the result in a variable, then pick the columns from that variable.

**Checkpoint:** you should see three columns, and no student with `A-`, since we want only exactly `A`.

### Your turn: 2.3 The F students

Find every student who earned an `F`. Print:
1. How many there are (`len(...)` counts the rows of a DataFrame).
2. Which course has the most of them (you used `value_counts()` in Part 1).

**Hint:** save the filtered DataFrame in a variable first, then use that variable for both questions.

### Challenge: 2.4 Last names

Find all students whose last name starts with the first letter of **your** last name.

For text columns, you add `.str` before a text method:

```python
df["last_name"].str.startswith("S")
```

This gives `True` or `False` for each row. (Change `"S"` to your own letter.) What do you do with a column of `True`/`False` values? You just learned that in Step B.

### Explore: 2.5 Two conditions at once

You can combine two questions with `&` (meaning *and*). Each question needs its own parentheses:

```python
df[(df["course"] == "CS110") & (df["grade"] == "A")]
```

Try it. What does it show? Then try changing `&` to `|` (meaning *or*). Why is the result so much bigger?

---

## Part 3: Turn letters into numbers (about 10 minutes)

### The idea

We want to average the grades, but you can't add up `"B+"` and `"A-"`. The fix is to translate each letter into **grade points**, the way a GPA is calculated.

The starter file already has a dictionary that does the translation:

```python
points = {"A": 4.0, "A-": 3.7, "B+": 3.3, ...}
```

You know how a dictionary works: `points["B+"]` gives `3.3`. The pandas tool `.map()` does that lookup for **every value in a column at once**.

### Try it: a tiny example

Here is `.map()` on made-up data (don't put this in your lab file, but you can try it in a scratch file):

```python
sizes = pd.Series(["small", "large", "small"])
print(sizes.map({"small": 1, "large": 3}))
```

Output:

```
0    1
1    3
2    1
dtype: int64
```

Each word was swapped for its number.

### Your turn: 3.1 Make a new column

Create a new column named `gpa_points` by mapping the `grade` column with the `points` dictionary.

**Hint:** the pattern is `df["new_column_name"] = df["old_column"].map(some_dictionary)`. Assigning to a column name that doesn't exist yet creates it.

### Your turn: 3.2 Check for missing values

If a grade was missing from the dictionary (say, a typo like `"B +"`), `.map()` would put `NaN` in that spot. Always check:

```python
df["gpa_points"].isna().sum()
```

- `.isna()` gives `True` for every missing value.
- `.sum()` adds them up (`True` counts as 1).

Print it.

**Checkpoint:** the answer should be **0**. If it's not, some grades didn't match the dictionary.

### Your turn: 3.3 Check it by eye

Don't just trust the code. Print the `grade` and `gpa_points` columns side by side for the first 10 rows. Does each letter match the right number?

**Hint:** pick two columns with double brackets (like in 2.2), then use `head(10)`.

---

## Part 4: Summarize (about 15 minutes)

### Your turn: 4.1 One overall number

Print the overall average of `gpa_points`. Pandas has a method that does this for a column.

**Hint:** look at the cheat sheet at the bottom for `.mean()`.

**Checkpoint:** you should get a single decimal number between 0 and 4.

### The idea: groups

What if you want the average **for each course**, not overall? That's what `groupby` is for. Picture it like this:

1. Sort the 1,000 rows into 9 piles, one for each course.
2. Look at one column inside each pile.
3. Calculate something (like an average) for each pile.

### Try it: counting per group

Here is the full pattern, shown with `.count()`:

```python
print(df.groupby("course")["gpa_points"].count())
```

Read it left to right:
- `df.groupby("course")`: make one pile per course.
- `["gpa_points"]`: look at the `gpa_points` column in each pile.
- `.count()`: count the rows in each pile.

**What to notice:** these counts should match what you got with `value_counts()` in Part 1 (just listed in a different order).

### Your turn: 4.2 Average per course

Use the same pattern, but with `.mean()` instead of `.count()`. Then sort the result from highest to lowest by adding `.sort_values(ascending=False)` to the end.

Save it in a variable called `course_avg` (you'll use it in the next step), and print it.

**Predict first:** which course do you think has the highest average?

### Your turn: 4.3 Highest and lowest

`course_avg` is a Series where the course names are the index. The methods `.idxmax()` and `.idxmin()` give you the **index label** of the biggest and smallest values, which here means the course name.

Print which course has the highest average and which has the lowest. Were you right in your prediction?

### Your turn: 4.4 Who passed?

Let's say a **C or better (2.0 grade points or higher)** counts as passing.

Comparing a numeric column works just like Part 2, Step A: you get `True`/`False` for every row. Save that as a new column named `passed`:

```python
df["passed"] = df["gpa_points"] >= 2.0
```

Then print the percentage of students who passed overall.

**Hint:** `True` counts as 1 and `False` counts as 0, so the `.mean()` of a `True`/`False` column is the **fraction** that are `True`. Multiply by 100 to turn it into a percentage. (Optional: wrap the result in `round(..., 1)` to tidy it up.)

### Explore: 4.5 Pass rates by course

Combine what you learned: use `groupby("course")` on the `passed` column with `.mean()`, and print the result.

- Which course has the lowest pass rate?
- Is it the same course that has the lowest average from 4.3? Why might they be different?

---

## Part 5: Reflect (about 5 minutes)

Answer in comments at the bottom of `starter.py`. A sentence or two each is plenty.

1. **5.1:** Why did we need to convert the letter grades to numbers before taking an average?
2. **5.2:** Choose one result from Part 4. Write one sentence about what it shows, and one sentence about something this data **cannot** tell you (for example, *why* the result looks the way it does).
3. **5.3:** What is one new question you'd like to ask this dataset? Which pandas tool from today might help you answer it?

---

## Submission

Submit your completed `starter.py` as directed by your instructor. Before you do, run it from top to bottom one more time and make sure it finishes without errors.

---

## Quick reference

Here `df` is our DataFrame (the table of data).

| I want to...                            | Code                                        |
| --------------------------------------- | ------------------------------------------- |
| See the first 5 rows                    | `df.head()`                                 |
| Get (rows, columns)                     | `df.shape`                                  |
| Get one column                          | `df["course"]`                              |
| Get several columns                     | `df[["first_name", "last_name"]]`           |
| Count how often each value appears      | `df["course"].value_counts()`               |
| Ask a yes/no question about every row   | `df["course"] == "CS110"`                   |
| Keep rows where the answer is yes       | `df[df["course"] == "CS110"]`               |
| Combine two questions                   | `df[(question1) & (question2)]`             |
| Count the rows in a result              | `len(result)`                               |
| Check if text starts with something     | `df["last_name"].str.startswith("S")`       |
| Replace values using a dictionary       | `df["grade"].map(my_dictionary)`            |
| Count missing values                    | `df["gpa_points"].isna().sum()`             |
| Average of a column                     | `df["gpa_points"].mean()`                   |
| Average of a column for each group      | `df.groupby("course")["gpa_points"].mean()` |
| Sort from highest to lowest             | `result.sort_values(ascending=False)`       |
| Find the name of the biggest / smallest | `result.idxmax()` / `result.idxmin()`       |
| Add a new column                        | `df["new_col"] = ...`                       |

## Common mistakes

| You see...                                | Likely cause                                                            |
| ----------------------------------------- | ----------------------------------------------------------------------- |
| Nothing prints                            | You forgot `print(...)`.                                                |
| `KeyError: 'Course'`                      | Column names are case-sensitive. It's `"course"`, not `"Course"`.       |
| `SyntaxError` on a filter line            | A single `=` where you meant `==`, or mismatched brackets or quotes.    |
| Output looks like `<bound method ...>`    | You forgot the `()` after a method, like `.mean` instead of `.mean()`.  |
| `KeyError: 'gpa_points'`                  | You're using the column before creating it. Finish Part 3 first.        |
| An unexpected `NaN`                       | A value didn't match the dictionary in `.map()`. Check spelling and spaces. |

---

## Troubleshooting

**`ModuleNotFoundError: No module named 'pandas'`**
pandas was installed for a different Python than the one running your file. Try:

- Re-run the install using the same command you use to run your code, for example `python3 -m pip install pandas` if you run `python3 starter.py`.
- In VS Code, press `Ctrl+Shift+P` (`Cmd+Shift+P` on Mac), choose **Python: Select Interpreter**, and pick the Python where you installed pandas.

**`error: externally-managed-environment`** (some macOS and Linux setups)
Your system Python won't let you install packages directly. Make a virtual environment inside the lab folder instead:

```
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows
python -m pip install pandas
```

Then run `python starter.py` from the same terminal window.

**`FileNotFoundError: ... 'classes.csv'`**
Python can't find the data file. Make sure `classes.csv` is in the same folder as `starter.py`, and that your terminal or editor is opened in that folder.
