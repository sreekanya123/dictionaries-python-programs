marks = {"Math": 90, "Science": 80, "English": 95}
for key in sorted(marks, key=marks.get):
    print(key, marks[key])
