from calc_operations import rounding, ceiling, floor, absolute_value, root, factorial, modulus, exponentiation, division, subtraction, addition, multiplication


MENU_WITH_OPERATIONS = """
    Choose 1 if you want to do addition
    Choose 2 if you want to do subtraction
    Choose 3 if you want to do multiplication
    Choose 4 if you want to do division
    Choose 5 if you want to do modulus
    Choose 6 if you want to do exponentiation
    Choose 7 if you want to do nth root    
    Choose 8 if you want to do rounding
    Choose 9 if you want to do absolute value
    Choose 10 if you want to do floor
    Choose 11 if you want to do ceiling
    Choose 12 if you want to do factorial"""

def get_number():
    a = input('Input number: ')
    return a

def is_valid_number(number_to_check, check_is_int=False):
    try:
        float(number_to_check)
        if check_is_int:
            int(number_to_check)
        return True
    except ValueError:
        return False

def is_restart_correct(x):
    if x.casefold() in ('y', 'n'):
        return True
    else:
        return False

def get_operation():
    operating = input('Input here: ')
    return operating

def is_valid_operation(operation_to_check):
    try:
        operation_inted = int(operation_to_check)
    except ValueError:
        return False
    if int(operation_to_check) != operation_inted:
        return False
    if 1 <= operation_inted <= 12:
        return True
    else:
        return False


restart = 'y'

while restart == 'y':
    print('Lets start with choosing operation:')
    print(MENU_WITH_OPERATIONS)

    operation = get_operation()
    z = is_valid_operation(operation)
    while not z :
        print('Input correct value')
        operation = get_operation()
        z = is_valid_operation(operation)
    operation = int(operation)

    if operation == 12:
        print(
            'program needs only int type number. Input int type value')
        first_number = get_number()
        second_number = 0
        is_correct = is_valid_number(first_number, True)
        while not is_correct:
            first_number = get_number()
            is_correct = is_valid_number(first_number, True)

    if operation == 8:
        print(
            'program needs only int type number. Input int type value')
        first_number = get_number()
        is_correct = is_valid_number(first_number, True)
        while not is_correct:
            first_number = get_number()
            is_correct = is_valid_number(first_number, True)
        second_number = get_number()
        is_correct = is_valid_number(second_number)
        while not is_correct:
            second_number = get_number()
            is_correct = is_valid_number(second_number)

    if 9 <= operation <= 11:
        first_number = get_number()
        second_number = 0
        is_correct = is_valid_number(first_number)
        while not is_correct:
            first_number = get_number()
            is_correct = is_valid_number(first_number)

    if operation <= 7:
        first_number = get_number()
        is_correct = is_valid_number(first_number)
        while not is_correct:
            first_number = get_number()
            is_correct = is_valid_number(first_number)
        second_number = get_number()
        is_correct = is_valid_number(second_number)
        while not is_correct:
            second_number = get_number()
            is_correct = is_valid_number(second_number)

    DICT_WITH_OPERATIONS = {
        1: addition,
        2: subtraction,
        3: multiplication,
        4: division,
        5: modulus,
        6: exponentiation,
        7: root,
        8: rounding,
        9: absolute_value,
        10: floor,
        11: ceiling,
        12: factorial,
    }

    result = DICT_WITH_OPERATIONS[operation](first_number, second_number)
    print(f"The result:\n{result}")

    restart = input('Do u want to reuse the code? Input y/n to continue:\n')
    check_restart = is_restart_correct(restart)
    while not check_restart:
        restart = input('Do u want to reuse the code? Input y/n to continue:\n')
    if restart.casefold() == 'n':
        exit()

