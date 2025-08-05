import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="关于", page_icon="ℹ️", layout="wide")

# 页面标题
st.title("ℹ️ 关于")

# 应用信息
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    ## 🚀 多页面Streamlit应用
    
    这是一个功能完整的多页面Streamlit应用程序示例，展示了：
    
    ### 🎯 主要特性
    - **多页面导航** - 清晰的页面结构和导航
    - **响应式设计** - 适配不同屏幕尺寸
    - **交互式组件** - 丰富的用户交互元素
    - **数据可视化** - 多种图表类型支持
    - **数据管理** - 数据筛选、导入导出功能
    - **个性化设置** - 用户偏好配置
    
    ### 🛠️ 技术栈
    - **Streamlit** - 主要框架
    - **Plotly** - 交互式图表
    - **Pandas** - 数据处理
    - **NumPy** - 数值计算
    - **Matplotlib/Seaborn** - 静态图表
    
    ### 📊 应用场景
    - 数据分析和可视化
    - 商业智能仪表板
    - 机器学习模型展示
    - 交互式报告生成
    - 教育和演示工具
    """)

with col2:
    st.image("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png", 
             caption="Streamlit Logo", use_column_width=True)
    
    st.markdown("""
    ### 🔧 快速链接
    - [Streamlit官网](https://streamlit.io)
    - [文档](https://docs.streamlit.io)
    - [GitHub](https://github.com/streamlit)
    - [社区](https://discuss.streamlit.io)
    """)

# 开发者信息
st.divider()
st.subheader("👨‍💻 开发者信息")

developer_info = {
    "应用名称": "多页面Streamlit应用",
    "版本": "1.0.0",
    "开发者": "Your Name",
    "联系方式": "your.email@example.com",
    "更新时间": "2024年",
    "许可证": "MIT License"
}

col1, col2 = st.columns(2)
for i, (key, value) in enumerate(developer_info.items()):
    if i % 2 == 0:
        with col1:
            st.info(f"**{key}**: {value}")
    else:
        with col2:
            st.info(f"**{key}**: {value}")

# 功能演示
st.divider()
st.subheader("🎮 功能演示")

# 交互式组件演示
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 🎚️ 滑块")
    slider_value = st.slider("选择数值", 0, 100, 50)
    st.metric("滑块值", slider_value)

with col2:
    st.markdown("### 🎯 选择框")
    option = st.selectbox("选择选项", ["选项1", "选项2", "选项3"])
    st.info(f"已选择: {option}")

with col3:
    st.markdown("### 📅 日期选择")
    date = st.date_input("选择日期")
    st.success(f"选择的日期: {date}")

# 进度条演示
st.divider()
st.subheader("⏳ 进度演示")

if st.button("开始演示"):
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for i in range(100):
        import time
        time.sleep(0.01)
        progress_bar.progress(i + 1)
        status_text.text(f"处理进度: {i+1}%")
    
    st.success("演示完成！")
    st.balloons()

# 反馈表单
st.divider()
st.subheader("📝 反馈与建议")

with st.form("feedback_form"):
    name = st.text_input("姓名")
    email = st.text_input("邮箱")
    feedback = st.text_area("反馈内容", height=150)
    
    col1, col2 = st.columns(2)
    with col1:
        feedback_type = st.radio("反馈类型", ["建议", "问题", "功能请求"])
    with col2:
        priority = st.select_slider("优先级", options=["低", "中", "高", "紧急"])
    
    submitted = st.form_submit_button("提交反馈")
    
    if submitted:
        st.success("感谢您的反馈！我们会尽快处理。")

# 版权信息
st.divider()
st.caption("""
<div style='text-align: center; color: #666;'>
<p>© 2024 多页面Streamlit应用. 保留所有权利.</p>
<p>本应用仅供学习和演示用途。</p>
</div>
""", unsafe_allow_html=True)