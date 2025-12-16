def basic_profile(rows: list[dict[str, str]]) -> dict:
    cols = get_columns(rows)
    report = {
        "summary": {
            "rows": len(rows),
            "columns": len(cols),
            "column_names": cols,
        },
        "columns": {},
    }

    for col in cols:
        values = column_values(rows, col)
        typ = infer_type(values)

        if typ == "number":
            stats = numeric_stats(values)
        else:
            stats = text_stats(values)

        report["columns"][col] = {"type": typ, **stats}

    return report

def get_columns(rows: list[dict[str, str]]) -> list[str]:
    if not rows:
        return []
    return list(rows[0].keys())

"""Compute row count, column names, and missing values per column."""
MISSING = {"", "na", "n/a", "null", "none", "nan"}
def is_missing(value: str | None) -> bool: # """True for empty / null-ish CSV values."""
    if value is None:
        return True
    cleaned = value.strip().casefold()
    return cleaned in MISSING

def try_float(value: str) -> float | None: # """Return float(value) or None if it fails.""" 
    try:
        return float(value)
    except ValueError:
        return None

def infer_type(values: list[str]) -> str: #
    usable = [v for v in values if not is_missing(v)]
    if not usable:
        return "text"
    for v in usable:
        if try_float(v) is None:
            return "text"
    return "number"

# on this functions we get the values of selected name columns that put in the functions
def column_values(rows: list[dict[str, str]], col: str) -> list[str]: 
    listx = []
    for row in rows:
        x = row.get(col, "")
        listx.append(x)
    return listx

#Compute stats for numeric column values (strings).
def numeric_stats(values: list[str]) -> dict:
    usable = [v for v in values if not is_missing(v)]
    missing = len(values) - len(usable)
    nums: list[float] = []
    for v in usable:
        x = try_float(v)
        if x is None:
            raise ValueError(f"Non-numeric value found: {v!r}")
        nums.append(x)

    count = len(nums)
    unique = len(set(nums))
    return {
        "count": count,
        "missing": missing,
        "unique": unique,
        "min": min(nums) if nums else None,
        "max": max(nums) if nums else None,
        "mean": (sum(nums) / count) if count else None,
    }

#Here we will compute the text stats
def text_stats(values: list[str], top_k: int = 5) -> dict:
    usable = [v for v in values if not is_missing(v)]
    missing = len(values) - len(usable)

    counts: dict[str, int] = {}
    for v in usable:
        counts[v] = counts.get(v, 0) + 1
    top = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:top_k]
    top_items = [{"value": v, "count": c} for v, c in top]

    return{
        "count": len(usable),
        "missing": missing,
        "unique": len(counts),
        "top": top_items,
    }

