import streamlit as st
st.title("odd-even python code:")
st.subheader("this code check the number you pick is even or odd\nfor example")
a1=st.slider("pick a number")
b=st.button("CHECK")
if b:
    if a1%2==0:
       st.success(f"{int(a1)} is even")
    else:
        st.success(f"{int(a1)} is odd")
st.subheader("python code")
st.code("import streamlit as st\nst.slider('enter a number')\nst.button('CHECK')\nif a1%2==0:\nst.success(f'{int(a1)} is even')\nelse:\nst.success(f'{int(a1)} is odd')")
