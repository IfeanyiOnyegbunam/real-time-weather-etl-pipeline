# Week 7: Data Pipelines & Automation

## Real-Time Weather ETL Pipeline

> This project was completed as part of the Week 7 Data Pipelines & Automation internship task at AnalystLab Africa.

## Project Overview

This project was completed as part of Week 7 of the AnalystLab Africa Data Analytics Internship.

The project focuses on building a basic ETL (Extract, Transform, Load) pipeline using real-time weather data from the OpenWeather API.

The pipeline extracts weather data for three cities, transforms the raw API responses into a clean and structured dataset using Python and Pandas then loads the processed data into CSV and Excel files for analysis.

A basic analysis was also performed to compare temperature, humidity, wind speed and weather conditions across the selected cities.

### Cities Analyzed

* Lagos
* London
* New York

## Project Objective

The main objective of this project was to demonstrate how data can be collected from an external API then transformed, validated, stored and analyzed using a simple automated ETL workflow.

The project also demonstrates the practical use of Python for working with API-based data sources and preparing data for further analysis.

## Data Source

### OpenWeather API

The weather data was collected using the OpenWeather API.

The API provided real-time weather information for the selected cities including:

* City name
* Temperature
* Humidity
* Weather condition
* Wind speed
* Date and time

The data represents a real-time snapshot captured on 19 August 2026.

## ETL Process

The project follows three main stages: Extract, Transform and Load.

### 1. Extract

The extraction stage connects to the OpenWeather API using Python's Requests library.

The pipeline sends API requests for Lagos, London and New York and retrieves the weather information returned by the API.

The API response initially contains several fields including location information, temperature details, atmospheric pressure, humidity, wind information, cloud coverage and timestamps.

Only the fields required for this project were selected for further processing.

### 2. Transform

The raw API responses were transformed into a structured Pandas DataFrame.

The transformation process included:

* Extracting the city name from the API response
* Extracting temperature in degrees Celsius
* Extracting humidity percentage
* Extracting the main weather condition
* Extracting wind speed in metres per second
* Converting the Unix timestamp into a readable date and time format
* Creating descriptive column names
* Organizing the extracted information into a structured DataFrame

The resulting dataset contains the following columns:

| Column            | Description                                           |
| ----------------- | ----------------------------------------------------- |
| City              | Name of the city                                      |
| Temperature (°C)  | Current temperature in degrees Celsius                |
| Humidity (%)      | Current relative humidity                             |
| Weather Condition | Main weather condition reported by the API            |
| Wind Speed (m/s)  | Current wind speed in metres per second               |
| Date & Time       | Date and time associated with the weather observation |

### Data Quality Checks

Basic data quality checks were performed after transformation.

The checks confirmed that:

* All required columns contained valid data
* There were no missing values
* There were no duplicate rows
* The numerical fields had appropriate numeric data types
* The date and time field was converted to a datetime data type

## 3. Load

The transformed dataset was stored in two formats:

* `weather_data.csv`
* `weather_data.xlsx`

The CSV file was also loaded back into Pandas to verify that the processed data had been successfully stored and could be retrieved for further analysis.

## Basic Analysis

After the ETL process was completed, the processed weather data was analyzed to compare the three cities.

The analysis focused on:

* Temperature
* Humidity
* Wind speed
* Weather conditions
* Temperature range across the cities

### Temperature Comparison

Lagos recorded the highest temperature at **27.48°C**.

London recorded the lowest temperature at **23.97°C**.

The difference between the warmest and coolest cities was **3.51°C**.

### Humidity Comparison

Lagos recorded the highest humidity at **77%**.

London recorded the lowest humidity among the three cities at **55%**.

New York recorded a humidity level of **59%**.

### Wind Speed Comparison

London recorded the highest wind speed at **4.90 m/s**.

Lagos recorded a wind speed of **4.11 m/s** while New York recorded **3.58 m/s**.

### Weather Condition Comparison

Two of the three cities reported **Clouds** as the main weather condition.

* Lagos: Clouds
* London: Clouds
* New York: Clear

This means that cloudy conditions were the most frequently reported weather condition in the collected snapshot.

## Key Findings

Based on the weather data collected on 19 August 2026:

1. **Lagos was the warmest city** among the three cities analyzed at **27.48°C**.

2. **London was the coolest city** at **23.97°C**.

3. The temperature difference between the warmest and coolest cities was **3.51°C**.

4. **Lagos recorded the highest humidity** at **77%**.

5. **London recorded the highest wind speed** at **4.90 m/s**.

6. **Clouds was the most common reported weather condition**, occurring in Lagos and London.

7. New York was the only city in the collected dataset reporting **Clear** conditions.

These findings represent a single real-time weather snapshot. They should not be interpreted as long-term climate patterns or general weather trends for the cities.

## Tools and Technologies

The following tools and technologies were used:

