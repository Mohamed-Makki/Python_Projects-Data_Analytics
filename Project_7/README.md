# Roller Coaster Analysis

## 📌 Overview

This project explores a dataset containing **roller coaster information** from various locations around the world.
 The goal is to **understand, prepare, and analyze** the data to answer interesting questions, such as identifying the locations with the **fastest roller coasters**.

------

## 📂 Dataset Description

- **Source**: CSV dataset of roller coaster specifications.
- **Key Features**:
  - **Name** – The roller coaster’s name.
  - **Location** – Where it is situated (city/country).
  - **Speed** – Maximum speed (in km/h or mph).
  - **Height** – Maximum height of the ride.
  - **Length** – Total track length.
  - **Type** – Steel, wooden, or hybrid coaster.
  - **Year Opened** – The year the ride started operating.

------

## 🔄 Data Preparation Steps

1. **Data Cleaning**
   - Removed duplicates and irrelevant entries.
   - Standardized column names.
   - Fixed inconsistent units (e.g., speed in mph vs. km/h).
2. **Feature Understanding**
   - Explored each attribute to understand its meaning and range.
   - Identified missing or incorrect values and handled them appropriately.
3. **Feature Relationships**
   - Investigated correlations between **speed, height, length**, and **year opened**.
   - Compared coaster specifications across different locations.

------

## ❓ Key Question Investigated

**"What are the locations with the fastest roller coasters (minimum of 10 coasters)?"**

- Grouped data by location.
- Calculated average maximum speed for locations with at least **10 roller coasters**.
- Ranked and displayed the **top fastest locations**.

------

## 💡 Insights

- Certain regions are known for consistently **high-speed coasters**, often found in large amusement parks.
- The relationship between speed and height is generally positive — taller rides often have higher speeds.
- Themed entertainment hubs tend to invest in faster rides to attract thrill-seekers.

------

## 📌 Recommendations

- **Park investors** can target locations with lower average coaster speeds to introduce record-breaking rides.
- **Tourism boards** can leverage high-speed coaster statistics for promotional campaigns.
- Future studies could explore **safety measures vs. speed limits** in different countries.

------

## ✅ Conclusion

The analysis identifies the **top-performing locations** in terms of roller coaster speed and reveals patterns that connect ride specifications with geographical trends.
 This insight can help amusement park developers, tourism agencies, and thrill ride enthusiasts better understand the **global roller coaster landscape**.