# Milestone B Reflection

## 1. How much of your Milestone A code could you reuse without modification? What broke when you pointed it at a new dataset, and what does that tell you about the assumptions baked into your original design?

A large portion of the Milestone A logic could be reused, especially the functions for descriptive statistics, missing-value handling, numeric and categorical analysis, and grouped aggregation. The main problem was that the original scripts were written around one Facebook Ads dataset. They assumed specific column names such as `page_id` and `ad_id`, and the filename was hardcoded.

When the same code was pointed at Facebook Posts and Twitter/X Posts, those assumptions became visible. The new datasets used different identifiers and had different schemas, so hardcoded grouping logic no longer worked. This showed that the original design was reusable at the statistical level, but not fully reusable at the dataset-structure level.

Milestone B required separating the general analysis logic from dataset-specific details. The descriptive-statistics functions could remain mostly unchanged, while file selection, grouping keys, and schema handling needed to become more flexible.

---

## 2. What strategies did you use to make your code dataset-agnostic? Did you parameterize column names? Use dynamic type detection? Something else?

The main strategy was to remove the hardcoded dataset filename and pass the CSV filename as a command-line argument. This allowed the same script to be executed against Facebook Ads, Facebook Posts, or Twitter/X Posts without editing the source code.

The scripts also detect column names directly from the loaded dataset instead of assuming a fixed schema. Numeric and categorical columns are identified dynamically. In Pure Python, this is done by attempting numeric conversion while ignoring missing values. Pandas and Polars rely more on their built-in data-type inference.

Grouping logic was also made more flexible. Instead of always assuming `page_id` and `ad_id`, the scripts check which identifier columns are present and select grouping keys that make sense for that dataset. For example, Facebook Ads uses `page_id` and `ad_id`, while Facebook Posts uses `Facebook_Id` and `post_id`.

Another important strategy was reusing the same analysis functions for both complete datasets and grouped subsets. This reduced duplication and made it easier to apply the same statistics regardless of which dataset was being processed.

---

## 3. For the shared columns across datasets, did the three platforms tell the same story or different ones? What might explain the differences?

The three datasets share many political-topic and message-type indicators, so there is a common structure across the platforms. However, the datasets do not tell exactly the same story because they represent different types of political communication.

Facebook Ads represents paid advertising, so the dataset includes measures such as estimated spending, impressions, and audience size. Facebook Posts and Twitter/X Posts focus more on organic social-media activity and include engagement measures such as likes, comments, shares, replies, retweets, and views.

The shared political-topic indicators make cross-platform comparison possible, but differences in platform purpose, user behavior, audience size, and content format can lead to different distributions. A topic that appears frequently in paid advertisements may not appear at the same rate in organic posts or tweets.

The engagement datasets also show that a relatively small number of posts can receive much higher interaction than typical records. This means that platform-specific behavior and highly visible posts can strongly influence averages.

Overall, the shared columns provide a common basis for comparison, but the surrounding platform context affects how those variables should be interpreted.

---

## 4. If you were handing this system to a colleague who needed to analyze a completely different dataset, what would they need to change? What would just work?

A large part of the system would work without modification. The scripts can already load a CSV file, identify its columns, detect numeric and categorical data, calculate missing values, and compute descriptive statistics without relying on one fixed schema.

For a completely different dataset, the main area that might need adjustment is grouped analysis. The current scripts select meaningful grouping columns based on identifiers found in the election datasets. A public health dataset might need grouping by variables such as region, hospital, or demographic category, while a financial dataset might use account, transaction type, or customer identifiers.

The core descriptive-statistics functions would still work as long as the input is a reasonably well-formed CSV file. Additional changes might also be required if the new dataset contains unusual formats such as currency symbols, dates requiring special parsing, nested JSON values, or numbers stored with formatting characters.

This means the system is mostly general at the descriptive-analysis level, while domain-specific grouping and cleaning may still require some configuration.

---

## 5. How has your opinion of Pure Python vs. Pandas vs. Polars evolved across three tasks? Has repeated use changed your initial impressions?

My view of the three approaches became more balanced after using them repeatedly.

Pure Python required the most code and the most manual work, especially for grouping, type detection, missing-value handling, and frequency calculations. However, it was useful for understanding what higher-level libraries are doing internally. Writing the logic manually made concepts such as grouping and aggregation much clearer.

Pandas remained the easiest approach for general exploratory analysis. Its methods are concise, readable, and familiar, and operations such as `describe()`, `value_counts()`, `nunique()`, and `groupby()` make common analysis tasks straightforward.

Polars became easier to understand with repeated use. Its expression-based syntax initially felt less familiar than Pandas, and its stricter behavior exposed mistakes more directly. After using it more, the consistency of its expressions and grouped operations became easier to appreciate.

At this stage, I would still choose Pandas for quick exploratory analysis because of its readability and familiarity. I would consider Polars when working with larger datasets or when performance and stricter data handling are important. Pure Python remains valuable mainly for understanding fundamentals and for environments where third-party libraries are unavailable.

---

## 6. Can coding AI tools produce useful code for the generalization problem, or do they tend to produce dataset-specific solutions? What did you observe?

AI coding tools can be useful for generating a starting point for generalized analysis, but the quality of the result depends heavily on how the request is written.

When asked simply to analyze a CSV file, AI tools usually produce code for one specific filename and often assume that certain columns are already known. Pandas is commonly suggested first, and the generated solution often uses methods such as `read_csv()`, `describe()`, `isnull()`, and `groupby()`.

When the prompt explicitly asks for code that must work across multiple schemas, AI tools can generate more reusable patterns such as command-line filename arguments, dynamic column detection, reusable functions, and schema checks. However, the generated code still needs to be tested against the actual datasets.

During this milestone, AI-generated starter code was useful, but it was not always correct on the first attempt. For example, the Polars grouped analysis initially produced a duplicate grouping-key error because a grouping column was included more than once. The solution required reviewing the error, understanding why it occurred, and modifying the logic.

This reinforced the idea that AI tools are useful for accelerating development, but they should not replace understanding or testing. For generalization problems in particular, it is important to verify that the code truly works across different schemas rather than only appearing flexible.
