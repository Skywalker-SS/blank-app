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
import streamlit as st
import random

st.set_page_config(page_title="10連ガチャシミュレーター", page_icon="🎰")

st.title("🎰 10連ガチャシミュレーター")
st.write("SSR確率 **3%** / 100連で天井確定 / 1回 300円")

SSR_ITEMS = ["👑 伝説の勇者", "🐉 終焉のドラゴン", "⚔️ 聖剣エクスカリバー", "✨ 時の支配者"]
SR_ITEMS = ["🛡️ 銀の騎士", "🔮 大魔導士", "🏹 エルフの弓使い", "🔥 炎の精霊"]
R_ITEMS = ["🌿 薬草", "🪵 こんぼう", "🪨 ただの石", "🍞 硬いパン", "🧦 片方の靴下"]

if "total_pulls" not in st.session_state:
    st.session_state.total_pulls = 0
if "pity" not in st.session_state:
    st.session_state.pity = 0
if "ssr_count" not in st.session_state:
    st.session_state.ssr_count = 0
if "history" not in st.session_state:
    st.session_state.history = []
if "last_results" not in st.session_state:
    st.session_state.last_results = []

def pull_once(guaranteed_sr=False):
    st.session_state.total_pulls += 1
    st.session_state.pity += 1

    if st.session_state.pity >= 100:
        st.session_state.pity = 0
        st.session_state.ssr_count += 1
        return ("SSR", random.choice(SSR_ITEMS), "🌟 天井確定")

    roll = random.random()
    if roll < 0.03:
        st.session_state.pity = 0
        st.session_state.ssr_count += 1
        return ("SSR", random.choice(SSR_ITEMS), "✨ 大当たり")
    elif roll < 0.20 or guaranteed_sr:
        return ("SR", random.choice(SR_ITEMS), "🔷 あたり")
    else:
        return ("R", random.choice(R_ITEMS), "⬜ ハズレ")

col1, col2, col3 = st.columns(3)
col1.metric("累計課金額", f"¥{st.session_state.total_pulls * 300:,}")
col2.metric("総ガチャ回数", f"{st.session_state.total_pulls} 回")
col3.metric("SSR獲得数", f"{st.session_state.ssr_count} 体")

st.progress(st.session_state.pity / 100, text=f"天井まであと {100 - st.session_state.pity} 回")

btn1, btn2 = st.columns(2)
with btn1:
    if st.button("🎲 単発ガチャ (¥300)", use_container_width=True):
        res = [pull_once()]
        st.session_state.last_results = res
        st.session_state.history = res + st.session_state.history
        if res[0][0] == "SSR":
            st.balloons()
        st.rerun()

with btn2:
    if st.button("🔥 10連ガチャ (¥3,000)", use_container_width=True, type="primary"):
        res = [pull_once(guaranteed_sr=(i == 9)) for i in range(10)]
        st.session_state.last_results = res
        st.session_state.history = res + st.session_state.history
        if any(r[0] == "SSR" for r in res):
            st.balloons()
        else:
            st.snow()
        st.rerun()

if st.session_state.last_results:
    st.divider()
    st.subheader("🎉 今回の結果")
    for rarity, item, note in st.session_state.last_results:
        if rarity == "SSR":
            st.success(f"**[{rarity}] {item}** — {note}")
        elif rarity == "SR":
            st.info(f"**[{rarity}] {item}** — {note}")
        else:
            st.write(f"[{rarity}] {item}")

if st.session_state.history:
    st.divider()
    with st.expander("📜 これまでの排出履歴を見る"):
        st.dataframe(
            [{"レア度": r, "アイテム": i, "備考": n} for r, i, n in st.session_state.history],
            use_container_width=True
        )
    if st.button("データリセット（破産）"):
        st.session_state.total_pulls = 0
        st.session_state.pity = 0
        st.session_state.ssr_count = 0
        st.session_state.history = []
        st.session_state.last_results = []
        st.rerun()
