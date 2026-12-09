import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file = "languages.csv"
Data = pd.read_csv(file)
def main_data(df):
    try:
        Data = pd.read_csv(df)
        print("Data loaded")
        return Data
    except FileNotFoundError:
        print("Error: File not found")
    except Exception as e:
        print("Error", e)
print(main_data(file), "\n")

def dataset_overview():
    Data = pd.read_csv(file)

    print("Number of Rows and Columns:")
    print(Data.shape, "\n")
    print('Name of the Columns:')
    print(Data.columns, '\n')
    print('The datatype of each column:')
    print(Data.dtypes,  '\n')
    print('Descriptive statistics for numerical columns:')
    numeric_cols = Data.select_dtypes(include=np.number)
    print(numeric_cols.describe())
dataset_overview()
print(' ')

def data_cleaning():
    Data = pd.read_csv(file)
    print("Number of None Values in data:")
    print(Data.isna().sum(), "\n")
data_cleaning()
print("Filling None Values with something")
Data["iso2_code"] = Data["iso2_code"].fillna("Unknown")
print("Checking the dataset again")
print(Data.isna().sum(), "\n")

languages_list = []
[languages_list.append(PL) for PL in Data['language'] if PL not in languages_list]
print(languages_list)
print("Overall number of Programming Language is about: ", len(languages_list))

years_set = {year for year in Data['year']}
print(years_set)

print("\n")
def top_languages(df, top_n=5):
    grouped = (
        df.groupby(['year', 'quarter', 'language'])['num_pushers']
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )
    return grouped

top_5 = top_languages(Data, 5)
top_10 = top_languages(Data, 10)

print("Top 5 languages:")
print(top_5)

print("\nTop 10 languages:")
print(top_10)
print(' ')

reshaping = Data.pivot_table(
    index="year",
    columns="language",
    values='num_pushers',
    aggfunc="sum"
).fillna(0)
print(reshaping)

top_programming = Data[Data['language_type']=='programming']
grouping = top_programming.groupby('language')['num_pushers'].sum()
grouping = grouping.sort_values(ascending=False)
print(grouping, "\n")

plt.figure(figsize=(12, 8))
top = grouping.head(10).sort_values(ascending=True)
colors = 'skyblue'
plt.bar(top.index, top.values, color=colors, edgecolor='black')
plt.xlabel('Programming Languages', fontsize=14)
plt.ylabel('Total numpushers(in 10 Millions)', fontsize=14)
plt.title('The 10 Most Popular Programming the World')
plt.show()

year_20205 = Data[(Data['year'] == 2025) & (Data['language_type'] == 'markup')]
top_2025 = year_20205.groupby('language')['num_pushers'].sum().sort_values(ascending=False)
print(top_2025)
plt.figure(figsize=(12, 8))
top_markup = top_2025.head(15)
colors = 'purple'
bars = plt.barh(top_markup.index, top_markup.values, color=colors)
plt.xlabel('Total num_pushers')
plt.title('The 10 Most Popular Markup Languages in 2025')
plt.show()

python_yearly = Data[Data['language'] == 'Python'].groupby('year')['num_pushers'].sum()
plt.figure(figsize=(10, 6))
plt.plot(python_yearly.index, python_yearly.values / 1000000,
         marker='o', linewidth=3, markersize=10, color='#3776AB')
plt.xlabel('Year', fontsize=14, fontweight='bold')
plt.ylabel('Num_pushers (Million)', fontsize=14, fontweight='bold')
plt.title('Python Popularity (2020-2025)', fontsize=16, fontweight='bold', pad=20)
plt.grid(True, alpha=0.3)
plt.show()

type_counts = Data.groupby('language_type')['num_pushers'].sum()
plt.figure(figsize=(8, 8))
plt.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%', startangle=90)
plt.title('Distribution of Activity: Programming vs Markup', fontsize=14, fontweight='bold')
plt.show()

era_pre_ai = Data[Data['year'] <= 2022].groupby('language')['num_pushers'].mean().sort_values(ascending=False).head(5)
df_pre = era_pre_ai.to_frame(name='avg_pushers')
df_pre['Era'] = 'Pre-AI (2020-2022)'

era_post_ai = Data[Data['year'] >= 2023].groupby('language')['num_pushers'].mean().sort_values(ascending=False).head(5)
df_post = era_post_ai.to_frame(name='avg_pushers')
df_post['Era'] = 'AI Era (2023-2025)'

combined_eras = pd.concat([df_pre, df_post])

print("Impact of AI Era on Top Languages:")
print(combined_eras)

comparison_table = combined_eras.reset_index().pivot(index='language', columns='Era', values='avg_pushers')
comparison_table.plot(kind='bar', figsize=(12, 7), width=0.8)
plt.title('Developer Activity Comparison: Before and After AI Boom', fontsize=15)
plt.ylabel('Average Annual Pushers')
plt.xlabel('Programming Languages')
plt.grid()
plt.legend()
plt.show()