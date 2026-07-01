import streamlit as st
import random
import time
st.set_page_config(
    page_title='지뢰 운빨 데스',
    page_icon='mine_game_icon.png'
)
level = {
    1:{"size":5, "mines":1, "target":10, "poop":0},
    2:{"size":5, "mines":0, "target":12, "poop":4},
    3:{"size":5, "mines":3, "target":11, "poop":2},
    4:{"size":5, "mines":3, "target":10, "poop":1},
    5:{"size":5, "mines":5, "target":10, "poop":0}
    }

if "level" not in st.session_state:
    st.session_state.level = 1
if st.session_state.level not in level:
    st.session_state.level = 1
current_level = level[st.session_state.level]
SIZE = current_level["size"]
MINES = current_level["mines"]
TARGET = current_level["target"]
POOP =  current_level["poop"] # 👉 목표 클릭 수
# 페이지 설정 바로 아래

if "click_count" not in st.session_state:
    st.session_state.click_count = 0

if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()
play_time = int(time.time() - st.session_state.start_time)

min = play_time // 60
sec = play_time % 60

# 통계
if "mine_victory" not in st.session_state:
    st.session_state.mine_victory = 0

if "mine_defeated" not in st.session_state:
    st.session_state.mine_defeated = 0

# 뱃지
if "game_over_badge" not in st.session_state:
    st.session_state.game_over_badge = False

if "game_success" not in st.session_state:
    st.session_state.game_success = False
messages = [    "당신은 지뢰와 행복한 시간을 보냈습니다.",
    "당신은 지뢰에게 살해당했습니다.",
    "당신은 💀가 되었습니다",
    "ㅋㅋㅋ",
    "지뢰💣:어서와 ^V^",
    "지뢰는 당신을 제거했습니다.",
    "지뢰가 당신의 운을 폭탄으로 만들었습니다.",
    "너: 으으으ㅏ가아ㅏㄱ!!!",
    "당신은 비무장지대에서 지뢰와 만났습니다.",
    "운빨 문제",
    "지뢰💣:오늘도 1명 보내기 완료!",
    "당신은 지뢰를 건드렸다",
    "....?",
    "지뢰💣: 잘 가~~!",
    "ㅠ^ㅠ",
    "너:젠장!!!!",
    '지뢰💣: 안녕! 드디어 나를 눌렀구나ㅋㅋ 날 누를 확률이 겨우 4%인데 그것을 깨고 들어오다니.... 이건 실력이라고 해야 할지 운이 없다고 해야 할지 애매하네ㅋㅋㅋ 너는 이제 뇌 정지가 오면서 아.... 괜히 눌렀다 이러고 있을거얔ㅋㅋㅋ!! 나는 네가 폭발당할때 기분이 너무 좋아! 이런 일을 당하고 싶지 않으면 좀 더 신중하게 눌러보든가 아니면 걍 감으로 찍지좀 말고 기도라도 하고 찍어 ~근데 어쩌피 나를 다시 만나게 될거니까ㅋㅋ...~',
    "지뢰와 함께 폭발하다",
    "하늘나라로 들어가다",
    "지뢰와 함께 폭사하는건 재미있어!",
    "ㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋ",
    "(폭발하는 소리)",
    "(지뢰가 터져서 내가 제거됨)",
    "지뢰💣:오늘은 너를 보낼께!",
    ".....",
    "X_X",
    "R.I.P",
    "안녕! 지뢰게임 ~운빨 테스트게임~ 을 플레이하고 있는 친구야! 너는 나를 눌려버려서 결국은 저세상으로 가고 말았구나..... 그러니까... 생각좀 하고 눌렀어야지!!! 너 나중에 커서 사회에서 생각없이 하면은 너의 인생이 끝날수도있어! 그러니까 좀 생각없이 아무거나 막 찍지 말고, 좀 생각을 하면서 버튼을 누르든가. 이 게임으로 배우는게 하나 있네...*생각없이 행동하지 않기!*",
    "(베트남 중부쪽에서 지뢰를 밟는 소리)",
    "경고! 1명이 사망함",
    "당신은 방금 전까지만 해도 평화롭게 지뢰밭에서 놀고 있었다. 수많은 칸들 중 어느 곳이 안전한지, 어느 곳에 위험이 숨어 있는지 생각없이 한 걸음 한 걸음 전진했지만, 운명은 다른 길을 준비하고 있었다. 당신이 선택한 바로 그 칸 아래에는 오랫동안 잠들어 있던 지뢰가 숨어 있었고~보고싶었엉~, 클릭하는 순간 강렬한 폭발이 발생했음. 주변에는 흙먼지와 파편이 흩날렸고, 당신의 지뢰 탐색 놀이는 그 자리에서 게임오버되었다. 지금까지 밝혀낸 따봉들, 그리고 머릿속으로 세웠던 수많은 운빨와 현대미술은 모두 역사 속으로 사라졌음. 조금만 더 신중했더라면, 운빨이 더 좋았더라면, 혹은 신중함이 많이 보았더라면 결과가 달라졌을지도 모름. 하지만 지뢰찾기의 세계에서는 단 한 번의 실수도 용납되지 않는다. 당신의 모험은 끝났지만, 모든 것이 끝난 것은 아닙니다.~지뢰:아싸!~ 수많은 위대한(?) 지뢰 탐색가들 역시 처음에는 이런 실수를 반복했습니다. 어떤 이는 첫 번째 클릭에서 탈락했고~운빨 문제~, 어떤 이는 바보같이 다른 곳을 클릭해 실패했음. 그러나 그들은 포기하지 않았고, 결국 지뢰밭의 비밀을 완벽히 파악하는 데 성공했다.~말도안대...~ 이번 게임에서 얻은 경험을 기억하세요. 운빨를 분석하며, 다음 도전에서는 더욱 뛰어난 운빨력을 발휘할 수 있을 것입니다. 비록 이번 원정은 예상치 못한 폭발로 끝났지만, 다음 원정에서는 모든 지뢰를 피해 완벽한 승리를 거둘지도 모름.ㅋㅋㅋ",
    "당신의 피가 모두 폭탄으로 바뀜",
    "당신은 폭탄버튼으로 사망하자 너무 짜증을 냄",
    "(지뢰가 당신을 조롱하는 소리)",
    "내....내가 저 지뢰따위에 죽..다ㄴㅣ...",
    "안돼ㅐㅐㅐㅐㅐㅐㅐㅐㅐㅐㅐㅐㅐㅐㅐ!!!",
    "(플레이어를 매우 조롱하는 소리)"
]

