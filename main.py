# Eric Reid
# HSC 4933 Final Project
# November 2026
# Gonorrhea Incidence Trends in Hillsborough County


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
        linewidth = 2,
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
ax.set_xlabel("Year")
ax.set_ylabel("Gonorrhea incidence rates per 100,000")
ax.set_title("Gonorrhea incidence trends in Hillsborough county")
ax.set_xticks(range(2015, 2026))
ax.legend()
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
            linewidth = 2,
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
ax.set_xlabel("Year")
ax.set_ylabel("Incidence rates per 100,000")
ax.set_title("Pre- and Post-pandemic trends in Hillsborough county")
ax.set_xticks(range(2015, 2026))
ax.legend()
ax.grid(alpha=0.3)

# Save graph
fig.tight_layout()
fig.savefig("regression_trends.png", dpi=300)
plt.show()