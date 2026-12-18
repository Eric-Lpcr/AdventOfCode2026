from itertools import cycle, islice, chain

CODES = 'roygbv'
UNDETERMINED = '?'

def check_program(program, barcode):
    return all(instruction == code or code == UNDETERMINED for instruction, code in zip(cycle(program), barcode))


def flatten(list_of_lists):
    "Flatten one level of nesting."
    return chain.from_iterable(list_of_lists)


def compute_minimal_program(barcode):
    for program_length in range(1, len(barcode)):
        program = ''
        for position in range(program_length):
            instructions = set(islice(barcode, position, None, program_length))
            instructions.discard(UNDETERMINED)  # not expected in program, instruction must be determined
            if len(instructions) == 0:  # there was only the undertermined code and it was removed
                instructions.add(CODES[0])  # any code will match in this case, let's take the first
            if len(instructions) == 1:
                program += instructions.pop()
            else:
                break

        if len(program) == program_length:  # Got a matching program!
            return program

    return barcode


def solve_problem(filename, expected1=None, expected2=None):
    print(f'--------- {filename}')

    with open(filename) as f:
        barcodes = [line.strip() for line in f.readlines()]

    if expected1 is not None:
        result1 = sum(len(compute_minimal_program(barcode)) for barcode in barcodes)
        print(f"Part 1: sum of instructions lengths is {result1}")
        assert result1 == expected1

    if expected2 is not None:
        result2 = len(compute_minimal_program(''.join(barcodes)))
        print(f"Part 2: instructions length is {result2}")
        assert result2 == expected2


def main():
    solve_problem('test.txt', 16, None)
    solve_problem('test2.txt', None, 16)
    solve_problem('input.txt', 7904, 1613)


if __name__ == '__main__':
    main()
