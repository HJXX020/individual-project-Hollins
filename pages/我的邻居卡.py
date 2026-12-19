# -*- coding: utf-8 -*-
"""Hollins 好邻舍 · 我的邻居卡（Streamlit 版）。

运行：streamlit run pages/我的邻居卡.py
数据与预览保存在本机 session state，不接入后端。
"""

from pathlib import Path

import streamlit as st

import sys

# 允许从 pages/ 子目录导入项目根目录的公共样式模块
sys.path.insert(0, str(Path(__file__).parent.parent))

from hollins_ui import apply_theme, lucide, render_footer, render_header

st.set_page_config(page_title="我的邻居卡 | Hollins", page_icon="🌿", layout="wide")
apply_theme()

# ---------------------------------------------------------------- Header
render_header(active="card")

# ---------------------------------------------------------------- 页面标题
st.markdown(
    '<p class="h-eyebrow">My Neighbor Card</p>'
    '<h2 class="h-section-title">我的邻居卡</h2>'
    '<p class="h-desc">留下一张温柔的邻里名片，让附近的人更快认识你、找到你。</p>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- 表单 + 预览
left, right = st.columns(2, gap="medium")

with left:
    st.markdown('<div class="h-card">', unsafe_allow_html=True)
    st.markdown(
        '<h3 style="font-size:1.3rem;font-weight:400;letter-spacing:.04em;margin:0 0 .4rem">编辑我的邻居卡</h3>'
        '<p style="font-size:.85rem;opacity:.75;margin:0 0 1.2rem">填写后预览会实时更新，保存在本次会话中。</p>',
        unsafe_allow_html=True,
    )
    name = st.text_input("昵称", placeholder="例如：小林", max_chars=20)
    community = st.text_input("所在小区 / 楼栋", placeholder="例如：蔚蓝小区 3 栋", max_chars=30)
    can_help = st.text_input("我可以帮忙", placeholder="例如：浇花、收快递、借工具", max_chars=40)
    need = st.text_input("我最近需要", placeholder="例如：想借一个梯子", max_chars=40)
    contact = st.text_input("联系方式（可选）", placeholder="例如：微信 / 电话", max_chars=30)

    save_col, clear_col = st.columns([1, 1])
    with save_col:
        if st.button("保存邻居卡", width="stretch"):
            st.session_state.update(
                saved_card={
                    "name": name, "community": community, "can_help": can_help,
                    "need": need, "contact": contact,
                }
            )
            st.success("邻居卡已保存在本次会话中。")
    with clear_col:
        if st.button("清空", width="stretch"):
            for key in ("name", "community", "can_help", "need", "contact", "saved_card"):
                st.session_state.pop(key, None)
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    saved = st.session_state.get("saved_card") or {
        "name": name, "community": community, "can_help": can_help,
        "need": need, "contact": contact,
    }
    st.markdown(
        '<div class="n-card">'
        '<div style="display:flex;justify-content:space-between;gap:1rem;align-items:flex-start">'
        '<div>'
        '<p class="n-label">Hollins Neighbor Card</p>'
        f'<h3 style="font-size:1.7rem;font-weight:400;letter-spacing:.04em;margin:.6rem 0 .3rem">{saved["name"] or "你的昵称"}</h3>'
        f'<p style="opacity:.75;margin:0">{saved["community"] or "所在小区 / 楼栋"}</p>'
        '</div>'
        f'<span class="n-avatar">{lucide("user-round", 20)}</span>'
        '</div>'
        '<div style="margin-top:2rem">'
        '<p class="n-label">Can Help</p>'
        f'<p class="n-value">我可以帮忙：{saved["can_help"] or "浇花、收快递、借工具"}</p>'
        '<p class="n-label">Need</p>'
        f'<p class="n-value">我最近需要：{saved["need"] or "想借一个梯子"}</p>'
        '<p class="n-label">Contact</p>'
        f'<p class="n-value">联系方式：{saved["contact"] or "可私信联系"}</p>'
        '</div>'
        '<div class="n-foot"><span style="opacity:.7">Near is dear</span>'
        '<span style="color:var(--mint-main)">Hollins</span></div>'
        '</div>',
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------- Footer
render_footer()
