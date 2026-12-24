import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
st.write("最初の第一歩")
import streamlit as st
import random

st.set_page_config(page_title="10連ガチャシミュレーター", page_icon="🎰")

st.title("🎰 10連ガチャシミュレーター")
st.write("SSR確率 **3%** / 100連で天井確定 / 1回 300円")

SSR_ITEMS = ["👑 伝説の勇者", "🐉 終焉のドラゴン", "⚔️ 聖剣エクスカリバー", "✨ 時の支配者"]
SR_ITEMS = ["🛡️ 銀の騎士", "🔮 大魔導士", "🏹 エルフの弓使い", "🔥 炎の精霊"]
R_ITEMS = ["🌿 薬草", "🪵 こんぼう", "🪨 ただの石", "🍞 硬いパン", "🧦 片方の靴下"]

if "gacha_total" not in st.session_state:
    st.session_state.gacha_total = 0
if "gacha_pity" not in st.session_state:
    st.session_state.gacha_pity = 0
if "gacha_ssr" not in st.session_state:
    st.session_state.gacha_ssr = 0
if "gacha_history" not in st.session_state:
    st.session_state.gacha_history = []
if "gacha_last" not in st.session_state:
    st.session_state.gacha_last = []

def pull_once(guaranteed_sr=False):
    st.session_state.gacha_total += 1
    st.session_state.gacha_pity += 1

    if st.session_state.gacha_pity >= 100:
        st.session_state.gacha_pity = 0
        st.session_state.gacha_ssr += 1
        return ("SSR", random.choice(SSR_ITEMS), "🌟 天井確定")

    roll = random.random()
    if roll < 0.03:
        st.session_state.gacha_pity = 0
        st.session_state.gacha_ssr += 1
        return ("SSR", random.choice(SSR_ITEMS), "✨ 大当たり")
    elif roll < 0.20 or guaranteed_sr:
        return ("SR", random.choice(SR_ITEMS), "🔷 あたり")
    else:
        return ("R", random.choice(R_ITEMS), "⬜ ハズレ")

col1, col2, col3 = st.columns(3)
col1.metric("累計課金額", f"¥{st.session_state.gacha_total * 300:,}")
col2.metric("総ガチャ回数", f"{st.session_state.gacha_total} 回")
col3.metric("SSR獲得数", f"{st.session_state.gacha_ssr} 体")

st.progress(st.session_state.gacha_pity / 100, text=f"天井まであと {100 - st.session_state.gacha_pity} 回")

btn1, btn2 = st.columns(2)
with btn1:
    if st.button("🎲 単発ガチャ (¥300)", use_container_width=True):
        res = [pull_once()]
        st.session_state.gacha_last = res
        st.session_state.gacha_history = res + st.session_state.gacha_history
        if res[0][0] == "SSR":
            st.balloons()
        st.rerun()

with btn2:
    if st.button("🔥 10連ガチャ (¥3,000)", use_container_width=True, type="primary"):
        res = [pull_once(guaranteed_sr=(i == 9)) for i in range(10)]
        st.session_state.gacha_last = res
        st.session_state.gacha_history = res + st.session_state.gacha_history
        if any(r[0] == "SSR" for r in res):
            st.balloons()
        else:
            st.snow()
        st.rerun()

if st.session_state.gacha_last:
    st.divider()
    st.subheader("🎉 今回の結果")
    for rarity, item, note in st.session_state.gacha_last:
        if rarity == "SSR":
            st.success(f"**[{rarity}] {item}** — {note}")
        elif rarity == "SR":
            st.info(f"**[{rarity}] {item}** — {note}")
        else:
            st.write(f"[{rarity}] {item}")

if st.session_state.gacha_history:
    st.divider()
    with st.expander("📜 これまでの排出履歴を見る"):
        st.dataframe(
            [{"レア度": r, "アイテム": i, "備考": n} for r, i, n in st.session_state.gacha_history],
            use_container_width=True,
        )
    if st.button("データリセット（破産）"):
        st.session_state.gacha_total = 0
        st.session_state.gacha_pity = 0
        st.session_state.gacha_ssr = 0
        st.session_state.gacha_history = []
        st.session_state.gacha_last = []
        st.rerun()
