import streamlit as st

st.title("🎈 My new app in streamlit!")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)

x = st.slider("Slider",1.0,10.0,step=0.2)
x

# map to steps #1 to #10
z = range(2,10)
y = st.select_slider("Slider #2", z)
y