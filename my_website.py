import streamlit as st

st.set_page_config(page_title="MyWeb", layout="wide")
with st.container():
    st.subheader("I am a tweenager who likes to do math I will teach you trigonometry")
    st.write("Lets get started!")
with st.container():
    st.write("---")
    left_column, right_column = st.columns(2)
    with left_column:
        st.header("Trigonometry is related to triangles")
        st.write("There are 3 main functions sine,cosine and tangent.")
        st.write("Before I go to explain them I need to tell you about")
        
