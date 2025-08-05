import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="数据分析", page_icon="📊", layout="wide")

# 页面标题
st.title("📊 数据分析")

# 侧边栏控件
st.sidebar.header("数据筛选")

# 生成或加载数据
@st.cache_data
def load_sample_data():
    """生成示例数据"""
    np.random.seed(42)
    dates = pd.date_range('2023-01-01', periods=100, freq='D')
    
    data = pd.DataFrame({
        '日期': dates,
        '销售额': np.random.randint(1000, 10000, 100),
        '成本': np.random.randint(500, 5000, 100),
        '访客数': np.random.randint(100, 1000, 100),
        '订单数': np.random.randint(10, 100, 100),
        '产品类别': np.random.choice(['电子产品', '服装', '家居', '食品'], 100)
    })
    
    data['利润'] = data['销售额'] - data['成本']
    data['转化率'] = data['订单数'] / data['访客数']
    
    return data

# 加载数据
df = load_sample_data()

# 侧边栏筛选器
with st.sidebar:
    st.subheader("筛选条件")
    
    # 日期范围选择
    date_range = st.date_input(
        "选择日期范围",
        value=(df['日期'].min(), df['日期'].max()),
        min_value=df['日期'].min(),
        max_value=df['日期'].max()
    )
    
    # 产品类别筛选
    categories = st.multiselect(
        "选择产品类别",
        options=df['产品类别'].unique(),
        default=df['产品类别'].unique()
    )
    
    # 数值筛选
    min_sales = st.slider("最小销售额", 0, int(df['销售额'].max()), 0)
    
    # 应用筛选
    if len(date_range) == 2:
        filtered_df = df[
            (df['日期'] >= pd.Timestamp(date_range[0])) & 
            (df['日期'] <= pd.Timestamp(date_range[1])) &
            (df['产品类别'].isin(categories)) &
            (df['销售额'] >= min_sales)
        ]
    else:
        filtered_df = df[df['产品类别'].isin(categories) & (df['销售额'] >= min_sales)]

# 主要内容区域
tab1, tab2, tab3 = st.tabs(["📈 数据概览", "🔍 详细分析", "💾 数据导出"])

with tab1:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("总销售额", f"¥{filtered_df['销售额'].sum():,}", 
                 f"{(filtered_df['销售额'].sum() - df['销售额'].sum()) / df['销售额'].sum() * 100:.1f}%")
    
    with col2:
        st.metric("总利润", f"¥{filtered_df['利润'].sum():,}",
                 f"{(filtered_df['利润'].sum() - df['利润'].sum()) / df['利润'].sum() * 100:.1f}%")
    
    with col3:
        st.metric("平均转化率", f"{filtered_df['转化率'].mean():.2%}",
                 f"{(filtered_df['转化率'].mean() - df['转化率'].mean()) / df['转化率'].mean() * 100:.1f}%")
    
    with col4:
        st.metric("总订单数", f"{filtered_df['订单数'].sum():,}",
                 f"{(filtered_df['订单数'].sum() - df['订单数'].sum()) / df['订单数'].sum() * 100:.1f}%")
    
    # 图表展示
    st.subheader("销售趋势")
    fig = px.line(filtered_df, x='日期', y='销售额', title='销售额趋势')
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    st.subheader("分类分析")
    
    # 按类别分组
    category_summary = filtered_df.groupby('产品类别').agg({
        '销售额': 'sum',
        '利润': 'sum',
        '访客数': 'sum',
        '订单数': 'sum'
    }).reset_index()
    
    # 类别销售饼图
    fig_pie = px.pie(category_summary, values='销售额', names='产品类别', title='各品类销售额占比')
    st.plotly_chart(fig_pie, use_container_width=True)
    
    # 类别对比表格
    st.dataframe(category_summary, use_container_width=True)

with tab3:
    st.subheader("原始数据")
    st.dataframe(filtered_df, use_container_width=True)
    
    # 导出按钮
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        label="📥 下载CSV文件",
        data=csv,
        file_name="分析数据.csv",
        mime="text/csv"
    )

# 数据上传功能
st.divider()
st.subheader("上传自定义数据")
uploaded_file = st.file_uploader("选择CSV文件", type="csv")

if uploaded_file is not None:
    try:
        custom_data = pd.read_csv(uploaded_file)
        st.success("数据上传成功！")
        st.dataframe(custom_data.head())
        
        # 显示数据信息
        st.info(f"数据形状: {custom_data.shape}")
        st.write("数据列:", list(custom_data.columns))
        
    except Exception as e:
        st.error(f"文件读取错误: {e}")