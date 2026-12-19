# -*- coding: utf-8 -*-
"""Hollins 好邻舍 · 邻里互助广场（Streamlit 版）。

发布的互助需求保存在当前会话（st.session_state）中，提交后立即出现在
「最新互助动态」列表里。后续接入后端时，只需把 session_state 换成数据库读写。
"""

from datetime import datetime
from pathlib import Path
import html as html_lib
import sys

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent.parent))
from hollins_ui import apply_theme, render_footer, render_header

st.set_page_config(page_title="互助广场 | Hollins", page_icon="🌿", layout="wide")
apply_theme()

# ---------------------------------------------------------------- 会话状态初始化
# 用列表存已发布需求，最新一条放在最前面
if "help_posts" not in st.session_state:
    st.session_state.help_posts = []

# ---------------------------------------------------------------- Header
render_header(active="help")

# ---------------------------------------------------------------- 页面标题
st.markdown(
    '<p class="h-eyebrow">Neighbor Help</p>'
    '<h2 class="h-section-title">邻里互助广场</h2>'
    '<p class="h-desc">咫尺邻里，守望相助。在这里发布、查看身边的求助与帮扶需求。</p>',
    unsafe_allow_html=True,
)

st.divider()

# ---------------------------------------------------------------- 发布表单 + 邻里提示
col1, col2 = st.columns([2, 1])
with col1:
    st.markdown('<h3 style="font-weight:400">发布互助需求</h3>', unsafe_allow_html=True)
    with st.form("help_form", clear_on_submit=True):
        need_type = st.selectbox("需求类型", ["求助", "帮扶", "借用", "其他"])
        content = st.text_area("需求内容", placeholder="例如：需要借用一个梯子，周末使用半天...")
        contact = st.text_input("联系方式（可选）", placeholder="如：楼栋/微信/电话")
        submitted = st.form_submit_button("发布")
        if submitted:
            text = content.strip()
            if not text:
                st.warning("请先填写需求内容。")
            else:
                # 写入会话状态：最新一条插入列表头部
                st.session_state.help_posts.insert(
                    0,
                    {
                        "id": f"LOCAL-{datetime.now():%Y%m%d%H%M%S}",
                        "type": need_type,
                        "content": text,
                        "contact": contact.strip(),
                        "time": datetime.now().strftime("%m-%d %H:%M"),
                    },
                )
                st.success(f"已发布【{need_type}】需求，可在下方最新动态中看到。")

with col2:
    st.markdown('<h3 style="font-weight:400">邻里提示</h3>', unsafe_allow_html=True)
    st.info("保持友善、清晰的描述，方便邻里快速响应。")
    st.markdown(
        '<div style="margin-top:1rem">'
        '<a class="h-btn" href="/社区互助数据看板">查看互助数据看板</a>'
        '</div>',
        unsafe_allow_html=True,
    )

st.divider()

# ---------------------------------------------------------------- 最新互助动态
st.markdown('<h3 style="font-weight:400">最新互助动态</h3>', unsafe_allow_html=True)

posts = st.session_state.help_posts
if posts:
    cards = []
    for p in posts:
        # 转义用户输入，避免破坏 HTML 结构
        safe_type = html_lib.escape(p["type"])
        safe_content = html_lib.escape(p["content"])
        contact_html = (
            f'<p class="post-contact">联系方式：{html_lib.escape(p["contact"])}</p>'
            if p["contact"]
            else ""
        )
        cards.append(
            '<div class="post-card">'
            f'<div class="post-head">'
            f'<span class="post-tag">{safe_type}</span>'
            f'<span class="post-time">{html_lib.escape(p["time"])} · 我发布的</span>'
            '</div>'
            f'<p class="post-content">{safe_content}</p>'
            f'{contact_html}'
            '</div>'
        )
    st.markdown(f'<div class="post-list">{"".join(cards)}</div>', unsafe_allow_html=True)
else:
    st.markdown(
        '<p class="post-demo">还没有发布记录。在上方填一条需求，发布后就会出现在这里。</p>',
        unsafe_allow_html=True,
    )

# 示例动态（历史占位数据）
st.markdown('<div style="height:1.2rem"></div>', unsafe_allow_html=True)
st.markdown(
    '<p class="post-demo" style="letter-spacing:.08em;margin-bottom:.4rem">以下为示例动态</p>',
    unsafe_allow_html=True,
)
st.write("- 【借用】想借一个小推车，明天下午用。")
st.write("- 【帮扶】家里老人需要陪同取药，求邻里帮忙。")
st.write("- 【求助】谁家有多余的纸箱？搬家需要。")

render_footer()
