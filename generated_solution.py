def sum_even_squares(values):
    total = 0
    for value in values:
        if value % 2 == 0:
            total += value * value
    return total