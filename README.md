🤖 AI 英语口语陪练 | 实战项目



项目简介

这是一个基于 Streamlit 和 智谱AI（GLM-4-Flash）搭建的轻量级英语学习助手。

专门面向简历筛选和 Python 后端实习面试设计，实现了大模型 API 的工程化调用与 Prompt 优化。



技术栈

\- Python 3.13

\- Streamlit (Web UI)

\- OpenAI SDK (兼容智谱AI接口)

\- Git / GitHub 版本管理



功能演示

输入口语化、有语法错误的句子（如：I very like play games.），AI 将返回：

1\. 语法修正后的标准英语。

2\. 替换为雅思/托福高级词汇的润色版本。

3\. 中文释义。


![运行截图](demo.png?v=2)






如何运行（代码已脱敏）

1\. 克隆仓库

2\. 安装依赖：`pip install -r requirements.txt`

3\. 在根目录创建 `config.py`，填入：

&#x20;  ```python

&#x20;  api\_key="你的智谱Key"

&#x20;  base\_url="https://open.bigmodel.cn/api/paas/v4/"

