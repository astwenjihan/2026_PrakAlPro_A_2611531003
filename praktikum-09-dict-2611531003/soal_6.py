schedule = {
    "Monday": ["Algorithms", "Calculus"],
    "Tuesday": ["English"],
    "Wednesday": ["Algorithms", "Physics", "Discrete Math"],
    "Thursday": ["Physics", "Calculus"],
    "Friday": ["Discrete Math"],
}

busiest_day = ""
most_courses = 0

for day, courses in schedule.items():
    if len(courses) > most_courses:
        most_courses = len(courses)
        busiest_day = day

print("Busiest Day:", busiest_day, "(" + str(most_courses) + ")")

course = input('Mata Kuliah: ')
count = 0

for day, courses in schedule.items():
    if course in courses:
        count += 1

print(course + ':', count, 'days')