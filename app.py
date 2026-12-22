import streamlit as st
from lookup import search

st.title("Alsatian dictionary")

word = st.text_input("Write an Alsatian word")

source =st.radio("Source",["all", "copadial", "restaure", "divital", "babelnet"])

if word != "":
    results = search(word, source, "data/sample.csv")

    if len(results) == 0:
        st.write(f"No results found for the word {word}")

    for row in results:
        st.write(f"The word {row[0]} means {row[2]} in german, {row[3]} in french in the source named {row[4]}")
