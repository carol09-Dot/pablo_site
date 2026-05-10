import streamlit as st
import base64
from datetime import date
import os

# 1. CONFIGURAÇÃO DA PÁGINA
st.set_page_config(
    page_title="Para Minha Mãe ❤️",
    page_icon="🌷",
    layout="centered"
)

# 2. ESTILIZAÇÃO CSS (PINTEREST STYLE)
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #ffd6e0, #fff1f5);
        font-family: 'sans-serif';
    }
    .main-box {
        background: rgba(255,255,255,0.25);
        backdrop-filter: blur(15px);
        padding: 30px;
        border-radius: 25px;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    }
    h1, h2, h3, p {
        text-align: center;
        color: #5c3b47 !important;
    }
    .polaroid-frame {
        background: white;
        padding: 15px 15px 40px 15px;
        border-radius: 10px;
        box-shadow: 0 6px 15px rgba(0,0,0,0.2);
        margin-bottom: 20px;
    }
    .caption {
        text-align: center;
        color: #5c3b47;
        font-size: 18px;
        margin-top: 10px;
    }
</style>
""", unsafe_allow_html=True)

# 3. FUNÇÃO PARA MÚSICA (AUTOPLAY)
def autoplay_audio(file_path):
    if os.path.exists(file_path):
        with open(file_path, "rb") as f:
            data = f.read()
        b64 = base64.b64encode(data).decode()
        md = f"""
            <audio autoplay loop>
                <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
            </audio>
            """
        st.markdown(md, unsafe_allow_html=True)
st.video("https://youtu.be/eiG-Ol642Ws?list=RDeiG-Ol642Ws")

autoplay_audio("musica.mp3")

# 4. CÁLCULO DO CONTADOR
nascimento = date(2008, 11, 6)
hoje = date.today()
dias = (hoje - nascimento).days

st.subheader("Tempo sendo minha mãe")

st.markdown(
    f"<h2>{dias} dias me amando incondicionalmente 💓</h2>",
    unsafe_allow_html=True
)

st.divider()



# 5. FUNÇÃO PARA EXIBIR FOTOS (COM PROTEÇÃO CONTRA ERROS)
def exibir_polaroid(img_path, legenda, rotacao):

    st.markdown(
        f'''
        <div class="polaroid-frame"
        style="transform: rotate({rotacao}deg);">
        ''',
        unsafe_allow_html=True
    )

    try:
        st.image(img_path, use_container_width=True)

    except Exception:
        st.error(f"Não foi possível carregar a imagem!")

    st.markdown(
        f'''
        <p class="caption">{legenda}</p>
        </div>
        ''',
        unsafe_allow_html=True
    )

st.title("Para a Melhor Mãe do Mundo 🌷")

st.write("""
Esse pequeno app foi feito com todo meu amor.
Hoje é o seu dia, mas eu acho que nenhum texto conseguiria explicar tudo o que você representa pra mim. Obrigada por cada conselho, cada abraço, cada preocupação e até pelas broncas que, no fundo, sempre foram cuidado e amor.

Você é a pessoa que me apoia mesmo quando eu duvido de mim, que percebe quando eu não estou bem sem eu precisar falar nada, e que faz as coisas mais simples se tornarem especiais. Sua força, seu carinho e sua dedicação inspiram quem está ao seu redor todos os dias.

Nem sempre consigo demonstrar o quanto sou grato, mas quero que saiba que admiro muito você e tudo o que faz. Espero que hoje você se sinta amada, valorizada e feliz, porque merece isso e muito mais.

Feliz Dia das Mães! 💐
Te amo muito. ❤️
""")

st.subheader("Nossas Memórias 📸")

# Grid de Fotos
col1, col2, col3 = st.columns(3)

with col1:
    exibir_polaroid("https://i.imgur.com/cv40E4k.jpeg",
                     "Algumas pessoas são grandes demais pra caber numa legenda. Minha mãe é uma delas", -2)

with col2:
    exibir_polaroid("https://i.imgur.com/a8ce3N3.jpeg",
                     "Entre todas as pessoas incríveis do mundo, tive sorte logo de chamar uma delas de mãe", 2)

with col3:
    exibir_polaroid("https://i.imgur.com/i1ykSKl.jpeg",
                     "A foto é nossa, mas o protagonismo sempre vai ser dela.",1)
# Foto grande centralizada abaixo
exibir_polaroid("https://i.imgur.com/i1ykSKl.jpeg", "Crescer com você como mãe fez o mundo parecer um lugar mais seguro. ✨", 0)

st.markdown('<div clas="main-box">', unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True) # Fechamento da main-box