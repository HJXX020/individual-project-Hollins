# -*- coding: utf-8 -*-
"""Hollins Streamlit 站点的公共视觉组件。

遵循 DESIGN.md：薄荷色系、圆角卡片、留白充足、Lucide 线性图标、衬线字体。
所有 Streamlit 页面共用本模块，保证视觉风格统一。
"""

from __future__ import annotations

import base64
import mimetypes
from pathlib import Path

import streamlit as st

# ---------------------------------------------------------------- 主题常量
MINT_LIGHT = "#c5f9e4"
MINT_MID = "#8bd8d0"
MINT_MAIN = "#6da7a1"
BG_WARM = "#fffdf9"
TEXT_SOFT = "#4a4a4a"
TEXT_MUTED = "#8a8a8a"

# ---------------------------------------------------------------- Header 专用样式
# 单独拆出，供只调用 render_header 的页面（如数据看板）使用，
# 避免整份主题样式覆盖看板自己的 block-container 宽度。
HEADER_CSS = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500&family=Great+Vibes&display=swap');
  :root {
    --mint-light: #c5f9e4;
    --mint-mid: #8bd8d0;
    --mint-main: #6da7a1;
    --bg-warm: #fffdf9;
    --text-soft: #4a4a4a;
  }
  .h-nav {
    display: flex; align-items: center; justify-content: space-between;
    gap: 1.5rem; flex-wrap: wrap;
    padding: 1.6rem 0; margin-bottom: 2.5rem;
    border-bottom: 1px solid #8bd8d0;
  }
  .h-logo {
    display: inline-flex; align-items: center; justify-content: center;
    padding: 0.5rem 1.5rem; background: var(--mint-light);
    border: 1px solid var(--mint-mid); border-radius: 0.4rem;
    text-decoration: none; font-size: 2rem; color: var(--mint-main);
    font-family: "Great Vibes", "Cormorant Garamond", serif;
  }
  .h-links { display: flex; flex-wrap: wrap; align-items: center; gap: 2.2rem; }
  .h-link {
    font-family: "Cormorant Garamond", "Noto Serif SC", "Songti SC", Georgia, serif;
    font-size: 0.8rem; letter-spacing: 0.12em; text-transform: uppercase;
    color: var(--text-soft); text-decoration: none; transition: color 0.3s ease;
  }
  .h-link:hover { color: var(--mint-main); }
  .h-link.active { color: var(--mint-main); }
