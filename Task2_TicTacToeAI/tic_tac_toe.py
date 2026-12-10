
import streamlit as st

st.set_page_config(
    page_title="Tic Tac Toe AI",
    page_icon="🎮",
    layout="centered"
)

st.title("🎮 Tic-Tac-Toe AI")
st.subheader("Challenge the Artificial Intelligence")
st.write("You are X | AI is O")

# Winning combinations
WINNING_COMBINATIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

# Initialize session data
if "board" not in st.session_state:
    st.session_state.board = [""] * 9

if "human_wins" not in st.session_state:
    st.session_state.human_wins = 0

if "ai_wins" not in st.session_state:
    st.session_state.ai_wins = 0

if "draws" not in st.session_state:
    st.session_state.draws = 0

if "result_recorded" not in st.session_state:
    st.session_state.result_recorded = False


# Check winner
def check_winner(board):
    for a, b, c in WINNING_COMBINATIONS:
        if board[a] == board[b] == board[c] != "":
            return board[a]
    return None


# Minimax algorithm
def minimax(board, is_maximizing):

    winner = check_winner(board)

    if winner == "O":
        return 1
    if winner == "X":
        return -1
    if "" not in board:
        return 0

    if is_maximizing:
        best_score = float("-inf")

        for i in range(9):
            if board[i] == "":
                board[i] = "O"
                score = minimax(board, False)
                board[i] = ""
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = float("inf")

        for i in range(9):
            if board[i] == "":
                board[i] = "X"
                score = minimax(board, True)
                board[i] = ""
                best_score = min(score, best_score)

        return best_score


# AI move
def ai_move(board):

    best_score = float("-inf")
    best_move = None

    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            score = minimax(board, False)
            board[i] = ""

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is not None:
        board[best_move] = "O"


# Get current board
board = st.session_state.board

winner = check_winner(board)
game_over = winner is not None or "" not in board

# Update scoreboard only once per game
if game_over and not st.session_state.result_recorded:

    if winner == "X":
        st.session_state.human_wins += 1

    elif winner == "O":
        st.session_state.ai_wins += 1

    else:
        st.session_state.draws += 1

    st.session_state.result_recorded = True


# Scoreboard
st.subheader("🏆 Scoreboard")

col1, col2, col3 = st.columns(3)

col1.metric("Your Wins", st.session_state.human_wins)
col2.metric("AI Wins", st.session_state.ai_wins)
col3.metric("Draws", st.session_state.draws)

st.divider()

# Game status
if winner == "X":
    st.success("🎉 Congratulations! You won!")

elif winner == "O":
    st.error("🤖 AI wins! Better luck next time.")

elif game_over:
    st.info("🤝 It's a draw!")

else:
    st.info("Your turn! Select an empty box.")

# Game board
for row in range(3):
    cols = st.columns(3)

    for col in range(3):
        i = row * 3 + col

        with cols[col]:
            if st.button(
                board[i] if board[i] else " ",
                key=f"cell_{i}",
                use_container_width=True,
                disabled=(board[i] != "" or game_over)
            ):
                board[i] = "X"

                if check_winner(board) is None and "" in board:
                    ai_move(board)

                st.rerun()

st.divider()

# New game
if st.button("🔄 New Game", use_container_width=True):

    st.session_state.board = [""] * 9
    st.session_state.result_recorded = False

    st.rerun()

# Reset scoreboard
if st.button("🗑️ Reset Scoreboard"):

    st.session_state.human_wins = 0
    st.session_state.ai_wins = 0
    st.session_state.draws = 0

    st.rerun()

