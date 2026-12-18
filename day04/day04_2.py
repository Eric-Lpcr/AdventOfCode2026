from itertools import islice

CODES = 'roygbv'
UNDETERMINED = '?'


def compute_minimal_program(barcode):
    for program_length in range(1, len(barcode)):
        program = ''
        mismatch = False
        for position in range(program_length):
            codes = (code for code in islice(barcode, position, None, program_length) if code != UNDETERMINED)
            instruction = next(codes, CODES[0])  # first determined code, if none choose one arbitrarily
            if all(code == instruction for code in codes):  # same code at the position in all subsequences
                program += instruction
            else:
                mismatch = True
                break
        if not mismatch:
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
