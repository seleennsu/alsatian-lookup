import streamlit as st
from lookup import search, count_by_source

sample = "data/sample.csv"

st.title("Alsatian dictionary")

word = st.sidebar.text_input("Write a word")

language = st.sidebar.radio("Search in", ["alsatian", "german", "french"], horizontal=True)
source =st.sidebar.radio("Source",["all", "copadial", "restaure", "divital", "babelnet"], horizontal=True)


if word != "":
    results = search(word, source, sample, language)

    st.metric("Results", len(results))

    if len(results) == 0:
        st.write(f"No results found for the word {word}")
    else:
        alsatian_column = []
        german_column = []
        french_column = []
        source_column = []
        for row in results:
            alsatian_column.append(row[0])
            if row[2] == "":
                german_column.append("None")
            else:
                german_column.append(row[2])
            if row[3] == "":
                french_column.append("None")
            else:
                french_column.append((row[3]))

            source_column.append(row[4])
        st.table({"Alsatian": alsatian_column, "German": german_column, "French": french_column, "Source": source_column})

st.subheader("Words per source in the sample")

names, counts = count_by_source(sample)
st.bar_chart({"Source": names, "Words": counts}, x="Source", y="Words")