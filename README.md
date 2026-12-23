# 📊 学习数据看板 (Learning Dashboard)

一个基于 **Streamlit** 的交互式 Web 应用示例，用于演示 Streamlit 的核心能力并部署在 Streamlit Community Cloud 上。

## ✨ 功能

- **侧边栏交互**：科目多选、平时分权重滑块、CSV 上传
- **指标卡**：平均总评、最高/最低分、及格率
- **原生图表**：柱状图（各科总评）与折线图（平时分 vs 期末分）
- **数据明细表**：含等级换算与加权 GPA 估算
- **自定义计算**：输入平时分/期末分即时计算总评与等级

## 🚀 本地运行

```bash
pip install -r requirements.txt
streamlit run app.py
```

## ☁️ 在线部署

本项目通过 GitHub 仓库连接到 [Streamlit Community Cloud](https://share.streamlit.io)，
主文件为 `app.py`，依赖见 `requirements.txt`。

## 📁 项目结构

```
.
├── app.py            # 应用主文件
├── requirements.txt  # 依赖
└── README.md
```
