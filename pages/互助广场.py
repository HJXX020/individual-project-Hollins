# -*- coding: utf-8 -*-
"""Hollins 好邻舍 · 邻里互助广场（Streamlit 版）。"""

from pathlib import Path
import sys

import streamlit as st

sys.path.insert(0, str(Path(__file__).parent.parent))
from hollins_ui import apply_theme, render_footer, render_header

st.set_page_config(page_title="互助广场 | Hollins", page_icon="🌿", layout="wide")
apply_theme()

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

col1, col2 = st.columns([2, 1])
with col1:
    st.markdown('<h3 style="font-weight:400">发布互助需求</h3>', unsafe_allow_html=True)
    with st.form("help_form", clear_on_submit=True):
        need_type = st.selectbox("需求类型", ["求助", "帮扶", "借用", "其他"])
        content = st.text_area("需求内容", placeholder="例如：需要借用一个梯子，周末使用半天...")
        contact = st.text_input("联系方式（可选）", placeholder="如：楼栋/微信/电话")
        submitted = st.form_submit_button("发布")
        if submitted:
            if content.strip():
                st.success("已发布（示例页面，未接入后端存储）。")
            else:
                st.warning("请先填写需求内容。")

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
st.markdown('<h3 style="font-weight:400">最新互助动态（示例）</h3>', unsafe_allow_html=True)
st.write("- 【借用】想借一个小推车，明天下午用。")
st.write("- 【帮扶】家里老人需要陪同取药，求邻里帮忙。")
st.write("- 【求助】谁家有多余的纸箱？搬家需要。")

render_footer()
