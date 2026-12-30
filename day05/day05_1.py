import re
from itertools import count


def op_append(number, _=None):
    return lambda x: x * 10 + number


def op_mul(_, number):
    return lambda x: x * number


def op_div(_, number):
    return lambda x: x // number


def op_replace(number, with_number):
    return lambda x: int(str(x).replace(str(number), str(with_number)))


def op_oct(*_):
    return lambda x: int(format(x, 'o'))


def op_bksp(*_):
    return lambda x: x // 10


BUTTONS = {
    None: op_append,
    '*': op_mul,
    '/': op_div,
    '->': op_replace,
    'oct': op_oct,
    'bksp': op_bksp,
}


def decode_input(input_data):
    buttons = []
    for b in input_data.split():
        match = re.fullmatch(r'\[(\d?)(\* | / | -> | oct | bksp)?(\d?)]', b, re.X)
        if match is not None:
            number1, op, number2 = match.groups()
            buttons.append(BUTTONS[op](int(number1 or 0), int(number2 or 0)))
    return buttons


def compute_results(buttons, turns=None, start_value=0):
    results = {start_value}
    if turns is not None:
        turns = range(turns)
    else:
        turns = count()

    for _ in turns:
        new_results = set()
        for value in results:
            for button in buttons:
                result = button(value)
                if result not in results:
                    new_results.add(result)
        if not new_results:
            break
        results.update(new_results)
    return results


def limit_digits(op, max_digits):
    max_value = 10 ** max_digits

    def new_op(x):
        result = op(x)
        return result if result < max_value else x

    return new_op


def solve_problem(input_data, expected1=None, expected2=None):
    print(f'--------- {input_data}')

    buttons = decode_input(input_data)

    if expected1 is not None:
        result1 = sum(compute_results(buttons, turns=3))
        print(f"Part 1: sum of possible results is {result1}")
        assert result1 == expected1

    if expected2 is not None:
        buttons = [limit_digits(button, 4) for button in buttons]

        result2 = sum(compute_results(buttons, turns=None))
        print(f"Part 2: sum of possible results is {result2}")
        assert result2 == expected2


def main():
    solve_problem('[9] [*9] [/2] [1->9] [oct] [bksp]', 4268, 35332647)
    solve_problem('[9] [bksp] [*9] [/2] [*5] [oct] [1->9] [0->2] [3]', 18787, 41068008)


if __name__ == '__main__':
    main()
