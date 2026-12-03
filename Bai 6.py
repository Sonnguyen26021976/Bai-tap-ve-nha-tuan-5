def is_one_product_of_others(a, b, c):
    if a == b*c or b == a*c or c == b*a:
        return True
    else :
        return False