* **Python** for data extraction, transformation and analysis
* **Pandas** for data manipulation and analysis
* **Requests** for connecting to the OpenWeather API
* **python-dotenv** for securely loading the API key from an environment variable
* **Jupyter Notebook** for developing and documenting the ETL workflow
* **OpenWeather API** as the real-time data source
* **CSV** for storing the processed dataset
* **Excel** for storing the processed dataset

## Project Workflow

The complete workflow can be summarized as:

```text
OpenWeather API
       ↓
    Extract
       ↓
Raw API Responses
       ↓
   Transform
       ↓
Pandas DataFrame
       ↓
Data Quality Checks
       ↓
      Load
       ↓
CSV + Excel
       ↓
Basic Analysis
       ↓
Key Insights
```

## Project Files

The repository contains the following project deliverables:

```text
Week-7-Data-Pipelines-Automation/
│
├── weather_etl_pipeline.ipynb
├── weather_etl_pipeline.py
├── weather_data.csv
├── weather_data.xlsx
└── README.md
```

### File Descriptions

**`weather_etl_pipeline.ipynb`**

The Jupyter Notebook containing the complete ETL workflow, data quality checks, data storage process and basic analysis.

**`weather_etl_pipeline.py`**

The Python script containing the ETL pipeline in script form.

**`weather_data.csv`**

The processed weather dataset stored in CSV format.

**`weather_data.xlsx`**

The processed weather dataset stored in Excel format.

**`README.md`**

Project documentation explaining the project objective, data source, ETL process, tools used, analysis and key findings.

## API Key Security

The OpenWeather API key is not stored directly in the source code.

Instead, the API key is loaded through an environment variable using `python-dotenv`.

The project uses:

```python
API_KEY = os.getenv("OPENWEATHER_API_KEY")
```

The `.env` file containing the API key should remain local and should **not** be uploaded to GitHub.

For anyone reproducing the project, an environment variable named `OPENWEATHER_API_KEY` should be configured with their own OpenWeather API key.

## What I Learned

This project provided practical experience with building an end-to-end ETL workflow using Python.

Key skills practiced include:

* Working with REST APIs
* Sending API requests using Python
* Handling JSON responses
* Extracting nested data from API responses
* Transforming raw data into a structured DataFrame
* Converting timestamps into readable datetime values
* Performing data quality checks
* Saving datasets in CSV and Excel formats
* Reloading stored data for verification
* Performing basic exploratory analysis with Pandas
* Managing API credentials using environment variables
* Understanding the structure and purpose of an ETL pipeline

## Challenges Encountered

One of the main challenges during the project was understanding how to securely handle the API key while still allowing the Python pipeline to access it.

This was addressed by using an environment variable and `python-dotenv` instead of hardcoding the API key directly into the pipeline.

Another challenge was saving the processed dataset in Excel format because the required `openpyxl` dependency was initially unavailable. Installing the required package resolved the issue and allowed the dataset to be successfully exported to Excel.

## Conclusion

This project demonstrated how a simple ETL pipeline can turn real-time API data into a structured dataset that is ready for analysis.

The workflow successfully extracted weather data from the OpenWeather API, transformed the raw responses using Pandas, performed data quality checks then loaded the processed data into CSV and Excel formats.

The analysis showed measurable differences in temperature, humidity, wind speed and weather conditions across Lagos, London and New York at the time of collection.

The project also reinforced the importance of separating data extraction, transformation and loading into clear stages while maintaining good practices around data validation and API credential security.

## Future Improvements

The current project uses a single real-time snapshot for each city. A more advanced version could collect weather data at regular intervals and store multiple observations over time.

Potential improvements include:

* Collecting weather data automatically at scheduled intervals
* Expanding the number of cities
* Storing historical observations in a database
* Building a dashboard for monitoring weather patterns
* Adding automated error handling and logging
* Performing time-series analysis on historical weather observations
* Automating the entire pipeline using a scheduling tool

## Project Context

This project was completed as part of the Week 7 Data Pipelines & Automation internship task at AnalystLab Africa.

The project was designed to demonstrate practical understanding of ETL workflows, API data extraction, data transformation, data storage and basic analysis using Python.

**Internship:** AnalystLab Africa  
**Week:** 7  
**Focus:** Data Pipelines & Automation

---

# About Me

Hi, I'm **Ifeanyi Onyegbunam**.

I'm a Data Analyst and AI Automation Specialist with a nursing and healthcare background. I enjoy transforming raw data into meaningful insights and building dashboards and automated solutions that help people make informed decisions.

I'm particularly interested in healthcare analytics, business intelligence and workflow automation.

---

<h2 align="center">Connect With Me</h2>

<p align="center">
  <a href="https://linkedin.com/in/ifeanyi-nwamaka">LinkedIn</a> •
  <a href="https://x.com/datababyifynix">X (Twitter)</a>
</p>

---

## If you found this project helpful, consider giving it a :star: