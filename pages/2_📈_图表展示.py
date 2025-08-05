import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="图表展示", page_icon="📈", layout="wide")

# 页面标题
st.title("📈 图表展示")

# 创建示例数据
@st.cache_data
def create_sample_data():
    np.random.seed(42)
    n = 1000
    
    data = pd.DataFrame({
        'x': np.random.randn(n),
        'y': np.random.randn(n),
        'category': np.random.choice(['A', 'B', 'C', 'D'], n),
        'size': np.random.randint(10, 100, n),
        'value': np.random.exponential(2, n)
    })
    
    return data

df = create_sample_data()

# 图表类型选择
chart_type = st.selectbox(
    "选择图表类型",
    ["散点图", "直方图", "箱线图", "热力图", "3D散点图"]
)

# 图表展示区域
col1, col2 = st.columns([3, 1])

with col2:
    st.subheader("图表设置")
    
    x_column = st.selectbox("X轴", df.columns, index=0)
    y_column = st.selectbox("Y轴", df.columns, index=1)
    color_column = st.selectbox("颜色分类", ['None'] + list(df.columns), index=0)
    
    show_trend = st.checkbox("显示趋势线", value=False)
    chart_height = st.slider("图表高度", 400, 800, 600)

with col1:
    if chart_type == "散点图":
        if color_column != 'None':
            fig = px.scatter(df, x=x_column, y=y_column, 
                           color=color_column, size='size',
                           hover_data=['value'])
        else:
            fig = px.scatter(df, x=x_column, y=y_column, size='size')
        
        if show_trend:
            fig.add_traces(px.scatter(df, x=x_column, y=y_column, trendline="ols").data[1])
        
        fig.update_layout(height=chart_height)
        st.plotly_chart(fig, use_container_width=True)
    
    elif chart_type == "直方图":
        fig = px.histogram(df, x=x_column, color=color_column if color_column != 'None' else None,
                          marginal="box", hover_data=df.columns)
        fig.update_layout(height=chart_height)
        st.plotly_chart(fig, use_container_width=True)
    
    elif chart_type == "箱线图":
        fig = px.box(df, x=color_column if color_column != 'None' else None, 
                    y=y_column, points="all")
        fig.update_layout(height=chart_height)
        st.plotly_chart(fig, use_container_width=True)
    
    elif chart_type == "热力图":
        # 创建相关性矩阵
        corr_matrix = df.select_dtypes(include=[np.number]).corr()
        fig = px.imshow(corr_matrix, text_auto=True, aspect="auto")
        fig.update_layout(height=chart_height)
        st.plotly_chart(fig, use_container_width=True)
    
    elif chart_type == "3D散点图":
        fig = px.scatter_3d(df, x=x_column, y=y_column, z='value',
                           color=color_column if color_column != 'None' else None,
                           size='size')
        fig.update_layout(height=chart_height)
        st.plotly_chart(fig, use_container_width=True)

# 交互式图表创建器
st.divider()
st.subheader("📊 交互式图表创建器")

# 自定义数据输入
st.markdown("### 自定义数据")
col1, col2 = st.columns(2)

with col1:
    num_points = st.number_input("数据点数量", min_value=10, max_value=10000, value=100)
    x_min = st.number_input("X最小值", value=0)
    x_max = st.number_input("X最大值", value=100)

with col2:
    y_func = st.selectbox("Y函数", ["线性", "二次", "正弦", "指数", "随机"])
    noise_level = st.slider("噪声水平", 0.0, 10.0, 1.0)

# 生成自定义数据
x = np.linspace(x_min, x_max, num_points)
if y_func == "线性":
    y = 2 * x + 5
elif y_func == "二次":
    y = 0.1 * x**2 + 2 * x + 5
elif y_func == "正弦":
    y = 10 * np.sin(0.1 * x) + 50
elif y_func == "指数":
    y = np.exp(0.01 * x)
else:  # 随机
    y = np.random.randn(num_points) * 50 + 50

# 添加噪声
y = y + np.random.randn(len(y)) * noise_level

custom_df = pd.DataFrame({'x': x, 'y': y})

# 显示图表
fig_custom = px.line(custom_df, x='x', y='y', title=f'{y_func}函数图表')
st.plotly_chart(fig_custom, use_container_width=True)

# 数据下载
csv = custom_df.to_csv(index=False)
st.download_button(
    label="📥 下载生成的数据",
    data=csv,
    file_name=f"{y_func}_data.csv",
    mime="text/csv"
)