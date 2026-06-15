import streamlit as st
st.title("check prime number")
n=st.slider("pick anumber",1,1000)
f=0
for i in range(1,n+1):
    if n%i==0:
        f=f+1
if f==2:
    st.success("PRIME")
else:
    st.success(" NOT PRIME")
st.subheader("python code")
st.code("import streamlit as st\nst.title('check prime number')\nst.slider('pick anumber',1,1000)\nf=0\nfor i in range(1,n+1):\nif n%i==0:\nf=f+1\nif f==2:\nst.success('PRIME')\nelse:\nst.success('NOT PRIME')")