</style>
"""

# ---------------------------------------------------------------- 全局 CSS
THEME_CSS = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500&family=Great+Vibes&display=swap');

  :root {
    --mint-light: #c5f9e4;
    --mint-mid: #8bd8d0;
    --mint-main: #6da7a1;
    --bg-warm: #fffdf9;
    --text-soft: #4a4a4a;
  }

  .stApp {
    background-color: var(--bg-warm);
    color: var(--text-soft);
    font-family: "Cormorant Garamond", "Noto Serif SC", "Songti SC", Georgia, serif;
    line-height: 1.85;
    letter-spacing: 0.01em;
  }

  .block-container {
    max-width: 1200px;
    padding: 0 1.5rem 3rem;
  }

  /* 花体：仅 Logo 与 Hero 标语 */
  .font-script {
    font-family: "Great Vibes", "Cormorant Garamond", serif;
    font-weight: 400;
    letter-spacing: 0.02em;
  }

  /* ---------- Header ---------- */
  .h-nav {
    display: flex; align-items: center; justify-content: space-between;
    gap: 1.5rem; flex-wrap: wrap;
    padding: 1.6rem 0; margin-bottom: 2.5rem;
    border-bottom: 1px solid #8bd8d0;
  }
  .h-logo {
    display: inline-flex; align-items: center; justify-content: center;
    padding: 0.5rem 1.5rem; background: var(--mint-light);
    border: 1px solid var(--mint-mid); border-radius: 0.4rem;
    text-decoration: none; font-size: 2rem; color: var(--mint-main);
  }
  .h-links { display: flex; flex-wrap: wrap; align-items: center; gap: 2.2rem; }
  .h-link {
    font-size: 0.8rem; letter-spacing: 0.12em; text-transform: uppercase;
    color: var(--text-soft); text-decoration: none; transition: color 0.3s ease;
  }
  .h-link:hover { color: var(--mint-main); }
  .h-link.active { color: var(--mint-main); }

  /* ---------- 通用文字 ---------- */
  .h-eyebrow {
    font-size: 0.78rem; letter-spacing: 0.2em; text-transform: uppercase;
    color: var(--mint-main); margin: 0 0 0.9rem;
  }
  .h-section-title {
    font-size: 1.9rem; font-weight: 400; color: var(--text-soft);
    letter-spacing: 0.06em; margin: 0 0 1rem;
  }
  .h-desc {
    font-size: 0.95rem; color: var(--text-soft); opacity: 0.75;
    max-width: 42rem; line-height: 1.85; margin: 0 0 1.5rem;
  }

  /* ---------- Hero ---------- */
  .h-hero { padding: 1rem 0 2rem; }
  .h-hero-title {
    font-size: 4rem; line-height: 1.15; color: var(--text-soft);
    margin: 0 0 1.6rem; font-weight: 400;
  }
  .h-img-wrap { position: relative; }
  .h-accent-dots {
    position: absolute; top: -1rem; left: -1rem; width: 5rem; height: 5rem;
    background-image: radial-gradient(rgba(109, 167, 161, 0.18) 0.7px, transparent 0.7px);
    background-size: 20px 20px; opacity: 0.5; pointer-events: none;
  }
  .h-accent-line {
    position: absolute; bottom: -0.75rem; right: -0.75rem; width: 3.5rem; height: 3.5rem;
    border-bottom: 1px solid rgba(139, 216, 208, 0.5);
    border-right: 1px solid rgba(139, 216, 208, 0.5);
    opacity: 0.7; pointer-events: none;
  }
  .h-hero-img {
    display: block; width: 100%; height: 26rem; object-fit: cover;
    border-radius: 1.5rem; border: 1px solid rgba(139, 216, 208, 0.7);
    box-shadow: inset 0 0 36px rgba(197, 249, 228, 0.6);
  }
  .h-hero-caption { margin: 1.8rem 0 0; font-size: 1.1rem; color: var(--text-soft); }

  /* ---------- 卡片 ---------- */
  .h-card {
    background: #fff; border: 1px solid rgba(139, 216, 208, 0.55);
    border-radius: 1.25rem; box-shadow: 0 10px 30px rgba(109, 167, 161, 0.10);
    padding: 1.25rem; transition: transform 0.3s ease, box-shadow 0.3s ease;
  }
  .h-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 14px 36px rgba(109, 167, 161, 0.14);
  }
  .h-item-img {
    display: block; width: 100%; height: 11rem; object-fit: cover;
    border-radius: 0.75rem; border: 1px solid rgba(139, 216, 208, 0.7);
  }
  .h-card-title {
    font-size: 1.1rem; font-weight: 400; color: var(--text-soft);
    letter-spacing: 0.04em; margin: 1.1rem 0 0.4rem;
  }
  .h-card-sub { font-size: 0.85rem; color: var(--text-soft); opacity: 0.7; margin: 0; }

  /* ---------- 邻里互助横幅 ---------- */
  .h-neighbor {
    background: #fff; border: 1px solid rgba(139, 216, 208, 0.6);
    border-radius: 1.5rem; box-shadow: 0 10px 30px rgba(109, 167, 161, 0.10);
    padding: 2.5rem;
  }
  .h-btn-row { display: flex; flex-wrap: wrap; gap: 0.9rem; margin-top: 1.5rem; }
  .h-btn {
    display: inline-flex; align-items: center; gap: 0.5rem;
    border: 1px solid var(--mint-main); color: var(--mint-main); background: #fff;
    border-radius: 9999px; padding: 0.55rem 1.4rem; text-decoration: none;
    letter-spacing: 0.08em; font-size: 0.9rem; transition: all 0.3s ease;
  }
  .h-btn:hover {
    color: #fff; background: var(--mint-main); transform: translateY(-2px);
  }
  .h-btn svg { flex: none; }

  /* ---------- 脚注 ---------- */
  .h-footer {
    display: flex; align-items: center; justify-content: space-between;
    gap: 1.5rem; flex-wrap: wrap;
    border-top: 1px solid #8bd8d0; margin-top: 3rem; padding-top: 2rem;
    font-size: 0.9rem; color: var(--text-soft);
  }
  .h-footer p { margin: 0; }
  .h-hint { font-size: 0.78rem; color: var(--text-soft); opacity: 0.6; margin-top: 1rem; }

  /* ---------- 互助动态条目 ---------- */
  .post-list { display: flex; flex-direction: column; gap: 0.9rem; }
  .post-card {
    background: #fff; border: 1px solid rgba(139, 216, 208, 0.55);
    border-radius: 1rem; padding: 1rem 1.2rem;
    box-shadow: 0 6px 20px rgba(109, 167, 161, 0.08);
  }
  .post-head { display: flex; align-items: center; gap: 0.6rem; flex-wrap: wrap; margin-bottom: 0.45rem; }
  .post-tag {
    display: inline-block; font-size: 0.75rem; color: var(--mint-main);
    border: 1px solid rgba(139, 216, 208, 0.7); border-radius: 9999px;
    padding: 0.1rem 0.7rem; letter-spacing: 0.05em;
  }
  .post-time { font-size: 0.72rem; color: #9aa6a3; letter-spacing: 0.02em; }
  .post-content { font-size: 0.95rem; color: var(--text-soft); line-height: 1.7; margin: 0; }
  .post-contact { font-size: 0.78rem; color: var(--mint-main); opacity: 0.85; margin: 0.5rem 0 0; }
  .post-demo { font-size: 0.9rem; color: var(--text-soft); opacity: 0.75; margin: 0; }

  /* ---------- 邻居卡表单 ---------- */
  .stTextInput > div > div > input {
    border-radius: 0.75rem; border: 1px solid rgba(139, 216, 208, 0.8);
    background: #fff; color: var(--text-soft); padding: 0.6rem 0.9rem;
  }
  .stTextInput > div > div > input:focus { border-color: var(--mint-main); }

  .n-card {
    background: linear-gradient(180deg, #ffffff 0%, #f7fffc 100%);
    border: 1px solid rgba(139, 216, 208, 0.55); border-radius: 1.25rem;
    box-shadow: 0 10px 30px rgba(109, 167, 161, 0.10); padding: 2rem;
  }
  .n-label { font-size: 0.75rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--mint-main); opacity: 0.8; margin: 0 0 0.5rem; }
  .n-value { font-size: 1rem; color: var(--text-soft); line-height: 1.8; margin: 0 0 1.4rem; }
  .n-foot { display: flex; justify-content: space-between; border-top: 1px solid rgba(139,216,208,0.5); padding-top: 1.2rem; font-size: 0.9rem; }
  .n-avatar {
    width: 3rem; height: 3rem; border-radius: 50%; background: var(--mint-light);
    border: 1px solid rgba(139, 216, 208, 0.7); color: var(--mint-main);
    display: inline-flex; align-items: center; justify-content: center;
  }
</style>
"""


