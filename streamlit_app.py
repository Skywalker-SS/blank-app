import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
st.write("最初の第一歩")
import streamlit as st
import time
import random
import plotly.graph_objects as go

st.set_page_config(page_title="ミニアプリ集", page_icon="🎮", layout="centered")

def render_timer():
    st.title("⏱️ 体内時計チャレンジ")
    st.write("タイマーを見ずに、目標タイムぴったりでストップを押してください。")

    if "timer_running" not in st.session_state:
        st.session_state.timer_running = False
    if "timer_start" not in st.session_state:
        st.session_state.timer_start = 0.0
    if "timer_history" not in st.session_state:
        st.session_state.timer_history = []

    target = st.select_slider(
        "目標タイム（秒）を選んでください",
        options=[3.0, 5.0, 7.0, 10.0, 15.0],
        value=5.0,
        disabled=st.session_state.timer_running,
    )

    if not st.session_state.timer_running:
        if st.button("🚀 スタート！", use_container_width=True, type="primary"):
            st.session_state.timer_start = time.time()
            st.session_state.timer_running = True
            st.rerun()
    else:
        st.info(f"計測中... 頭の中で **{target:.0f}秒** 数えたら押してください！")
        if st.button("🛑 ストップ！", use_container_width=True, type="primary"):
            elapsed = time.time() - st.session_state.timer_start
            diff = elapsed - target
            abs_diff = abs(diff)
            st.session_state.timer_running = False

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

            st.session_state.timer_history.insert(0, {
                "目標(秒)": target,
                "記録(秒)": round(elapsed, 2),
                "誤差(秒)": f"{diff:+.2f}",
                "ランク": rank,
            })

            col1, col2 = st.columns(2)
            col1.metric("あなたの記録", f"{elapsed:.2f} 秒", f"{diff:+.2f} 秒")
            col2.metric("判定", rank)

    if st.session_state.timer_history:
        st.divider()
        st.subheader("📜 これまでの挑戦履歴")
        st.dataframe(st.session_state.timer_history, use_container_width=True)
        if st.button("履歴をリセット", key="reset_timer"):
            st.session_state.timer_history = []
            st.rerun()

def render_gacha():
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
        if st.button("データリセット（破産）", key="reset_gacha"):
            st.session_state.gacha_total = 0
            st.session_state.gacha_pity = 0
            st.session_state.gacha_ssr = 0
            st.session_state.gacha_history = []
            st.session_state.gacha_last = []
            st.rerun()

