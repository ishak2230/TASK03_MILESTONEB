import pandas as pd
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

df = pd.read_csv(filename)

print("\nDataset loaded successfully!")

print(f"Total rows: {df.shape[0]}")
print(f"Total columns: {df.shape[1]}")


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
print(df.dtypes)


# ---------------------------------------------------------
# Missing Values
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("MISSING VALUES")
print("=" * 70)


missing_counts = df.isnull().sum()

missing_percentages = (
    missing_counts / len(df)
) * 100


missing_summary = pd.DataFrame({
    "Missing Count": missing_counts,
    "Missing Percentage": missing_percentages
})


print(missing_summary)


# ---------------------------------------------------------
# Identify Numeric and Categorical Columns
# ---------------------------------------------------------

numeric_columns = (
    df.select_dtypes(include="number")
    .columns
    .tolist()
)

categorical_columns = (
    df.select_dtypes(exclude="number")
    .columns
    .tolist()
)


print("\nNumeric Columns:")
print(numeric_columns)


print("\nCategorical Columns:")
print(categorical_columns)


# ---------------------------------------------------------
# Dataset-Level Numeric Statistics
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("NUMERIC DESCRIPTIVE STATISTICS")
print("=" * 70)


if numeric_columns:

    print(
        df[numeric_columns]
        .describe()
    )

else:

    print("No numeric columns found.")


# ---------------------------------------------------------
# Dataset-Level Categorical Statistics
# ---------------------------------------------------------

print("\n" + "=" * 70)
print("CATEGORICAL DESCRIPTIVE STATISTICS")
print("=" * 70)


if categorical_columns:

    print(
        df[categorical_columns]
        .describe()
    )

    for column in categorical_columns:

        print("\n" + "-" * 60)

        print(f"Column: {column}")

        print(
            f"Count: "
            f"{df[column].count()}"
        )

        print(
            f"Unique Values: "
            f"{df[column].nunique(dropna=True)}"
        )

        value_counts = (
            df[column]
            .value_counts(dropna=True)
        )

        if len(value_counts) > 0:

            print(
                f"Mode: "
                f"{value_counts.index[0]}"
            )

            print(
                f"Mode Frequency: "
                f"{value_counts.iloc[0]}"
            )

        print("Top 5 Values:")

        print(
            value_counts.head(5)
        )

else:

    print("No categorical columns found.")


# =========================================================
# Determine Grouping Columns
# =========================================================

def get_grouping_columns(columns):
    """
    Select grouping columns based on the
    structure of the dataset.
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
    Perform grouped descriptive analysis and
    display a small sample of the results.
    """

    group_name = " + ".join(
        group_columns
    )

    print("\n" + "#" * 70)

    print(
        f"GROUPED ANALYSIS BY {group_name}"
    )

    print("#" * 70)

    if len(group_columns) == 1:

        grouped = dataframe.groupby(
            group_columns[0],
            dropna=False
        )

    else:

        grouped = dataframe.groupby(
            group_columns,
            dropna=False
        )

    print(
        f"Number of groups: "
        f"{grouped.ngroups}"
    )

    # -----------------------------------------------------
    # Group Size Summary
    # -----------------------------------------------------

    group_sizes = grouped.size()

    print(
        f"Smallest group: "
        f"{group_sizes.min()} rows"
    )

    print(
        f"Largest group: "
        f"{group_sizes.max()} rows"
    )

    print(
        f"Average group size: "
        f"{group_sizes.mean():.2f} rows"
    )

    single_row_groups = (
        group_sizes == 1
    ).sum()

    print(
        f"Groups containing one row: "
        f"{single_row_groups}"
    )

    # -----------------------------------------------------
    # Numeric Grouped Statistics
    # -----------------------------------------------------

    if numeric_columns:

        print(
            "\nComputing numeric grouped statistics..."
        )

        numeric_results = (
            grouped[numeric_columns]
            .agg([
                "count",
                "mean",
                "min",
                "max",
                "std",
                "median"
            ])
        )

        print(
            f"Computed numeric statistics for "
            f"{len(numeric_results)} groups."
        )

        print(
            "\nSample Numeric Group Results:"
        )

        print(
            numeric_results.head(sample_size)
        )

    # -----------------------------------------------------
    # Categorical Grouped Statistics
    # -----------------------------------------------------

    print(
        "\nComputing categorical grouped statistics..."
    )

    categorical_results = {}

    for column in categorical_columns:

        # Do not analyze a column as categorical
        # if it is already being used as a group key.
        if column in group_columns:
            continue

        result = grouped[column].agg([
            "count",
            "nunique"
        ])

        categorical_results[column] = result

    print(
        "Categorical count and unique-value "
        "statistics computed for all groups."
    )

    categorical_frequencies = {}

    for column in categorical_columns:

        if column in group_columns:
            continue

        frequency_columns = (
            group_columns + [column]
        )

        frequencies = (
            dataframe
            .groupby(
                frequency_columns,
                dropna=False
            )
            .size()
            .reset_index(
                name="frequency"
            )
        )

        frequencies = (
            frequencies
            .sort_values(
                by=group_columns + ["frequency"],
                ascending=(
                    [True] * len(group_columns)
                    + [False]
                )
            )
        )

        categorical_frequencies[column] = (
            frequencies
        )

    print(
        "Categorical frequency distributions "
        "computed for all groups."
    )

    print(
        f"\nSample Groups "
        f"(first {sample_size})"
    )

    sample_count = 0

    for group_key, group in grouped:

        if sample_count >= sample_size:
            break

        print("\n" + "-" * 70)

        print(
            f"Group: "
            f"{group_key}"
        )

        print(
            f"Rows in group: "
            f"{len(group)}"
        )

        # ---------------------------------------------
        # Numeric Sample Statistics
        # ---------------------------------------------

        if numeric_columns:

            print(
                "\nNumeric Statistics:"
            )

            print(
                group[numeric_columns]
                .describe()
            )

        # ---------------------------------------------
        # Categorical Sample Statistics
        # ---------------------------------------------

        if categorical_columns:

            print(
                "\nCategorical Statistics:"
            )

            sample_categorical_columns = [
                column
                for column in categorical_columns
                if column not in group_columns
            ]

            if sample_categorical_columns:

                print(
                    group[
                        sample_categorical_columns
                    ]
                    .describe()
                )

                for column in sample_categorical_columns:

                    print(
                        f"\nColumn: "
                        f"{column}"
                    )

                    print(
                        f"Unique Values: "
                        f"{group[column].nunique(dropna=True)}"
                    )

                    print(
                        "Top 5 Values:"
                    )

                    print(
                        group[column]
                        .value_counts(dropna=True)
                        .head(5)
                    )

        sample_count += 1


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
    "\nPandas analysis completed successfully."
)
