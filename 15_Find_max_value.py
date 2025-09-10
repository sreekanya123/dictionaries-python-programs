marks = {"Math": 90, "Science": 80, "English": 95}
print(max(marks, key=marks.get))  # Subject with highest marks
