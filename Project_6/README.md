# TMDB Movies Dataset Analysis

## 📌 Overview

This project analyzes a dataset from **The Movie Database (TMDB)** to uncover insights about movies’ **profitability, popularity trends, genres, and production companies**.
 The analysis focuses on calculating financial metrics, visualizing popularity and voting patterns, and exploring the relationships between movie characteristics and performance.

------

## 📂 Dataset Description

- **Source**: TMDB movie dataset (CSV format).
- **Key Features**:
  - **Title** – Movie name.
  - **Budget** – Production cost in USD.
  - **Revenue** – Total earnings in USD.
  - **Genres** – Movie genres (Action, Drama, Comedy, etc.).
  - **Popularity** – Popularity score from TMDB.
  - **Vote Average** – Average rating (0–10 scale).
  - **Release Date** – Date of movie release.
  - **Production Companies** – Studios involved in production.
  - **Keywords** – Key descriptive tags for the movie.

------

## 🔄 Data Preparation Steps

1. **Data Cleaning**
   - Dropped irrelevant or unimportant columns.
   - Handled missing data and standardized formats.
2. **Data Transformation**
   - Calculated **Net Profit** = Revenue − Budget.
   - Computed **Return on Investment (ROI)** = Net Profit ÷ Budget.
   - Converted `genres` column into a list format for analysis.
   - Changed `release_date` column to proper datetime format.
3. **Feature Engineering**
   - Extracted **release year** and **release month** for trend analysis.

------

## 📊 Analysis Conducted

### 1. **Financial Performance**

- **Net Profit per Movie** – Identified most and least profitable films.
- **ROI Calculation** – Determined return ratios for better comparison across budgets.
- **Top 10 Movies by Profit** – Ranked movies based on financial success.

### 2. **Popularity & Ratings Trends**

- **Popularity by Release Year** – Trends in movie buzz over time.
- **Vote Average by Release Year** – Changes in audience ratings over decades.
- **Popularity vs. Vote Average** – Relationship between ratings and popularity.

### 3. **Genre Analysis**

- Popularity distribution by genre.
- Seasonal genre popularity using release months.

### 4. **Revenue Patterns**

- **Revenue by Release Month** – Identified high-earning months for movie releases.

### 5. **Production Insights**

- **Top 10 Production Companies** – Studios with the most box office success.
- **Top 10 Keywords** – Common themes linked with profitable movies.

------

## 💡 Insights

- Summer and holiday seasons show **higher average revenues**.
- Certain genres (e.g., Action, Adventure) dominate **popularity rankings**.
- High ratings don’t always translate to high popularity.
- A small group of production companies controls most blockbuster hits.

------

## 📌 Recommendations

- Studios should **strategically release** big-budget movies during high-earning months.
- Independent filmmakers can target **niche genres** that have steady popularity but less competition.
- Marketing teams should note that **buzz (popularity)** can be independent of critical acclaim (vote average).

------

## ✅ Conclusion

This analysis provides valuable insights into **movie profitability drivers, audience trends, and seasonal effects**, helping filmmakers, investors, and marketers make data-driven decisions.