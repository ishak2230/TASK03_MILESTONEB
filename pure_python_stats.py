import csv
import sys
import statistics
from collections import Counter, defaultdict


# ---------------------------------------------------------
# Get Dataset Filename
# ---------------------------------------------------------

filename = sys.argv[1]

print(f"Analyzing dataset: {filename}")


# ---------------------------------------------------------
# Missing Values
# ---------------------------------------------------------

MISSING_VALUES = {
    "",
    "NA",
    "N/A",
    "NULL",
    "NONE"
}


def is_missing(value):
    """
    Check whether a value should be treated as missing.
    """

    if value is None:
        return True

    return value.strip().upper() in MISSING_VALUES


# ---------------------------------------------------------
# Infer Data Type
# ---------------------------------------------------------

def infer_data_type(rows, column):
    """
    Infer whether a column is numeric or non-numeric.
    """

    found_value = False

    for row in rows:

        value = row[column]

        if is_missing(value):
            continue

        found_value = True

        try:
            float(value)

        except ValueError:
            return "Non-numeric"

    if found_value:
        return "Numeric"

    return "Non-numeric"


# ---------------------------------------------------------
# Numeric Statistics
# ---------------------------------------------------------

def compute_numeric_stats(values):
    """
    Compute descriptive statistics for numeric values.
    """

    if len(values) == 0:

        return {
            "Count": 0,
            "Mean": None,
            "Minimum": None,
            "Maximum": None,
            "Standard Deviation": None,
            "Median": None
        }

    return {
        "Count": len(values),

        "Mean":
            statistics.mean(values),

        "Minimum":
            min(values),

        "Maximum":
            max(values),

        "Standard Deviation":
            statistics.stdev(values)
            if len(values) > 1
            else 0,

        "Median":
            statistics.median(values)
    }


# ---------------------------------------------------------
# Categorical Statistics
# ---------------------------------------------------------

def compute_categorical_stats(values):
    """
    Compute descriptive statistics for non-numeric values.
    """

    if len(values) == 0:

        return {
            "Count": 0,
            "Unique Values": 0,
            "Mode": None,
            "Mode Frequency": 0,
            "Top 5 Values": []
        }

    counts = Counter(values)

    mode, frequency = counts.most_common(1)[0]

    return {
        "Count":
            len(values),

        "Unique Values":
            len(counts),

        "Mode":
            mode,

        "Mode Frequency":
            frequency,

        "Top 5 Values":
            counts.most_common(5)
    }


# ---------------------------------------------------------
# Analyze Rows
# ---------------------------------------------------------

def analyze_rows(rows, columns, data_types):
    """
    Perform descriptive statistics on any collection
    of rows.
    """

    results = {}

    for column in columns:

        # ---------------------------------------------
        # Numeric Column
        # ---------------------------------------------

        if data_types[column] == "Numeric":

            numeric_values = []

            for row in rows:

                value = row[column]

                if is_missing(value):
                    continue

                numeric_values.append(
                    float(value)
                )

            results[column] = compute_numeric_stats(
                numeric_values
            )

        # ---------------------------------------------
        # Non-Numeric Column
        # ---------------------------------------------

        else:

            categorical_values = []

            for row in rows:

                value = row[column]

                if is_missing(value):
                    continue

                categorical_values.append(
                    value.strip()
                )

            results[column] = compute_categorical_stats(
                categorical_values
            )

    return results


# ---------------------------------------------------------
# Print Analysis
# ---------------------------------------------------------

def print_analysis(title, results, data_types):
    """
    Print descriptive statistics.
    """

    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    for column, stats in results.items():

        print(f"\nColumn: {column}")

        if data_types[column] == "Numeric":

            print(
                f"Count: "
                f"{stats['Count']}"
            )

            print(
                f"Mean: "
                f"{stats['Mean']}"
            )

            print(
                f"Minimum: "
                f"{stats['Minimum']}"
            )

            print(
                f"Maximum: "
                f"{stats['Maximum']}"
            )

            print(
                f"Standard Deviation: "
                f"{stats['Standard Deviation']}"
            )

            print(
                f"Median: "
                f"{stats['Median']}"
            )

        else:

            print(
                f"Count: "
                f"{stats['Count']}"
            )

            print(
                f"Unique Values: "
                f"{stats['Unique Values']}"
            )

            print(
                f"Mode: "
                f"{stats['Mode']}"
            )

            print(
                f"Mode Frequency: "
                f"{stats['Mode Frequency']}"
            )

            print("Top 5 Values:")

            for value, frequency in stats["Top 5 Values"]:

                print(
                    f"  {value}: {frequency}"
                )


# ---------------------------------------------------------
# Determine Grouping Columns
# ---------------------------------------------------------

def get_grouping_columns(columns):
    """
    Select appropriate grouping columns based on
    the structure of the dataset.
    """

    # Facebook Ads
    if "page_id" in columns and "ad_id" in columns:

        return (
            ["page_id"],
            ["page_id", "ad_id"]
        )

    # Facebook Posts
    if "Facebook_Id" in columns and "post_id" in columns:

        return (
            ["Facebook_Id"],
            ["Facebook_Id", "post_id"]
        )

    # Twitter / X Posts
    if "source" in columns and "id" in columns:

        return (
            ["source"],
            ["source", "id"]
        )

    return None, None


