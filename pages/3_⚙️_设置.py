import streamlit as st
import json
from datetime import datetime

st.set_page_config(page_title="设置", page_icon="⚙️", layout="wide")

# 页面标题
st.title("⚙️ 设置")

# 初始化会话状态
if 'settings' not in st.session_state:
    st.session_state.settings = {
        'theme': 'light',
        'language': '中文',
        'auto_save': True,
        'notifications': True,
        'data_cache': True,
        'max_data_points': 1000,
        'default_chart_type': 'line'
    }

# 设置选项卡
tab1, tab2, tab3 = st.tabs(["🎨 外观设置", "💾 数据设置", "🔧 高级设置"])

with tab1:
    st.subheader("主题和显示")
    
    col1, col2 = st.columns(2)
    
    with col1:
        theme = st.selectbox(
            "主题",
            ["light", "dark"],
            index=["light", "dark"].index(st.session_state.settings['theme'])
        )
        
        language = st.selectbox(
            "语言",
            ["中文", "English"],
            index=["中文", "English"].index(st.session_state.settings['language'])
        )
    
    with col2:
        auto_save = st.toggle("自动保存", st.session_state.settings['auto_save'])
        notifications = st.toggle("启用通知", st.session_state.settings['notifications'])
    
    st.divider()
    
    st.subheader("显示偏好")
    chart_size = st.radio("图表大小", ["紧凑", "标准", "宽屏"])
    show_grid = st.checkbox("显示网格线", value=True)
    show_legend = st.checkbox("显示图例", value=True)

with tab2:
    st.subheader("数据管理")
    
    cache_data = st.toggle("启用数据缓存", st.session_state.settings['data_cache'])
    
    max_points = st.slider(
        "最大数据点数",
        100, 10000, 
        st.session_state.settings['max_data_points']
    )
    
    default_chart = st.selectbox(
        "默认图表类型",
        ["line", "bar", "scatter", "area"],
        index=["line", "bar", "scatter", "area"].index(st.session_state.settings['default_chart_type'])
    )
    
    st.divider()
    
    st.subheader("数据清理")
    if st.button("清除缓存数据"):
        st.cache_data.clear()
        st.success("缓存数据已清除！")
    
    if st.button("重置所有设置"):
        st.session_state.settings = {
            'theme': 'light',
            'language': '中文',
            'auto_save': True,
            'notifications': True,
            'data_cache': True,
            'max_data_points': 1000,
            'default_chart_type': 'line'
        }
        st.success("所有设置已重置！")

with tab3:
    st.subheader("高级配置")
    
    # 显示当前设置
    st.write("当前配置:")
    st.json(st.session_state.settings)
    
    st.divider()
    
    # 系统信息
    st.subheader("系统信息")
    st.info(f"""
    - Python版本: {st.__version__}
    - 运行时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    - 会话ID: {id(st.session_state)}
    """)
    
    # 性能监控
    st.subheader("性能监控")
    if st.checkbox("启用性能监控"):
        import time
        start_time = time.time()
        # 模拟一些计算
        time.sleep(0.1)
        end_time = time.time()
        st.metric("响应时间", f"{(end_time - start_time)*1000:.2f}ms")

# 保存设置按钮
st.divider()
if st.button("💾 保存设置", type="primary", use_container_width=True):
    st.session_state.settings.update({
        'theme': theme,
        'language': language,
        'auto_save': auto_save,
        'notifications': notifications,
        'data_cache': cache_data,
        'max_data_points': max_points,
        'default_chart_type': default_chart
    })
    st.success("设置已保存！")

# 显示保存的设置
st.divider()
st.subheader("已保存的设置")
st.json(st.session_state.settings)

# 导出设置
settings_json = json.dumps(st.session_state.settings, indent=2, ensure_ascii=False)
st.download_button(
    label="📥 导出设置",
    data=settings_json,
    file_name="app_settings.json",
    mime="application/json"
)

# 导入设置
uploaded_settings = st.file_uploader("📤 导入设置文件", type="json")
if uploaded_settings is not None:
    try:
        imported_settings = json.load(uploaded_settings)
        st.session_state.settings.update(imported_settings)
        st.success("设置导入成功！")
    except Exception as e:
        st.error(f"设置导入失败: {e}")