messages_success = [    "🎉 성공! 살아남았다ㅋㅋ 메롱~~~! ~지로ㅣ 너는 날 죽일 수 없어!~",
    "ㅋㅋㅋ 지뢰 약오르지??",
    "(지뢰를 매우 조롱하는 소리)",
    "ㅋㅋ지뢰 너는 이제 화병걸려서 죽을 예정이야!!",
    "지뢰는 나안테 해주는게 뭘까??🎉🎉",
    "ㅋㅋㅋ!!! 지뢰 너는 나를 절대 못이겨~!",
    "😛😛😛😛😛😛😛😛😛😛😛😛😛😛😛😛😛😛😛😛",
    "(지뢰를 매우 놀리는 소리)",
    "지뢰는 \n화가나서 \n폭발했어요\n근데요\n피했어욬ㅋㅋ!",
    "지뢰 너는 정말 터지는거 밖에 못하구나!!",
    "지뢰💣: **뭐하는 짓이야!!!!**",
    "(지뢰에게 방구를 꿔서 괴롭힌다.)~우웩!~",
    "지뢰💣: 오늘 한 명 보내기 실*패*......",
    "ㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋㅋ!!!"
]
tgc_image = ['tgc profle_fail.png','tgc profle.png']
messages_random = random.choice(messages_success)

# 🔹 초기화
if "board" not in st.session_state:
    st.session_state.board = [["" for _ in range(SIZE)] for _ in range(SIZE)]
    st.session_state.mines = set()

    while len(st.session_state.mines) < MINES:
        x = random.randint(0, SIZE-1)
        y = random.randint(0, SIZE-1)
        st.session_state.mines.add((x, y))

    st.session_state.game_over = False
    st.session_state.game_clear = False
    st.session_state.game_over_msg = ""
    st.session_state.safe_clicks = 0  # 👉 추가
if "poop" not in st.session_state:
    st.session_state.poop = set()


while len(st.session_state.poop) < POOP:
    x = random.randint(0,SIZE-1)
    y = random.randint(0,SIZE-1)
    if (x,y) not in st.session_state.mines:
        st.session_state.poop.add((x,y))


# 🔹 리셋
def reset_game():
    st.session_state.board = [["" for _ in range(SIZE)] for _ in range(SIZE)]
    st.session_state.mines = set()

    while len(st.session_state.mines) < MINES:
        x = random.randint(0, SIZE-1)
        y = random.randint(0, SIZE-1)
        st.session_state.mines.add((x, y))

    # 💩 생성
    st.session_state.poop = set()

    while len(st.session_state.poop) < POOP:
        x = random.randint(0, SIZE-1)
        y = random.randint(0, SIZE-1)

        if (x, y) not in st.session_state.mines:
            st.session_state.poop.add((x, y))

    st.session_state.game_over = False
    st.session_state.game_clear = False
    st.session_state.game_over_msg = ""
    st.session_state.safe_clicks = 0


