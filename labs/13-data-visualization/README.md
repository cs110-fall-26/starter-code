# Lab 13: Data Visualization

In this lab, you will explore data visualization using a library called matplotlib. We will visualize the data from the classes.csv file from a previous in-class. We will graph the course averages and the number of students per class.

## Technology

- matplotlib

## Setup

- In your terminal, type in `pip3 install matplotlib`. On Windows, use `pip install matplotlib`.

## What is it?

Matplotlib is a library that provides different functions to visualize data. These functions take in x and y values, along with different parameters to customize the appearance of the graphs. Matplotlib is commonly used with another library called Pandas when used for Data Analysis and Visualizing the analyzed data. However, in this lab, we will focus on the visualization portion.

## Provided code

The code provided will read the `classes.csv` file, parse the courses, convert the grades, calculate course averages, and sort the course dictionaries. This data will then be graphed by you. The values have already been prepared at the bottom.

If you run this code, you will see that the bar graph for the course average grades has already been done.

## Task

### Get Course Sizes

For the first part, you will implement the `get_course_sizes` function. This function takes in the courses and should return a dictionary with the key being the course name and the value being the size of the course. This can simply be computed using the length of the values in that given course.

Start by iterating through the courses dictionary. The key of this dictionary is the name of the course. The value is a dictionary containing each student and their grade. For each name, set the key for the `course_sizes` dictionary as the name of the course. Set the corresponding value to the length of the inner dictionary from the courses dictionary divided by 40. This will ensure the line plot that we will use from this course_sizes dictionary won't be skewed too far from the bar plot.

Return the course_sizes dictionary at the end.

### Main

Now, bring your attention down to the main function. We will create a line plot on top of the bar plot. In order to do this, we need to get our x and y values.

After the `ax.bar(x, y)` line in the `main()`, create the `plot_x` variable. This should be set to the `list(sorted_averages.keys())`. Next, do the `plot_y` variable. This should be set to the `list(sorted_averages.values())`. After these, set the plot to use these plot values. Do this with `ax.plot(plot_x, plot_y, color="gold")`. You can use a different color, and I invite you to change the color to a different color so it's easy to see. You can check them [here](https://matplotlib.org/stable/gallery/color/named_colors.html).

Now, try running `python3 index.py` and see if both plots appear in the same plot.

