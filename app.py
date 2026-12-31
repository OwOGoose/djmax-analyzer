import streamlit as st
import pandas as pd
import plotly.express as px

# 1. 網頁基本設定
st.set_page_config(page_title="DJMAX 成績分析工具", layout="wide")
st.title("🎵 DJMAX RESPECT V 成績分析工具")
st.caption("支援 SC / 一般難度獨立切換、自訂達標門檻、卡關難度診斷與單曲歷史紀錄查詢")

# 2. 準備豐富的預設展示資料（共 48 筆，涵蓋各種模式與難度，多數落在 85%~95%）
default_data = pd.DataFrame([
    # --- 經典與熱門曲目（刻意包含重複歌名，方便展示歷史紀錄查詢） ---
    {"歌名": "glory day", "模式": "4B", "難度": "HD", "等級": 6, "達成率": 94.82, "狀態": "FC"},
    {"歌名": "glory day", "模式": "4B", "難度": "MX", "等級": 9, "達成率": 91.45, "狀態": "CLEAR"},
    {"歌名": "glory day", "模式": "4B", "難度": "SC", "等級": 7, "達成率": 89.60, "狀態": "CLEAR"},
    {"歌名": "glory day", "模式": "6B", "難度": "MX", "等級": 10, "達成率": 88.24, "狀態": "CLEAR"},
    {"歌名": "OBLIVION", "模式": "4B", "難度": "MX", "等級": 8, "達成率": 95.60, "狀態": "FC"},
    {"歌名": "OBLIVION", "模式": "4B", "難度": "SC", "等級": 5, "達成率": 93.15, "狀態": "CLEAR"},
    {"歌名": "OBLIVION", "模式": "5B", "難度": "SC", "等級": 6, "達成率": 90.42, "狀態": "CLEAR"},
    {"歌名": "OBLIVION", "模式": "6B", "難度": "SC", "等級": 8, "達成率": 87.30, "狀態": "CLEAR"},
    {"歌名": "Nightmare", "模式": "4B", "難度": "MX", "等級": 12, "達成率": 86.75, "狀態": "CLEAR"},
    {"歌名": "Nightmare", "模式": "6B", "難度": "MX", "等級": 13, "達成率": 85.40, "狀態": "CLEAR"},
    {"歌名": "Nightmare", "模式": "6B", "難度": "SC", "等級": 12, "達成率": 84.18, "狀態": "CLEAR"},
    {"歌名": "HAMSIN", "模式": "4B", "難度": "MX", "等級": 11, "達成率": 90.88, "狀態": "CLEAR"},
    {"歌名": "HAMSIN", "模式": "6B", "難度": "SC", "等級": 12, "達成率": 86.12, "狀態": "CLEAR"},
    {"歌名": "Misty Er'A", "模式": "4B", "難度": "NM", "等級": 4, "達成率": 96.40, "狀態": "FC"},
    {"歌名": "Misty Er'A", "模式": "4B", "難度": "SC", "等級": 9, "達成率": 91.20, "狀態": "CLEAR"},
    {"歌名": "Misty Er'A", "模式": "5B", "難度": "SC", "等級": 9, "達成率": 88.95, "狀態": "CLEAR"},
    {"歌名": "Liar", "模式": "4B", "難度": "MX", "等級": 10, "達成率": 92.35, "狀態": "CLEAR"},
    {"歌名": "Liar", "模式": "6B", "難度": "MX", "等級": 11, "達成率": 89.70, "狀態": "CLEAR"},
    {"歌名": "Liar", "模式": "6B", "難度": "SC", "等級": 11, "達成率": 87.55, "狀態": "CLEAR"},
    {"歌名": "Brand NEW Days", "模式": "4B", "難度": "SC", "等級": 15, "達成率": 85.10, "狀態": "CLEAR"},
    {"歌名": "Brand NEW Days", "模式": "4B", "難度": "MX", "等級": 12, "達成率": 89.33, "狀態": "CLEAR"},
    {"歌名": "We're All Gonna Die", "模式": "4B", "難度": "SC", "等級": 14, "達成率": 86.42, "狀態": "CLEAR"},
    {"歌名": "We're All Gonna Die", "模式": "8B", "難度": "SC", "等級": 14, "達成率": 83.90, "狀態": "CLEAR"},
    # --- 4B 其他曲目 ---
    {"歌名": "BlythE", "模式": "4B", "難度": "MX", "等級": 10, "達成率": 93.40, "狀態": "CLEAR"},
    {"歌名": "BlythE", "模式": "4B", "難度": "SC", "等級": 10, "達成率": 88.65, "狀態": "CLEAR"},
    {"歌名": "Thor", "模式": "4B", "難度": "SC", "等級": 11, "達成率": 87.90, "狀態": "CLEAR"},
    {"歌名": "SON OF SUN", "模式": "4B", "難度": "HD", "等級": 8, "達成率": 94.10, "狀態": "FC"},
    {"歌名": "SON OF SUN", "模式": "4B", "難度": "MX", "等級": 13, "達成率": 86.20, "狀態": "CLEAR"},
    {"歌名": "Mulch", "模式": "4B", "難度": "SC", "等級": 8, "達成率": 92.80, "狀態": "CLEAR"},
    {"歌名": "BlackCat", "模式": "4B", "難度": "HD", "等級": 7, "達成率": 94.55, "狀態": "FC"},
    {"歌名": "Fermion", "模式": "4B", "難度": "MX", "等級": 14, "達成率": 85.75, "狀態": "CLEAR"},
    # --- 5B 其他曲目 ---
    {"歌名": "End of the Moonlight", "模式": "5B", "難度": "HD", "等級": 7, "達成率": 93.90, "狀態": "CLEAR"},
    {"歌名": "End of the Moonlight", "模式": "5B", "難度": "SC", "等級": 6, "達成率": 91.50, "狀態": "CLEAR"},
    {"歌名": "Never Say", "模式": "5B", "難度": "MX", "等級": 9, "達成率": 90.15, "狀態": "CLEAR"},
    {"歌名": "Memory of Beach", "模式": "5B", "難度": "HD", "等級": 6, "達成率": 94.60, "狀態": "FC"},
    {"歌名": "U.A.D", "模式": "5B", "難度": "SC", "等級": 10, "達成率": 87.40, "狀態": "CLEAR"},
    # --- 6B 其他曲目 ---
    {"歌名": "WhiteBlue", "模式": "6B", "難度": "MX", "等級": 12, "達成率": 88.10, "狀態": "CLEAR"},
    {"歌名": "WhiteBlue", "模式": "6B", "難度": "SC", "等級": 11, "達成率": 86.85, "狀態": "CLEAR"},
    {"歌名": "Running Girl", "模式": "6B", "難度": "HD", "等級": 5, "達成率": 95.80, "狀態": "PP"},
    {"歌名": "Running Girl", "模式": "6B", "難度": "SC", "等級": 4, "達成率": 93.25, "狀態": "FC"},
    {"歌名": "O'men", "模式": "6B", "難度": "MX", "等級": 10, "達成率": 91.60, "狀態": "CLEAR"},
    {"歌名": "DIE IN", "模式": "6B", "難度": "SC", "等級": 15, "達成率": 85.05, "狀態": "CLEAR"},
    # --- 8B 其他曲目 ---
    {"歌名": "JBG", "模式": "8B", "難度": "NM", "等級": 5, "達成率": 92.40, "狀態": "CLEAR"},
    {"歌名": "JBG", "模式": "8B", "難度": "HD", "等級": 8, "達成率": 88.30, "狀態": "CLEAR"},
    {"歌名": "Syriana", "模式": "8B", "難度": "MX", "等級": 11, "達成率": 87.15, "狀態": "CLEAR"},
    {"歌名": "Sin", "模式": "8B", "難度": "SC", "等級": 10, "達成率": 86.50, "狀態": "CLEAR"},
    {"歌名": "NB RANGER - Virgin Force", "模式": "8B", "難度": "HD", "等級": 9, "達成率": 89.40, "狀態": "CLEAR"},
    {"歌名": "Airwave", "模式": "8B", "難度": "NM", "等級": 4, "達成率": 94.90, "狀態": "FC"},
])

