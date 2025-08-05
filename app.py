import streamlit as st
from PIL import Image
import pandas as pd
import numpy as np

# 页面配置
st.set_page_config(
    page_title="多页面应用",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #424242;
        margin-bottom: 1rem;
    }
    .welcome-text {
        font-size: 1.2rem;
        line-height: 1.6;
        color: #616161;
    }
</style>
""", unsafe_allow_html=True)

# 主页内容
def main():
    st.markdown('<h1 class="main-header">🏠 欢迎来到多页面应用</h1>', unsafe_allow_html=True)
    
    # 创建三列布局
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class="welcome-text">
        <p>这是一个功能丰富的多页面Streamlit应用程序示例。</p>
        <p>请使用左侧的导航栏访问不同的页面：</p>
        <ul>
            <li>📊 数据分析 - 探索和分析数据集</li>
            <li>📈 图表展示 - 可视化各种图表</li>
            <li>⚙️ 设置 - 应用程序配置</li>
            <li>ℹ️ 关于 - 了解更多信息</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)
        
        # 添加一些交互元素
        st.divider()
        st.subheader("快速开始")
        
        if st.button("生成示例数据", type="primary"):
            # 生成示例数据
            data = pd.DataFrame({
                '日期': pd.date_range('2023-01-01', periods=30),
                '销售额': np.random.randint(1000, 5000, 30),
                '访客数': np.random.randint(50, 200, 30),
                '转化率': np.random.uniform(0.02, 0.08, 30)
            })
            
            st.session_state.sample_data = data
            st.success("示例数据已生成！请前往'数据分析'页面查看。")
        
        # 显示数据预览
        if 'sample_data' in st.session_state:
            st.subheader("数据预览")
            st.dataframe(st.session_state.sample_data.head(), use_container_width=True)

if __name__ == "__main__":
    main()