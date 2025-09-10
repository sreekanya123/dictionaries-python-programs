marks = {"Math": 90, "Science": 80, "English": 95}
high_marks = {k:v for k,v in marks.items() if v > 85}
print(high_marks)
