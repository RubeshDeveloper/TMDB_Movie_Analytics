
import streamlit as st
import sqlite3
import pandas as pd

from streamlit_option_menu import option_menu


# --------------------------------------------------
# 1. Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="TMDB Movie Analytics",
    page_icon="🎬",
    layout="wide"
)


# --------------------------------------------------
# 2. Custom CSS - Compact Dashboard UI
# --------------------------------------------------

st.markdown("""
<style>

/* Reduce top and side page spacing */
.block-container {
    padding-top: 1.2rem;
    padding-bottom: 1rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 100%;
}

/* Compact main title */
h1 {
    font-size: 1.8rem !important;
    padding-bottom: 0rem !important;
    margin-bottom: 0.15rem !important;
}

/* Compact section headings */
h2 {
    font-size: 1.35rem !important;
    margin-top: 0.4rem !important;
    margin-bottom: 0.2rem !important;
}

h3 {
    font-size: 1.1rem !important;
    margin-top: 0.4rem !important;
    margin-bottom: 0.4rem !important;
}

/* Reduce paragraph spacing */
p {
    margin-bottom: 0.4rem !important;
}

/* Compact horizontal divider */
hr {
    margin-top: 0.6rem !important;
    margin-bottom: 0.6rem !important;
}

/* Filter card styling */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 10px;
}

/* Metric card styling */
div[data-testid="stMetric"] {
    background-color: var(--secondary-background-color);
    border: 1px solid var(--border-color);
    padding: 12px 15px;
    border-radius: 8px;
}

/* Metric label */
div[data-testid="stMetricLabel"] {
    font-size: 0.85rem;
}

/* Metric value */
div[data-testid="stMetricValue"] {
    font-size: 1.65rem;
}

/* Compact dataframe */
div[data-testid="stDataFrame"] {
    width: 100%;
}

/* Compact button */
.stButton button {
    min-height: 38px;
    border-radius: 6px;
}

/* Keep the existing red accent colour */
.stButton button[kind="primary"] {
    border-color: #E50914;
}

/* Sidebar spacing */
section[data-testid="stSidebar"] {
    padding-top: 1rem;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. Database Configuration
# --------------------------------------------------

DB_PATH = '/content/tmdb_movies.db'


# --------------------------------------------------
# 4. Load Data from SQLite Database
# --------------------------------------------------

@st.cache_data
def load_data():

    conn = sqlite3.connect(DB_PATH)

    try:

        movies = pd.read_sql_query(
            "SELECT * FROM movies", conn
        )

        genres = pd.read_sql_query(
            "SELECT * FROM genres", conn
        )

        movie_genres = pd.read_sql_query(
            "SELECT * FROM movie_genres", conn
        )

        cast = pd.read_sql_query(
            'SELECT * FROM "cast"', conn
        )

        crew = pd.read_sql_query(
            "SELECT * FROM crew", conn
        )

        movie_keywords = pd.read_sql_query(
            "SELECT * FROM movie_keywords", conn
        )

    finally:
        conn.close()

    return movies, genres, movie_genres, cast, crew, movie_keywords


movies, genres, movie_genres, cast, crew, movie_keywords = load_data()


# --------------------------------------------------
# 5. Prepare Movie Data
# --------------------------------------------------

movies['release_year'] = (
    pd.to_datetime(
        movies['release_date'],
        errors='coerce'
    ).dt.year
)

movies['vote_average'] = pd.to_numeric(
    movies['vote_average'],
    errors='coerce'
)

valid_years = movies['release_year'].dropna()

min_year = int(valid_years.min())
max_year = int(valid_years.max())


# --------------------------------------------------
# 5.1 Prepare Filter Options
# --------------------------------------------------

# Get unique genre names
genre_options = sorted(
    genres['genre_name'].dropna().unique().tolist()
)

# Get unique language codes
language_options = ['All languages'] + sorted(
    movies['original_language'].dropna().unique().tolist()
)


# --------------------------------------------------
# 6. Initialize Session State
# --------------------------------------------------

# These variables store filter selections permanently
# during the user's Streamlit session.

if 'selected_genres' not in st.session_state:
    st.session_state.selected_genres = []

if 'selected_years' not in st.session_state:
    st.session_state.selected_years = (min_year, max_year)

if 'min_rating' not in st.session_state:
    st.session_state.min_rating = 0.0

if 'selected_language' not in st.session_state:
    st.session_state.selected_language = 'All languages'

# --------------------------------------------------
# 7. Apply Selected Filters
# --------------------------------------------------

def get_filtered_movies():

    filtered_movies = movies.copy()

    # Genre filter
    if st.session_state.selected_genres:

        selected_genre_ids = genres[
            genres['genre_name'].isin(
                st.session_state.selected_genres
            )
        ]['genre_id']

        matching_movie_ids = movie_genres[
            movie_genres['genre_id'].isin(selected_genre_ids)
        ]['movie_id'].unique()

        filtered_movies = filtered_movies[
            filtered_movies['movie_id'].isin(matching_movie_ids)
        ]

    # Release year filter
    year_start, year_end = st.session_state.selected_years

    filtered_movies = filtered_movies[
        filtered_movies['release_year'].between(
            year_start,
            year_end
        )
    ]

    # Minimum rating filter
    filtered_movies = filtered_movies[
        filtered_movies['vote_average'] >= st.session_state.min_rating
    ]

    # Language filter
    if st.session_state.selected_language != 'All languages':

        filtered_movies = filtered_movies[
            filtered_movies['original_language']
            == st.session_state.selected_language
        ]

    return filtered_movies


# --------------------------------------------------
# 8. Application Header
# --------------------------------------------------

st.title("🎬 TMDB Movie Analytics")

st.caption(
    "Explore movie data, analyze trends and discover insights."
)




# --------------------------------------------------
# 9. Sidebar Navigation
# --------------------------------------------------

with st.sidebar:

    selected_page = option_menu(
        "Main Menu",
        ["Filters", "Dashboard", "Query Explorer"],
        icons=["sliders", "bar-chart", "search"],
        menu_icon="cast",
        default_index=0
    )


# --------------------------------------------------
# 10. Filters Page
# --------------------------------------------------

if selected_page == "Filters":

    st.subheader("Movie Filters")

    # Restore widget values when returning to Filters
    if "_genre_widget" not in st.session_state:
        st.session_state["_genre_widget"] = (
            st.session_state.selected_genres
        )

    if "_year_widget" not in st.session_state:
        st.session_state["_year_widget"] = (
            st.session_state.selected_years
        )

    if "_rating_widget" not in st.session_state:
        st.session_state["_rating_widget"] = (
            st.session_state.min_rating
        )

    if "_language_widget" not in st.session_state:
        st.session_state["_language_widget"] = (
            st.session_state.selected_language
        )

    # Clear Filters
    if st.button("Clear Filters"):

        st.session_state.selected_genres = []
        st.session_state.selected_years = (min_year, max_year)
        st.session_state.min_rating = 0.0
        st.session_state.selected_language = 'All languages'

        st.session_state["_genre_widget"] = []
        st.session_state["_year_widget"] = (min_year, max_year)
        st.session_state["_rating_widget"] = 0.0
        st.session_state["_language_widget"] = 'All languages'

    # Filter controls in MAIN PAGE, not sidebar
    col1, col2 = st.columns(2)

    with col1:

        st.multiselect(
            "Select Genre(s)",
            options=genre_options,
            key="_genre_widget"
        )

        st.slider(
            "Release Year Range",
            min_value=min_year,
            max_value=max_year,
            key="_year_widget"
        )

    with col2:

        st.slider(
            "Minimum Rating",
            min_value=0.0,
            max_value=10.0,
            step=0.1,
            key="_rating_widget"
        )

        st.selectbox(
            "Select Language",
            options=language_options,
            key="_language_widget"
        )

    # Save selections
    st.session_state.selected_genres = (
        st.session_state["_genre_widget"]
    )

    st.session_state.selected_years = (
        st.session_state["_year_widget"]
    )

    st.session_state.min_rating = (
        st.session_state["_rating_widget"]
    )

    st.session_state.selected_language = (
        st.session_state["_language_widget"]
    )


# --------------------------------------------------
# 11. Dashboard and Query Explorer
# --------------------------------------------------

else:

    if "_genre_widget" in st.session_state:
        st.session_state.selected_genres = (
            st.session_state["_genre_widget"]
        )

    if "_year_widget" in st.session_state:
        st.session_state.selected_years = (
            st.session_state["_year_widget"]
        )

    if "_rating_widget" in st.session_state:
        st.session_state.min_rating = (
            st.session_state["_rating_widget"]
        )

    if "_language_widget" in st.session_state:
        st.session_state.selected_language = (
            st.session_state["_language_widget"]
        )


# Apply saved selections
filtered_movies = get_filtered_movies()


# --------------------------------------------------
# 12. Filters Page Results
# --------------------------------------------------

if selected_page == "Filters":

    st.divider()

    st.subheader("Filter Results")

    st.markdown(
        f"**{len(filtered_movies):,} matching movies** "
        f"out of **{len(movies):,} total movies**"
    )

    average_rating = filtered_movies['vote_average'].mean()

    language_count = filtered_movies[
        'original_language'
    ].nunique()

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric("Matching Movies", f"{len(filtered_movies):,}")

    with metric2:
        st.metric(
            "Average Rating",
            f"{average_rating:.1f}/10"
            if pd.notna(average_rating)
            else "N/A"
        )

    with metric3:
        st.metric("Languages", f"{language_count:,}")

    st.subheader("Filtered Movies")

    display_movies = filtered_movies[
        [
            'movie_id',
            'title',
            'release_year',
            'original_language',
            'vote_average'
        ]
    ].copy()

    display_movies.columns = [
        'Movie ID',
        'Title',
        'Year',
        'Language',
        'Rating'
    ]

    display_movies['Rating'] = (
        display_movies['Rating'].round(1)
    )

    st.dataframe(
        display_movies.sort_values(
            'Title',
            na_position='last'
        ),
        use_container_width=True,
        hide_index=True,
        column_config={
            'Movie ID': st.column_config.NumberColumn(
                'Movie ID', format='%d'
            ),
            'Title': st.column_config.TextColumn(
                'Title', width='large'
            ),
            'Year': st.column_config.NumberColumn(
                'Year', format='%d'
            ),
            'Language': st.column_config.TextColumn(
                'Language'
            ),
            'Rating': st.column_config.NumberColumn(
                'Rating', format='%.1f'
            )
        }
    )


# --------------------------------------------------
# 13. Dashboard Page
# --------------------------------------------------


elif selected_page == "Dashboard":

    st.title("TMDB Movie Dashboard")

  # KPI cards (st.metric) for: total movies, total genres represented,(1)
  #total actors, and average rating—all reflecting the current filter selection.
#**********************************************************************


    # Get movie IDs from the filtered movies
    filtered_movie_ids = filtered_movies['movie_id'].unique()

    # 1. Total Movies
    total_movies = len(filtered_movies)

    # 2. Total Genres represented in filtered movies
    filtered_movie_genres = movie_genres[
        movie_genres['movie_id'].isin(filtered_movie_ids)
    ]

    total_genres = filtered_movie_genres['genre_id'].nunique()

    # 3. Total Actors in filtered movies
    filtered_cast = cast[
        cast['movie_id'].isin(filtered_movie_ids)
    ]

    total_actors = filtered_cast['person_id'].nunique()

    # 4. Average Rating
    average_rating = filtered_movies['vote_average'].mean()

    # Display KPI cards(1)****************************
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        label="Total Movies",
        value=f"{total_movies:,}"
    )

    col2.metric(
        label="Total Genres",
        value=f"{total_genres:,}"
    )

    col3.metric(
        label="Total Actors",
        value=f"{total_actors:,}"
    )

    col4.metric(
        label="Average Rating",
        value=f"{average_rating:.2f}" if pd.notna(average_rating) else "N/A"
    )

    # Top 10 movies by revenue (bar chart) for the filtered selection.(2)
    #**********************************************************************



    st.subheader("Top 10 Movies by Revenue")

    # Remove movies with unavailable revenue (0)
    revenue_data = filtered_movies[
        filtered_movies['revenue'] > 0
    ].copy()

    # Sort movies by revenue from highest to lowest
    top_10_revenue = revenue_data.sort_values(
        by='revenue',
        ascending=False
    ).head(10)

    # Display the bar chart
    if not top_10_revenue.empty:

        st.bar_chart(
            top_10_revenue.set_index('title')['revenue'],
            x_label="Movie Title",
            y_label="Revenue"
        )

    else:
        st.info("No movies with valid revenue found for the selected filters.")

            # Insight 1: Top movie by revenue
    if not top_10_revenue.empty:

        highest_revenue_movie = top_10_revenue.iloc[0]

        st.caption(
            f"Insight: **{highest_revenue_movie['title']}** "
            f"generated the highest revenue of "
            f"**${highest_revenue_movie['revenue']:,.0f}** "
            f"among the selected movies."
        )


    # Genre distribution (pie/donut or bar chart) for the filtered selection.(3)
    #**********************************************************************


    st.subheader("Genre Distribution")

    # Get genre records for filtered movies
    filtered_movie_genres = movie_genres[
        movie_genres['movie_id'].isin(filtered_movies['movie_id'])
    ]

      # Merge with genres table to get genre names
    genre_distribution = filtered_movie_genres.merge(
        genres,
        on='genre_id',
        how='left'
    )

     # Count unique movies in each genre
    genre_counts = (
        genre_distribution
        .groupby('genre_name')['movie_id']
        .nunique()
        .reset_index(name='movie_count')
        .sort_values(by='movie_count', ascending=False)
    )

     # Display genre distribution
    if not genre_counts.empty:

        st.bar_chart(
            genre_counts.set_index('genre_name')['movie_count'],
            x_label="Genre",
            y_label="Number of Movies"
        )

    else:
        st.info("No genre data available for the selected filters.")

# Insights **********************************
    st.subheader("Insights")

    # Prepare revenue data for filtered movies
    insight_data = filtered_movies[
        filtered_movies['revenue'] > 0
    ].copy()

    if not insight_data.empty:

        # Get genre information for filtered movies
        insight_genres = insight_data[
            ['movie_id', 'revenue']
        ].merge(
            movie_genres,
            on='movie_id',
            how='inner'
        ).merge(
            genres,
            on='genre_id',
            how='left'
        )

        # Calculate total revenue by genre
        revenue_by_genre = (
            insight_genres
            .groupby('genre_name')['revenue']
            .sum()
            .reset_index()
            .sort_values(by='revenue', ascending=False)
        )

        # Get the highest-grossing genre
        top_genre = revenue_by_genre.iloc[0]

        st.write(
            f"The highest-grossing genre in this selection is "
            f"**{top_genre['genre_name']}**, with total revenue of "
            f"**${top_genre['revenue']:,.0f}**."
        )

    else:
        st.info("No revenue data available to generate insights.")

       # Insight: Most represented genre*********************
    if not genre_counts.empty:

        top_genre_count = genre_counts.iloc[0]

        st.caption(
            f"Insight: **{top_genre_count['genre_name']}** is the most represented genre, "
            f"appearing in **{top_genre_count['movie_count']:,} movies** "
            f"within the current selection."
        )



    #Budget vs revenue scatter plot for the filtered selection.(4)
    #**********************************************************************


    st.subheader("Budget vs Revenue")

    # Prepare filtered movie data
    budget_revenue_data = filtered_movies[
        (filtered_movies['budget'] > 0) &
        (filtered_movies['revenue'] > 0)
    ].copy()

    # Display scatter plot
    if not budget_revenue_data.empty:

        st.scatter_chart(
            budget_revenue_data,
            x='budget',
            y='revenue',
            x_label="Movie Budget",
            y_label="Movie Revenue"
        )

    else:
        st.info("No movies with valid budget and revenue found for the selected filters.")

  # Insight: Correlation between budget and revenue**************
    if len(budget_revenue_data) >= 2:

        correlation = budget_revenue_data['budget'].corr(
            budget_revenue_data['revenue']
        )

        if correlation >= 0.7:
            strength = "strong positive"
        elif correlation >= 0.3:
            strength = "moderate positive"
        elif correlation > 0:
            strength = "weak positive"
        elif correlation <= -0.7:
            strength = "strong negative"
        elif correlation <= -0.3:
            strength = "moderate negative"
        elif correlation < 0:
            strength = "weak negative"
        else:
            strength = "no"

        st.caption(
            f"Insight: Budget and revenue have a **{strength} correlation** "
            f"(r = **{correlation:.2f}**) in the current selection."
        )

    else:
        st.caption(
            "Insight: At least two movies with valid budget and revenue "
            "are required to calculate correlation."
        )

# --------------------------------------------------
# 14. Query Explorer Page
# --------------------------------------------------

# creating the saved SQL queries and dropdown.

elif selected_page == "Query Explorer":

    st.title("SQL Query Explorer")

    st.write(
        "Select a saved SQL query to explore movie data, "
        "view results and understand key insights."
    )

    # --------------------------------------------------
    # Step 14.1: Define saved SQL queries
    # --------------------------------------------------

    saved_queries = {

        "Q1 - Action Movies Released After 2015": """
            SELECT m.title, m.release_date
            FROM movies m
            INNER JOIN movie_genres mg
                ON m.movie_id = mg.movie_id
            INNER JOIN genres g
                ON mg.genre_id = g.genre_id
            WHERE m.release_date > '2015-12-31'
              AND g.genre_name = 'Action'
            ORDER BY m.release_date
        """,

        "Q2 - Top 10 Highest-Grossing Movies by Genre": """
            SELECT m.title, m.revenue, g.genre_name
            FROM movies m
            JOIN movie_genres mg
                ON m.movie_id = mg.movie_id
            JOIN genres g
                ON mg.genre_id = g.genre_id
            ORDER BY m.revenue DESC
            LIMIT 10
        """,

        "Q3 - Average Budget and Revenue by Genre": """
            SELECT
                g.genre_name,
                AVG(m.budget) AS avg_budget,
                AVG(m.revenue) AS avg_revenue
            FROM movies m
            JOIN movie_genres mg
                ON m.movie_id = mg.movie_id
            JOIN genres g
                ON mg.genre_id = g.genre_id
            GROUP BY g.genre_name
            ORDER BY avg_revenue DESC
        """,

        "Q4 - Top 10 Actors by Movie Count": """
            SELECT
                actor_name,
                COUNT(movie_id) AS movie_count
            FROM "cast"
            GROUP BY actor_name
            ORDER BY movie_count DESC
            LIMIT 10
        """,

        "Q5 - Directors with More Than 3 Movies": """
            SELECT
                person_name AS director_name,
                COUNT(movie_id) AS movie_count
            FROM crew
            WHERE job = 'Director'
            GROUP BY person_name
            HAVING COUNT(movie_id) > 3
            ORDER BY movie_count DESC
        """,

        "Q6 - Top 10 Most Used Keywords": """
            SELECT
                keyword_name,
                COUNT(movie_id) AS movie_count
            FROM movie_keywords
            GROUP BY keyword_name
            ORDER BY movie_count DESC
            LIMIT 10
        """,

        "Q7 - High Budget but Below-Average Revenue": """
            SELECT title, budget, revenue
            FROM movies
            WHERE budget > (
                SELECT AVG(budget)
                FROM movies
                WHERE budget > 0
            )
            AND revenue < (
                SELECT AVG(revenue)
                FROM movies
                WHERE revenue > 0
            )
            AND budget > 0
            AND revenue > 0
        """,

        "Q8 - Actors in Christopher Nolan Movies": """
         SELECT
        c.actor_name,
        COUNT(DISTINCT c.movie_id) AS movie_count
        FROM "cast" c
        JOIN crew cr
        ON c.movie_id = cr.movie_id
        WHERE cr.person_name = 'Christopher Nolan'
        AND cr.job = 'Director'
        GROUP BY c.actor_name
        ORDER BY movie_count DESC, c.actor_name
        """,

        "Q9 - Genre with Highest Average Rating": """
            SELECT
                g.genre_name,
                COUNT(DISTINCT m.movie_id) AS movie_count,
                AVG(m.vote_average) AS avg_rating
            FROM movies m
            JOIN movie_genres mg
                ON m.movie_id = mg.movie_id
            JOIN genres g
                ON mg.genre_id = g.genre_id
            GROUP BY g.genre_name
            HAVING COUNT(DISTINCT m.movie_id) >= 20
            ORDER BY avg_rating DESC
            LIMIT 1
        """,

        "Q10 - Top 10 Movies by Keyword Count": """
            SELECT
                m.title,
                COUNT(mk.keyword_id) AS keyword_count
            FROM movies m
            JOIN movie_keywords mk
                ON m.movie_id = mk.movie_id
            GROUP BY m.movie_id, m.title
            ORDER BY keyword_count DESC
            LIMIT 10
        """
    }

    # --------------------------------------------------
    # Step 14.2: Create query dropdown
    # --------------------------------------------------

    selected_query = st.selectbox(
        "Select a SQL Query",
        options=list(saved_queries.keys())
    )

    st.write("**Selected Query:**", selected_query)


    # --------------------------------------------------
    # Step 14.3: Execute selected SQL query
    # --------------------------------------------------

    query_conn = sqlite3.connect(DB_PATH)

    try:
        query_result = pd.read_sql_query(
            saved_queries[selected_query],
            query_conn
        )
    finally:
        query_conn.close()

    # --------------------------------------------------
    # Step 14.4: Display query results
    # --------------------------------------------------

    st.subheader("Query Results")

    st.write(f"**{len(query_result):,} records found**")

    if not query_result.empty:

        # Display query results
        st.dataframe(
            query_result,
            use_container_width=True,
            hide_index=True
        )

        # --------------------------------------------------
        # Step 14.5: Display chart based on selected query
        # --------------------------------------------------

        st.subheader("Query Visualization")

        # Q1 - Action Movies Released After 2015
        if selected_query == "Q1 - Action Movies Released After 2015":

            chart_data = query_result.copy()

            chart_data["release_year"] = pd.to_datetime(
                chart_data["release_date"]
            ).dt.year

            yearly_counts = (
                chart_data.groupby("release_year")
                .size()
                .reset_index(name="movie_count")
            )

            st.bar_chart(
                yearly_counts,
                x="release_year",
                y="movie_count"
            )

            st.info(
                f"Insight: The query returned {len(query_result)} "
                "Action movies released after 2015."
            )

        # Q2 - Top 10 Highest-Grossing Movies by Genre
        elif selected_query == "Q2 - Top 10 Highest-Grossing Movies by Genre":

            chart_data = query_result.set_index("title")[["revenue"]]

            st.bar_chart(chart_data)

            st.info(
                f"Insight: The highest revenue among these movies is "
                f"${query_result['revenue'].max():,.0f}."
            )

        # Q3 - Average Budget and Revenue by Genre
        elif selected_query == "Q3 - Average Budget and Revenue by Genre":

            chart_data = query_result.set_index("genre_name")[
                ["avg_budget", "avg_revenue"]
            ]

            st.bar_chart(chart_data)

            st.info(
                "Insight: This chart compares the average movie budget "
                "and average revenue across different genres."
            )

        # Q4 - Top 10 Actors by Movie Count
        elif selected_query == "Q4 - Top 10 Actors by Movie Count":

            chart_data = query_result.set_index("actor_name")[
                ["movie_count"]
            ]

            st.bar_chart(chart_data)

            st.info(
                f"Insight: {query_result.iloc[0]['actor_name']} "
                f"has appeared in the most movies "
                f"({query_result.iloc[0]['movie_count']})."
            )

        # Q5 - Directors with More Than 3 Movies
        elif selected_query == "Q5 - Directors with More Than 3 Movies":

            chart_data = query_result.set_index("director_name")[
                ["movie_count"]
            ]

            st.bar_chart(chart_data)

            st.info(
                f"Insight: {len(query_result)} directors have directed "
                "more than 3 movies."
            )

        # Q6 - Top 10 Most Used Keywords
        elif selected_query == "Q6 - Top 10 Most Used Keywords":

            chart_data = query_result.set_index("keyword_name")[
                ["movie_count"]
            ]

            st.bar_chart(chart_data)

            st.info(
                f"Insight: '{query_result.iloc[0]['keyword_name']}' "
                "is the most frequently used keyword in the results."
            )

        # Q7 - High Budget but Below-Average Revenue
        elif selected_query == "Q7 - High Budget but Below-Average Revenue":

            st.scatter_chart(
                query_result,
                x="budget",
                y="revenue"
            )

            st.info(
                f"Insight: {len(query_result)} movies have a budget "
                "above the average but revenue below the average."
            )

        # Q8 - Actors in Christopher Nolan Movies
        elif selected_query == "Q8 - Actors in Christopher Nolan Movies":

            chart_data = query_result.set_index("actor_name")[
                ["movie_count"]
            ]

            st.bar_chart(chart_data)

            st.info(
                f"Insight: {query_result.iloc[0]['actor_name']} "
                "appeared in the most Christopher Nolan movies "
                f"({query_result.iloc[0]['movie_count']})."
            )

        # Q9 - Genre with Highest Average Rating
        elif selected_query == "Q9 - Genre with Highest Average Rating":

            chart_data = query_result.set_index("genre_name")[
                ["avg_rating"]
            ]

            st.bar_chart(chart_data)

            st.info(
                f"Insight: {query_result.iloc[0]['genre_name']} "
                f"has the highest average rating of "
                f"{query_result.iloc[0]['avg_rating']:.2f}/10 "
                "among genres with at least 20 movies."
            )

        # Q10 - Top 10 Movies by Keyword Count
        elif selected_query == "Q10 - Top 10 Movies by Keyword Count":

            chart_data = query_result.set_index("title")[
                ["keyword_count"]
            ]

            st.bar_chart(chart_data)

            st.info(
                f"Insight: '{query_result.iloc[0]['title']}' "
                "has the highest number of keywords "
                f"({query_result.iloc[0]['keyword_count']})."
            )

    else:
        st.info("No records found for this query.")






