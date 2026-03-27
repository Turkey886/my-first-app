import streamlit as st
st.title("我的第一个外网小工具")
st.write("部署成功啦！")
name = st.text_input("输入你的名字")
if name:
    st.success(f"你好{name}!")
    