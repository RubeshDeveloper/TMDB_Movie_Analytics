# TMDB Movie Analytics Project

## Project Overview

The **TMDB Movie Analytics** project is an end-to-end Data Analytics project that explores movie data to identify trends, understand audience preferences, analyze movie performance, and discover insights using Python, SQL, Pandas, and data visualization techniques.

The project covers the complete data analytics workflow, including data cleaning, database management, SQL analysis, exploratory data analysis (EDA), data visualization, and the development of an interactive Streamlit dashboard.

The analysis is performed on a dataset containing **2,503 movies**, along with related genre, cast, crew, and keyword information.

## Project Objectives

- Clean and prepare movie datasets for analysis.
- Store and manage structured movie data using SQLite.
- Perform SQL queries to answer business-related analytical questions.
- Use Pandas for exploratory data analysis and statistical analysis.
- Identify trends in movie budgets, revenue, popularity, ratings, and genres.
- Create meaningful visualizations to communicate analytical findings.
- Develop an interactive Streamlit application for exploring movie data.

## Technologies and Tools Used

| Technology / Tool | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development and execution of notebooks |
| Jupyter Notebook | Data analysis and documentation |
| SQLite | Relational database management |
| SQL | Data querying and analysis |
| Pandas | Data cleaning, manipulation and analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |
| Plotly | Interactive data visualization |
| Streamlit | Interactive analytics application |
| Streamlit Option Menu | Application page navigation |
| Git & GitHub | Version control and project hosting |

## Python Libraries Used

- `pandas` – Data manipulation and analysis.
- `sqlite3` – Connecting to and querying the SQLite database.
- `matplotlib` – Creating charts and graphs.
- `seaborn` – Statistical visualizations.
- `plotly` – Interactive charts and visualizations.
- `streamlit` – Building the interactive web application.
- `streamlit-option-menu` – Navigation menu for the Streamlit application.
- `numpy` – Numerical operations where required.

## Dataset and Database

The project uses a TMDB movie dataset containing approximately 2,500 movie records.

The data is organized into six relational tables in an SQLite database.

| Table | Description | Records |
|---|---|---:|
| movies | Movie details and financial information | 2,503 |
| genres | Movie genre information | 19 |
| movie_genres | Movie-to-genre relationships | 6,878 |
| cast | Actor and movie information | 24,902 |
| crew | Crew and production information | 7,289 |
| movie_keywords | Movie keyword information | 41,681 |

The database contains information such as movie titles, release dates, budgets, revenue, popularity, ratings, genres, cast members, crew members, and keywords.

**Data Cleaning Consideration:**

Budget and revenue values recorded as zero are treated as unknown or unavailable values rather than actual zero-value financial figures. These values are excluded from relevant financial analyses to avoid misleading conclusions, while the original raw data is preserved.

## Project Workflow

### 1. Data Cleaning and Preparation

Notebook: `01_data_cleaning.ipynb`

- Loaded and explored the raw movie datasets.
- Examined missing values and duplicate records.
- Checked data types and inconsistencies.
- Handled missing and invalid values.
- Investigated zero budget and revenue values.
- Prepared cleaned datasets for database storage and further analysis.

### 2. SQL Analysis

Notebook: `02_sql_analysis.ipynb`

Performed 10 SQL-based analytical queries using SQLite.

Analysis included:

- Action movies released after 2015.
- Top 10 highest-grossing movies by genre.
- Average budget and revenue by genre.
- Top 10 actors by movie count.
- Directors with more than three movies.
- Most frequently used movie keywords.
- High-budget movies with below-average revenue.
- Actors appearing in Christopher Nolan movies.
- Genre with the highest average rating.
- Top 10 movies by keyword count.

### 3. Pandas Analysis

Notebook: `03_pandas_analysis.ipynb`

Performed exploratory data analysis using Pandas to understand movie characteristics and identify patterns.

Analysis covered:

- Movie and genre distributions.
- Average movie ratings.
- Movie popularity.
- Budget and revenue analysis.
- Actor performance.
- Genre-wise analysis.
- Release-year trends.
- Duplicate movie titles.
- Relationships between different numerical variables.

### 4. Data Visualization

Notebook: `04_visualizations.ipynb`

Created visualizations to communicate important findings and relationships.

Visualizations included:

- Budget distribution.
- Runtime distribution and outlier analysis.
- Movie rating distribution.
- Budget vs. revenue relationship.
- Popularity vs. vote count.
- Movie releases over time.
- Correlation analysis.
- Genre-wise and decade-wise analysis.

### 5. Interactive Streamlit Application

