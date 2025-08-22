import pandas as pd


def calculate_demographic_data(print_data=True):
    df = pd.read_csv('adult.data.csv')

    race_count = df['race'].value_counts()

    male_data = df[df['sex'] == 'Male']
    average_age_men = round(male_data['age'].mean(), 1)

    bachelors = df[df['education'] == 'Bachelors']
    percentage_bachelors = round((len(bachelors) / len(df)) * 100, 1)

    higher_ed = df[(df['education'] == 'Bachelors') | (df['education'] == 'Masters') | (df['education'] == 'Doctorate')]
    lower_ed = df[(df['education'] != 'Bachelors') & (df['education'] != 'Masters') & (df['education'] != 'Doctorate')]

    higher_rich = higher_ed[higher_ed['salary'] == '>50K']
    lower_rich = lower_ed[lower_ed['salary'] == '>50K']

    higher_education_rich = round((len(higher_rich) / len(higher_ed)) * 100, 1)
    lower_education_rich = round((len(lower_rich) / len(lower_ed)) * 100, 1)

    min_work_hours = df['hours-per-week'].min()

    min_workers = df[df['hours-per-week'] == min_work_hours]
    min_workers_rich = min_workers[min_workers['salary'] == '>50K']
    rich_percentage = round((len(min_workers_rich) / len(min_workers)) * 100, 1)

    countries = df['native-country'].unique()
    best_country = ''
    best_percentage = 0
    
    for country in countries:
        country_data = df[df['native-country'] == country]
        rich_in_country = country_data[country_data['salary'] == '>50K']
        percentage = (len(rich_in_country) / len(country_data)) * 100
        if percentage > best_percentage:
            best_percentage = percentage
            best_country = country
    
    highest_earning_country = best_country
    highest_earning_country_percentage = round(best_percentage, 1)

    india_data = df[df['native-country'] == 'India']
    india_rich = india_data[india_data['salary'] == '>50K']
    
    if len(india_rich) > 0:
        occupations = india_rich['occupation'].value_counts()
        top_IN_occupation = occupations.index[0]
    else:
        top_IN_occupation = None

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
