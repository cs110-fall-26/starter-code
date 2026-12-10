"""
Lab 13: Data Analysis

Instructions: Follow the steps in README.md. Write your code under each
comment, and use print() to show your answers.
Run your file after every step so you can check your work as you go.
Work from top to bottom: later parts use columns you create earlier.
"""

import pandas as pd


# ======================================================================
# Part 1: Meet the data
# ======================================================================

# Load the data (done for you).
# Make sure classes.csv is in the same folder as this file.
df = pd.read_csv("classes.csv")

# 1.1 Print the first 5 rows.
# (The README shows you the code. Try df.head(10) and df.tail() too.)
# print(df.head(10))
# print(df.tail())

df.head(10)
df.tail()


# 1.2 Print the shape (number of rows and columns) of the data.
# You should see (1000, 5).

print(df.shape)

# 1.3 Print just the "course" column.
print(df["course"])
# print(course) 


# 1.4 Print how many students are in each course.
# Predict first: how many different courses are there?
# Hint: df["course"].value_counts()

print(df["course"].value_counts())


# 1.5 Print how many students earned each letter grade.
# Hint: just like 1.4, but with the "grade" column.

print(df["grade"].value_counts())

# 1.6 Explore: try df.columns, df.dtypes, and
#     df["last_name"].value_counts() (one at a time, with print).
#     Write one thing you noticed here, as a comment:
      #
#
# I noticed: The most common last name is Watson, which occurs 9 times. 

print(df.columns)
print(df.dtypes)
print(df["last_name"].value_counts())

# ======================================================================
# Part 2: Filter
# ======================================================================

# Worked example (done for you): only the students in CS480.
#
# Step A: ask a True/False question about every row.
#         (Remove the # in front of the next line to see it.)
print(df["course"] == "CS480")
#
# Step B: keep only the rows where the answer is True.
cs480 = df[df["course"] == "CS480"]
print(cs480)

# 2.1 Make a new DataFrame with only the students in CS110, then print it.
# Use the CS480 example above as your pattern.

cs110 = df[df["course"] == "CS110"]
print(cs110)

# 2.2 Show only the first name, last name, and course of every student
#     who earned an "A".
# Hint: filter first and save it in a variable, then pick the columns
#       with double brackets: that_variable[["first_name", "last_name", "course"]]

# print(df[["first_name", "last_name", "course"]].head())
grade = df[df["grade"] == "A"]
# print(grade)
# print(df[["first_name", "last_name", "grade"]].head())
print(grade[["first_name", "last_name", "course"]].head())

# 2.3 Find every student who earned an "F".
#     Print (1) how many there are, and (2) which course has the most.
# Hint: len(...) counts rows, and .value_counts() counts per course.


grade = df[df["grade"] == "F"]
print(grade[["course"]].value_counts())
# print(grade.value_counts())

# 2.4 (Challenge) Find all students whose last name starts with the
#     first letter of YOUR last name. Print them.
# Hint: df["last_name"].str.startswith("S") gives True/False for each row.
#       (change "S" to your own letter, and use it as a filter like Step B)

print(df["last_name"].str.startswith("L"))


# 2.5 Explore: combine two conditions with & (and) or | (or).
#     Each condition needs its own parentheses:
#     df[(df["course"] == "CS110") & (df["grade"] == "A")]
#     What changes if you use | instead of &?
#     Write what you noticed: I noticed 
#
# I noticed: it prints out the students with their first_name, last_name, id, course, and grade and the students are the ones that got all As for CS110. 

print(df[(df["course"] == "CS110") & (df["grade"] == "A")])

# ======================================================================
# Part 3: Turn letters into numbers
# ======================================================================

# Grade points for each letter grade (done for you).
points = {
    "A": 4.0, "A-": 3.7,
    "B+": 3.3, "B": 3.0, "B-": 2.7,
    "C+": 2.3, "C": 2.0, "C-": 1.7,
    "D+": 1.3, "D": 1.0, "D-": 0.7,
    "F": 0.0,
}

# 3.1 Create a new column called "gpa_points" using .map() and the
#     dictionary above.
# Hint: df["new_column_name"] = df["old_column"].map(some_dictionary)

df["gpa_points"] = df["grade"].map(points)
print(df["gpa_points"])

# 3.2 Check for missing values: print how many values in "gpa_points"
#     are missing. The answer should be 0.
# Hint: df["gpa_points"].isna().sum()

print(df["gpa_points"].isna().sum())


# 3.3 Check it by eye: print the "grade" and "gpa_points" columns side by
#     side for the first 10 rows. Does each letter match the right number?
# Hint: double brackets to pick two columns, then .head(10)

print(grade)
print(df[["grade", "gpa_points"]].head(10))



# ======================================================================
# Part 4: Summarize
# ======================================================================

# 4.1 Print the overall average of "gpa_points".
# Hint: .mean()

print(df["gpa_points"].mean())

# 4.2 Print the average "gpa_points" for each course,
#     sorted from highest to lowest.
#     Save it in a variable called course_avg so you can use it in 4.3.
#     Predict first: which course will be highest?
# Hint: df.groupby("course")["gpa_points"].mean()
#       then add .sort_values(ascending=False)

course_avg = df.groupby("course")["gpa_points"].mean()
course_avg = course_avg.sort_values(ascending=False)
print(course_avg)

# print(df.groupby("course")["gpa_points"].mean())


# 4.3 Print which course has the highest average and which has the lowest.
# Hint: course_avg.idxmax() and course_avg.idxmin()

print(course_avg.idxmax())
print(course_avg.idxmin())

# 4.4 Create a column called "passed" that is True when "gpa_points"
#     is at least 2.0 (a C or better).
#     Then print the percentage of students who passed overall.
# Hint: df["passed"] = df["gpa_points"] >= 2.0
#       then take the .mean() of that column and multiply by 100

df["passed"] = df["gpa_points"] >= 2.0
result = df["passed"].mean() * 100
print(result)

# 4.5 Explore: print the pass rate for each course (use groupby on the
#     "passed" column with .mean()).
#     Which course has the lowest pass rate? Is it the same course that
#     has the lowest average from 4.3? Why might they differ?
#     Write your thoughts:
#
# My thoughts: The course that has the lowest pass rate is CS245. It is the same course that has the lowest average from 4.3. It might differ because the functions that we used differ. 

result = df.groupby("course")["passed"].mean()
print(result)

# ======================================================================
# Part 5: Reflect
# Answer in comments (a sentence or two each).
# ======================================================================

# 5.1 Why did we need to convert the letter grades to numbers before
#     taking an average?
#
# Your answer: We need to convert the letter grades to numbers before taking an average because we can calculate the average by only using numbers, meaning that we cannot do .mean() on letters. 


# 5.2 Pick one result from Part 4. Write one sentence about what it shows,
#     and one sentence about something this data cannot tell you.
#
# What it shows: I picked lesson 3 from Part 4. It shows the biggest scores and smallest scores of every CS course. 
#
# What it cannot tell us: It cannot tell us how many people took this course. 


# 5.3 What is one new question you'd like to ask this dataset?
#     Which pandas tool from today might help you answer it?
#
# My question: How many total CS courses in general? The pandas tool from today that might help me answer it is .count(). 
