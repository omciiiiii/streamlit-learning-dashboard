# -*- coding: utf-8 -*-
"""我的第一个 Streamlit 应用：学习数据看板

功能：
1. 侧边栏交互（科目筛选、成绩权重调节）
2. 指标卡（平均分、最高分、及格率）
3. 原生图表（柱状图、折线图）
4. CSV 上传与自定义计算
"""

import pandas as pd
import streamlit as st

st.set_page_config(page_title="学习数据看板", page_icon="📊", layout="wide")

# ---------------- 示例数据 ----------------
DEFAULT_DATA = pd.DataFrame(
    {
        "科目": ["高等数学", "线性代数", "概率论", "Python", "数据结构", "英语"],
        "平时分": [88, 92, 85, 95, 90, 87],
        "期末分": [76, 84, 79, 93, 88, 81],
        "学分": [5, 3, 3, 4, 4, 3],
    }
)


@st.cache_data
def load_default() -> pd.DataFrame:
    return DEFAULT_DATA.copy()


def grade_level(score: float) -> str:
    if score >= 90:
        return "优秀"
    if score >= 80:
        return "良好"
    if score >= 70:
        return "中等"
    if score >= 60:
        return "及格"
    return "不及格"


# ---------------- 侧边栏 ----------------
st.sidebar.header("⚙️ 参数设置")
uploaded = st.sidebar.file_uploader("上传成绩 CSV（可选）", type=["csv"])
if uploaded is not None:
    try:
        df = pd.read_csv(uploaded)
        st.sidebar.success("已使用上传的数据")
    except Exception as exc:  # noqa: BLE001
        st.sidebar.error(f"读取失败，已回退到示例数据：{exc}")
        df = load_default()
else:
    df = load_default()

required_cols = {"科目", "平时分", "期末分", "学分"}
if not required_cols.issubset(df.columns):
    st.warning("数据缺少必要列（科目 / 平时分 / 期末分 / 学分），已回退到示例数据。")
    df = load_default()

all_subjects = df["科目"].tolist()
picked = st.sidebar.multiselect("选择科目", all_subjects, default=all_subjects)

weight = st.sidebar.slider("平时分占比（%）", 0, 100, 40, step=5)

# ---------------- 数据计算 ----------------
view = df[df["科目"].isin(picked)].copy()
view["总评"] = (view["平时分"] * weight + view["期末分"] * (100 - weight)) / 100
view["总评"] = view["总评"].round(1)
view["等级"] = view["总评"].apply(grade_level)

# ---------------- 页面主体 ----------------
st.title("📊 学习数据看板")
st.caption("一个用 Streamlit 搭建的交互式成绩分析小应用 · 支持上传 CSV 自定义数据")

if view.empty:
    st.info("请在上方至少选择一个科目。")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("平均总评", f"{view['总评'].mean():.1f}")
c2.metric("最高总评", f"{view['总评'].max():.1f}", view.loc[view["总评"].idxmax(), "科目"])
c3.metric("最低总评", f"{view['总评'].min():.1f}", view.loc[view["总评"].idxmin(), "科目"])
pass_rate = (view["总评"] >= 60).mean() * 100
c4.metric("及格率", f"{pass_rate:.0f}%")

tab1, tab2, tab3 = st.tabs(["📈 成绩图表", "📋 数据明细", "🧮 加权计算"])

with tab1:
    left, right = st.columns(2)
    with left:
        st.subheader("各科总评")
        st.bar_chart(view.set_index("科目")[["总评"]])
    with right:
        st.subheader("平时分 vs 期末分")
        st.line_chart(view.set_index("科目")[["平时分", "期末分"]])

with tab2:
    st.subheader("明细表")
    st.dataframe(
        view[["科目", "平时分", "期末分", "学分", "总评", "等级"]],
        use_container_width=True,
        hide_index=True,
    )
    gpa_map = {"优秀": 4.0, "良好": 3.5, "中等": 3.0, "及格": 2.0, "不及格": 0.0}
    credits = view["学分"].sum()
    gpa = (view["等级"].map(gpa_map) * view["学分"]).sum() / credits if credits else 0
    st.success(f"所选科目共 {credits:.0f} 学分，加权 GPA 约 **{gpa:.2f}**（4.0 制，仅供参考）")

with tab3:
    st.subheader("自定义加权计算")
    a, b = st.columns(2)
    usual = a.number_input("平时分", 0.0, 100.0, 85.0, step=0.5)
    final = b.number_input("期末分", 0.0, 100.0, 80.0, step=0.5)
    total = round(usual * weight / 100 + final * (100 - weight) / 100, 1)
    st.metric("按当前权重的总评", f"{total}", grade_level(total))

st.divider()
st.caption("Made with ❤️ using Streamlit")
