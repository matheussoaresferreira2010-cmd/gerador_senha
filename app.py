import streamlit as st
import secrets
import string


# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Gerador de Senhas",
    page_icon="🔐",
    layout="centered"
)


# ==========================================
# CONFIGURAÇÕES
# ==========================================

SIMBOLOS = "!@#$%&*()-_=+[]{};:,.?/"


# ==========================================
# FUNÇÃO PARA GERAR SENHA
# ==========================================

def gerar_senha(tamanho, maiusculas, minusculas, numeros, simbolos):

    caracteres = ""

    if maiusculas:
        caracteres += string.ascii_uppercase

    if minusculas:
        caracteres += string.ascii_lowercase

    if numeros:
        caracteres += string.digits

    if simbolos:
        caracteres += SIMBOLOS

    if not caracteres:
        return None

    senha = "".join(
        secrets.choice(caracteres)
        for _ in range(tamanho)
    )

    return senha


# ==========================================
# FUNÇÃO PARA AVALIAR A FORÇA DA SENHA
# ==========================================

def avaliar_forca(senha):

    pontos = 0

    if len(senha) >= 8:
        pontos += 1

    if len(senha) >= 12:
        pontos += 1

    if len(senha) >= 16:
        pontos += 1

    if any(c.islower() for c in senha):
        pontos += 1

    if any(c.isupper() for c in senha):
        pontos += 1

    if any(c.isdigit() for c in senha):
        pontos += 1

    if any(c in SIMBOLOS for c in senha):
        pontos += 1

    if pontos <= 2:
        return "Fraca", "🔴"

    elif pontos <= 4:
        return "Média", "🟡"

    else:
        return "Forte", "🟢"


# ==========================================
# TÍTULO
# ==========================================

st.title("🔐 Gerador de Senhas")

st.write(
    "Crie senhas aleatórias e fortes de forma rápida e segura."
)


# ==========================================
# CONFIGURAÇÃO DA SENHA
# ==========================================

st.subheader("⚙️ Configurações")


tamanho = st.slider(
    "Tamanho da senha",
    min_value=4,
    max_value=128,
    value=16
)


coluna1, coluna2 = st.columns(2)

with coluna1:

    maiusculas = st.checkbox(
        "Letras maiúsculas (A-Z)",
        value=True
    )

    minusculas = st.checkbox(
        "Letras minúsculas (a-z)",
        value=True
    )


with coluna2:

    numeros = st.checkbox(
        "Números (0-9)",
        value=True
    )

    simbolos = st.checkbox(
        "Símbolos (!@#$...)",
        value=True
    )


# ==========================================
# BOTÃO GERAR
# ==========================================

if st.button(
    "🔄 Gerar senha",
    type="primary",
    use_container_width=True
):

    senha = gerar_senha(
        tamanho,
        maiusculas,
        minusculas,
        numeros,
        simbolos
    )

    if senha is None:

        st.error(
            "Selecione pelo menos um tipo de caractere."
        )

    else:

        st.session_state["senha"] = senha


# ==========================================
# EXIBIÇÃO DA SENHA
# ==========================================

if "senha" in st.session_state:

    senha = st.session_state["senha"]

    st.subheader("🔑 Sua senha")

    st.code(
        senha,
        language=None
    )

    # Campo para facilitar cópia
    st.text_input(
        "Senha",
        value=senha,
        key="campo_senha"
    )

    # Avaliação da força
    forca, icone = avaliar_forca(senha)

    st.subheader(
        f"{icone} Força da senha: {forca}"
    )

    # Informações
    st.write(
        f"**Tamanho:** {len(senha)} caracteres"
    )

    # Botão para gerar outra
    if st.button(
        "🎲 Gerar outra senha",
        use_container_width=True
    ):

        nova_senha = gerar_senha(
            tamanho,
            maiusculas,
            minusculas,
            numeros,
            simbolos
        )

        if nova_senha:
            st.session_state["senha"] = nova_senha
            st.rerun()