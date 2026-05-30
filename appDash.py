import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv('dashboard_data.csv')


st.set_page_config(
    page_title="Book  Dashboard",
    page_icon="📚",
    layout="wide"
)
st.markdown(
    """
    <div style="background-color: #f0f0f0; padding: 24px; border-radius: 10px;">
        <h1 style="color: #333;">📚 Book  Dashboard</h1>
       
    </div>
    """,
    unsafe_allow_html=True
 )
def format_bar_chart(fig, hover_template, x_title=""):

    fig.update_layout(
        height=900,

        font=dict(
            size=22,
            color="black"
        ),

        xaxis_title="",
        yaxis_title="",

        yaxis=dict(
            autorange="reversed",
            tickfont=dict(
                size=20,
                color="black"
            )
        ),

       

        xaxis=dict(
            tickfont=dict(
                size=20,
                color="black"
            )
        )
    )

    fig.update_traces(
        textposition="inside",
        textfont=dict(
            size=22,
            color="White"
        ),
        hovertemplate=hover_template
    )

    return fig
# =========================
# METRICS
# =========================

col1, col2, col3, col4 = st.columns(4)


col1.metric(
    " 📚 Books",
    f"{df['Book-Title'].nunique():,}",
    
)

col2.metric(
    "👤 Users",
    f"{df['User-ID'].nunique():,}"
)

col3.metric(
    "⭐ Total Ratings",
    f"{df['Book-Rating'].count():,}"

)

col4.metric(
    "✍️ Authors",
    f"{df['Book-Author'].nunique():,}"
)

st.divider()

#======== FILTERS ========

st.sidebar.markdown(
    "<h2 style='font-size:28px;'>Filters</h2>",
    unsafe_allow_html=True
)


selected_year = st.sidebar.slider(
    "Books Published Period",

    1980,
    2024,
    (1980, 2024)
)

df_filtered = df[
    (df['Year-Of-Publication'] >= selected_year[0]) &
    (df['Year-Of-Publication'] <= selected_year[1])
]

if df_filtered.empty:
    st.warning(
        "No books found for the selected years."
    )
    st.stop()




# =========================
# TOP AUTHORS
# =========================
st.markdown("""
<h2 style='font-size:34px;'>
Top 10 Authors by Number of Books
</h2>
""", unsafe_allow_html=True)

top_authors = (
    df_filtered
    .groupby("Book-Author")["Book-Title"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

top_authors.columns = [
    "Author",
    "Books"
]

fig = px.bar(
    top_authors,
    x="Books",
    y="Author",
    orientation="h",
    text="Books"
)

fig = format_bar_chart(
    fig,
    "<b>Author:</b> %{y}<br><b>Books:</b> %{x:,}<extra></extra>",
   
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.markdown("""
<h2 style='font-size:34px;'>
Publishers with the Most Books
</h2>
""", unsafe_allow_html=True)

top_publishers = (
    df_filtered
    .groupby("Publisher")["ISBN"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

fig2 = px.bar(
    x=top_publishers.values,
    y=top_publishers.index,
    orientation="h",
    text=top_publishers.values
)

fig2 = format_bar_chart(
    fig2,
    "<b>Publisher:</b> %{y}<br><b>Books:</b> %{x:,}<extra></extra>",
    
)

st.plotly_chart(
    fig2,
    use_container_width=True
)
# =========================
# BOOKS PUBLISHED OVER TIME
# =========================

st.markdown("""
<h2 style='font-size:34px;'>
Books Published Over Time
</h2>
""", unsafe_allow_html=True)

books_by_year = (
    df_filtered
    .groupby("Year-Of-Publication")["ISBN"]
    .nunique()
    .reset_index(name="Books")
    .sort_values("Year-Of-Publication")
)

fig_year = px.line(
    books_by_year,
    x="Year-Of-Publication",
    y="Books",
    markers=True
)

fig_year.update_layout(
    height=700,
    font=dict(
        size=22,
        color="black"
    ),
    xaxis_title="",
    yaxis_title="",
    xaxis=dict(
        tickfont=dict(size=18)
    ),
    yaxis=dict(
        tickfont=dict(size=18)
    )
)

fig_year.update_traces(
    hovertemplate=
    "<b>Year:</b> %{x}<br>" +
    "<b>Books:</b> %{y:,}<extra></extra>"
)

st.plotly_chart(
    fig_year,
    use_container_width=True,
    key="books_over_time"
)

#
# =========================
# RATING CATEGORIES
# =========================

st.markdown("""
<h2 style='font-size:34px;'>
Rating Categories
</h2>
""", unsafe_allow_html=True)

rating_categories = pd.DataFrame({
    'Category': [
        'Poor (1-3)',
        'Average (4-6)',
        'Good (7-8)',
        'Excellent (9-10)'
    ],
    'Count': [
        df_filtered[
            (df_filtered['Book-Rating'] >= 1) &
            (df_filtered['Book-Rating'] <= 3)
        ].shape[0],

        df_filtered[
            (df_filtered['Book-Rating'] >= 4) &
            (df_filtered['Book-Rating'] <= 6)
        ].shape[0],

        df_filtered[
            (df_filtered['Book-Rating'] >= 7) &
            (df_filtered['Book-Rating'] <= 8)
        ].shape[0],

        df_filtered[
            (df_filtered['Book-Rating'] >= 9) &
            (df_filtered['Book-Rating'] <= 10)
        ].shape[0]
    ]
})

fig3 = px.pie(
    rating_categories,
    values='Count',
    names='Category',
    hole=0.45
)

fig3.update_traces(
    textinfo='percent+label',
    textfont=dict(
        size=24,
        color='black'
    ),
    hovertemplate=
    "<b>Category:</b> %{label}<br>" +
    "<b>Ratings:</b> %{value:,}<br>" +
    "<b>Percentage:</b> %{percent}<extra></extra>"
)

fig3.update_layout(
    height=750,
    font=dict(
        size=22,
        color='black'
    ),
    legend_title="Rating Category",
    legend=dict(
        font=dict(
            size=18,
            color='black'
        )
    )
)
st.plotly_chart(
    fig3,
    use_container_width=True
)

st.divider()

# =========================
# TOP BOOKS


st.markdown("""
<h2 style='font-size:34px;'>
Top 10 Books with Positive Ratings (7–10)
</h2>
""", unsafe_allow_html=True)

top_books = (
    df_filtered[df_filtered["Book-Rating"] >= 7]
    .groupby("Book-Title")
    .size()
    .sort_values(ascending=False)
    .head(10)
    .reset_index(name="Positive Ratings")
)

fig_books = px.bar(
    top_books,
    x="Positive Ratings",
    y="Book-Title",
    orientation="h",
    text="Positive Ratings"
)

fig_books = format_bar_chart(
    fig_books,
    "<b>Book:</b> %{y}<br><b>Positive Ratings:</b> %{x:,}<extra></extra>",
    "Number of Positive Ratings (7-10)"
)

st.plotly_chart(
    fig_books,
    use_container_width=True
)
st.divider()


