import pandas as pd


def calculate_demographic_data(print_data=True):

    # 1. Importar el conjunto de datos
    df = pd.read_csv('adult.data.csv')

    # 2. Cantidad de personas de cada raza
    race_count = df['race'].value_counts()

    # 3. Edad promedio de los hombres
    average_age_men = round(
        df.loc[df['sex'] == 'Male', 'age'].mean(), 1
    )

    # 4. Porcentaje de personas con licenciatura
    percentage_bachelors = round(
        (df['education'] == 'Bachelors').sum()
        / len(df) * 100,
        1
    )

    # 5. Separar los grupos según su educación
    higher_education = df[
        df['education'].isin(
            ['Bachelors', 'Masters', 'Doctorate']
        )
    ]

    lower_education = df[
        ~df['education'].isin(
            ['Bachelors', 'Masters', 'Doctorate']
        )
    ]

    # 6. Porcentaje con educación avanzada
    # que gana más de 50K
    higher_education_rich = round(
        (higher_education['salary'] == '>50K').sum()
        / len(higher_education) * 100,
        1
    )

    # 7. Porcentaje sin educación avanzada
    # que gana más de 50K
    lower_education_rich = round(
        (lower_education['salary'] == '>50K').sum()
        / len(lower_education) * 100,
        1
    )

    # 8. Mínimo de horas trabajadas por semana
    min_work_hours = df['hours-per-week'].min()

    # 9. Personas que trabajan el mínimo de horas
    min_workers = df[
        df['hours-per-week'] == min_work_hours
    ]

    num_min_workers = len(min_workers)

    # Porcentaje que gana más de 50K
    rich_percentage = round(
        (min_workers['salary'] == '>50K').sum()
        / num_min_workers * 100,
        1
    )

    # 10. País con mayor porcentaje de personas
    # que ganan más de 50K
    country_count = df['native-country'].value_counts()

    country_rich_count = df.loc[
        df['salary'] == '>50K', 'native-country'
    ].value_counts()

    country_rich_percentage = (
        country_rich_count / country_count * 100
    )

    highest_earning_country = (
        country_rich_percentage.idxmax()
    )

    highest_earning_country_percentage = round(
        country_rich_percentage.max(), 1
    )

    # 11. Ocupación más frecuente en India
    # entre quienes ganan más de 50K
    top_IN_occupation = df.loc[
        (df['native-country'] == 'India') &
        (df['salary'] == '>50K'),
        'occupation'
    ].value_counts().idxmax()

    
    # DO NOT MODIFY BELOW THIS LINE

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
