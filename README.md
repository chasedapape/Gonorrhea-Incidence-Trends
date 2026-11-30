# Gonorrhea Incidence Trends in Hillsborough County (2015–2025)

## Project Overview
This project examines reported gonorrhea incidence rates among adults ages 18–24 and 35–44 in Hillsborough County, Florida, before and after the onset of COVID-19.

## Data Source
Florida Department of Health – FL Health CHARTS.

## Methods
Python was used to clean and analyze annual incidence data from 2015–2025.

The analysis included:
- Data cleaning and preparation
- Descriptive statistics
- Percentage changes in mean incidence rates
- Ordinary least squares (OLS) linear regression
- Segmented regression
- Data visualization

The analysis periods were 2015–2019 and 2021–2025, with 2020 treated as a transition year and excluded from regression analyses.

## Key Findings
- Ages 18–24 consistently had higher reported incidence rates.
- Average incidence increased by 17.62% among ages 18–24 and 72.07% among ages 35–44 between the two periods.
- Ages 18–24 experienced a statistically significant change in slope (p = 0.0008).
- Ages 35–44 did not experience a statistically significant change in slope (p = 0.1922).

## Limitations
The analysis was limited by the small number of annual observations and potential changes in testing and reporting practices. The findings do not establish causation.

## Tools
- Python
- pandas
- NumPy
- Matplotlib
- statsmodels
- openpyxl

## Running the Project
1. Download the repository.
2. Install the required Python libraries.
3. Run main.py with both original Excel datasets in the same directory.
4. The program generates cleaned data, statistical results, and visualizations.

## Author
Eric Reid
University of South Florida
HSC 4933 – Python for Health Analytics
November 2026

## References

- Cleveland Clinic. (2024). *Gonorrhea*. https://my.clevelandclinic.org/health/diseases/4217-gonorrhea#additional-common-questions

- Sentís, A., et al. (2021). The impact of the COVID-19 pandemic on sexually transmitted infections surveillance data: Incidence drop or artefact? *BMC Public Health, 21*, 1637. https://pmc.ncbi.nlm.nih.gov/articles/PMC8423330/

- Florida Department of Health. (n.d.). *FL Health CHARTS: Sexually Transmitted Diseases Data Viewer*. https://www.flhealthcharts.gov/ChartsDashboards/rdPage.aspx?rdReport=STD.Dataviewer

- Impact of covid-19 on stis | STI statistics | CDC. CDC. (2024, November 12). https://www.cdc.gov/sti-statistics/about/impact-of-covid-19.html 

## Troubleshooting

- If a required package is missing, run:
  `pip install pandas numpy matplotlib statsmodels openpyxl`
- Ensure both original Excel datasets are located in the same directory as main.py.
- Close each graph window to allow the script to continue running.
- Verify that the dataset filenames match those specified in the script.
