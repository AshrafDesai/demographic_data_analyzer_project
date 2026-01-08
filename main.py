from demographic_data_analyzer import (
    race_count, average_age_men, percentage_bachelors,
    percentage_higher_advanced, percentage_higher_non_advanced,
    min_work_hours, rich_percentage,
    highest_earning_country, highest_earning_country_percentage,
    top_IN_occupation
)

if __name__ == "__main__":
    print("Race count:\n", race_count)
    print("Average age of men:", average_age_men)
    print("Percentage with Bachelors:", percentage_bachelors)
    print("Percentage with higher education earning >50K:", percentage_higher_advanced)
    print("Percentage without higher education earning >50K:", percentage_higher_non_advanced)
    print("Min work hours:", min_work_hours)
    print("Percentage rich among min workers:", rich_percentage)
    print("Highest earning country:", highest_earning_country, highest_earning_country_percentage)
    print("Top occupation in India:", top_IN_occupation)
