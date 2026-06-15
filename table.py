import streamlit as st
st.title("table python code")
st.subheader("this code give you table of a number")
t1=st.slider("pick a number")
if st.button("TABLE"):
    for i in range(1,11):
        st.write(i*t1)
st.subheader("python code")
st.code("import streamlit as st\nst.title('table python code')\nt1=st.slider('pick a number')\nif st.button('TABLE'):\nfor i in range(1,11):\nst.write(i*t1)")
        