def render_rpg_diagnosis():
    st.title("⚔️ あなたの『隠れRPGジョブ』診断")
    st.write("5つの日常シチュエーションから、あなたの本当の職業とステータスを暴きます。")

    QUESTIONS = [
        {
            "q": "Q1. 課題や仕事の締切まであと3日。今のあなたは？",
            "options": {
                "すでに8割終わっている": {"plan": 3, "energy": 1, "chaos": 0, "chill": 0},
                "計画表だけ完璧に作って満足する": {"plan": 2, "energy": 0, "chaos": 1, "chill": 1},
                "前日の深夜に覚醒して一気に終わらせる": {"plan": 0, "energy": 3, "chaos": 2, "chill": 0},
                "とりあえず布団に入って現実逃避する": {"plan": 0, "energy": 0, "chaos": 1, "chill": 3},
            },
        },
        {
            "q": "Q2. スマホの充電が残り5%！充電器はない。どうする？",
            "options": {
                "常にモバイルバッテリーを持ち歩いているので無傷": {"plan": 3, "energy": 0, "chaos": 0, "chill": 1},
                "省電力モードにして画面を極限まで暗くする": {"plan": 1, "energy": 1, "chaos": 0, "chill": 2},
                "切れる前にSNSに「充電ない」と投稿する": {"plan": 0, "energy": 2, "chaos": 3, "chill": 0},
                "切れたら切れたでデジタルデトックスを楽しむ": {"plan": 0, "energy": 0, "chaos": 1, "chill": 3},
            },
        },
        {
            "q": "Q3. グループ作業でのあなたの立ち位置は？",
            "options": {
                "進行管理・スケジュール調整役": {"plan": 3, "energy": 2, "chaos": 0, "chill": 0},
                "思いつきで面白いアイデアを投げる役": {"plan": 0, "energy": 2, "chaos": 3, "chill": 0},
                "言われたタスクを黙々とこなす職人": {"plan": 1, "energy": 1, "chaos": 0, "chill": 2},
                "場の空気を和ませるマスコット枠": {"plan": 0, "energy": 1, "chaos": 1, "chill": 3},
            },
        },
        {
            "q": "Q4. 夜中の2時に急にラーメンが食べたくなったら？",
            "options": {
                "明日の健康を考えて水を飲んで寝る": {"plan": 3, "energy": 0, "chaos": 0, "chill": 1},
                "24時間営業の店に今すぐ突撃する": {"plan": 0, "energy": 3, "chaos": 2, "chill": 0},
                "カップ麺にお湯を注いで背徳感を味わう": {"plan": 0, "energy": 1, "chaos": 2, "chill": 2},
                "ラーメンの動画を見ながら空腹を紛らわす": {"plan": 1, "energy": 0, "chaos": 1, "chill": 3},
            },
        },
        {
            "q": "Q5. 予定のない完全オフの休日、何をする？",
            "options": {
                "朝からカフェやジムに行って充実させる": {"plan": 2, "energy": 3, "chaos": 0, "chill": 0},
                "昼まで寝て、気づいたら夕方になっている": {"plan": 0, "energy": 0, "chaos": 1, "chill": 3},
                "急に部屋の模様替えや謎のDIYを始める": {"plan": 0, "energy": 2, "chaos": 3, "chill": 0},
                "やりたかったことをリスト化して消化する": {"plan": 3, "energy": 1, "chaos": 0, "chill": 1},
            },
        },
    ]

    JOBS = {
        "plan": {
            "title": "🛡️ 完璧主義のパラディン",
            "catch": "備えあれば憂いなし。パーティの絶対的守護神。",
            "desc": "計画性と安定感がバツグン。周りからの信頼も厚いが、予定外のハプニングが起きるとHPがごっそり削られる弱点あり。",
            "best": "🔥 締切ギリギリの魔術師",
            "worst": "🃏 予測不能のトリックスター",
            "color": "#3B82F6",
        },
        "energy": {
            "title": "🔥 締切ギリギリの魔術師",
            "catch": "追い込まれてからが本番。火事場の馬鹿力マスター。",
            "desc": "普段はのんびりしているが、ここぞという時の爆発力と行動力は最強クラス。深夜2時のテンションで世界を救うタイプ。",
            "best": "🛡️ 完璧主義のパラディン",
            "worst": "🦥 省エネの賢者",
            "color": "#EF4444",
        },
        "chaos": {
            "title": "🃏 予測不能のトリックスター",
            "catch": "面白ければOK！常識を壊すアイデアマン。",
            "desc": "独自の発想力とノリの良さで場を盛り上げるムードメーカー。本人に悪気はないが、気づくと周囲をカオスに巻き込んでいる。",
            "best": "🦥 省エネの賢者",
            "worst": "🛡️ 完璧主義のパラディン",
            "color": "#A855F7",
        },
        "chill": {
            "title": "🦥 省エネの賢者",
            "catch": "最小の労力で最大の平和を守るマイペース王。",
            "desc": "ストレスを溜め込まない達人。何事にも動じないメンタルを持ち、周りが慌てているときほど冷静なツッコミを入れる。",
            "best": "🃏 予測不能のトリックスター",
            "worst": "🔥 締切ギリギリの魔術師",
            "color": "#10B981",
        },
    }

    with st.form("diagnosis_form"):
        answers = []
        for i, item in enumerate(QUESTIONS):
            choice = st.radio(item["q"], list(item["options"].keys()), key=f"rpg_q_{i}")
            answers.append(item["options"][choice])
        submitted = st.form_submit_button("🔮 診断結果を見る！", use_container_width=True, type="primary")

    if submitted:
        scores = {"plan": 0, "energy": 0, "chaos": 0, "chill": 0}
        for ans in answers:
            for k, v in ans.items():
                scores[k] += v

        top_stat = max(scores, key=scores.get)
        job = JOBS[top_stat]

        st.balloons()
        st.divider()
        st.subheader("✨ あなたの隠れジョブは…")
        st.markdown(f"## {job['title']}")
        st.info(f"**「{job['catch']}」**\n\n{job['desc']}")

        st.subheader("📊 ステータス・レーダーチャート")
        categories = ["計画性", "爆発力・行動力", "カオス度", "マイペース度"]
        values = [scores["plan"], scores["energy"], scores["chaos"], scores["chill"]]

        fig = go.Figure(
            data=go.Scatterpolar(
                r=values + [values[0]],
                theta=categories + [categories[0]],
                fill="toself",
                line=dict(color=job["color"], width=3),
                fillcolor=job["color"],
                opacity=0.6,
            )
        )
        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 15], tickvals=[3, 6, 9, 12, 15]),
            ),
            showlegend=False,
            margin=dict(l=40, r=40, t=30, b=30),
            height=380,
        )
        st.plotly_chart(fig, use_container_width=True)

        col1, col2 = st.columns(2)
        col1.success(f"**相性◎**\n\n{job['best']}")
        col2.error(f"**天敵×**\n\n{job['worst']}")

        st.subheader("📋 シェア用テキスト（右上のボタンでコピー）")
        share_text = (
            f"【隠れRPGジョブ診断】\n"
            f"私のジョブは『{job['title']}』でした！\n"
            f"「{job['catch']}」\n"
            f"計画性:{scores['plan']} / 行動力:{scores['energy']} / カオス度:{scores['chaos']} / マイペース:{scores['chill']}"
        )
        st.code(share_text, language=None)

st.sidebar.title("🎮 ミニアプリ集")
app_choice = st.sidebar.radio(
    "遊びたいアプリを選んでください",
    [
        "⏱️ 体内時計チャレンジ",
        "🎰 10連ガチャシミュレーター",
        "⚔️ 隠れRPGジョブ診断",
    ],
)

if app_choice == "⏱️ 体内時計チャレンジ":
    render_timer()
elif app_choice == "🎰 10連ガチャシミュレーター":
    render_gacha()
elif app_choice == "⚔️ 隠れRPGジョブ診断":
    render_rpg_diagnosis()
