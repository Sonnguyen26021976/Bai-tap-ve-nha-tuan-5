def quadratic_roots_count(a, b, c):
    if a == 0:
        if b != 0:
            return 1
        if c != 0:
            return 0
        return -1
    delta = b * b - 4 * a * c
    if delta > 0:
        return 2
    if delta == 0:
        return 1
    return 0
