import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
st.write("最初の第一歩")
import streamlit as st
import time

st.set_page_config(page_title="体内時計チャレンジ", page_icon="⏱️")

st.title("⏱️ 体内時計チャレンジ")
st.write("タイマーを見ずに、目標タイムぴったりでストップを押してください。")

if "running" not in st.session_state:
    st.session_state.running = False
if "start_time" not in st.session_state:
    st.session_state.start_time = 0.0
if "history" not in st.session_state:
    st.session_state.history = []

target = st.select_slider(
    "目標タイム（秒）を選んでください",
    options=[3.0, 5.0, 7.0, 10.0, 15.0],
    value=5.0,
    disabled=st.session_state.running
)

if not st.session_state.running:
    if st.button("🚀 スタート！", use_container_width=True, type="primary"):
        st.session_state.start_time = time.time()
        st.session_state.running = True
        st.rerun()
else:
    st.info(f"計測中... 頭の中で **{target:.0f}秒** 数えたら押してください！")
    if st.button("🛑 ストップ！", use_container_width=True, type="primary"):
        elapsed = time.time() - st.session_state.start_time
        diff = elapsed - target
        abs_diff = abs(diff)
        st.session_state.running = False

        if abs_diff <= 0.05:
            rank = "👑 神の領域（人間卒業）"
            st.balloons()
        elif abs_diff <= 0.2:
            rank = "🔥 プロの体内時計"
            st.balloons()
        elif abs_diff <= 0.5:
            rank = "👍 なかなか優秀"
        elif abs_diff <= 1.0:
            rank = "😅 ちょっとズレてる"
        else:
            rank = "💀 時計を買おう"
            st.snow()

        st.session_state.history.insert(0, {
            "目標(秒)": target,
            "記録(秒)": round(elapsed, 2),
            "誤差(秒)": f"{diff:+.2f}",
            "ランク": rank
        })

        col1, col2 = st.columns(2)
        col1.metric("あなたの記録", f"{elapsed:.2f} 秒", f"{diff:+.2f} 秒")
        col2.metric("判定", rank)

if st.session_state.history:
    st.divider()
    st.subheader("📜 これまでの挑戦履歴")
    st.dataframe(st.session_state.history, use_container_width=True)
    if st.button("履歴をリセット"):
        st.session_state.history = []
        st.rerun()
