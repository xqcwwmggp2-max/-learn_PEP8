def check_values(a, b):
    if a is True and b is False:
        return True
    elif a is None or b is None:
        return None
    else:
        if a != b:
            return a < b
        elif a == b:
            return a == b
        elif a > b:
            return a > b

flag = True
while flag is True:
    flag = False