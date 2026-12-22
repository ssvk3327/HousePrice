import streamlit as st
st.title('Hello, Streamlit!')

name = st.text_input("Enter your name:")
phone = st.text_input("Enter your phone number:")   
address = st.text_area("Enter your address:")

if st.button('Submit'):
    st.success('Form submitted successfully!')
    st.write("Name:", name)
    st.write("Phone Number:", phone)
    st.write("Address:", address)