def  detect_number_type(s):
    try:
        n = int(s)
        return "int"
    except ValueError:
        pass
    try:
        n = float(s)
        return "float"
    except ValueError:
        return "Neither"

