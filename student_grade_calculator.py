
def calculate_average(marks):
    return sum(marks) / len(marks)

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    elif avg >= 50:
        return "E"
    else:
        return "F"

marks = []

n = int(input("Enter number of subjects: "))

for i in range(n):
    mark = float(input(f"Enter mark {i+1}: "))
    if 0 <= mark <= 100:
        marks.append(mark)
    else:
        print("Invalid mark")
        exit()

if n > 0:
    avg = calculate_average(marks)
    print("Average:", round(avg, 2))
    print("Grade:", calculate_grade(avg))
else:
    print("Number of subjects must be positive")