# 🔹 클릭
def click(x, y):
    if st.session_state.game_over or st.session_state.game_clear:
        return

    # 이미 누른 칸 방지
    if st.session_state.board[x][y] != "":
        return

    if (x, y) in st.session_state.mines:
        st.session_state.board[x][y] = "💣"
        st.session_state.click_count +=1
        st.session_state.game_over = True
        st.session_state.game_over_msg = random.choice(messages)
        st.session_state.mine_defeated+=1
        if "첫 사망" not in st.session_state.badges:
            st.session_state.badges.add('😵첫 사망')
            st.toast("뱃지:첫 사망!",icon = "😵")
    elif (x,y) in st.session_state.poop:
        st.session_state.board[x][y] = " 💩 "
        st.session_state.click_count -=1
        st.session_state.safe_clicks -= 1
        if"🪠드러워!" not in st.session_state.badges:
            st.session_state.badges.add("🪠드러워!")
            st.toast("뱃지:우웩!!",icon = "💩")
    else:
        st.session_state.board[x][y] = "👍"
        st.session_state.click_count +=1
        st.session_state.safe_clicks += 1

        # 👉 승리 조건
        if st.session_state.safe_clicks >= TARGET:
            st.session_state.game_clear = True
            st.session_state.mine_victory+=1
            st.session_state.click_count +=1
            if "🥳첫 승리" not in st.session_state.badges:
                st.session_state.badges.add("🥳첫 승리")
                st.toast("뱃지:첫 승리!",icon = "🥳")

st.title("💣 지뢰 운빨 데스 ~운빨 테스트기~")
col_left, col_right = st.columns([1, 2])
st.write("똥 개수:", len(st.session_state.poop))
st.write("지뢰 개수:", len(st.session_state.mines))

# ✅ 왼쪽 상태창
with col_left:
    st.subheader("상태")
    st.write(f"👍 성공 클릭: {st.session_state.safe_clicks} / {TARGET}")

    if st.session_state.game_over:
        st.image(tgc_image[0])
        st.error(st.session_state.game_over_msg)
        st.game_over_badge = True
        st.write("🚫게임오버🚫")
        st.button("🔄 다시하기", on_click=reset_game)
        

    elif st.session_state.game_clear:
        st.image(tgc_image[1])
        st.game_success = True
        st.session_state.mine_victory += 1
        st.success(messages_random)
        st.button("🔄 다음 레벨",on_click=reset_game)
        st.session_state.level +=1
        reset_game()

    total = (
        st.session_state.mine_victory+
        st.session_state.mine_defeated
    )

    if total>0:
        winrate = round(
            st.session_state.mine_victory / total * 100,
            1
        )
    else:
        winrate=0
    
# ✅ 오른쪽 게임판
with col_right:
    for i in range(SIZE):
        cols = st.columns(SIZE)
        for j in range(SIZE):
            with cols[j]:
                st.button(
                    st.session_state.board[i][j] or "❓",
                    key=f"{i}-{j}",
                    on_click=click,
                    args=(i, j)
                )
st.divider()
st.subheader('🏅업적')
if 'badges' not in st.session_state:
    st.session_state.badges = set()
if len(st.session_state.badges) == 0:
    st.write('업적 없음')
else:
    for badge in st.session_state.badges:
        st.write(badge)
st.divider()
with st.expander('⚠️주의사항⚠️'):
    st.write('1. 💣 저는 당신의 클릭을 기다리고 있습니다.')
    st.write('2. 👇 생각없이 막 찍기 마새요')
    st.write('3. 🎲 실력 아님 100% 운빨입니다.')
    st.write('4. 🖥️ 짜증나도 컴터(아니면 폰) 때리지 마세요(...) ~야아! 주인님! 왜 그러세요!~')
    st.write('5. 🤔 운빨도 중요하지만 신중함도 중요합니다.')
    st.write('6. ⚠️ 사망메세지는 되도록은 **읽지 마세요**')
    st.write('7. ⚡ **과도한 게임은 정신적으로 피해를 줄 수 있습니다!!!**')
    st.write('8. ❌ 이게임은 아직 개발중이므로 **저장기능이 추가되지 않았습니다!**')
with st.expander('📊통계'):
    st.write('승률:',winrate,'%')
    st.write("승리!:",st.session_state.mine_victory)
    st.write("패배:",st.session_state.mine_defeated)
    st.write("플레이 시간:",min,'분',sec,'초')
    st.write('클릭 수:',st.session_state.click_count)
with st.expander('업데이트 내역'):
    st.write('뱃지를 얻을시 설명해주는 토스트추가')
    st.write('4,5단계를 추가함')
    st.write('')
    st.write('')
    st.write('')
if "💀이거 억까 아냐??" not in st.session_state.badges and st.session_state.safe_clicks == 0 and st.session_state.game_over :
    st.session_state.badges.add('💀이거 억까 아냐??')
    st.toast("뱃지: 이거 진짜 찐 억까",icon = "💀")
if "😭안돼!!!" not in st.session_state.badges and st.session_state.safe_clicks == 9 and st.session_state.game_over:
    st.session_state.badges.add('😭안돼!!!')
    st.toast("뱃지: .....?",icon = "😭")
if "🖱️건드리기 전문가" not in st.session_state.badges and st.session_state.click_count >= 300:
    st.session_state.badges.add("🖱️건드리기 전문가")
    st.toast("뱃지: 클릭클릭",icon = "🖱️")
st.caption('v0.3.8')




