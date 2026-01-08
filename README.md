# Demographic Data Analyzer

## Overview

The **Demographic Data Analyzer** project analyzes demographic data from the 1994 Census database using **Python** and **Pandas**.  
It calculates statistics such as race distribution, education levels, working hours, and income distribution.

This project was developed as part of the **freeCodeCamp Python Data Analysis curriculum**.

---

## Dataset

The dataset is the **Adult Census dataset (1994)** from the UCI Machine Learning Repository.

- **File:** `adult.data`
- **Columns:**
  - `age`, `workclass`, `fnlwgt`, `education`, `education-num`
  - `marital-status`, `occupation`, `relationship`, `race`, `sex`
  - `capital-gain`, `capital-loss`, `hours-per-week`, `native-country`, `salary`
- **Sample row:**


> Note: The dataset has spaces after commas, which are handled in the code using `skipinitialspace=True`.

---

## Features

The project calculates the following demographic statistics:

1. Number of people of each race.  
2. Average age of men.  
3. Percentage of people with a Bachelor's degree.  
4. Percentage with advanced education (Bachelors, Masters, Doctorate) earning >50K.  
5. Percentage without advanced education earning >50K.  
6. Minimum number of hours worked per week.  
7. Percentage of people working minimum hours earning >50K.  
8. Country with the highest percentage earning >50K.  
9. Most popular occupation for those earning >50K in India.

---

## Project Structure

demographic_data_analyzer_project/
│
├── adult.data # The Census dataset
├── demographic_data_analyzer.py # Module that performs data analysis
├── main.py # Script to run and print results
├── test_module.py # Unit tests for the project
└── README.md # Project documentation


---

## How to Run

1. Make sure **Python 3.x** is installed.
2. Install required packages:

```bash
pip install pandas

python main.py

Race count:
 White                 27816
Black                  3124
Asian-Pac-Islander      888
Amer-Indian-Eskimo      311
Other                   271

Average age of men: 39.4
Percentage with Bachelors: 16.4
Percentage with higher education earning >50K: 46.5
Percentage without higher education earning >50K: 17.4
Min work hours: 1
Percentage rich among min workers: 10.0
Highest earning country: United-States 30.0
Top occupation in India: Prof-specialty
