import polars as pl
import sys


# ---------------------------------------------------------
# Get Dataset Filename
# ---------------------------------------------------------

if len(sys.argv) < 2:
    print("Please provide a CSV filename.")
    sys.exit()

filename = sys.argv[1]

print(f"Analyzing dataset: {filename}")


# ---------------------------------------------------------
# Load Dataset
# ---------------------------------------------------------

df = pl.read_csv(filename)

print("\nDataset loaded successfully!")

print(f"Total rows: {df.height}")
print(f"Total columns: {df.width}")


# ---------------------------------------------------------
# Dataset Structure
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("DATASET STRUCTURE")
print("=" * 70)

print("\nColumn Names:")

for column in df.columns:
    print(column)


print("\nData Types:")

for column, dtype in zip(
    df.columns,
    df.dtypes
):
    print(f"{column}: {dtype}")


# ---------------------------------------------------------
# Missing / Null Values
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("MISSING / NULL VALUES")
print("=" * 70)


print("\nNull Counts:")

print(
    df.null_count()
)


print("\nNull Counts and Percentages:")

for column in df.columns:

    null_count = (
        df[column]
        .null_count()
    )

    null_percentage = (
        null_count / df.height
    ) * 100

    print(
        f"{column}: "
        f"{null_count} "
        f"({null_percentage:.2f}%)"
    )


# ---------------------------------------------------------
# Identify Numeric and Categorical Columns
# ---------------------------------------------------------

numeric_columns = []
categorical_columns = []


for column, dtype in zip(
    df.columns,
    df.dtypes
):

    if dtype.is_numeric():
        numeric_columns.append(column)

    else:
        categorical_columns.append(column)


print("\nNumeric Columns:")
print(numeric_columns)


print("\nCategorical Columns:")
print(categorical_columns)


# ---------------------------------------------------------
# Dataset-Level Summary
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("DATASET-LEVEL DESCRIPTIVE STATISTICS")
print("=" * 70)


print(
    df.describe()
)


# ---------------------------------------------------------
# Numeric Column Statistics
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("NUMERIC DESCRIPTIVE STATISTICS")
print("=" * 70)


for column in numeric_columns:

    print("\n" + "-" * 60)
    print(f"Column: {column}")

    result = df.select(

        pl.col(column)
        .count()
        .alias("Count"),

        pl.col(column)
        .mean()
        .alias("Mean"),

        pl.col(column)
        .min()
        .alias("Minimum"),

        pl.col(column)
        .max()
        .alias("Maximum"),

        pl.col(column)
        .std()
        .alias("Standard Deviation"),

        pl.col(column)
        .median()
        .alias("Median")
    )

    print(result)


# ---------------------------------------------------------
# Categorical Column Statistics
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("CATEGORICAL DESCRIPTIVE STATISTICS")
print("=" * 70)


for column in categorical_columns:

    print("\n" + "-" * 60)
    print(f"Column: {column}")

    non_null = (
        df[column]
        .drop_nulls()
    )

    count = non_null.len()

    unique_count = (
        non_null
        .n_unique()
    )

    print(
        f"Count: "
        f"{count}"
    )

    print(
        f"Unique Values: "
        f"{unique_count}"
    )

    value_counts = (
        non_null
        .value_counts()
        .sort(
            "count",
            descending=True
        )
    )

    if value_counts.height > 0:

        mode = (
            value_counts[0, column]
        )

        mode_frequency = (
            value_counts[0, "count"]
        )

        print(
            f"Mode: "
            f"{mode}"
        )

        print(
            f"Mode Frequency: "
            f"{mode_frequency}"
        )

    print("Top 5 Values:")

    print(
        value_counts.head(5)
    )


# =========================================================
# Determine Grouping Columns
# =========================================================

