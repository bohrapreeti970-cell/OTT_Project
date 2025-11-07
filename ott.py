# =====================================================
# 🎬 Movie & Series Data Analysis App using Streamlit
# =====================================================

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------------------------------
# ⚙️ Page Configuration
# -----------------------------------------------------
st.set_page_config(page_title="Movie & Series Dashboard", page_icon="🎬", layout="wide")

st.title("🎥 Movie & Series Data Analysis Dashboard")
st.markdown("Explore movie and series statistics interactively using **Pandas**, **NumPy**, and **Streamlit**.")

# -----------------------------------------------------
# 📊 Create Local DataFrame (Static Data)
# -----------------------------------------------------
data = pd.DataFrame({
    "Title": ["Stranger Things", "Money Heist", "The Gray Man", "Enola Holmes", 
              "Wednesday", "Beef", "3 Body Problem"],
    "Type": ["Series", "Series", "Movie", "Movie", "Series", "Movie", "Series"],
    "Genre": ["Sci-Fi", "Crime", "Action", "Mystery", "Comedy", "Comedy", "Sci-Fi"],
    "Rating": [8.9, 8.4, 7.0, 7.3, 9.9, 7.5, 8.2],
    "Duration (min)": [50, 45, 122, 120, 47, 116, 60],
    "Views_millions": [25, 30, 15, 10, 28, 20, 18],
    "Actor": ["Millie Bobby Brown", "Álvaro Morte", "Ryan Gosling", 
              "Millie Bobby Brown", "Jenna Ortega", "Chris Hemsworth", "Henry Cavill"]
})

# -----------------------------------------------------
# 🔍 Search Bar
# -----------------------------------------------------
st.sidebar.header("🔍 Search Options")

search_type = st.sidebar.selectbox("Search by:", ["Title", "Type", "Genre", "Actor"])
search_query = st.sidebar.text_input(f"Enter {search_type} name:")

if search_query:
    filtered_df = data[data[search_type].str.contains(search_query, case=False, na=False)]
    if not filtered_df.empty:
        st.subheader(f"Results for {search_type}: **{search_query}**")
        st.dataframe(filtered_df)
    else:
        st.warning(f"No results found for '{search_query}' in {search_type}.")
else:
    st.info("Type something in the sidebar to search 🔎")

# -----------------------------------------------------
# 🧮 Statistical Summary
# -----------------------------------------------------
st.subheader("📈 Statistical Summary")
st.write(data.describe())

# -----------------------------------------------------
# 🎭 Genre Count
# -----------------------------------------------------
st.subheader("🎭 Number of Shows per Genre")
genre_count = data["Genre"].value_counts()
st.bar_chart(genre_count)

# -----------------------------------------------------
# ⏱️ Average Duration by Type
# -----------------------------------------------------
st.subheader("⏱️ Average Duration by Type")
avg_duration = data.groupby("Type")["Duration (min)"].mean()
st.bar_chart(avg_duration)

# -----------------------------------------------------
# ⭐ Rating Analysis (NumPy)
# -----------------------------------------------------
ratings = np.array(data["Rating"])
st.subheader("⭐ Rating Statistics")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Mean Rating", round(np.mean(ratings), 2))
col2.metric("Median Rating", round(np.median(ratings), 2))
col3.metric("Highest Rating", np.max(ratings))
col4.metric("Lowest Rating", np.min(ratings))

# -----------------------------------------------------
# 📉 Chart: Rating vs Duration
# -----------------------------------------------------
st.subheader("📉 Rating vs Duration")
fig, ax = plt.subplots()
ax.plot(data["Rating"], data["Duration (min)"], marker='o', color='purple', linestyle='-')
ax.set_xlabel("Rating")
ax.set_ylabel("Duration (min)")
ax.set_title("Rating vs Duration Chart")
st.pyplot(fig)

# -----------------------------------------------------
# 🎬 Genre-Specific Data
# -----------------------------------------------------
st.subheader("🎞️ Genre-Based Filter")
selected_genre = st.selectbox("Select Genre:", sorted(data["Genre"].unique()))
genre_data = data[data["Genre"] == selected_genre]
st.dataframe(genre_data)

# -----------------------------------------------------
# 🏆 Insights
# -----------------------------------------------------
st.markdown("### 🏆 Highlights")
st.write("**Most Favourite Genre:** Sci-Fi 🚀")
st.write("**Most Watched Series:** Money Heist 💰")
st.success("✅ Analysis Completed Successfully!")
