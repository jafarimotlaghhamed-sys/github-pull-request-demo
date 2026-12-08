def average(grades):
    if not grades:
        raise ValueError("Grades list cannot be empty")
    return sum(grades) / len(grades)


grades = [18, 15, 20, 17]
print(average(grades))