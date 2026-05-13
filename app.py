import streamlit as st
import random
import pandas as pd

# =========================================
# 画面設定
# =========================================

st.set_page_config(
    page_title="WORLD CUP CAREER MODE",
    layout="wide"
)

st.title("🏆 WORLD CUP CAREER MODE")
st.subheader("64チーム・育成・移籍・実況・キャリアモード")

# =========================================
# 64チーム
# =========================================

countries = [
    "Japan","Argentina","France","Brazil",
    "England","Spain","Germany","Portugal",
    "Italy","Netherlands","Belgium","Croatia",
    "USA","Mexico","Morocco","Korea",
    "Uruguay","Colombia","Chile","Peru",
    "Denmark","Sweden","Norway","Poland",
    "Turkey","Switzerland","Austria","Serbia",
    "Nigeria","Egypt","Cameroon","Ghana",
    "Canada","Australia","Iran","Saudi",
    "Qatar","China","Thailand","Vietnam",
    "Indonesia","India","Pakistan","Iraq",
    "Ukraine","Greece","Czech","Hungary",
    "Scotland","Wales","Ireland","Finland",
    "Algeria","Tunisia","Senegal","Mali",
    "SouthAfrica","Ecuador","Bolivia","Paraguay",
    "Venezuela","CostaRica","Panama","Jamaica"
]

# =========================================
# 選手生成
# =========================================

players = {}

for country in countries:

    squad = []

    for i in range(15):

        player = {
            "name": f"{country}_Player_{i+1}",
            "power": random.randint(65, 95),
            "age": random.randint(18, 34)
        }

        squad.append(player)

    players[country] = squad

# =========================================
# 国の強さ
# =========================================

def calc_team_power(team):

    total = 0

    for p in players[team]:
        total += p["power"]

    return round(total / len(players[team]), 1)

# =========================================
# 若手発掘
# =========================================

def scout_player(team):

    names = [
        "Aoi","Ren","Sora","Yuma",
        "Haru","Kaito","Takumi"
    ]

    rookie = {
        "name": random.choice(names),
        "power": random.randint(60, 80),
        "age": random.randint(16, 19)
    }

    players[team].append(rookie)

    return rookie

# =========================================
# 成長
# =========================================

def grow_players():

    for team in players:

        for p in players[team]:

            if p["age"] <= 24:
                p["power"] += random.randint(0, 3)

            elif p["age"] >= 30:
                p["power"] -= random.randint(0, 2)

            p["power"] = max(50, min(99, p["power"]))

            p["age"] += 1

# =========================================
# 移籍
# =========================================

def transfer_market():

    all_teams = list(players.keys())

    for _ in range(20):

        from_team = random.choice(all_teams)
        to_team = random.choice(all_teams)

        if from_team != to_team:

            player = random.choice(players[from_team])

            players[from_team].remove(player)

            players[to_team].append(player)

# =========================================
# 試合
# =========================================

def simulate_match(team1, team2):

    power1 = calc_team_power(team1)
    power2 = calc_team_power(team2)

    diff = power1 - power2

    goal1 = max(
        0,
        int(random.gauss(
            2 + diff * 0.05,
            1.5
        ))
    )

    goal2 = max(
        0,
        int(random.gauss(
            2 - diff * 0.05,
            1.5
        ))
    )

    return goal1, goal2

# =========================================
# 実況
# =========================================

def commentary(team1, team2, g1, g2):

    comments = [
        f"⚽ {team1} の高速カウンター！！",
        f"🔥 {team2} の猛攻！！",
        "😱 スーパーセーブ！！",
        "🎯 ミドルシュート！！",
        "⚡ ドリブル突破！！",
        "📣 スタジアム大歓声！！",
        "💥 強烈なシュート！！"
    ]

    for c in comments:
        st.write(c)

    st.success(f"{team1} {g1} - {g2} {team2}")

# =========================================
# グループ作成
# =========================================

group_names = [
    "A","B","C","D",
    "E","F","G","H",
    "I","J","K","L",
    "M","N","O","P"
]

groups = {}

index = 0

for g in group_names:

    groups[g] = countries[index:index+4]

    index += 4

# =========================================
# グループリーグ
# =========================================

