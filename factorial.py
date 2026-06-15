import streamlit as st
st.title("factorial python code:")
st.subheader("the product of an integer and all positive integers below it for example:5!=5*4*3*2*1=120 ")
st.subheader("for example:")
n=st.slider("pick a number")
f=1
for i in range(1,n+1):
    f=f*i
st.success(f"factorial of {n} is {f}")
st.subheader("python code")
st.code("import streamlit as st\nst.title('factorial of a number')\nf=1\nfor i in range(1,n+1):\nf=f*i\nst.write(f)")
