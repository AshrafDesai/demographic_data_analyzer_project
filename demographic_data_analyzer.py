import pandas as pd

# Load dataset with skipinitialspace to handle spaces after commas
df = pd.read_csv(
    'adult.data',
    header=None,
    names=[
        'age', 'workclass', 'fnlwgt', 'education', 'education-num',
        'marital-status', 'occupation', 'relationship', 'race', 'sex',
        'capital-gain', 'capital-loss', 'hours-per-week', 'native-country', 'salary'
    ],
    skipinitialspace=True
)

# Strip whitespace from all string columns (extra safety)
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

# 1. How many people of each race
race_count = df['race'].value_counts()

# 2. Average age of men
average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

# 3. Percentage of people with a Bachelor's degree
total_people = len(df)
bachelors_count = len(df[df['education'] == 'Bachelors'])
percentage_bachelors = round((bachelors_count / total_people) * 100, 1)

# 4. Percentage with advanced education (Bachelors, Masters, Doctorate) earning >50K
advanced_edu = df[df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
higher_advanced = advanced_edu[advanced_edu['salary'] == '>50K']
percentage_higher_advanced = round((len(higher_advanced) / len(advanced_edu)) * 100, 1) if len(advanced_edu) > 0 else 0

# 5. Percentage without advanced education earning >50K
non_advanced = df[~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]
higher_non_advanced = non_advanced[non_advanced['salary'] == '>50K']
percentage_higher_non_advanced = round((len(higher_non_advanced) / len(non_advanced)) * 100, 1) if len(non_advanced) > 0 else 0

# 6. Minimum number of hours worked per week
min_work_hours = df['hours-per-week'].min()

# 7. Percentage of people working minimum hours with salary >50K
min_workers = df[df['hours-per-week'] == min_work_hours]
rich_min_workers = min_workers[min_workers['salary'] == '>50K']
rich_percentage = round((len(rich_min_workers) / len(min_workers)) * 100, 1) if len(min_workers) > 0 else 0

# 8. Country with highest percentage earning >50K
country_salary = df[df['salary'] == '>50K'].groupby('native-country').size()
country_total = df.groupby('native-country').size()
country_percentage = (country_salary / country_total * 100).fillna(0)
highest_earning_country = country_percentage.idxmax()
highest_earning_country_percentage = round(country_percentage.max(), 1)

# 9. Most popular occupation for >50K earners in India
india_rich = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
top_IN_occupation = india_rich['occupation'].value_counts().idxmax() if not india_rich.empty else None