# ---------------------------------------------------------
# Create Groups
# ---------------------------------------------------------

def create_groups(rows, group_columns):
    """
    Group rows using one or more columns.
    """

    groups = defaultdict(list)

    for row in rows:

        # One grouping column
        if len(group_columns) == 1:

            key = row[group_columns[0]]

        # Multiple grouping columns
        else:

            key = tuple(
                row[column]
                for column in group_columns
            )

        groups[key].append(row)

    return groups


# ---------------------------------------------------------
# Perform Grouped Analysis
# ---------------------------------------------------------

def grouped_analysis(
    rows,
    columns,
    data_types,
    group_columns,
    sample_size=5
):
    """
    Perform descriptive statistics for every group,
    but retain only a small sample for printing.
    """

    groups = create_groups(
        rows,
        group_columns
    )

    group_name = " + ".join(
        group_columns
    )

    print("\n" + "#" * 70)
    print(
        f"GROUPED ANALYSIS BY {group_name}"
    )
    print("#" * 70)

    print(
        f"Number of groups: "
        f"{len(groups)}"
    )

    # -----------------------------------------------------
    # Group Size Summary
    # -----------------------------------------------------

    group_sizes = [
        len(group_rows)
        for group_rows in groups.values()
    ]

    print(
        f"Smallest group: "
        f"{min(group_sizes)} rows"
    )

    print(
        f"Largest group: "
        f"{max(group_sizes)} rows"
    )

    print(
        f"Average group size: "
        f"{sum(group_sizes) / len(group_sizes):.2f} rows"
    )

    single_row_groups = sum(
        1
        for size in group_sizes
        if size == 1
    )

    print(
        f"Groups containing one row: "
        f"{single_row_groups}"
    )

    # -----------------------------------------------------
    # Analyze Every Group
    # -----------------------------------------------------

    analyzed_groups = 0

    samples = []

    for group_key, group_rows in groups.items():

        group_results = analyze_rows(
            group_rows,
            columns,
            data_types
        )

        analyzed_groups += 1

        # Keep only a small number of groups
        # for display.
        if len(samples) < sample_size:

            samples.append(
                (
                    group_key,
                    len(group_rows),
                    group_results
                )
            )

    print(
        f"Completed descriptive analysis for "
        f"{analyzed_groups} groups."
    )

    # -----------------------------------------------------
    # Display Sample Groups
    # -----------------------------------------------------

    print(
        f"\nSample Results "
        f"(first {len(samples)} groups)"
    )

    for group_key, row_count, results in samples:

        print("\n" + "-" * 70)

        print(
            f"Group: {group_key}"
        )

        print(
            f"Rows in group: "
            f"{row_count}"
        )

        print_analysis(
            f"Statistics for {group_key}",
            results,
            data_types
        )


# =========================================================
# LOAD DATASET
# =========================================================

with open(
    filename,
    mode="r",
    encoding="utf-8-sig",
    newline=""
) as file:

    reader = csv.DictReader(file)

    data = list(reader)

    columns = reader.fieldnames


print("\nDataset loaded successfully!")

print(
    f"Total rows: "
    f"{len(data)}"
)

print(
    f"Total columns: "
    f"{len(columns)}"
)


# ---------------------------------------------------------
# Column Names
# ---------------------------------------------------------

print("\nColumn Names")
print("-" * 50)

for column in columns:
    print(column)


# =========================================================
# MISSING VALUE ANALYSIS
# =========================================================

print("\nMissing Values Per Column")
print("-" * 50)


missing_counts = {}


for column in columns:

    count = 0

    for row in data:

        if is_missing(
            row[column]
        ):

            count += 1

    missing_counts[column] = count

    percentage = (
        count / len(data)
    ) * 100

    print(
        f"{column}: "
        f"{count} "
        f"({percentage:.2f}%)"
    )


# =========================================================
# DATA TYPE INFERENCE
# =========================================================

print("\nInferred Data Types")
print("-" * 50)


data_types = {}


for column in columns:

    data_types[column] = infer_data_type(
        data,
        column
    )

    print(
        f"{column}: "
        f"{data_types[column]}"
    )


# =========================================================
# DATASET-LEVEL DESCRIPTIVE STATISTICS
# =========================================================

dataset_results = analyze_rows(
    data,
    columns,
    data_types
)


print_analysis(
    "DATASET-LEVEL DESCRIPTIVE STATISTICS",
    dataset_results,
    data_types
)


# =========================================================
# DETERMINE GROUPING COLUMNS
# =========================================================

group_1, group_2 = get_grouping_columns(
    columns
)


print("\nGrouping Columns")
print("-" * 50)

print(
    f"Primary grouping: "
    f"{group_1}"
)

print(
    f"Secondary grouping: "
    f"{group_2}"
)


# =========================================================
# GROUPED ANALYSIS
# =========================================================

if group_1 is not None:

    grouped_analysis(
        data,
        columns,
        data_types,
        group_1
    )


if group_2 is not None:

    grouped_analysis(
        data,
        columns,
        data_types,
        group_2
    )


if group_1 is None and group_2 is None:

    print(
        "\nNo suitable grouping columns "
        "were identified for this dataset."
    )


print("\nAnalysis completed successfully.")
