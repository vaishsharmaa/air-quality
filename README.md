# Air Quality Analysis Dashboard

Analyzing how air quality changes over time in Indian cities using Python, Pandas, Matplotlib and Streamlit.

## Dataset
- Air Quality Data in India (2015-2020), from Kaggle (by Rohan Rao)
- Originally published by the Central Pollution Control Board (CPCB), India
- File used: city_day.csv (daily data for 26 cities)

## Features (planned)
- AQI over time for a selected city
- Comparison of pollution levels across cities
- PM2.5 and PM10 charts
- Detection of unusually high pollution days
- Daily, weekly and seasonal patterns
- Interactive Streamlit dashboard

## Tools
Python, Pandas, Matplotlib, Streamlit

## Status
In progress. Deadline: Nov 10.
# Air Quality Analysis Dashboard

An interactive dashboard that analyses how air quality changes over time in Indian cities, built with Python, Pandas, Matplotlib and Streamlit.

## Dataset
- Air Quality Data in India (2015-2020), Kaggle (by Rohan Rao)
- Originally published by the Central Pollution Control Board (CPCB), India
- File used: city_day.csv (daily data for 26 cities)

## Features
- AQI over time for one or more cities, with an optional 30-day average
- City comparison (average AQI)
- PM2.5 and PM10 charts
- Detection of unusually high days (AQI above mean + k standard deviations)
- Monthly and weekday patterns
- Sidebar filters for cities and date range

## Screenshots
![High days](screenshots/high_days_delhi.png)

## How to run
1. Install Python 3.13 or newer
2. Install the libraries: `pip install -r requirements.txt`
3. Start the dashboard: `python -m streamlit run app.py`

## Method
1. Cleaned the data: converted dates, removed rows with missing AQI, kept PM gaps as NaN (clean.py)
2. Analysed it with Pandas groupby and rolling averages
3. Plotted with Matplotlib and put everything in Streamlit

## Key findings
- ___ (e.g. AQI is highest in winter months in ___)
- ___ (e.g. ___ has the highest average AQI, ___ the lowest)
- ___ (e.g. weekday differences are small)

## Limitations
- Some cities have fewer records or shorter date ranges, so averages are not perfectly comparable
- Many early rows have missing AQI and PM values
- Data covers 2015-2020 only
- The high-day rule (mean + 2 std) is a simple statistical choice, not an official standard

## Author
Vaishnavi Sharma, B.Tech CSE