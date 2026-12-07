import math
import sys

import build_data


FIELDS = {
    "Education.Bachelor's Degree or Higher":
        ("education", "Bachelor's Degree or Higher"),
    "Education.High School or Higher":
        ("education", "High School or Higher"),
    "Ethnicities.American Indian and Alaska Native Alone":
        ("ethnicities", "American Indian and Alaska Native Alone"),
    "Ethnicities.Asian Alone":
        ("ethnicities", "Asian Alone"),
    "Ethnicities.Black Alone":
        ("ethnicities", "Black Alone"),
    "Ethnicities.Hispanic or Latino":
        ("ethnicities", "Hispanic or Latino"),
    "Ethnicities.Native Hawaiian and Other Pacific Islander Alone":
        ("ethnicities", "Native Hawaiian and Other Pacific Islander Alone"),
    "Ethnicities.Two or More Races":
        ("ethnicities", "Two or More Races"),
    "Ethnicities.White Alone":
        ("ethnicities", "White Alone"),
    "Ethnicities.White Alone, not Hispanic or Latino":
        ("ethnicities", "White Alone, not Hispanic or Latino"),
    "Income.Persons Below Poverty Level":
        ("income", "Persons Below Poverty Level"),
}


def get_field_value(county, field):
    """Return the percentage value for one supported field."""
    if field not in FIELDS:
        raise ValueError("unsupported field: " + field)

    attribute, key = FIELDS[field]
    return getattr(county, attribute)[key]


def parse_operation(line):
    """Parse one nonblank operation line into (operation, arguments)."""
    line = line.strip()
    if not line:
        return None

    pieces = [piece.strip() for piece in line.split(":")]
    operation = pieces[0]
    expected_counts = {
        "display": 1,
        "filter-state": 2,
        "filter-gt": 3,
        "filter-lt": 3,
        "population-total": 1,
        "population": 2,
        "percent": 2,
    }

    if operation not in expected_counts:
        raise ValueError("unknown operation: " + operation)

    if len(pieces) != expected_counts[operation]:
        raise ValueError("incorrect number of arguments for " + operation)

    if operation == "filter-state":
        if not pieces[1]:
            raise ValueError("missing state abbreviation")
        return operation, pieces[1]

    if operation in ("filter-gt", "filter-lt"):
        field = pieces[1]
        if field not in FIELDS:
            raise ValueError("unsupported field: " + field)
        try:
            number = float(pieces[2])
        except ValueError:
            raise ValueError("invalid numeric argument")
        if not math.isfinite(number):
            raise ValueError("invalid numeric argument")
        return operation, field, number

    if operation in ("population", "percent"):
        field = pieces[1]
        if field not in FIELDS:
            raise ValueError("unsupported field: " + field)
        return operation, field

    return (operation,)


def display_counties(counties):
    for county in counties:
        print(f"{county.county}, {county.state}")
        print("  Education:", county.education)
        print("  Ethnicities:", county.ethnicities)
        print("  Income:", county.income)
        print("  Population:", county.population)


def process_operations(counties, lines):
    """Process operations and return the final current county list."""
    current = list(counties)
    print(f"Initial entries: {len(current)}")

    for line_number, line in enumerate(lines, start=1):
        try:
            parsed = parse_operation(line)
            if parsed is None:
                continue

            operation = parsed[0]

            if operation == "display":
                display_counties(current)

            elif operation == "filter-state":
                state = parsed[1]
                current = [county for county in current
                           if county.state == state]
                print(f"Filter: state == {state} ({len(current)} entries)")

            elif operation in ("filter-gt", "filter-lt"):
                field, threshold = parsed[1], parsed[2]
                if operation == "filter-gt":
                    current = [county for county in current
                               if get_field_value(county, field) > threshold]
                    comparison = "gt"
                else:
                    current = [county for county in current
                               if get_field_value(county, field) < threshold]
                    comparison = "lt"

                print(f"Filter: {field} {comparison} {threshold:g} "
                      f"({len(current)} entries)")

            elif operation == "population-total":
                total = sum(county.population["2014 Population"]
                            for county in current)
                print(f"2014 population: {total:g}")

            elif operation == "population":
                field = parsed[1]
                estimate = sum(
                    county.population["2014 Population"]
                    * get_field_value(county, field) / 100
                    for county in current
                )
                print(f"2014 {field} population: {estimate:g}")

            elif operation == "percent":
                field = parsed[1]
                total_population = sum(
                    county.population["2014 Population"]
                    for county in current
                )
                if total_population == 0:
                    print("Error: cannot calculate a percentage with zero population")
                    continue

                estimate = sum(
                    county.population["2014 Population"]
                    * get_field_value(county, field) / 100
                    for county in current
                )
                print(f"2014 {field} percentage: "
                      f"{estimate / total_population * 100:g}")

        except ValueError as error:
            print(f"Error on line {line_number}: {error}")

    return current


def main():
    if len(sys.argv) != 2:
        print("Error: provide exactly one operations-file path.")
        return

    try:
        with open(sys.argv[1], encoding="utf-8") as operations_file:
            process_operations(build_data.get_data(), operations_file)
    except OSError:
        print(f"Error: could not open '{sys.argv[1]}'.")


if __name__ == "__main__":
    main()