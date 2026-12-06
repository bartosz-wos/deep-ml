def typical_person(salaries):
    salaries.sort()
    mid = len(salaries) // 2

    if len(salaries) % 2 == 0:
        return (salaries[mid] + salaries[mid - 1]) / 2
    else:
        return salaries[mid]
