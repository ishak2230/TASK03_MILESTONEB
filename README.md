# Task 03 

## Project Description

This project extends the descriptive statistics work from earlier tasks into a reusable system that can analyze multiple datasets with different schemas.

The analysis is performed on three datasets related to political communication during the 2024 U.S. Presidential election:

- Facebook Ads
- Facebook Posts
- Twitter/X Posts

Three separate implementations are provided:

1. **Pure Python** using only the Python standard library
2. **Pandas**
3. **Polars**

Unlike the previous milestone, the scripts are not tied to a single hardcoded dataset. Each script accepts a CSV filename as a command-line argument, detects the structure of the dataset, identifies numeric and categorical columns, handles missing values, and performs descriptive statistics.

Grouped analysis is also performed using grouping columns appropriate to each dataset.

For Facebook Ads, the analysis groups by:

- `page_id`
- `page_id` and `ad_id`

For Facebook Posts, the analysis groups by:

- `Facebook_Id`
- `Facebook_Id` and `post_id`

For Twitter/X Posts, the analysis uses available grouping fields based on the structure of the dataset.

The purpose of this milestone is to move from dataset-specific scripts toward a more reusable data summarization system that can adapt to datasets with different schemas.

---
# Summary of Findings

## Facebook Ads

The Facebook Ads dataset contains **246,745 rows and 41 columns**. It includes advertisement identifiers, advertiser information, estimated spending, impressions, audience size, and a collection of political-topic and message-type indicators.

The dataset is relatively complete compared with the other two datasets. The most noticeable missing-value issue occurs in the `bylines` column, while most other columns contain complete data.

The advertising-related numeric fields show substantial variation. Estimated spending, impressions, and audience size vary considerably across advertisements, indicating that some ads reached much larger audiences and involved substantially greater spending than others.

Grouping by `page_id` makes it possible to examine advertisements associated with the same page or advertiser. The dataset contains many unique pages, showing that political advertising activity is distributed across a large number of organizations and accounts.

Grouping by both `page_id` and `ad_id` creates a much more detailed level of analysis. These groups are generally very small because the combination is closely associated with an individual advertisement.

---

## Facebook Posts

The Facebook Posts dataset contains **19,009 rows and 56 columns**. It includes page information, post identifiers, engagement measures, video-related fields, sponsor information, and political-topic and message-type indicators.

The engagement-related fields include measures such as likes, comments, shares, total interactions, and post views. These values vary substantially across posts, showing that some posts receive much more engagement than others.

The dataset also contains more missing information than the Facebook Ads dataset. Sponsor-related and video-related fields contain many missing values. In many cases, this is likely because the information is not applicable to every post.

One data-formatting issue is that some engagement fields may contain values formatted with comma separators. These values may be interpreted as text instead of numeric data unless additional cleaning is performed.

Grouping by `Facebook_Id` allows activity to be compared across Facebook pages. Grouping by both `Facebook_Id` and `post_id` provides a more detailed post-level analysis.

---

## Twitter/X Posts

The Twitter/X dataset contains **27,304 rows and 47 columns**. It includes tweet identifiers, posting source information, engagement measures, and political-topic and message-type indicators.

Engagement measures include values such as likes, replies, retweets, quotes, views, and bookmarks. These measures vary substantially across tweets, indicating that a relatively small number of posts may receive much more attention than typical posts.

The dataset also contains missing values in fields such as `quoteId` and `inReplyToId`. These missing values are expected because not every tweet is a quote or reply.

Some of the scored political-topic fields also contain missing values, showing that not every record has complete information across every variable.

The available `source` field can be used to group tweets according to the posting source, while `id` identifies individual tweet records.

---

# Cross-Dataset Comparison

The three datasets differ substantially in both size and structure.

| Dataset | Rows | Columns |
| --- | ---: | ---: |
| Facebook Ads | 246,745 | 41 |
| Facebook Posts | 19,009 | 56 |
| Twitter/X Posts | 27,304 | 47 |

Although each platform has different metadata and engagement variables, the datasets share a large set of political-topic and message-type indicators.

These common variables include indicators related to areas such as:

- Economy
- Immigration
- Education
- Healthcare
- Foreign policy
- Governance
- Race and ethnicity
- Women's issues
- Public safety

This shared structure makes it possible to compare political communication across different platforms and types of content.

Facebook Ads represents paid political advertising, while Facebook Posts and Twitter/X Posts represent social-media content posted by political accounts or organizations.

The quantitative measures also differ by platform. Facebook Ads contains advertising-specific fields such as estimated spending, impressions, and audience size. Facebook Posts contains engagement measures such as likes, comments, shares, interactions, and views. Twitter/X contains engagement measures such as likes, replies, retweets, quotes, views, and bookmarks.

A major similarity between Facebook Posts and Twitter/X Posts is that engagement is not evenly distributed. Some posts receive substantially greater engagement than typical posts. This makes both the mean and median important when interpreting engagement because unusually successful posts can strongly affect averages.

The datasets also differ in their missing-value patterns. Facebook Ads is relatively complete, while Facebook Posts contains more missing sponsor and video-related information. Twitter/X contains substantial missingness in fields related to replies and quote tweets because these fields only apply to certain records.

Overall, the cross-dataset comparison demonstrates why a generalized analysis system is useful. Even though all three datasets relate to political communication during the same election period, their schemas, identifiers, numeric measures, and missing-value patterns differ. A reusable script therefore needs to detect the structure of each dataset instead of assuming that every file contains the same columns.

---

# Comparison of the Three Approaches

A detailed reflection on the Pure Python, Pandas, and Polars implementations is available in:

[**REFLECTION.md**](REFLECTION.md)

The reflection discusses code reuse from Milestone A, dataset generalization, handling schema differences, and how the experience of using Pure Python, Pandas, and Polars changed across the tasks.

---

## Dataset Source

https://drive.google.com/file/d/1UPo11lH2Mlk2cnLtjv8P9XqlKitms-gp/view
