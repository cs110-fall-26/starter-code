import matplotlib.pyplot as plt
from csv import reader

def read_file(filename):
    contents = []
    with open(filename, 'r') as f:
        for line in reader(f, delimiter=","):
            contents.append(line)
    return contents

def get_courses(contents):
    courses = {}
    for line in contents[1:]:
        id, first_name, last_name, course, grade = line
        if course not in courses:
            courses[course] = {}
        courses[course][f"{first_name} {last_name}"] = grade
    return courses

def convert_grade(grade):    
    if grade == "A":
        return 4.0
    elif grade == "A-":
        return 3.7
    elif grade == "B+":
        return 3.3
    elif grade == "B":
        return 3.0
    elif grade == "B-":
        return 2.7
    elif grade == "C+":
        return 2.3
    elif grade == "C":
        return 2.0
    elif grade == "C-":
        return 1.7
    elif grade == "D+":
        return 1.3 
    elif grade == "D":
        return 1.0
    elif grade == "D-":
        return 0.7
    else:
        return 0.0


def get_course_average(course):
    total = 0.0
    for student_name, grade in course.items():
        total += convert_grade(grade)
    return total / len(course)
    

def get_course_averages(courses):
    course_averages = {}
    for course in courses:
        course_averages[course] = get_course_average(courses[course])
    return course_averages

def sort_data(data):
    sorted_keys = list(data.keys())
    sorted_keys.sort()
    sorted_averages = {}
    for sorted_key in sorted_keys:
        sorted_averages[sorted_key] = data[sorted_key]
    return sorted_averages

def sort_course_averages(course_averages):
    return sort_data(course_averages)

def get_course_sizes(courses):
    course_sizes = {}
    # TODO Iterate through the courses, set the key of the course_sizes to the course_name and set the value to the length of each corresponding value
    return course_sizes

def main():
    classes = read_file("classes.csv")
    courses = get_courses(classes)
    course_averages = get_course_averages(courses)
    sorted_averages = sort_course_averages(course_averages)
    course_sizes = get_course_sizes(courses)
    sorted_sizes = sort_data(course_sizes)

    fig, ax = plt.subplots() 
    x = list(sorted_averages.keys())
    y = list(sorted_averages.values())

    ax.bar(x, y)

    # TODO set plot_x to the list of the keys from the sorted_sizes
    # TODO set plot_y to the list of the values from the sorted_sizes

    # TODO call ax.plot(plot_x, plot_y, color="color of your choice")
    # TODO Experiment with different colors

    plt.xlabel("Course names")
    plt.ylabel("Course average")
    plt.show()

if __name__ == "__main__":
    main()