File: `app.py`

Developed a three-page interactive application using Streamlit and SQLite.

**Page 1 — Filters**

- Filter movies by genre.
- Select release-year range.
- Set minimum movie rating.
- Filter by original language.
- View matching movie counts and summary metrics.
- Display filtered movie records.
- Clear selected filters.
- Maintain filter selections when navigating between pages.

**Page 2 — Dashboard**

Displays key performance indicators:

- Total Movies.
- Total Genres.
- Total Actors.
- Average Rating.

Visualizations include:

- Top 10 Movies by Revenue.
- Genre Distribution.
- Budget vs. Revenue.

Includes short analytical insights to help understand the visualizations.

**Page 3 — Query Explorer**

- Dropdown containing 10 saved SQL queries.
- Execute the selected SQL query.
- Display query results using `st.dataframe`.
- Generate a corresponding chart for each query.
- Display a short insight below each chart.

The Query Explorer operates independently of the Filters page.

## Top 5 Overall Insights and Recommendations

### 1. Movie Budget and Revenue Relationship

**Insight:**

The correlation between movie budget and revenue is approximately **0.67**, indicating a moderate positive relationship.

Movies with higher production budgets generally tend to generate higher revenue.

**Recommendation:**

Production companies can consider budget as one factor when planning movie investments. However, a higher budget does not guarantee commercial success, so other factors such as genre, audience interest, and marketing should also be considered.

### 2. Genre-wise Movie Ratings

**Insight:**

War movies have an average rating of approximately **7.36**, followed by History movies at approximately **7.34**.

These genres show comparatively high average ratings among genres with sufficient movie records.

**Recommendation:**

Movie producers and analysts can explore audience preferences for War and History movies when evaluating potential movie genres. Average ratings should be considered alongside the number of ratings and movie counts.

### 3. Most Represented Movie Genres

**Insight:**

Drama is the most represented genre, with **937 movies**, followed by Action with 808 and Comedy with 762 movies.

**Recommendation:**

Drama, Action, and Comedy represent a significant portion of the dataset. Further analysis of revenue and ratings within these genres can help identify which genres perform well commercially and with audiences.

### 4. Science Fiction and Movie Popularity

**Insight:**

Science Fiction has the highest average popularity score of approximately **21.26** when using the primary genre classification in the analysis.

**Recommendation:**

Science Fiction movies are worth exploring for audience-interest trends. However, popularity should not be treated as equivalent to revenue or audience ratings.

### 5. Relationship Between Revenue and Audience Engagement

**Insight:**

Revenue and vote count have a positive correlation of approximately **0.61**. Popularity and vote count have a weaker positive correlation of approximately **0.36**.

This indicates that higher-revenue movies tend to receive more votes, while popularity scores have a less consistent relationship with vote counts.

**Recommendation:**

Movie performance should be evaluated using multiple indicators, including revenue, popularity, vote count, and average rating, rather than relying on a single metric.


## How to Run the Project

### Prerequisites

- Python 3.x
- Google Colab or Jupyter Notebook
- Required Python libraries
- SQLite database file

### Install Required Libraries

```bash
pip install pandas matplotlib seaborn plotly streamlit streamlit-option-menu
```

### Run the Notebooks

1. Open the project notebooks in Google Colab or Jupyter Notebook.
2. Ensure the required CSV files and SQLite database are available.
3. Execute the notebooks in the following order:

   - `01_data_cleaning.ipynb`
   - `02_sql_analysis.ipynb`
   - `03_pandas_analysis.ipynb`
   - `04_visualizations.ipynb`

### Run the Streamlit Application

Ensure that the SQLite database is available at the database path configured in `app.py`.

Run the application using:

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

## Skills Demonstrated

- Data Cleaning and Data Preprocessing
- Exploratory Data Analysis (EDA)
- Python Programming
- SQL Query Writing
- SQLite Database Management
- Data Manipulation using Pandas
- Statistical Analysis
- Data Visualization
- Correlation Analysis
- Insight Generation and Recommendations
- Interactive Dashboard Development
- Git and GitHub

## Conclusion

This project demonstrates an end-to-end data analytics workflow, from raw data preparation and database management to analytical querying, visualization, and interactive dashboard development.

By combining Python, SQL, Pandas, and Streamlit, the project transforms movie data into meaningful insights that support better understanding of movie trends, financial performance, genre preferences, and audience engagement.

---

**Project Name:** TMDB Movie Analytics  
**Tools:** Python | SQL | Pandas | SQLite | Matplotlib | Seaborn | Plotly | Streamlit
