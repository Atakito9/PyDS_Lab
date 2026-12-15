"""cleaning.py – Lab 5: find and handle bad data.

WHAT GOES HERE
    Rules that decide whether a row is valid, exceptions for invalid data,
    a generator that yields only the good rows and a report of what was
    removed and why. Never change the raw file – clean in code.

EXAMPLE (reference project – basketball shots)
    validate(row)                      raises DataError("missing coordinates")
    clean = list(valid_rows(rows, report))
    report -> {"missing value": 0, "half-court heave": 517}
"""

# Your code from Lab 5 goes below.

import functools
import time


REQUIRED = [
    'X', 'Y', 'id', 'initialdate', 'finaldate', 'area_ha',
    'iso2', 'iso3', 'country', 'admlvl1', 'admlvl2', 'admlvl3', 'admlvl5',
    'map_source',
]
NON_NEGATIVE = [
    'id', 'area_ha',
    'broadleaved_forest_percent', 'coniferous_forest_percent',
    'mixed_forest_percent', 'sclerophillous_vegetation_percent',
    'transitional_vegetation_percent', 'other_natural_percent',
    'agriculture_percent', 'artificial_percent', 'other_percent',
    'natura2k_percent',
]
PERCENT_COLUMNS = [
    'broadleaved_forest_percent', 'coniferous_forest_percent',
    'mixed_forest_percent', 'sclerophillous_vegetation_percent',
    'transitional_vegetation_percent', 'other_natural_percent',
    'agriculture_percent', 'artificial_percent', 'other_percent',
    'natura2k_percent',
]
COORD_RANGES = {'X': (-180.0, 180.0), 'Y': (-90.0, 90.0)}
COUNTRY_NORMALIZATION = {'Spain': 'España', 'Italy': 'Italia', 'Greece': 'Ελλάδα'}


def check_row(row, required, non_negative, percent_columns=PERCENT_COLUMNS, coord_ranges=COORD_RANGES):
    """Validate one data row, raising ValueError with a descriptive reason on failure."""
    for column in required:
        if row[column] is None:
            raise ValueError(f"{column} is missing")
    for column in non_negative:
        value = row[column]
        if value is not None and value < 0:
            raise ValueError(f"{column} is negative")
    for column in percent_columns or ():
        if column in row:
            value = row[column]
            if value is not None and value > 100:
                raise ValueError(f"{column} is above 100")
    for column, (low, high) in (coord_ranges or {}).items():
        if column in row:
            value = row[column]
            if value is not None and not (low <= value <= high):
                raise ValueError(f"{column} is out of range")


def valid_rows(
    rows,
    report,
    required,
    non_negative,
    percent_columns=PERCENT_COLUMNS,
    coord_ranges=COORD_RANGES,
    country_map=COUNTRY_NORMALIZATION,
):
    """Yield validated (and country-normalized) copies of rows while recording rejection counts."""
    for row in rows:
        try:
            check_row(
                row,
                required,
                non_negative,
                percent_columns=percent_columns,
                coord_ranges=coord_ranges,
            )
        except ValueError as e:
            message = str(e)
            report[message] = report.get(message, 0) + 1
            continue
        clean_row = dict(row)
        if country_map and 'country' in clean_row and clean_row['country'] in country_map:
            clean_row['country'] = country_map[clean_row['country']]
        yield clean_row


def timed(func):
    """Decorator that prints the elapsed execution time of a function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.4f} s")
        return result

    return wrapper


@timed
def clean(
    rows,
    required=REQUIRED,
    non_negative=NON_NEGATIVE,
    percent_columns=PERCENT_COLUMNS,
    coord_ranges=COORD_RANGES,
    country_map=COUNTRY_NORMALIZATION,
):
    """Clean rows according to validation rules and return (kept_rows, report)."""
    report = {}
    kept = list(
        valid_rows(
            rows,
            report,
            required,
            non_negative,
            percent_columns=percent_columns,
            coord_ranges=coord_ranges,
            country_map=country_map,
        )
    )
    return kept, report