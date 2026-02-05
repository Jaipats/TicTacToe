import streamlit as st

st.set_page_config(page_title="Tic Tac Toe", page_icon="❌", layout="centered")


def init_state():
    if "board" not in st.session_state:
        st.session_state.board = ["" for _ in range(9)]
    if "current" not in st.session_state:
        st.session_state.current = "X"
    if "winner" not in st.session_state:
        st.session_state.winner = None
    if "draw" not in st.session_state:
        st.session_state.draw = False
    if "x_score" not in st.session_state:
        st.session_state.x_score = 0
    if "o_score" not in st.session_state:
        st.session_state.o_score = 0
    if "games" not in st.session_state:
        st.session_state.games = 0


def check_winner(board):
    lines = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    for a, b, c in lines:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    if all(cell for cell in board):
        return "draw"
    return None


def play(index):
    if st.session_state.winner or st.session_state.draw:
        return
    if st.session_state.board[index]:
        return
    st.session_state.board[index] = st.session_state.current
    outcome = check_winner(st.session_state.board)
    if outcome == "X":
        st.session_state.winner = "X"
        st.session_state.x_score += 1
        st.session_state.games += 1
    elif outcome == "O":
        st.session_state.winner = "O"
        st.session_state.o_score += 1
        st.session_state.games += 1
    elif outcome == "draw":
        st.session_state.draw = True
        st.session_state.games += 1
    else:
        st.session_state.current = "O" if st.session_state.current == "X" else "X"


def new_round():
    st.session_state.board = ["" for _ in range(9)]
    st.session_state.current = "X"
    st.session_state.winner = None
    st.session_state.draw = False


def reset_match():
    new_round()
    st.session_state.x_score = 0
    st.session_state.o_score = 0
    st.session_state.games = 0


init_state()

st.title("Tic Tac Toe")

st.markdown(
    """
    <style>
    .ttt-cell {
        height: 80px;
        display: flex;
        align-items: center;
        justify-content: center;
        border: 2px solid #e0e0e0;
        border-radius: 8px;
        font-size: 36px;
        font-weight: 700;
    }
    .ttt-x { color: #f97316; }
    .ttt-o { color: #16a34a; }
    div.stButton > button {
        height: 80px;
        font-size: 28px;
        font-weight: 700;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

col_a, col_b, col_c = st.columns(3)
col_a.metric("X Wins", st.session_state.x_score)
col_b.metric("O Wins", st.session_state.o_score)
col_c.metric("Games", st.session_state.games)

status = ""
if st.session_state.winner:
    status = f"Winner: {st.session_state.winner}"
elif st.session_state.draw:
    status = "Draw"
else:
    status = f"Turn: {st.session_state.current}"

st.subheader(status)

board_container = st.container()

with board_container:
    for row in range(3):
        cols = st.columns(3)
        for col_index, col in enumerate(cols):
            idx = row * 3 + col_index
            cell_value = st.session_state.board[idx]
            if cell_value:
                css_class = "ttt-x" if cell_value == "X" else "ttt-o"
                col.markdown(
                    f"<div class='ttt-cell {css_class}'>{cell_value}</div>",
                    unsafe_allow_html=True,
                )
            else:
                col.button(
                    " ",
                    key=f"cell_{idx}",
                    use_container_width=True,
                    on_click=play,
                    args=(idx,),
                    disabled=st.session_state.winner is not None or st.session_state.draw,
                )

controls = st.columns(2)
with controls[0]:
    st.button("New Round", use_container_width=True, on_click=new_round)
with controls[1]:
    st.button("Reset Match", use_container_width=True, on_click=reset_match)

st.caption("Play locally with Streamlit. Deploy by running: streamlit run app.py")
