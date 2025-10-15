import streamlit as st
name=st.text_input("enter your name.")
st.write (f"Hello,{name}!")

# Buttons, checkboxes, and selectors

if st. button("click me"):
    st.write("button clicked!")

if st.checkbox("check me"):
    st.write("checkboc selected!")

option=st.selectbox("choose one", ["option 1", "option 2"])
st.write(f"your selected {option}")

#slider 
age=st.slider ("select your age" ,0,100,25)
st.write(f"your age is{age}")

from PIL import Image
img = Image.open("WhatsApp Image 2024-11-24 at 9.43.13 AM.jpeg")
st.image(img, caption="sample image")
st.video("WhatsApp Video 2024-07-18 at 11.32.44_20cbf7d7.mp4")


st.title("form example") 

with st.form("my_form")
   name = st.text=input("enter your name :")
   age=st.slider("select your age :,0,100,25")
   submit_botton=st.form.submit_button("submit")

   if submit_button:
       st.success(f)

      # multiselect example
      st.title("multiselect and Radio button")
   
   # multiselect
   options = st multiselect(
       "choose your favorite programing language :",
       ["phthon", "javascript", "c++", "java", "ruby", "oo"],
   )

   if options 
    st.write(f"your selected: {','.join option,}")

    # Radio Button
    color =st.radio(
       "choose your favorite color :",
       ["read", "green", "blue", "yellow",]
    )
    st.write(f"your favorite color is {color}.")