# 初始化暫存狀態 (session_state)
if "scores_df" not in st.session_state:
    st.session_state.scores_df = default_data.copy()
if "last_uploaded_file" not in st.session_state:
    st.session_state.last_uploaded_file = None

# 3. 側邊欄：核心控制開關
st.sidebar.header("⚙️ 分析模式設定")
is_sc_mode = st.sidebar.toggle("🔥 啟用 SC 難度模式", value=True, help="開啟時僅顯示 SC 成績；關閉時僅顯示 NM / HD / MX 成績")
target_rate = st.sidebar.slider("🎯 自訂達標要求 (%)", min_value=80.0, max_value=100.0, value=90.0, step=0.5)

st.sidebar.divider()

# 4. 側邊欄：資料管理 (上傳/新增/下載)
st.sidebar.header("📂 資料管理")
uploaded_file = st.sidebar.file_uploader("上傳成績 CSV 檔", type=["csv"])

if uploaded_file is not None and uploaded_file.name != st.session_state.last_uploaded_file:
    try:
        st.session_state.scores_df = pd.read_csv(uploaded_file)
        st.session_state.last_uploaded_file = uploaded_file.name
        st.sidebar.success(f"已載入：{uploaded_file.name}")
    except Exception as e:
        st.sidebar.error(f"讀取失敗：{e}")