def group_stage(group_teams):

    table = {}

    for t in group_teams:

        table[t] = {
            "Points": 0,
            "GF": 0,
            "GA": 0,
            "GD": 0
        }

    logs = []

    for i in range(len(group_teams)):

        for j in range(i + 1, len(group_teams)):

            t1 = group_teams[i]
            t2 = group_teams[j]

            g1, g2 = simulate_match(t1, t2)

            logs.append([t1, g1, g2, t2])

            table[t1]["GF"] += g1
            table[t1]["GA"] += g2

            table[t2]["GF"] += g2
            table[t2]["GA"] += g1

            if g1 > g2:
                table[t1]["Points"] += 3

            elif g2 > g1:
                table[t2]["Points"] += 3

            else:
                table[t1]["Points"] += 1
                table[t2]["Points"] += 1

    for t in table:

        table[t]["GD"] = (
            table[t]["GF"] - table[t]["GA"]
        )

    ranking = sorted(
        table.items(),
        key=lambda x: (
            x[1]["Points"],
            x[1]["GD"],
            x[1]["GF"]
        ),
        reverse=True
    )

    return ranking, logs

# =========================================
# PKあり
# =========================================

def knockout(team1, team2):

    g1, g2 = simulate_match(team1, team2)

    commentary(team1, team2, g1, g2)

    if g1 > g2:
        return team1

    elif g2 > g1:
        return team2

    else:

        winner = random.choice([team1, team2])

        st.warning(f"PK勝利 → {winner}")

        return winner

# =========================================
# 日本代表表示
# =========================================

st.header("🇯🇵 JAPAN SQUAD")

japan_df = pd.DataFrame(players["Japan"])

st.dataframe(japan_df)

# =========================================
# 若手発掘
# =========================================

if st.button("🔍 若手発掘"):

    rookie = scout_player("Japan")

    st.success(
        f"""
        新選手獲得！

        名前: {rookie['name']}
        能力: {rookie['power']}
        年齢: {rookie['age']}
        """
    )

# =========================================
# 1年進める
# =========================================

if st.button("📅 1年進める"):

    grow_players()

    transfer_market()

    st.success("選手が成長しました！")

# =========================================
# ワールドカップ
# =========================================

if st.button("🏆 ワールドカップ開始"):

    qualified = []

    # -----------------------------
    # グループリーグ
    # -----------------------------

    st.header("🌍 GROUP STAGE")

    for g in groups:

        st.subheader(f"GROUP {g}")

        ranking, logs = group_stage(groups[g])

        for m in logs:

            commentary(
                m[0],
                m[3],
                m[1],
                m[2]
            )

        df = pd.DataFrame(
            [r[1] for r in ranking],
            index=[r[0] for r in ranking]
        )

        st.dataframe(df)

        qualified.append(ranking[0][0])
        qualified.append(ranking[1][0])

    # -----------------------------
    # ベスト32
    # -----------------------------

    st.header("🔥 ROUND OF 32")

    round16 = []

    for i in range(0, len(qualified), 2):

        winner = knockout(
            qualified[i],
            qualified[i+1]
        )

        round16.append(winner)

    # -----------------------------
    # ベスト16
    # -----------------------------

    st.header("⚔️ ROUND OF 16")

    quarter = []

    for i in range(0, len(round16), 2):

        winner = knockout(
            round16[i],
            round16[i+1]
        )

        quarter.append(winner)

    # -----------------------------
    # 準々決勝
    # -----------------------------

    st.header("💥 QUARTER FINAL")

    semi = []

    for i in range(0, len(quarter), 2):

        winner = knockout(
            quarter[i],
            quarter[i+1]
        )

        semi.append(winner)

    # -----------------------------
    # 準決勝
    # -----------------------------

    st.header("🔥 SEMI FINAL")

    finalists = []

    for i in range(0, len(semi), 2):

        winner = knockout(
            semi[i],
            semi[i+1]
        )

        finalists.append(winner)

    # -----------------------------
    # 決勝
    # -----------------------------

    st.header("🏆 FINAL")

    champion = knockout(
        finalists[0],
        finalists[1]
    )

    st.balloons()

    st.success(
        f"🏆 WORLD CUP 優勝国: {champion}"
    )

# =========================================
# 世界ランキング
# =========================================

st.header("🌎 WORLD RANKING")

ranking = []

for team in countries:

    ranking.append({
        "Team": team,
        "Power": calc_team_power(team)
    })

ranking_df = pd.DataFrame(ranking)

ranking_df = ranking_df.sort_values(
    "Power",
    ascending=False
)

st.dataframe(ranking_df)
