# -*- coding: utf-8 -*-
# Time: 2026/4/16 13:56
# Author: 李寒霜
# File: app.py
# Software: PyCharm
import streamlit as st
from openai import OpenAI
import config
# 1. 这里填你刚才申请的钥匙
client = OpenAI(
    api_key=config.api_key,
    base_url=config.base_url  # 注意结尾有斜杠
)

st.set_page_config(page_title="AI口语陪练", page_icon="🤖")
# 2. 网页标题
st.title("🤖 AI 雅思口语陪练")
st.write("跟我说英语，AI帮你改语法、换高级词汇！")

# 3. 用户输入框
user_input = st.text_area("在这里输入你想说的英语句子：", "I very like play games.")

# 4. 点击按钮触发AI
if st.button("让AI帮我润色"):
    if user_input:
        with st.spinner("AI老师正在思考..."):
            # 这里是关键：我们告诉大模型该怎么回话
            response = client.chat.completions.create(
                model="glm-4-flash", # 调用模型
                messages=[
                    {"role": "system", "content": "你是一个严格的英语语法老师。用户输入英语后，你不仅要改正语法错误，还要把句子里的普通词汇替换成更高级的雅思词汇，最后给出中文解释。"},
                    {"role": "user", "content": user_input}
                ],
                stream=False
            )
            result = response.choices[0].message.content
            st.success("AI帮你改好啦：")
            st.write(result)
    else:
        st.warning("请输入一点内容呀！")