elif uploaded_file is None and st.session_state.last_uploaded_file is not None:
    st.session_state.last_uploaded_file = None

with st.sidebar.expander("➕ 手動新增單筆成績"):
    with st.form("add_score_form", clear_on_submit=True):
        new_song = st.text_input("歌名")
        new_mode = st.selectbox("模式", ["4B", "5B", "6B", "8B"])
        new_diff = st.selectbox("難度", ["NM", "HD", "MX", "SC"])
        new_level = st.number_input("等級 (1~15)", min_value=1, max_value=15, value=10)
        new_rate = st.number_input("達成率 (%)", min_value=0.0, max_value=100.0, value=90.0, step=0.01, format="%.2f")
        new_status = st.selectbox("狀態", ["CLEAR", "FC", "PP"])
        submitted = st.form_submit_button("加入紀錄")

        if submitted:
            if new_song.strip() == "":
                st.warning("請輸入歌名！")
            else:
                new_row = pd.DataFrame([{
                    "歌名": new_song.strip(),
                    "模式": new_mode,
                    "難度": new_diff,
                    "等級": int(new_level),
                    "達成率": float(new_rate),
                    "狀態": new_status
                }])
                st.session_state.scores_df = pd.concat([st.session_state.scores_df, new_row], ignore_index=True)
                st.success(f"已新增：{new_song}")

csv_export = st.session_state.scores_df.to_csv(index=False).encode("utf-8-sig")
st.sidebar.download_button(
    label="💾 下載目前成績 / 範本 CSV",
    data=csv_export,
    file_name="my_djmax_scores.csv",
    mime="text/csv",
    use_container_width=True
)

st.sidebar.divider()

# 5. 側邊欄：進階篩選條件
st.sidebar.header("🔍 篩選條件")
df = st.session_state.scores_df

# 優先套用 SC 切換開關
if is_sc_mode:
    mode_label = "SC 難度 (1~15)"
    base_df = df[df["難度"] == "SC"].copy()
else:
    mode_label = "一般難度 NM / HD / MX (1~15)"
    base_df = df[df["難度"].isin(["NM", "HD", "MX"])].copy()

search_keyword = st.sidebar.text_input("篩選歌名關鍵字")
all_modes = base_df["模式"].unique().tolist()
selected_modes = st.sidebar.multiselect("按鍵模式", options=all_modes, default=all_modes)

# 套用按鍵與關鍵字篩選
filtered_df = base_df[base_df["模式"].isin(selected_modes)]
if search_keyword:
    filtered_df = filtered_df[filtered_df["歌名"].str.contains(search_keyword, case=False, na=False)]

# 6. 頂部提示與 KPI 數據卡片
st.info(f"目前分析模式：**{mode_label}** ｜ 目前達標門檻：**{target_rate:.1f}%**")

col1, col2, col3, col4 = st.columns(4)
col1.metric("紀錄曲數", f"{len(filtered_df)} 首", border=True)
col2.metric("平均達成率", f"{filtered_df['達成率'].mean():.2f}%" if not filtered_df.empty else "0.00%", border=True)
col3.metric("達標曲數", f"{(filtered_df['達成率'] >= target_rate).sum()} 首", border=True)
col4.metric("未達標 (卡關) 曲數", f"{(filtered_df['達成率'] < target_rate).sum()} 首", border=True)

st.divider()

# 共用的表格欄位進度條設定
column_settings = {
    "達成率": st.column_config.ProgressColumn(
        "達成率 (%)",
        format="%.2f",
        min_value=0,
        max_value=100,
    ),
}

# 7. 主畫面分頁籤（新增第 4 個分頁：歌曲歷史紀錄查詢）
tab1, tab2, tab3, tab4 = st.tabs([
    "📋 完整成績單",
    "📊 實力總覽 (長條圖)",
    "🚧 卡關難度分析",
    "🔎 歌曲歷史紀錄查詢"
])