def get_grouping_columns(columns):
    """
    Select appropriate grouping columns based
    on the structure of the dataset.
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


group_1, group_2 = get_grouping_columns(
    df.columns
)


print("\n" + "=" * 70)
print("GROUPING COLUMNS")
print("=" * 70)

print(
    f"Primary grouping: "
    f"{group_1}"
)

print(
    f"Secondary grouping: "
    f"{group_2}"
)


# =========================================================
# Grouped Analysis Function
# =========================================================

def grouped_analysis(
    dataframe,
    group_columns,
    numeric_columns,
    categorical_columns,
    sample_size=5
):
    """
    Perform grouped descriptive analysis using
    Polars and display only a small sample.
    """

    group_name = " + ".join(
        group_columns
    )

    print("\n" + "#" * 70)

    print(
        f"GROUPED ANALYSIS BY {group_name}"
    )

    print("#" * 70)

    # -----------------------------------------------------
    # Group Size Summary
    # -----------------------------------------------------

    group_sizes = (
        dataframe
        .group_by(group_columns)
        .agg(
            pl.len()
            .alias("group_size")
        )
    )

    print(
        f"Number of groups: "
        f"{group_sizes.height}"
    )

    print(
        f"Smallest group: "
        f"{group_sizes['group_size'].min()} rows"
    )

    print(
        f"Largest group: "
        f"{group_sizes['group_size'].max()} rows"
    )

    print(
        f"Average group size: "
        f"{group_sizes['group_size'].mean():.2f} rows"
    )

    single_row_groups = (
        group_sizes
        .filter(
            pl.col("group_size") == 1
        )
        .height
    )

    print(
        f"Groups containing one row: "
        f"{single_row_groups}"
    )

    # -----------------------------------------------------
    # Numeric Grouped Statistics
    # -----------------------------------------------------

    numeric_expressions = []

    for column in numeric_columns:

        # Skip columns already used as grouping keys.
        if column in group_columns:
            continue

        numeric_expressions.extend([

            pl.col(column)
            .count()
            .alias(
                f"{column}_count"
            ),

            pl.col(column)
            .mean()
            .alias(
                f"{column}_mean"
            ),

            pl.col(column)
            .min()
            .alias(
                f"{column}_min"
            ),

            pl.col(column)
            .max()
            .alias(
                f"{column}_max"
            ),

            pl.col(column)
            .std()
            .alias(
                f"{column}_std"
            ),

            pl.col(column)
            .median()
            .alias(
                f"{column}_median"
            )
        ])

    if numeric_expressions:

        numeric_results = (
            dataframe
            .group_by(group_columns)
            .agg(
                numeric_expressions
            )
        )

        print(
            f"\nComputed numeric statistics for "
            f"{numeric_results.height} groups."
        )

        print(
            "\nSample Numeric Group Results:"
        )

        print(
            numeric_results.head(
                sample_size
            )
        )

    # -----------------------------------------------------
    # Categorical Count and Unique Values
    # -----------------------------------------------------

    categorical_results = {}

    for column in categorical_columns:

        if column in group_columns:
            continue

        result = (
            dataframe
            .group_by(group_columns)
            .agg(

                pl.col(column)
                .count()
                .alias("count"),

                pl.col(column)
                .n_unique()
                .alias("unique_count")
            )
        )

        categorical_results[column] = (
            result
        )

    print(
        "\nCategorical count and unique-value "
        "statistics computed for all groups."
    )

    # -----------------------------------------------------
    # Categorical Frequency Distributions
    # -----------------------------------------------------

    categorical_frequencies = {}

    for column in categorical_columns:

        # Avoid duplicate grouping keys.
        if column in group_columns:
            continue

        frequency_columns = (
            group_columns
            + [column]
        )

        result = (
            dataframe
            .group_by(
                frequency_columns
            )
            .agg(
                pl.len()
                .alias("frequency")
            )
            .sort(
                group_columns
                + ["frequency"],
                descending=(
                    [False]
                    * len(group_columns)
                    + [True]
                )
            )
        )

        categorical_frequencies[column] = (
            result
        )

    print(
        "Categorical frequency distributions "
        "computed for all groups."
    )

    print(
        f"\nSample Groups "
        f"(first {sample_size})"
    )

    sample_keys = (
        group_sizes
        .select(group_columns)
        .head(sample_size)
        .rows()
    )

    for key_values in sample_keys:

        # Convert returned tuple into a tuple
        # even when there is only one grouping key.
        if not isinstance(
            key_values,
            tuple
        ):
            key_values = (
                key_values,
            )

        condition = None

        for column, value in zip(
            group_columns,
            key_values
        ):

            current_condition = (
                pl.col(column) == value
            )

            if condition is None:

                condition = (
                    current_condition
                )

            else:

                condition = (
                    condition
                    & current_condition
                )

        group = (
            dataframe
            .filter(condition)
        )

        print("\n" + "-" * 70)

        group_label = dict(
            zip(
                group_columns,
                key_values
            )
        )

        print(
            f"Group: "
            f"{group_label}"
        )

        print(
            f"Rows in group: "
            f"{group.height}"
        )

        print(
            "\nGroup Summary:"
        )

        print(
            group.describe()
        )

        # ---------------------------------------------
        # Categorical Sample Results
        # ---------------------------------------------

        for column in categorical_columns:

            if column in group_columns:
                continue

            print(
                f"\nColumn: "
                f"{column}"
            )

            non_null = (
                group[column]
                .drop_nulls()
            )

            print(
                f"Unique Values: "
                f"{non_null.n_unique()}"
            )

            print(
                "Top 5 Values:"
            )

            print(
                non_null
                .value_counts()
                .sort(
                    "count",
                    descending=True
                )
                .head(5)
            )


# =========================================================
# Primary Grouped Analysis
# =========================================================

if group_1 is not None:

    grouped_analysis(
        df,
        group_1,
        numeric_columns,
        categorical_columns
    )


# =========================================================
# Secondary Grouped Analysis
# =========================================================

if group_2 is not None:

    grouped_analysis(
        df,
        group_2,
        numeric_columns,
        categorical_columns
    )


if group_1 is None and group_2 is None:

    print(
        "\nNo suitable grouping columns "
        "were identified for this dataset."
    )


print(
    "\nPolars analysis completed successfully."
)
