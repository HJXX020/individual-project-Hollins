# -*- coding: utf-8 -*-
"""Hollins 好邻舍 · Streamlit 首页（复刻 index.html 的视觉与结构）。

运行：streamlit run app.py
区块顺序遵循 DESIGN.md：Header → Hero → 闲置借用 → 邻里互助 → Footer。
"""

from pathlib import Path

import streamlit as st

from hollins_ui import (
    apply_theme,
    b64_image,
    lucide,
    render_footer,
    render_header,
)

st.set_page_config(page_title="Hollins | Near is dear", page_icon="🌿", layout="wide")
apply_theme()

ROOT = Path(__file__).parent

# ---------------------------------------------------------------- Header
render_header(active="home")

# ---------------------------------------------------------------- Hero 首屏
hero_src = b64_image(ROOT / "ref" / "60024daa38baab7463f59f0bbe710e9f.png")
st.markdown(
    '<section class="h-hero">'
    '<p class="h-eyebrow">Hollins</p>'
    '<h1 class="h-hero-title font-script">Near is dear</h1>'
    '<div class="h-img-wrap">'
    '<div class="h-accent-dots" aria-hidden="true"></div>'
    '<div class="h-accent-line" aria-hidden="true"></div>'
    f'<img class="h-hero-img" src="{hero_src}" alt="Hollins Hero">'
    '</div>'
    '<p class="h-hero-caption">家门口的交易场，一公里的互助圈</p>'
    '</section>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- 闲置借用
st.markdown('<div style="height:2rem"></div>', unsafe_allow_html=True)
st.markdown(
    '<p class="h-eyebrow">Borrow &amp; Share</p>'
    '<h2 class="h-section-title">闲置借用</h2>'
    '<p class="h-desc">以邻里为单位的借用与分享，让闲置的好物在附近继续发光。</p>',
    unsafe_allow_html=True,
)

items = [
    ("ref2/42818e5c1d81ce9b1dd9e534334836d9.jpg", "hello studios撞色手机壳", "免押金，请爱护手机壳"),
    ("ref2/807c120fa216b8472714ae69f3daf6db.jpg", "三丽鸥玉桂狗大耳狗公仔", "押金￥150，请爱护玩偶"),
    ("ref2/4c909eed03f135162d02993baa4b5996.jpg", "黑色大号双肩包", "押金￥80，请注意清洗"),
    ("ref2/37827f522ba025a7a160bdd804b97e30.jpg", "木质椅子一把", "押金￥40，请轻拿轻放"),
]

cols = st.columns(4)
for col, (img_rel, title, sub) in zip(cols, items):
    with col:
        src = b64_image(ROOT / img_rel)
        st.markdown(
            f'<article class="h-card">'
            f'<img class="h-item-img" src="{src}" alt="{title}">'
            f'<h3 class="h-card-title">{title}</h3>'
            f'<p class="h-card-sub">{sub}</p>'
            f'</article>',
            unsafe_allow_html=True,
        )

# ---------------------------------------------------------------- 邻里互助
st.markdown('<div style="height:3rem"></div>', unsafe_allow_html=True)
st.markdown(
    '<section class="h-neighbor">'
    '<p class="h-eyebrow">Neighbor Help</p>'
    '<h2 class="h-section-title">邻里互助</h2>'
    '<p class="h-desc">咫尺邻里，守望相助。在这里发布、查看身边的求助与帮扶需求。</p>'
    '<div class="h-btn-row">'
    f'<a class="h-btn" href="/互助广场">{lucide("hand-heart", 16)}进入互助广场</a>'
    f'<a class="h-btn" href="/社区互助数据看板">{lucide("chart-column", 16)}查看互助数据看板</a>'
    '</div>'
    '<p class="h-hint">四个页面已统一由 Streamlit 承载，可从顶部导航无缝切换。</p>'
    '</section>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- Footer
render_footer()
