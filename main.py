# Eric Reid
# HSC 4933 Final Project
# November 2026
# Gonorrhea Incidence Trends in Hillsborough County
# Script: main.py
# Contact: reid333@usf.edu
# Description: Analyzes reported incidence trends among
# adults aged 18 - 24 and 35 - 44 in Hillsborough County
# from 2015 - 2025 using descriptive stats, linear
# regression and segmented regression





# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import statsmodels.api as sm



# Load excel data
young_df = pd.read_excel(
    "Hillsborough-FL_Data.xlsx",
    header=2
)

older_df = pd.read_excel(
    "Hillsborough-FL_Data (1).xlsx",
    header=2
)

#Clean the datasets and keep only year and county rate
young_df = young_df[["Data Year", "Rate"]].copy()
older_df = older_df[["Data Year", "Rate"]].copy()

# Renaming columns for easier use
young_df.columns = ["year", "rate"]
older_df.columns =["year", "rate"]

# Establish the age groups for analysis
young_df["age_group"] = "18-24"
older_df["age_group"] = "35-44"

#Combines the datasets
df = pd.concat([young_df, older_df], ignore_index=True)

# Keep only years 2015-2025
df = df[(df["year"] >= 2015) & (df["year"] <= 2025)].copy()

# Get rid of missing values
df = df.dropna(subset=["year", "rate"])

# Label the pandemic periods
df["period"] = np.select(
    [
        df["year"] < 2020,
        df["year"] == 2020,
        df["year"] > 2020
    ],
    [
        "Pre-pandemic",
        "Transition",
        "Post-pandemic"
    ],
    default="Unknown"
)

#sort by age group and year
df = df.sort_values(["age_group", "year"])

# Save cleaned dataset
df.to_csv("gonnorrhea_clean.csv", index=False)

# Display results
print("\nCleaned Dataset:")
print(df.to_string(index=False))

print("\nNumber of observations:", len(df))
print("\nMissing values:")
print(df.isna().sum())




# Descriptive statistics
# Exclude 2020 from pre/post comparisons
analysis_df = df[df["year"] != 2020].copy()

# Calculate descriptive statistics by age group and period
summary = analysis_df.groupby(
    ["age_group", "period"]
)["rate"].agg(["mean", "min", "max", "std"])

print("\nDescriptive Statistics:")
print(summary.round(2))

# Calculate the percentage change in average rates
for age in ["18-24", "35-44"]:
    group = analysis_df[
        analysis_df["age_group"] == age
    ]

    pre_mean = group[
        group["period"] == "Pre-pandemic"
    ]["rate"].mean()

    post_mean = group[
        group["period"] == "Post-pandemic"
    ]["rate"].mean()

    percent_change = ((post_mean - pre_mean) / pre_mean) * 100

    print(f"\nAge Group: {age}")
    print(f"Pre-pandemic mean: {pre_mean:.2f}")
    print(f"Post-pandemic mean: {post_mean:.2f}")
    print(f"Percent change: {percent_change:.2f}%")

# Save summary
summary.to_csv("descriptive_stats.csv")

# Creating figure for incidence rate
fig, ax = plt.subplots(figsize=(10, 6))

# Plot annual rates for each age group
for age in ["18-24", "35-44"]:
    group = df[df["age_group"] == age]

    ax.plot(
        group["year"],
        group["rate"],
        marker = "o",
        linewidth = 3,
        label = f"Ages {age}"
 )

# Mark 2020 as the transition year
ax.axvline(
    x = 2020,
    color = "grey",
    linestyle = "--",
    label = "2020 Transition"
)

#Adding graph labels
ax.set_xlabel("Year", fontsize=14)
ax.set_ylabel("Gonorrhea incidence rate per 100,000", fontsize=14)
ax.set_title("Gonorrhea Incidence Trends in Hillsborough County", fontsize=16)
ax.set_xticks(range(2015, 2026))
ax.legend(fontsize=12)
ax.grid(alpha=0.3)

# Save graph
fig.tight_layout()
fig.savefig("Gonorrhea_incidence_trends.png", dpi=300)

# Display graph
plt.show()

# Pre and post pandemic linear regression
# Creating graph
fig, ax = plt.subplots(figsize=(10, 6))

# Analyzes each group seperately
for age in ["18-24", "35-44"]:
    group = analysis_df[analysis_df["age_group"] == age]

    # Analyze each period seperately
    for period in ["Pre-pandemic", "Post-pandemic"]:
        data = group[group["period"] == period]

        # Perform OLS regression
        X = sm.add_constant(data["year"])
        model = sm.OLS(data["rate"], X).fit()

        # Create regression line
        x_line = np.linspace(
            data["year"].min(),
            data["year"].max(),
            100
        )

        y_line = (model.params["const"] + model.params["year"] * x_line)

        # Plot observations
        ax.scatter(
            data["year"],
            data["rate"],
        )

        # Plot regression line
        ax.plot(
            x_line,
            y_line,
            linewidth = 3,
            label = f"Ages {age}, {period}"
        )

        # Print regression results
        print(f"\nAges {age} - {period}")
        print(f"Slope: {model.params['year']:.2f}")
        print(f"R-Squared: {model.rsquared:.3f}")

