from fractions import Fraction
from itertools import combinations, permutations, product


def scalar(real=0, omega=0):
    return Fraction(real), Fraction(omega)


ZERO, ONE = scalar(), scalar(1)
POWERS = (ONE, scalar(0, 1), scalar(-1, -1))
INDICES = range(3)
LABELS = tuple(product(INDICES, repeat=2))


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def multiply(left, right):
    cross = left[1] * right[1]
    return left[0] * right[0] - cross, left[0] * right[1] + left[1] * right[0] - cross


def conjugate(value):
    return value[0] - value[1], -value[1]


def matrix(entry):
    return tuple(tuple(entry(row, column) for column in INDICES) for row in INDICES)


def matrix_sum(matrices):
    matrices = tuple(matrices)
    return matrix(lambda row, col: sum_exact(item[row][col] for item in matrices))


def sum_exact(values):
    total = ZERO
    for value in values:
        total = add(total, value)
    return total


def matrix_product(left, right):
    return matrix(lambda row, col: sum_exact(multiply(left[row][idx], right[idx][col]) for idx in INDICES))


def scale(value, array):
    return matrix(lambda row, col: multiply(value, array[row][col]))


def dagger(array):
    return matrix(lambda row, col: conjugate(array[col][row]))


def trace(array):
    return sum_exact(array[idx][idx] for idx in INDICES)


def displacement(shift, phase):
    return matrix(lambda row, col: POWERS[(2 * shift * phase + phase * col) % 3]
                  if row == (col + shift) % 3 else ZERO)


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def principal_minor(array, indices):
    terms = []
    for permuted in permutations(indices):
        inversions = sum(first > second for first, second in combinations(permuted, 2))
        term = scalar((-1) ** inversions)
        for row, column in zip(indices, permuted):
            term = multiply(term, array[row][column])
        terms.append(term)
    rational, omega = sum_exact(terms)
    require(omega == 0, 'Hermitian principal minor is rational')
    return rational


def qutrit_support_counts(points):
    minors = [indices for size in range(1, 4) for indices in combinations(INDICES, size)]
    counts = []
    for size in range(1, 10):
        count = 0
        for support in combinations(LABELS, size):
            candidate = matrix_sum(points[label] for label in support)
            count += all(principal_minor(candidate, indices) >= 0 for indices in minors)
        counts.append(count)
    require(counts == [0, 0, 12, 0, 54, 84, 36, 9, 1], 'qutrit support counts')
    return counts


def main():
    identity = matrix(lambda row, col: scalar(row == col))
    parity = matrix(lambda row, col: scalar(row == -col % 3))
    operators = {label: displacement(*label) for label in LABELS}
    origin = scale(scalar(Fraction(1, 9)), matrix_sum(operators.values()))
    require(origin == scale(scalar(Fraction(1, 3)), parity), 'origin phase-point operator')
    strange = (0, 1, -1)
    quarter = Fraction(1, 4)
    eighth = Fraction(1, 8)
    rho = matrix_sum((scale(scalar(quarter), identity),
                      matrix(lambda row, col: scalar(eighth * strange[row] * strange[col]))))
    require(rho == matrix_sum((scale(scalar(3 * eighth), identity), scale(scalar(-eighth), parity))), 'state')
    require(rho == dagger(rho) and trace(rho) == ONE, 'Hermiticity and trace')
    purity = scalar(Fraction(3, 8))
    require(trace(matrix_product(rho, rho)) == purity, 'purity')
    law, points = {}, {}
    for label, operator in operators.items():
        point = matrix_product(matrix_product(operator, origin), dagger(operator))
        require(point == dagger(point) and trace(point) == scalar(Fraction(1, 3)), 'phase-point trace')
        points[label] = scale(scalar(3), point)
        law[label] = trace(matrix_product(rho, dagger(point)))
        require(law[label] == (ZERO if label == (0, 0) else scalar(eighth)), f'coordinate {label}')
    support = sum(value != ZERO for value in law.values())
    require(sum_exact(law.values()) == ONE and support == 8 and support % 3 != 0, 'support')
    require(Fraction(3, 1) / purity[0] == support, 'exact entropy comparison')
    print('Gross-Wigner coordinates (rows a, columns b):')
    for shift in INDICES:
        print(' '.join(str(law[shift, phase][0]) for phase in INDICES))
    print('Trace: 1; purity: 3/8; support: 8.')
    print('Uniform on the support; H(Q) = ln(8) = ln(3/(3/8)).')
    for first, second in product(LABELS, repeat=2):
        require(trace(matrix_product(points[first], points[second])) == scalar(3 * (first == second)),
                'phase-point orthogonality')
    counts = qutrit_support_counts(points)
    print('Support sizes:        ' + ' '.join(f'{size:2}' for size in range(1, 10)))
    print('Feasible qutrit sets: ' + ' '.join(f'{count:2}' for count in counts))


if __name__ == '__main__':
    main()