def apply_theme() -> None:
    """注入全站统一样式。需在 st.set_page_config 之后调用。"""
    st.markdown(THEME_CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------- Lucide 图标
_ICON_PATHS = {
    "hand-heart": (
        '<path d="M11 14h2a2 2 0 1 0 0-4h-3"/>'
        '<path d="M2 4h2a4 4 0 0 1 4 4v3a4 4 0 0 1-4 4H2z"/>'
        '<path d="M20 4h-2a4 4 0 0 0-4 4v1"/>'
        '<path d="M16 6.5a4 4 0 0 1 6 3.5v1a4 4 0 0 1-4 4h-1"/>'
        '<path d="M9 15s-1.5 2.5-4 3.5"/>'
        '<path d="M14 15s1.5 2.5 4 3.5"/>'
    ),
    "chart-column": (
        '<rect x="3" y="12" width="4" height="9" rx="1"/>'
        '<rect x="10" y="8" width="4" height="13" rx="1"/>'
        '<rect x="17" y="4" width="4" height="17" rx="1"/>'
    ),
    "chart-no-axes": (
        '<path d="M3 3v16a2 2 0 0 0 2 2h16"/>'
        '<path d="M7 16v-5"/><path d="M12 16V8"/><path d="M17 16v-3"/>'
    ),
    "user-round": (
        '<circle cx="12" cy="8" r="5"/>'
        '<path d="M20 21a8 8 0 0 0-16 0"/>'
    ),
}


def lucide(name: str, size: int = 18, color: str = MINT_MAIN, stroke: float = 1.75) -> str:
    """返回内联 Lucide SVG，线条粗细统一，不依赖额外库。"""
    body = _ICON_PATHS.get(name, _ICON_PATHS["chart-column"])
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke}" '
        f'stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
    )


# ---------------------------------------------------------------- 图片工具
def b64_image(path: str | Path) -> str:
    """把本地图片转成 data URI，避免依赖静态文件服务，且可完全用 CSS 控制。"""
    path = Path(path)
    mime = mimetypes.guess_type(path)[0] or "image/png"
    data = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{data}"


# ---------------------------------------------------------------- 通用区块
def render_header(active: str = "home") -> None:
    """渲染顶部导航。active 取值：home / borrow / help / card / board。"""
    # 自带 header 样式；即使页面未调用 apply_theme（如数据看板）也能正常显示
    st.markdown(HEADER_CSS, unsafe_allow_html=True)
    links = [
        ("home", "Home", "/"),
        ("borrow", "Borrow &amp; Share", "/#borrow-share"),
        ("help", "Neighbor Help", "/互助广场"),
        ("card", "My Neighbor Card", "/我的邻居卡"),
        ("board", "Data Board", "/社区互助数据看板"),
    ]
    nav = "".join(
        f'<a class="h-link{" active" if key == active else ""}" href="{href}">{label}</a>'
        for key, label, href in links
    )
    st.markdown(
        f'<div class="h-nav">'
        f'<a class="h-logo font-script" href="/">Hollins</a>'
        f'<nav class="h-links" aria-label="主导航">{nav}</nav>'
        f'</div>',
        unsafe_allow_html=True,
    )


def render_footer() -> None:
    """渲染页脚。"""
    st.markdown(
        '<footer class="h-footer">'
        '<div><p>© 2026 Hollins. All rights reserved.</p></div>'
        '<div><p>Slogan：Near is dear</p></div>'
        '</footer>',
        unsafe_allow_html=True,
    )
