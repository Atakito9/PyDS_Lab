"""stats.py – Lab 3: functions that compute numbers from your data.

WHAT GOES HERE
    Small, reusable functions (one function = one job) that use loops and
    conditions: averages, percentages, filters, grouping, rankings.
    They take lists / dictionaries from loader.py and return numbers or
    new lists / dictionaries – they do not read files and do not plot.

EXAMPLE (reference project – basketball shots)
    shooting_pct(rows)              -> 0.47
    points_per_shot(rows)           -> 1.09
    group_by(rows, "BASIC_ZONE")    -> {"Restricted Area": [...], ...}
    summary_by(rows, "BASIC_ZONE")  -> ranking of zones by points per shot
"""

# Your code from Lab 3 goes below.
def mean(values, digits=2):
    """The mean of a list of numbers, rounded to `digits` decimals.
    Example: mean([1, 2, 4]) -> 2.33  ·  mean([1, 2, 4], digits=0) -> 2.0
    """
    if not values:
        return 0.0
    total = 0
    for v in values:
        total += v
    return round(total / len(values), digits)

def median(values):
    """The middle value of a list of numbers.
    Example: median([3, 1, 2]) -> 2  ·  median([4, 1, 3, 2]) -> 2.5
    """
    if not values:
        return 0.0
    s = sorted(values)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    else:
        return (s[mid - 1] + s[mid]) / 2

def count_by(rows, key):
    """How many rows have each value of the column `key`.
    Example: count_by(rows, "type1") -> {"Grass": 2, "Fire": 2, "Water": 2}
    """
    counts = {}
    for row in rows:
        val = row[key]
        if val in counts:
            counts[val] += 1
        else:
            counts[val] = 1
    return counts

def group_stat(rows, group, value, how="mean"):
    """One number per group: the mean / median / count / max of `value` in every group of `group`.
    Example: group_stat(rows, "type1", "attack") -> {"Grass": 55.5, "Fire": 58.0, "Water": 48.0}
    """
    groups = {}
    for row in rows:
        g = row[group]
        v = row[value]
        if g is not None and v is not None:
            if g not in groups:
                groups[g] = []
            groups[g].append(v)

    result = {}
    for g, values in groups.items():
        if how == "mean":
            result[g] = mean(values)
        elif how == "median":
            result[g] = median(values)
        elif how == "count":
            result[g] = len(values)
        elif how == "max":
            result[g] = max(values)
        elif how == "min":
            result[g] = min(values)
        else:
            raise ValueError(f"Unknown statistic: {how!r}")
    return result

def std(values, digits=2):
    """The standard deviation (sample): how far the values are from the mean.
    Example: std([2, 4, 4, 4, 5, 5, 7, 9]) -> 2.14
    """
    n = len(values)
    if n < 2:
        return 0.0
    m = sum(values) / n
    sq_diff_sum = sum((x - m) ** 2 for x in values)
    return round((sq_diff_sum / (n - 1)) ** 0.5, digits)


def share(values, digits=2):
    """The share of True values (0–1): e.g. the share of made shots.
    Example: share([True, False, True, True]) -> 0.75
    """
    if not values:
        return 0.0
    true_count = sum(1 for v in values if v)
    return round(true_count / len(values), digits)


def filter_rows(rows, where):
    """The rows for which where(row) is True – where is a FUNCTION (a lambda).
    Example: filter_rows(rows, lambda r: r["type1"] == "Fire") -> only the Fire rows
    """
    return [row for row in rows if where(row)]


def top(result, n=5):
    """The n biggest (key, number) pairs of a dictionary, biggest first – a ranking.
    Example: top({"a": 1, "b": 3, "c": 2}, n=2) -> [("b", 3), ("c", 2)]
    """
    return sorted(result.items(), key=lambda item: item[1], reverse=True)[:n]


def min_max(values):
    """The smallest and the biggest value as a pair.
    Example: min_max([3, 1, 2]) -> (1, 3)
    """
    if not values:
        return (None, None)
    return (min(values), max(values))


def summary_by(rows, group, value):
    """A table: for every group the number of values and their mean, the biggest mean first.
    Example: summary_by(rows, "type1", "attack") -> [{"group": "Fire", "count": 2, "mean": 58.0}, ...]
    """
    counts = group_stat(rows, group, value, how="count")
    means = group_stat(rows, group, value, how="mean")
    table = []
    for g in counts:
        table.append({"group": g, "count": counts[g], "mean": means[g]})
    return sorted(table, key=lambda r: r["mean"], reverse=True)


def top_burned_places(rows, place_col="admlvl3", area_col="area_ha", n=5):
    """Rank places by total burned area and include representative coordinates."""
    groups = {}
    for row in rows:
        place = row.get(place_col)
        area = row.get(area_col)
        if place is not None and area is not None:
            key = (place, row.get("country"))
            groups.setdefault(key, []).append(row)

    table = []
    for (place, country), grp in groups.items():
        areas = [r[area_col] for r in grp]
        iso2 = next((r.get("iso2") for r in grp if r.get("iso2") is not None), "")
        lat_vals = [r["Y"] for r in grp if r.get("Y") is not None]
        lon_vals = [r["X"] for r in grp if r.get("X") is not None]
        table.append(
            {
                "place": place,
                "country": country,
                "iso2": iso2,
                "total_area_ha": round(sum(areas), 2),
                "fire_count": len(grp),
                "mean_area_ha": mean(areas),
                "max_fire_ha": max(areas),
                "lat_y": mean(lat_vals, digits=4) if lat_vals else None,
                "lon_x": mean(lon_vals, digits=4) if lon_vals else None,
            }
        )

    table.sort(key=lambda r: r["total_area_ha"], reverse=True)
    return table[:n] if n is not None else table


def country_risk_summary(rows, country_col="country", area_col="area_ha", severe_threshold=500.0):
    """Summarize and rank countries by a 0-100 wildfire risk score."""
    groups = {}
    for row in rows:
        country = row.get(country_col)
        area = row.get(area_col)
        if country is not None and area is not None:
            groups.setdefault(country, []).append(area)

    table = []
    for country, areas in groups.items():
        severe_fires = sum(1 for a in areas if a >= severe_threshold)
        table.append(
            {
                "country": country,
                "fire_count": len(areas),
                "total_area_ha": round(sum(areas), 2),
                "mean_area_ha": mean(areas),
                "severe_fires": severe_fires,
                "severe_share_pct": round(100.0 * severe_fires / len(areas), 2),
                "max_fire_ha": max(areas),
            }
        )

    if not table:
        return []

    max_total = max(r["total_area_ha"] for r in table) or 1.0
    max_count = max(r["fire_count"] for r in table) or 1.0
    max_mean = max(r["mean_area_ha"] for r in table) or 1.0
    for row in table:
        score = (
            (row["total_area_ha"] / max_total)
            + (row["fire_count"] / max_count)
            + (row["mean_area_ha"] / max_mean)
        ) / 3.0
        row["risk_score"] = round(100.0 * score, 1)

    table.sort(key=lambda r: r["risk_score"], reverse=True)
    return table