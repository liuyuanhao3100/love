import streamlit as st
import time

# 页面配置
st.set_page_config(
    page_title="For You",
    page_icon="✨",
    layout="centered"
)

# 自定义 CSS 高级样式
st.markdown("""
    <style>
    /* 整体背景与文字 */
    .stApp {
        background: linear-gradient(135deg, #0f0f1e 0%, #1a1a2e 50%, #24243e 100%);
        color: #e0e0e0;
        font-family: 'SF Pro Display', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    /* 标题居中渐变 */
    .title {
        text-align: center;
        font-size: 3rem;
        font-weight: 600;
        background: linear-gradient(90deg, #a8b8d4, #c4b6d8, #e0c5c5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 2rem 0 1rem;
        opacity: 0;
        animation: fadeIn 1.2s ease forwards;
    }
    /* 副标题 */
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        color: #b0b0c8;
        margin-bottom: 3rem;
        opacity: 0;
        animation: fadeIn 1.2s ease 0.4s forwards;
    }
    /* 卡片 */
    .card {
        background: rgba(255, 255, 255, 0.04);
        border-radius: 16px;
        padding: 2.5rem 2rem;
        margin: 0 auto;
        max-width: 600px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        opacity: 0;
        animation: fadeIn 1.2s ease 0.8s forwards;
    }
    .card p {
        font-size: 1.1rem;
        line-height: 1.8;
        text-align: center;
        color: #d0d0e8;
    }
    /* 按钮样式 */
    .stButton>button {
        background: linear-gradient(90deg, #6a66cc, #8a66cc);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.7rem 2.2rem;
        font-size: 1rem;
        font-weight: 500;
        transition: all 0.3s ease;
        margin: 2rem auto;
        display: block;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(106, 102, 204, 0.3);
    }
    /* 动画 */
    @keyframes fadeIn {
        to { opacity: 1; }
    }
    /* 隐藏多余元素 */
    footer, #MainMenu, header {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

# 页面内容
st.markdown('<div class="title">For Someone Special</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">一些想认真说给你听的话</div>', unsafe_allow_html=True)

st.markdown("""
<div class="card">
<p>
遇见本身就是一件很有缘分的事。<br>
很珍惜和你相处的每一段时光，<br>
安静、舒服，又带着一点光亮。<br><br>
愿往后的日子里，<br>
星光与温柔，都与你有关。
</p>
</div>
""", unsafe_allow_html=True)

# 互动按钮
if st.button("点开有惊喜 ✨"):
    with st.spinner("正在为你加载心意..."):
        time.sleep(1.2)
    st.balloons()
    st.markdown("""
        <div style="text-align:center; margin-top:2rem; font-size:1.4rem; color:#c4b6d8;">
        我喜欢你，认真且克制。<br>
        想和你，一起走更远的路。
        </div>
    """, unsafe_allow_html=True)