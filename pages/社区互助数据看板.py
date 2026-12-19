# -*- coding: utf-8 -*-
"""
Hollins 好邻舍 · 社区互助数据看板

设计基线（与 DESIGN.md / 现有页面保持一致）：
- 主色：#c5f9e4 / #8bd8d0 / #6da7a1，暖白底 #fffdf9
- 圆角卡片、留白充足、柔和淡阴影，拒绝厚重商务报表感
- 图标统一使用 Lucide 线性 SVG（内联，不引入新依赖）

运行方式：
    streamlit run pages/社区互助数据看板.py

数据说明：
    当前使用模拟数据；后续只需替换 load_mock_data() 为真实数据库查询即可，
    其余计算与展示逻辑无需改动。
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

# Altair 是 Streamlit 自带的依赖，用于把图表调成薄荷色系，无需额外安装
import altair as alt

# 公共顶部导航（本页数据与图表逻辑保持独立，便于后续替换真实数据）
sys.path.insert(0, str(Path(__file__).parent.parent))
from hollins_ui import render_header

# ---------------------------------------------------------------- 主题常量
MINT_LIGHT = "#c5f9e4"
MINT_MID = "#8bd8d0"
MINT_MAIN = "#6da7a1"
BG_WARM = "#fffdf9"
TEXT_SOFT = "#4a4a4a"
TEXT_MUTED = "#8a8a8a"
GRID_LINE = "#eef6f2"

# 必须是最先执行的 Streamlit 命令
st.set_page_config(
    page_title="社区互助数据看板 | Hollins",
    page_icon="🌿",
    layout="wide",
)

# ---------------------------------------------------------------- Lucide 图标
# 内联 Lucide 的 path，保证离线可用、线条粗细统一、不新增依赖
_ICON_PATHS = {
    "clipboard-list": (
        '<rect x="8" y="2" width="8" height="4" rx="1"/>'
        '<path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2"/>'
        '<path d="M12 11h4"/><path d="M12 16h4"/><path d="M8 11h.01"/><path d="M8 16h.01"/>'
    ),
    "circle-check-big": (
        '<path d="M21.8 10A10 10 0 1 1 17 3.3"/>'
        '<path d="m9 11 3 3L22 4"/>'
    ),
    "percent": (
        '<line x1="19" y1="5" x2="5" y2="19"/>'
        '<circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>'
    ),
    "clock-3": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "star": (
        '<path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21'
        'l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3L12 3Z"/>'
    ),
    "filter": '<polygon points="22 3 2 3 10 12.5 10 19 14 21 14 12.5 22 3"/>',
    "calendar-days": (
        '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M3 10h18"/>'
        '<path d="M8 2v4"/><path d="M16 2v4"/><path d="M8 14h.01"/><path d="M12 14h.01"/>'
        '<path d="M16 14h.01"/><path d="M8 18h.01"/><path d="M12 18h.01"/><path d="M16 18h.01"/>'
    ),
    "map-pin": (
        '<path d="M20 10c0 5-5.5 10.2-7.4 11.8a1 1 0 0 1-1.2 0C9.5 20.2 4 15 4 10a8 8 0 0 1 16 0"/>'
        '<circle cx="12" cy="10" r="3"/>'
    ),
    "layout-grid": (
        '<rect x="3" y="3" width="7" height="7" rx="1"/>'
        '<rect x="14" y="3" width="7" height="7" rx="1"/>'
        '<rect x="14" y="14" width="7" height="7" rx="1"/>'
        '<rect x="3" y="14" width="7" height="7" rx="1"/>'
    ),
    "trending-up": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
    "bar-chart-3": (
        '<line x1="18" y1="20" x2="18" y2="10"/>'
        '<line x1="12" y1="20" x2="12" y2="4"/>'
        '<line x1="6" y1="20" x2="6" y2="14"/>'
    ),
    "activity": '<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>',
    "table-2": (
        '<path d="M9 3H5a2 2 0 0 0-2 2v4m6-6h10a2 2 0 0 1 2 2v4M9 3v18m0 0h10a2 2 0 0 0 2-2V9'
        'M9 21H5a2 2 0 0 1-2-2V9m0 0h18"/>'
    ),
    "sparkles": (
        '<path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21'
        'l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3L12 3Z"/>'
        '<path d="M5 3v4"/><path d="M19 17v4"/><path d="M3 5h4"/><path d="M17 19h4"/>'
    ),
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
    "home": '<path d="m3 10 9-7 9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M9 22V12h6v10"/>',
}


def lucide(name: str, size: int = 18, color: str = MINT_MAIN, stroke: float = 1.75) -> str:
    """返回一个内联 Lucide SVG，线条粗细统一，风格与站内图标一致。"""
    body = _ICON_PATHS.get(name, _ICON_PATHS["info"])
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{stroke}" '
        f'stroke-linecap="round" stroke-linejoin="round" '
        f'style="flex:none;vertical-align:-0.16em;">{body}</svg>'
    )


# ---------------------------------------------------------------- 全局样式
# 使用普通字符串（颜色写死），避免 f-string 与 CSS 花括号冲突
st.markdown(
    """
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500&display=swap');

      .stApp { background-color: #fffdf9; color: #4a4a4a; }
      .block-container { padding-top: 2.4rem; padding-bottom: 3.2rem; max-width: 1500px; }

      section[data-testid="stSidebar"] {
        background-color: #fbfefc;
        border-right: 1px solid rgba(139, 216, 208, 0.35);
      }
      section[data-testid="stSidebar"] .block-container { padding-top: 2rem; }

      /* 标题区 */
      .db-header { display: flex; align-items: flex-end; justify-content: space-between;
                   gap: 1rem; flex-wrap: wrap; margin-bottom: 1.6rem; }
      .db-eyebrow { font-size: 0.76rem; letter-spacing: 0.22em; text-transform: uppercase;
                    color: #6da7a1; margin-bottom: 0.35rem; }
      .db-title { font-family: "Cormorant Garamond", "Noto Serif SC", "Songti SC", Georgia, serif;
                  font-size: 2.45rem; font-weight: 400; letter-spacing: 0.05em;
                  color: #4a4a4a; margin: 0; line-height: 1.2; }
      .db-subtitle { font-size: 0.85rem; color: #8a8a8a; margin-top: 0.55rem; letter-spacing: 0.02em; }
      .db-hint { display: inline-flex; align-items: center; gap: 0.45rem;
                 background: rgba(197, 249, 228, 0.42);
                 border: 1px solid rgba(139, 216, 208, 0.6);
                 border-radius: 9999px; padding: 0.42rem 0.95rem;
                 font-size: 0.78rem; color: #6da7a1; white-space: nowrap; }

      /* KPI 卡片 */
      .kpi-card { background: #ffffff; border: 1px solid rgba(139, 216, 208, 0.55);
                  border-radius: 1.25rem; box-shadow: 0 10px 30px rgba(109, 167, 161, 0.10);
                  padding: 1.05rem 1.15rem 1rem; min-height: 138px; }
      .kpi-card.tint1 { background: #f7fdfa; }
      .kpi-card.tint2 { background: #f3fbf8; }
      .kpi-card.tint3 { background: #eff9f5; }
      .kpi-card.tint4 { background: #f6fcf8; }
      .kpi-card.tint5 { background: #f4fbf6; }
      .kpi-top { display: flex; align-items: center; gap: 0.6rem; }
      .kpi-icon { width: 34px; height: 34px; border-radius: 50%; display: inline-flex;
                  align-items: center; justify-content: center; }
      .kpi-icon.b1 { background: #e6f8f0; }
      .kpi-icon.b2 { background: #dff5ee; }
      .kpi-icon.b3 { background: #d7f1ea; }
      .kpi-icon.b4 { background: #eaf8f1; }
      .kpi-icon.b5 { background: #e3f6ec; }
      .kpi-label { font-size: 0.84rem; color: #6f7e7b; letter-spacing: 0.04em; }
      .kpi-value { font-family: "Cormorant Garamond", "Noto Serif SC", Georgia, serif;
                   font-size: 2rem; color: #6da7a1; line-height: 1.15; margin-top: 0.6rem; }
      .kpi-foot { font-size: 0.72rem; color: #9aa6a3; margin-top: 0.3rem; letter-spacing: 0.02em; }

      /* 区块标题 */
      .section-title { display: flex; align-items: center; gap: 0.5rem;
                       font-size: 1.06rem; color: #4a4a4a; margin: 0.4rem 0 0.7rem;
                       letter-spacing: 0.04em; }
      .section-sub { font-size: 0.72rem; color: #9aa6a3; margin-left: 0.2rem; letter-spacing: 0.03em; }
      .section-gap { height: 1.2rem; }

      /* 侧边栏筛选 */
      .side-brand { font-family: "Cormorant Garamond", Georgia, serif;
                    font-size: 1.7rem; color: #6da7a1; letter-spacing: 0.03em; }
      .side-brand small { display: block; font-family: inherit; font-size: 0.7rem;
                          letter-spacing: 0.18em; color: #9aa6a3; margin-top: 0.1rem; }
      .side-label { display: flex; align-items: center; gap: 0.4rem;
                    font-size: 0.85rem; color: #6da7a1; letter-spacing: 0.05em; margin-bottom: 0.25rem; }
      .side-note { font-size: 0.72rem; color: #9aa6a3; line-height: 1.7; margin-top: 1rem; }

      /* 数据解读卡片 */
      .note-card { background: linear-gradient(120deg, #f3fbf8 0%, #fffdf9 100%);
                   border: 1px solid rgba(139, 216, 208, 0.55); border-radius: 1.25rem;
                   box-shadow: 0 10px 30px rgba(109, 167, 161, 0.08);
                   padding: 1.2rem 1.4rem; }
      .note-title { display: flex; align-items: center; gap: 0.5rem;
                    font-size: 1rem; color: #6da7a1; letter-spacing: 0.05em; margin-bottom: 0.5rem; }
      .note-text { font-size: 0.92rem; color: #4a4a4a; line-height: 1.95; opacity: 0.9; margin: 0; }

      /* 表格容器轻微柔化 */
      div[data-testid="stDataFrame"] { border: 1px solid rgba(139, 216, 208, 0.45);
                                       border-radius: 1rem; overflow: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------- 模拟数据
@st.cache_data(show_spinner=False)
def load_mock_data() -> pd.DataFrame:
    """生成模拟互助数据。后续替换为真实数据库查询时，保持返回字段一致即可。"""
    rng = np.random.default_rng(20261219)
    n = 720

    # 时间：最近 90 天，按小时设置柔和的发布偏好（上午与傍晚略多）
    end_day = pd.Timestamp("2026-12-19")
    start_day = end_day - pd.Timedelta(days=89)
    hour_p = np.full(24, 0.018)
    hour_p[8:12] = [0.06, 0.09, 0.07, 0.05]
    hour_p[18:22] = [0.07, 0.10, 0.08, 0.05]
    hour_p = hour_p / hour_p.sum()

    days = rng.integers(0, 90, size=n)
    hours = rng.choice(np.arange(24), size=n, p=hour_p)
    minutes = rng.integers(0, 60, size=n)
    publish_time = (
        start_day
        + pd.to_timedelta(days, unit="D")
        + pd.to_timedelta(hours, unit="h")
        + pd.to_timedelta(minutes, unit="m")
    )

    types = rng.choice(
        ["求助", "帮扶", "借用", "其他"], size=n, p=[0.28, 0.33, 0.26, 0.13]
    )
    communities = rng.choice(
        ["薄荷苑", "青禾里", "木棉花园", "梧桐里", "香草社区", "云杉小筑", "海棠里", "南风花园"],
        size=n,
        p=[0.16, 0.15, 0.14, 0.13, 0.12, 0.11, 0.10, 0.09],
    )
    statuses = rng.choice(
        ["待接单", "进行中", "已完成", "已取消"], size=n, p=[0.20, 0.12, 0.60, 0.08]
    )
    paid = rng.choice(["否", "是"], size=n, p=[0.68, 0.32])

    # 仅已完成需求有完成时长与评分
    finished = statuses == "已完成"
    duration = np.full(n, np.nan)
    duration[finished] = np.round(
        np.clip(rng.lognormal(mean=1.55, sigma=0.75, size=finished.sum()), 0.5, 96.0), 1
    )
    rating = np.full(n, np.nan)
    rating[finished] = np.round(
        np.clip(rng.normal(4.55, 0.45, size=finished.sum()), 3.0, 5.0), 1
    )

    return pd.DataFrame(
        {
            "需求ID": [f"HLP-{20260001 + i}" for i in range(n)],
            "发布时间": pd.Series(publish_time),
            "类型": types,
            "小区": communities,
            "状态": statuses,
            "是否有偿": paid,
            "完成时长": duration,
            "评分": rating,
        }
    )


# ---------------------------------------------------------------- 通用渲染组件
def section_title(icon: str, text: str, sub: str = "") -> None:
    """统一的小节标题：Lucide 图标 + 标题 + 柔和副标题。"""
    st.markdown(
        f'<div class="section-title">{lucide(icon, 17)}{text}'
        f'<span class="section-sub">{sub}</span></div>',
        unsafe_allow_html=True,
    )


def kpi_card(tint: int, icon: str, label: str, value: str, foot: str) -> None:
    """渲染单张 KPI 卡片（浅底色、圆角、柔和阴影）。"""
    st.markdown(
        f'<div class="kpi-card tint{tint}">'
        f'<div class="kpi-top"><span class="kpi-icon b{tint}">'
        f'{lucide(icon, 18)}</span><span class="kpi-label">{label}</span></div>'
        f'<div class="kpi-value">{value}</div>'
        f'<div class="kpi-foot">{foot}</div></div>',
        unsafe_allow_html=True,
    )


def mint_chart_style(chart: alt.Chart, height: int = 248) -> alt.Chart:
    """统一图表底色、网格、字号与淡边框，避免默认刺眼配色。"""
    return (
        chart.properties(
            height=height,
            background="#ffffff",
            padding={"left": 6, "right": 12, "top": 6, "bottom": 2},
        )
        .configure_view(stroke="#dceee7", strokeWidth=1, fill="#ffffff")
        .configure_axis(
            labelColor=TEXT_MUTED,
            titleColor=TEXT_MUTED,
            domainColor="#e2efe9",
            tickColor="#e2efe9",
            gridColor=GRID_LINE,
            labelFontSize=10,
            titleFontSize=10,
        )
        .configure_legend(labelColor=TEXT_MUTED, titleColor=TEXT_MUTED, labelFontSize=10)
    )


# ---------------------------------------------------------------- 侧边栏筛选
df_all = load_mock_data()
min_date = df_all["发布时间"].min().date()
max_date = df_all["发布时间"].max().date()
all_communities = sorted(df_all["小区"].unique().tolist())
all_types = ["求助", "帮扶", "借用", "其他"]

with st.sidebar:
    st.markdown(
        '<div class="side-brand">Hollins<small>NEAR IS DEAR</small></div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div style="height:1.1rem"></div>', unsafe_allow_html=True)

    st.markdown(
        f'<div class="side-label">{lucide("calendar-days", 15)}时间范围</div>',
        unsafe_allow_html=True,
    )
    date_range = st.date_input(
        "时间范围",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
        label_visibility="collapsed",
    )

    st.markdown('<div style="height:0.7rem"></div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="side-label">{lucide("map-pin", 15)}小区（可多选）</div>',
        unsafe_allow_html=True,
    )
    selected_communities = st.multiselect(
        "小区", options=all_communities, default=all_communities,
        label_visibility="collapsed",
    )

    st.markdown('<div style="height:0.7rem"></div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="side-label">{lucide("layout-grid", 15)}需求类型（可多选）</div>',
        unsafe_allow_html=True,
    )
    selected_types = st.multiselect(
        "需求类型", options=all_types, default=all_types,
        label_visibility="collapsed",
    )

    st.markdown(
        '<div class="side-note">当前为模拟数据，仅用于跑通看板。<br>'
        '后续替换 load_mock_data() 即可接入真实数据库。</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div style="height:0.6rem"></div>', unsafe_allow_html=True)
    icon_col, btn_col = st.columns([0.12, 0.88])
    with icon_col:
        st.markdown(lucide("home", 17), unsafe_allow_html=True)
    with btn_col:
        if st.button("返回首页", width="stretch"):
            st.switch_page("app.py")

# 兼容 date_input 返回单日期的情况
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range

# ---------------------------------------------------------------- 顶部导航
render_header(active="board")

# ---------------------------------------------------------------- 页面标题区
st.markdown(
    f'<div class="db-header">'
    f'<div>'
    f'<div class="db-eyebrow">Hollins · Neighbor Help Insights</div>'
    f'<h1 class="db-title">社区互助数据看板</h1>'
    f'<div class="db-subtitle">用一点薄荷绿的清爽，看看邻里之间正在发生的小事。</div>'
    f'</div>'
    f'<div class="db-hint">{lucide("filter", 14)}'
    f'当前筛选：{start_date} → {end_date} · {len(selected_communities)} 个小区 · '
    f'{len(selected_types)} 类需求</div>'
    f'</div>',
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------- 应用筛选
publish_norm = df_all["发布时间"].dt.normalize()
mask = (
    (publish_norm >= pd.Timestamp(start_date))
    & (publish_norm <= pd.Timestamp(end_date))
    & (df_all["小区"].isin(selected_communities))
    & (df_all["类型"].isin(selected_types))
)
df = df_all.loc[mask].copy()

if df.empty:
    st.info("当前筛选条件下没有需求记录，请在左侧放宽时间、小区或类型后重试。")
    st.stop()

# ---------------------------------------------------------------- 指标计算
total = len(df)
completed_df = df.loc[df["状态"] == "已完成"]
completed = len(completed_df)
taken = int(df["状态"].isin(["进行中", "已完成"]).sum())
take_rate = taken / total * 100 if total else 0.0
avg_hours = float(completed_df["完成时长"].mean()) if completed else 0.0
good_count = int((completed_df["评分"] >= 4.5).sum())
good_rate = good_count / completed * 100 if completed else 0.0

# 第一排：5 个 KPI 指标卡片
k1, k2, k3, k4, k5 = st.columns(5, gap="small")
with k1:
    kpi_card(1, "clipboard-list", "累计发布需求", f"{total:,}", "筛选范围内全部需求")
with k2:
    kpi_card(2, "circle-check-big", "成功完成互助数", f"{completed:,}",
             f"占全部需求 {completed / total * 100:.1f}%" if total else "—")
with k3:
    kpi_card(3, "percent", "接单率", f"{take_rate:.1f}%", f"已接单 {taken:,} 条")
with k4:
    kpi_card(4, "clock-3", "平均完成时长", f"{avg_hours:.1f} h", "已完成需求均值")
with k5:
    kpi_card(5, "star", "好评率", f"{good_rate:.1f}%", f"评分 ≥ 4.5 · {good_count:,} 条")

st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)

# ---------------------------------------------------------------- 第一排图表
left, right = st.columns(2, gap="medium")

with left:
    section_title("trending-up", "每日需求趋势", "发布量 / 完成量")
    daily = (
        df.assign(
            日期=df["发布时间"].dt.normalize(),
            完成标记=df["状态"].eq("已完成").astype(int),
        )
        .groupby("日期")
        .agg(发布量=("需求ID", "count"), 完成量=("完成标记", "sum"))
        .reindex(pd.date_range(start_date, end_date, freq="D"), fill_value=0)
        .rename_axis("日期")
        .reset_index()
    )
    trend_long = daily.melt(
        id_vars="日期", value_vars=["发布量", "完成量"], var_name="指标", value_name="数量"
    )
    trend = (
        alt.Chart(trend_long)
        .encode(
            x=alt.X("日期:T", title=None,
                    axis=alt.Axis(format="%m/%d", grid=False, labelColor=TEXT_MUTED)),
            y=alt.Y("数量:Q", title=None, axis=alt.Axis(gridColor=GRID_LINE, tickCount=5)),
            color=alt.Color(
                "指标:N",
                scale=alt.Scale(domain=["发布量", "完成量"], range=[MINT_MAIN, MINT_MID]),
                legend=alt.Legend(title=None, orient="top", direction="horizontal"),
            ),
            tooltip=[
                alt.Tooltip("日期:T", title="日期", format="%Y-%m-%d"),
                "指标:N",
                alt.Tooltip("数量:Q", title="数量"),
            ],
        )
        .mark_line(strokeWidth=2.4, point=True)
    )
    st.altair_chart(mint_chart_style(trend), width="stretch")

with right:
    section_title("bar-chart-3", "互助需求类型分布", "按需求条数")
    type_counts = df["类型"].value_counts().rename_axis("类型").reset_index(name="数量")
    type_chart = (
        alt.Chart(type_counts)
        .mark_bar(cornerRadiusEnd=5, size=30)
        .encode(
            x=alt.X("类型:N", sort="-y", title=None,
                    axis=alt.Axis(labelColor=TEXT_MUTED, domainColor="#e2efe9", tickColor="#e2efe9")),
            y=alt.Y("数量:Q", title=None, axis=alt.Axis(gridColor=GRID_LINE)),
            color=alt.Color("数量:Q", scale=alt.Scale(range=[MINT_LIGHT, MINT_MAIN]), legend=None),
            tooltip=[alt.Tooltip("类型:N", title="需求类型"), alt.Tooltip("数量:Q", title="条数")],
        )
    )
    st.altair_chart(mint_chart_style(type_chart), width="stretch")

# ---------------------------------------------------------------- 第二排图表
hour_left, hour_right = st.columns(2, gap="medium")

with hour_left:
    section_title("activity", "需求发布时段分布", "一天 24 小时")
    hour_counts = (
        df["发布时间"].dt.hour.value_counts()
        .reindex(range(24), fill_value=0)
        .rename_axis("小时")
        .reset_index(name="数量")
    )
    hour_counts["时段"] = hour_counts["小时"].map(lambda h: f"{h:02d}:00")
    hour_chart = (
        alt.Chart(hour_counts)
        .mark_bar(cornerRadiusEnd=4)
        .encode(
            x=alt.X(
                "时段:O",
                sort=[f"{h:02d}:00" for h in range(24)],
                title=None,
                axis=alt.Axis(
                    labelColor=TEXT_MUTED, domainColor="#e2efe9", tickColor="#e2efe9",
                    values=[f"{h:02d}:00" for h in range(0, 24, 2)], labelFontSize=9,
                ),
            ),
            y=alt.Y("数量:Q", title=None, axis=alt.Axis(gridColor=GRID_LINE)),
            color=alt.Color("数量:Q", scale=alt.Scale(range=[MINT_LIGHT, MINT_MAIN]), legend=None),
            tooltip=[alt.Tooltip("时段:O", title="时段"), alt.Tooltip("数量:Q", title="条数")],
        )
    )
    st.altair_chart(mint_chart_style(hour_chart), width="stretch")

with hour_right:
    section_title("map-pin", "各小区需求数量分布", "按小区")
    community_counts = (
        df["小区"].value_counts().rename_axis("小区").reset_index(name="数量")
    )
    community_chart = (
        alt.Chart(community_counts)
        .mark_bar(cornerRadiusEnd=5, size=30)
        .encode(
            x=alt.X("小区:N", sort="-y", title=None,
                    axis=alt.Axis(labelColor=TEXT_MUTED, domainColor="#e2efe9", tickColor="#e2efe9")),
            y=alt.Y("数量:Q", title=None, axis=alt.Axis(gridColor=GRID_LINE)),
            color=alt.Color("数量:Q", scale=alt.Scale(range=[MINT_LIGHT, MINT_MAIN]), legend=None),
            tooltip=[alt.Tooltip("小区:N", title="小区"), alt.Tooltip("数量:Q", title="条数")],
        )
    )
    st.altair_chart(mint_chart_style(community_chart), width="stretch")

st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)

# ---------------------------------------------------------------- 履约明细表格
section_title("table-2", "履约明细", "原始互助数据 · 共 %d 条" % total)
table = df[
    ["需求ID", "发布时间", "类型", "小区", "状态", "是否有偿", "完成时长", "评分"]
].copy()
table["发布时间"] = table["发布时间"].dt.strftime("%Y-%m-%d %H:%M")
table["完成时长"] = table["完成时长"].map(lambda v: "—" if pd.isna(v) else f"{v:.1f} h")
table["评分"] = table["评分"].map(lambda v: "—" if pd.isna(v) else f"{v:.1f}")
table = table.sort_values("发布时间", ascending=False)

st.dataframe(
    table,
    width="stretch",
    hide_index=True,
    height=340,
    column_config={
        "需求ID": st.column_config.TextColumn("需求ID", width="small"),
        "发布时间": st.column_config.TextColumn("发布时间", width="medium"),
        "类型": st.column_config.TextColumn("类型", width="small"),
        "小区": st.column_config.TextColumn("小区", width="small"),
        "状态": st.column_config.TextColumn("状态", width="small"),
        "是否有偿": st.column_config.TextColumn("是否有偿", width="small"),
        "完成时长": st.column_config.TextColumn("完成时长", width="small"),
        "评分": st.column_config.TextColumn("评分", width="small"),
    },
)

st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)

# ---------------------------------------------------------------- 自动数据解读
peak_hour = int(df["发布时间"].dt.hour.value_counts().idxmax())
peak_count = int(df["发布时间"].dt.hour.value_counts().max())
top_type = df["类型"].value_counts().index[0]
top_type_count = int(df["类型"].value_counts().iloc[0])
top_community = df["小区"].value_counts().index[0]
top_community_count = int(df["小区"].value_counts().iloc[0])
good_word = "邻里满意度很不错" if good_rate >= 85 else "口碑还有一点提升空间"
tone_word = "互助氛围温和而活跃" if take_rate >= 70 else "接单环节还有提升空间"

insight = (
    f"在筛选后的 <b>{total}</b> 条需求中，「{top_type}」类最常见（{top_type_count} 条，"
    f"占 {top_type_count / total * 100:.0f}%）；发布高峰集中在 "
    f"<b>{peak_hour:02d}:00–{(peak_hour + 1) % 24:02d}:00</b>（{peak_count} 条），"
    f"{top_community} 的需求量最高（{top_community_count} 条）。"
    f"整体接单率为 <b>{take_rate:.1f}%</b>，"
    f"已完成需求的平均完成时长约 <b>{avg_hours:.1f} 小时</b>，"
    f"好评率 <b>{good_rate:.1f}%</b>。{tone_word}，{good_word}；"
    f"可以重点关注高峰时段的人力调配，以及需求较少小区的覆盖。"
)

st.markdown(
    f'<div class="note-card">'
    f'<div class="note-title">{lucide("sparkles", 17)}数据小解读</div>'
    f'<p class="note-text">{insight}</p></div>',
    unsafe_allow_html=True,
)
