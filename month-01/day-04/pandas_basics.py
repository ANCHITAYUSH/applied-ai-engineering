import pandas as pd

# 1-D labelledd data
skills = pd.Series([
    "Python",
    "React",
    "FastAPI",
    "Docker"
])

print(skills)
print(skills[0])

# 2-D tabular data
data = {
    "skills":[
        "Python",
        "React",
        "FastAPI",
        "Docker"
    ],
    "score": [90, 95, 80 ,49],
    "category":[
        "Backend",
        "Frontend",
        "Backend",
        "Devops"
    ]
}

df = pd.DataFrame(data)


print(df)
print(df.head())        # first 5 rows
print(df.tail())        # last 5 rows
print(df.shape)         # (rows, cols)
print(df.columns)       # name of cols list[str]
print(df.dtypes)        # data types of each cols
print(df.info())        # schema
print(df.describe())    # statisical summary

print(df["skills"])     # print specific column
print(df[["skills", "score"]]) 

print(df.loc[1, "skills"])      # selecting elemt using col name and position
print(df.iloc[1])               # selecting the whole row

high_score = df[df["score"]>80]        # returns rows satisfying the condition
print(high_score)


# sorting
print(
    df.sort_values(
        by="score",
        ascending=True
    )
)

print(df["score"].mean())

# aggregation
print(
    df.groupby("category")["score"].mean()
)

# writing files
df.to_csv(
    "data/skills.csv",
    index=False
)

df.to_html(
    "data/skills.html"
)

# to JSON
df.to_json(
    "data/skills.json",
    orient="records",
    indent=4
)

# reading files
loaded_df = pd.read_csv(
    "data/skills.csv"
)

print(loaded_df)

"""
    Creating dirty data set
"""
data = {
    "title": [
        "Python",
        "React",
        "Python",
        None,
        None,
        "  Docker  "
    ],
    "content": [
        "Python is a programming language",
        "React builds user interfaces",
        "Python is a programming language",
        None,
        "Test",
        "  Docker runs containers  "
    ]
}

df = pd.DataFrame(data)

print(df)

print(df.isna())                    # True if NaN else False for each element
print(df.isna().sum())              # total count of NaN for each column

"""
# Removing row if "content" is none
df = df.dropna(
    subset=["content"]
)
"""

df["title"] = df["title"].fillna(
    "Untitled"
)

# clean whitespaces
df["title"] = df["title"].str.strip()
df["content"] = df["content"].str.strip()

"""
Droping duplicate "contents"

df = df.drop_duplicates(
    subset=["content"]
)

df = df.reset_index(drop=True)

"""

print(df)


