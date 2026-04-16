import altair as alt
import pandas as pd
import streamlit as st
from numpy.random import default_rng as rng

# Title of the app
st.title("graphique")

title = st.text_input("Enter your name", "")

df = pd.DataFrame(rng(0).standard_normal((200, 3)), columns=["a", "b", "c"])
chart = (
    alt.Chart(df)
    .mark_circle()
    .encode(x="a", y="b", size="c", color="c", tooltip=["a", "b", "c"])
)

st.write(chart)