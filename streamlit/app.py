import streamlit as st
import pandas as pd
st.title("hello,stream")
st.write("this is my first streamlit app.")

st.header("this is a header")
st.subheader("this is a subheader")
st.text("this is a plain text")
st.markdown("this is **markdown** text.")

data = {'colum1':[1,2,3,],'colum2':[4,5,6]}
df = pd.DataFrame(data)
st.dataframe(df)
st.table(df)

import matplotlib.pyplot as plt
fig, ax =plt.subplots()
ax.plot([1,2,3],[4,5,6])
st.pyplot(fig)