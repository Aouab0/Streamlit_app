import streamlit as st
st.write("Bonjour, créons une app ensemble")
nom = st.text_input("Quel est votre nom ?")
if nom : 
    st.success(f"Bonjour {nom} ! Bienvenue sur Streamlit")
age = st.slider('select your age', 0, 100, 25)
list = ['SAR', 'LIDAR', 'OPTIQUE']
expertise = st.radio('Select your Expertise',list)