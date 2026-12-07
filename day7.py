from fractions import Fraction


def find_x(rules):
    equations = []
    names = set()

    for line in rules:
        parts = line.split()

        if len(parts) == 4 and parts[2] == "at":
            x, y = map(int, parts[3].split(","))
            coefficients = {parts[0]: Fraction(1)}
            result = (Fraction(x), Fraction(y))
        elif len(parts) == 5 and parts[3] == "from":
            x, y = map(int, parts[2].split(","))
            coefficients = {
                parts[0]: Fraction(1),
                parts[4]: Fraction(-1),
            }
            result = (Fraction(x), Fraction(y))
        elif len(parts) == 6 and parts[2] == "between":
            coefficients = {
                parts[0]: Fraction(2),
                parts[3]: Fraction(-1),
                parts[5]: Fraction(-1),
            }
            result = (Fraction(0), Fraction(0))
        else:
            raise ValueError(f"Unrecognized input line: {line!r}")

        names.update(coefficients)
        equations.append((coefficients, result))

    if "X" not in names:
        raise ValueError("The input does not contain a point named X.")

    name_by_index = sorted(names)
    index_by_name = {name: index for index, name in enumerate(name_by_index)}
    pivots = {}

    for coefficients, result in equations:
        coefficients = {
            index_by_name[name]: value
            for name, value in coefficients.items()
        }

        while coefficients:
            pivot = min(coefficients)
            factor = coefficients[pivot]

            if pivot not in pivots:
                coefficients = {
                    column: value / factor
                    for column, value in coefficients.items()
                }
                pivots[pivot] = (
                    coefficients,
                    (result[0] / factor, result[1] / factor),
                )
                break

            pivot_coefficients, pivot_result = pivots[pivot]
            for column, value in pivot_coefficients.items():
                updated = coefficients.get(column, Fraction(0)) - factor * value
                if updated:
                    coefficients[column] = updated
                else:
                    coefficients.pop(column, None)

            result = (
                result[0] - factor * pivot_result[0],
                result[1] - factor * pivot_result[1],
            )

        if not coefficients and result != (0, 0):
            raise ValueError("The input contains inconsistent coordinate constraints.")

    free_columns = set(range(len(name_by_index))) - set(pivots)
    expressions = {
        column: ({column: Fraction(1)}, (Fraction(0), Fraction(0)))
        for column in free_columns
    }

    for pivot in sorted(pivots, reverse=True):
        coefficients, result = pivots[pivot]
        dependencies = {}
        value = result

        for column, factor in coefficients.items():
            if column == pivot:
                continue

            free_dependencies, column_value = expressions[column]
            value = (
                value[0] - factor * column_value[0],
                value[1] - factor * column_value[1],
            )

            for free_column, free_factor in free_dependencies.items():
                updated = dependencies.get(free_column, Fraction(0)) - factor * free_factor
                if updated:
                    dependencies[free_column] = updated
                else:
                    dependencies.pop(free_column, None)

        expressions[pivot] = (dependencies, value)

    dependencies, coordinates = expressions[index_by_name["X"]]
    if dependencies:
        raise ValueError("The input does not determine a unique coordinate for X.")

    return coordinates


with open("day7.txt", "r", encoding="UTF-8") as f:
    rules = f.read().splitlines()

x, y = find_x(rules)
print(f"X: {x}, {y}")