# Mark transition year
ax.axvline(
    x = 2020,
    color = "grey",
    linestyle = "--",
    label = "2020 Transition"
)

# Format graph
ax.set_xlabel("Year", fontsize=14)
ax.set_ylabel("Incidence rates per 100,000", fontsize=14)
ax.set_title("Pre- and Post-pandemic trends in Hillsborough county", fontsize=16)
ax.set_xticks(range(2015, 2026))
ax.legend(fontsize=10)
ax.grid(alpha=0.3)

# Save graph
fig.tight_layout()
fig.savefig("regression_trends.png", dpi=300)
plt.show()



# Export regression results to csv
# Create empty list to store regression results
regression_results = []

# Loop through both age groups
for age in ["18-24", "35-44"]:

    #Loop through pre and post-pandemic
    for period in ["Pre-pandemic", "Post-pandemic"]:

        # Filter data by age group and pandemic period
        data = analysis_df[
            (analysis_df["age_group"] == age) &
            (analysis_df["period"] == period)
        ]

        # Add constant to include intercept
        X = sm.add_constant(data["year"])

        # Fit the OLS regression model
        model = sm.OLS(data["rate"], X).fit()

        # Store the slope and R^2 for each model
        regression_results.append({
            "Age Group": age,
            "Period": period,
            "Slope": round(model.params["year"], 2),
            "R-Squared": round(model.rsquared, 3)
        })

# Convert regression results into dataframe
regression_df = pd.DataFrame(regression_results)

# Export regression results to CSV file
regression_df.to_csv("regression_results.csv", index=False)

# Display results
print(regression_df)



# Segmented regression analysis
#Creating a copy of the analysis dataset
segmented_df = analysis_df.copy()

# Calculate the number of years before or after 2020
segmented_df["time"] = segmented_df["year"] - 2020

# Assign 0 to pre-pandemic years and 1 to post-pandemic years
segmented_df["post"] = (
    segmented_df["year"] > 2020
).astype(int)

# Create interaction variable to measure the change in slope
segmented_df["time_post"] = (
    segmented_df["time"] * segmented_df["post"]
)

# Create list to store results
segmented_results = []

# Loop through both age groups
for age in ["18-24", "35-44"]:
    # Filter data by age group
    data = segmented_df[
        segmented_df["age_group"] == age
    ]

    # Select independent variables and add an intercept
    X = sm.add_constant(
        data[["time", "post", "time_post"]])

    # Fit OLS regression model
    model = sm.OLS(data["rate"], X).fit()

    # Display regression summary
    print(f"\nSegmented Regression: Ages {age}")
    print(model.summary())

    # Calculate pre-pandemic slope
    pre_slope = model.params["time"]

    # Calculate post-pandemic slope
    post_slope = pre_slope + model.params["time_post"]

    # Calculate change in slope
    slope_change = model.params["time_post"]

    # Display slopes and change in slope
    print(f"Pre-pandemic slope: {pre_slope:.2f}")
    print(f"Post-pandemic slope: {post_slope:.2f}")
    print(f"Change in slope: {slope_change:.2f}")


    # Store results before moving to next age group
    segmented_results.append({
        "Age Group": age,
        "Pre-pandemic slope": round(pre_slope, 2),
        "Post-pandemic slope": round(post_slope, 2),
        "Change in slope": round(slope_change, 2),
        "P-Value": round(model.pvalues["time_post"], 4),
        "R-Squared": round(model.rsquared, 3)
     })

# Export segmented results
# Convert results to dataframe
segmented_results_df = pd.DataFrame(segmented_results)

# Export results to CSV file
segmented_results_df.to_csv("segmented_results.csv", index=False)

#Display final results
print("\nSegmented regression results:")
print(segmented_results_df.to_string(index=False))


# Creating table for all results
# List for storing final results
final_results = []

for age in ["18-24", "35-44"]:

    # Filter data by age group
    data = analysis_df[
        analysis_df["age_group"] == age
    ]

    # Calculate mean incidence for each period
    pre_mean = data[
        data["period"] == "Pre-pandemic"
    ]["rate"].mean()

    post_mean = data[
        data["period"] == "Post-pandemic"
    ]["rate"].mean()

    # Calculate percentage change for mean incidence
    percent_change = (post_mean - pre_mean) / pre_mean * 100

    #Select segmented regression results for each age group
    regression = segmented_results_df[
        segmented_results_df["Age Group"] == age
    ].iloc[0]

    # Combine descriptive and regression results
    final_results.append({
        "Age Group": age,
        "Pre-pandemic Mean": round(pre_mean, 2),
        "Post-pandemic Mean": round(post_mean, 2),
        "Percent Change": round(percent_change, 2),
        "Pre-pandemic Slope": regression["Pre-pandemic slope"],
        "Post-pandemic Slope": regression["Post-pandemic slope"],
        "Change in Slope": regression["Change in slope"],
        "P-Value": regression["P-Value"],
        "R-Squared": regression["R-Squared"]
    })

# Convert final results to dataframe and export final table
final_results_df = pd.DataFrame(final_results)
final_results_df.to_csv("final_results.csv", index=False)

#Display table
print("\nFinal regression results:")
print(final_results_df.to_string(index=False))