# --- 分頁 1：完整成績單 ---
with tab1:
    if not filtered_df.empty:
        st.subheader(f"完整成績清單（{mode_label}）")
        st.dataframe(
            filtered_df.sort_values(by=["等級", "達成率"], ascending=[False, False]),
            column_config=column_settings,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning(f"在【{mode_label}】與目前的篩選條件下沒有任何資料！")

# --- 分頁 2：實力總覽（只留長條圖 + 達標線） ---
with tab2:
    if not filtered_df.empty:
        st.subheader("各等級平均達成率")
        level_avg = filtered_df.groupby("等級")["達成率"].mean().reset_index()

        y_min = max(0, min(80, level_avg["達成率"].min() - 5))

        fig_bar = px.bar(
            level_avg,
            x="等級",
            y="達成率",
            text_auto=".2f",
            range_y=[y_min, 100],
            color="達成率",
            color_continuous_scale="Purp"
        )
        fig_bar.add_hline(
            y=target_rate,
            line_dash="dash",
            line_color="#FF4B91",
            annotation_text=f"達標線 {target_rate:.1f}%",
            annotation_position="top left"
        )
        fig_bar.update_layout(xaxis=dict(dtick=1))
        st.plotly_chart(fig_bar, use_container_width=True)
    else:
        st.warning(f"在【{mode_label}】與目前的篩選條件下沒有資料可繪圖！")

# --- 分頁 3：卡關難度分析 ---
with tab3:
    if not filtered_df.empty:
        st.subheader("各等級卡關程度統計")
        stats = filtered_df.groupby("等級").agg(
            遊玩曲數=("歌名", "count"),
            平均達成率=("達成率", "mean"),
            未達標曲數=("達成率", lambda x: (x < target_rate).sum())
        ).reset_index()
        stats["與目標差距"] = (stats["平均達成率"] - target_rate).round(2)

        stuck_levels = stats[stats["未達標曲數"] > 0].sort_values(by=["未達標曲數", "平均達成率"], ascending=[False, True])

        if not stuck_levels.empty:
            worst_lv = int(stuck_levels.iloc[0]["等級"])
            worst_avg = stuck_levels.iloc[0]["平均達成率"]
            worst_cnt = int(stuck_levels.iloc[0]["未達標曲數"])
            st.error(f"🚨 目前最容易卡關的等級是 **Lv.{worst_lv}**（共有 **{worst_cnt}** 首未達標，平均達成率 **{worst_avg:.2f}%**）")

            st.dataframe(
                stuck_levels.sort_values(by="等級"),
                use_container_width=True,
                hide_index=True
            )

            st.subheader(f"未達標曲目清單（低於 {target_rate:.1f}%）")
            stuck_songs = filtered_df[filtered_df["達成率"] < target_rate].sort_values(by=["等級", "達成率"], ascending=[True, True])
            st.dataframe(
                stuck_songs,
                column_config=column_settings,
                use_container_width=True,
                hide_index=True
            )
        else:
            st.success(f"🎉 太強了！目前篩選條件下的所有曲目都已達到 **{target_rate:.1f}%** 的標準！")
    else:
        st.warning(f"在【{mode_label}】與目前的篩選條件下沒有資料可供分析！")

# --- 分頁 4：歌曲歷史紀錄查詢（不受 SC 開關限制，查全庫紀錄） ---
with tab4:
    st.subheader("🔎 查詢特定歌曲的所有歷史紀錄")
    st.caption("此分頁會搜尋全部紀錄（不分一般難度或 SC），方便你完整比較同一首歌的各種譜面成績。")

    all_songs = sorted(df["歌名"].dropna().unique().tolist())
    selected_song = st.selectbox("請選擇或直接輸入歌名搜尋：", options=all_songs, index=0 if all_songs else None)

    if selected_song:
        song_history = df[df["歌名"] == selected_song].copy()
        song_history["譜面標籤"] = song_history["模式"] + " " + song_history["難度"] + " Lv." + song_history["等級"].astype(str)

        s_col1, s_col2, s_col3 = st.columns(3)
        s_col1.metric("歷史紀錄筆數", f"{len(song_history)} 筆", border=True)
        s_col2.metric("該曲最高達成率", f"{song_history['達成率'].max():.2f}%", border=True)
        s_col3.metric("該曲平均達成率", f"{song_history['達成率'].mean():.2f}%", border=True)

        st.dataframe(
            song_history[["歌名", "模式", "難度", "等級", "達成率", "狀態"]].sort_values(by="達成率", ascending=False),
            column_config=column_settings,
            use_container_width=True,
            hide_index=True
        )

        # 若該曲有多筆紀錄，畫出比較圖表
        if len(song_history) > 1:
            st.subheader(f"《{selected_song}》各譜面成績比較")
            fig_song = px.bar(
                song_history,
                x="譜面標籤",
                y="達成率",
                color="難度",
                text_auto=".2f",
                range_y=[max(0, song_history["達成率"].min() - 5), 100]
            )
            st.plotly_chart(fig_song, use_container_width=True)