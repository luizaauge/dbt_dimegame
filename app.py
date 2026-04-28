"""
Jogo da Moeda — Streamlit App
Execute com: streamlit run app_streamlit.py
"""

import streamlit as st
from pathlib import Path
from main import DimeGame

# Diretório onde este arquivo está — resolve caminhos independente de onde
# você executa o `streamlit run`
BASE_DIR = Path(__file__).parent

# ── Configuração da página ──────────────────────────────────────────────────
st.set_page_config(
    page_title="Jogo da Moeda",
    page_icon="🥮",
    layout="centered",
)

# ── CSS customizado ──────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Courier+Prime:wght@400;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Courier Prime', monospace;
    }

    .stApp {
        background-color: #B1DDC6;
    }

    .card {
        background: white;
        border-radius: 16px;
        padding: 2.5rem 2rem;
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
        text-align: center;
        margin-bottom: 1.5rem;
    }

    .card h2 {
        font-family: 'Courier Prime', monospace;
        font-size: 1.6rem;
        font-weight: 700;
        color: #2d5a3d;
        margin-bottom: 1rem;
    }

    .card p {
        font-size: 1.1rem;
        color: #444;
        line-height: 1.7;
    }

    .coins-display {
        font-size: 2rem;
        letter-spacing: 4px;
        text-align: center;
        margin: 1rem 0;
    }

    .result-box {
        background: #2d5a3d;
        color: white;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        font-size: 1.3rem;
        font-weight: 700;
        margin-top: 1rem;
    }

    div[data-testid="stButton"] > button {
        font-family: 'Courier Prime', monospace;
        font-size: 1rem;
        border-radius: 8px;
        border: 2px solid #2d5a3d;
        background: white;
        color: #2d5a3d;
        padding: 0.5rem 1.5rem;
        transition: all 0.2s;
        width: 100%;
    }

    div[data-testid="stButton"] > button:hover {
        background: #2d5a3d;
        color: white;
    }

    .stRadio > label {
        font-family: 'Courier Prime', monospace;
        font-size: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Inicialização do estado da sessão ────────────────────────────────────────
if "game" not in st.session_state:
    game = DimeGame()
    game.load_banks(
        pedir_path=BASE_DIR / "questions" / "quando_pedir.csv",
        dizer_nao_path=BASE_DIR / "questions" / "dizer_nao.csv",
    )
    st.session_state.game = game
    st.session_state.screen = "start"  # start | mode | questions | result

game: DimeGame = st.session_state.game


# ── Tela: Início ─────────────────────────────────────────────────────────────
def screen_start():
    st.markdown(
        """
        <div class="card">
            <h2>🥮 Jogo da Moeda 🥮</h2>
            <p>
                O jogo da moeda é uma forma prática para avaliar com que
                intensidade pedir ou dizer não e descobrir sua melhor opção
                em determinada situação.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("Começar!", use_container_width=True):
        st.session_state.screen = "mode"
        st.rerun()


# ── Tela: Escolha do modo ─────────────────────────────────────────────────────
def screen_mode():
    st.markdown(
        """
        <div class="card">
            <h2>Qual decisão você está tentando tomar?</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🙏 Decidindo com qual\nintensidade pedir\nalguma coisa"):
            game.set_mode(DimeGame.MODE_PEDIR)
            st.session_state.screen = "questions"
            st.rerun()
    with col2:
        if st.button("🚫 Decidindo com qual\nintensidade\ndizer não"):
            game.set_mode(DimeGame.MODE_DIZER_NAO)
            st.session_state.screen = "questions"
            st.rerun()


# ── Tela: Perguntas ───────────────────────────────────────────────────────────
def screen_questions():
    if game.is_finished():
        st.session_state.screen = "result"
        st.rerun()
        return

    pergunta = game.current_question()

    # Moedas acumuladas
    coins_str = "🥮" * game.coins if game.coins > 0 else "—"
    st.markdown(f'<div class="coins-display">{coins_str}</div>', unsafe_allow_html=True)

    # Card com a pergunta
    st.markdown(
        f"""
        <div class="card">
            <h2>{pergunta['title']}</h2>
            <p>{pergunta['question']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("✅ Sim", use_container_width=True):
            game.answer_yes()
            st.rerun()
    with col2:
        if st.button("❌ Não", use_container_width=True):
            game.answer_no()
            st.rerun()


# ── Tela: Resultado ───────────────────────────────────────────────────────────
def screen_result():
    coins_str = "🥮" * game.coins if game.coins > 0 else "—"
    label = f"Você tem {game.coins} moeda(s)" if game.coins > 0 else "Você não tem moedas"

    st.markdown(
        f"""
        <div class="card">
            <h2>{label}</h2>
            <div class="coins-display">{coins_str}</div>
            <div class="result-box">{game.result()}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("🔄 Jogar novamente", use_container_width=True):
        st.session_state.screen = "start"
        game.set_mode(None)
        game.coins = 0
        game.current_index = 0
        st.rerun()


# ── Roteador de telas ─────────────────────────────────────────────────────────
SCREENS = {
    "start": screen_start,
    "mode": screen_mode,
    "questions": screen_questions,
    "result": screen_result,
}

SCREENS[st.session_state.screen]()