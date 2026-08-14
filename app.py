
import streamlit as st



st.set_page_config(
    page_title="WLF | Washington Liberation Front",
    page_icon="🐺",
    layout="wide",
    initial_sidebar_state="collapsed"
)





DISCORD_WLF = "https://discord.gg/wlff"







st.markdown("""
<style>

.stApp {
    background:
    radial-gradient(
        circle at top,
        #252525 0%,
        #0d0d0d 45%,
        #050505 100%
    );

    color: white;
}


/* Esconder elementos padrão */

#MainMenu {
    visibility: hidden;
}

header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}


/* TÍTULO */

.titulo {
    text-align: center;
    font-size: 75px;
    font-weight: 900;

    letter-spacing: 8px;

    color: white;

    text-shadow:
        0px 0px 10px #ffffff,
        0px 0px 30px #777777;

    margin-top: 30px;
    margin-bottom: 0px;
}


.subtitulo {
    text-align: center;

    font-size: 23px;

    color: #bdbdbd;

    letter-spacing: 4px;

    margin-bottom: 50px;
}


/* HERO */

.hero {

    text-align: center;

    padding: 45px 30px;

    background:
        linear-gradient(
            145deg,
            rgba(35,35,35,0.95),
            rgba(8,8,8,0.95)
        );

    border-radius: 25px;

    border: 1px solid #333333;

    margin-bottom: 45px;
}


.hero h1 {

    font-size: 45px;

    margin-bottom: 15px;
}


.hero p {

    font-size: 19px;

    color: #c2c2c2;

    line-height: 1.7;
}


/* TÍTULOS DAS SEÇÕES */

.secao {

    text-align: center;

    font-size: 38px;

    margin-top: 55px;

    margin-bottom: 30px;
}


/* CARDS */

.card {

    background: rgba(20,20,20,0.92);

    border: 1px solid #333333;

    border-radius: 20px;

    padding: 30px;

    margin-bottom: 25px;

    box-shadow:
        0px 0px 20px rgba(255,255,255,0.04);
}


.card h2 {

    color: white;

    margin-top: 0px;
}


.card p {

    color: #c8c8c8;

    font-size: 17px;

    line-height: 1.8;
}


/* CARGOS */

.cargo {

    color: #888888;

    font-size: 14px;

    letter-spacing: 2px;

    text-transform: uppercase;
}


.nome {

    color: white;

    font-size: 29px;

    font-weight: bold;

    margin-top: 7px;
}


/* MEMBROS */

.membro {

    background: #111111;

    border: 1px solid #303030;

    border-radius: 15px;

    padding: 18px;

    text-align: center;

    margin-bottom: 15px;

    font-size: 20px;

    font-weight: bold;

    color: white;
}


/* PARCERIAS */

.parceria {

    background: #111111;

    border: 1px solid #333333;

    border-radius: 18px;

    padding: 25px;

    text-align: center;

    min-height: 170px;
}


.parceria h3 {

    font-size: 23px;
}


.parceria p {

    color: #999999;
}


/* DISCORD */

.discord {

    text-align: center;

    padding: 45px 25px;

    background:
        linear-gradient(
            135deg,
            #171717,
            #090909
        );

    border: 1px solid #3b3b3b;

    border-radius: 25px;

    margin-top: 50px;

    margin-bottom: 30px;
}


.discord h1 {

    font-size: 40px;
}


.discord p {

    color: #bcbcbc;

    font-size: 18px;

    line-height: 1.6;
}


/* RODAPÉ */

.rodape {

    text-align: center;

    color: #666666;

    padding: 45px 10px 25px 10px;

    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)




st.markdown(
    '<div class="titulo">WLF</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitulo">Washington Liberation Fron</div>',
    unsafe_allow_html=True
)




st.markdown("""
<div class="hero">

<h1>🐺 Bem-vindo à WLF</h1>

<p>
A <strong>Washington Liberation Front</strong> é uma comunidade brasileira de Roblox especializada em jogos do gênero Gunfight, como Prison Life, RCL e outros títulos semelhantes.
</p>



</div>
""", unsafe_allow_html=True)




st.markdown(
    '<div class="secao">📖 O que é a WLF?</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="card">

<h2>🐺 Washington Liberation Front</h2>

<p>
A <strong>WLF (Washington Liberation Front)</strong> é um grupo criado
para reunir jogadores da comunidade de <strong>Prison Life</strong>.
</p>

<p>
A WLF é considerada uma das maiores comunidades de
Prison Life da América Latina, reunindo jogadores,
membros oficiais, administradores e uma equipe de liderança.
</p>

<p>
O grupo possui uma comunidade organizada através do
Discord, onde os membros podem conversar, participar
das atividades e acompanhar as novidades da WLF.
</p>

</div>
""", unsafe_allow_html=True)




st.markdown(
    '<div class="secao">🕐 Como surgiu?</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="card">

<h2>📜 História da WLF</h2>

<p>
  Breck é um ex-membro da CRW, no início de 2025, o atual líder da WLF ingressou no grupo estrangeiro por curiosidade e para aprender mais sobre a comunidade, porém, devido a falta de identificação, a dificuldade de interação por inglês e ao isolamento comparado aos demais membros, Breck resolveu sair do grupo e iniciar uma grande história, o início da WLF! A WLF nasceu como um grupo exclusivo para brasileiros, tempo depois, portugueses também foram aceitos,  hoje, a WLF é o maior grupo brasileiro de Prison Life no cenário, contando com diversos jogadores, staffs e membros que fazem a WLF ser oq é, uma grande família. Hoje, a WLF aceita qualquer membro nativo-português (que fala a língua portuguesa de forma nativa) e está crescendo cada vez mais na cena.
</p>



</div>
""", unsafe_allow_html=True)




st.markdown(
    '<div class="secao">👑 Liderança</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)


with col1:

    st.markdown("""
    <div class="card">

    <div class="cargo">
    👑 Dono
    </div>

    <div class="nome">
    Brecks
    </div>

    <p>
    Responsável pela liderança principal da WLF.
    </p>

    </div>
    """, unsafe_allow_html=True)


with col2:

    st.markdown("""
    <div class="card">

    <div class="cargo">
    ⭐ Sub-Dono
    </div>

    <div class="nome">
    Asunno
    </div>

    <p>
    Auxilia na liderança e organização da comunidade.
    </p>

    </div>
    """, unsafe_allow_html=True)




st.markdown(
    '<div class="secao">🛡️ Administradores</div>',
    unsafe_allow_html=True
)

admin1, admin2, admin3 = st.columns(3)


with admin1:

    st.markdown("""
    <div class="card">

    <div class="cargo">
    🛡️ Administrador
    </div>

    <div class="nome">
    Itaipava 33
    </div>

    <p>
    Membro da equipe administrativa da WLF.
    </p>

    </div>
    """, unsafe_allow_html=True)


with admin2:

    st.markdown("""
    <div class="card">

    <div class="cargo">
    🛡️ Administrador
    </div>

    <div class="nome">
    Januario
    </div>

    <p>
    Membro da equipe administrativa da WLF.
    </p>

    </div>
    """, unsafe_allow_html=True)


with admin3:

    st.markdown("""
    <div class="card">

    <div class="cargo">
    🛡️ Administrador
    </div>

    <div class="nome">
    Shu
    </div>

    <p>
    Membro da equipe administrativa da WLF.
    </p>

    </div>
    """, unsafe_allow_html=True)





st.markdown(
    '<div class="secao">🐺 Membros Oficiais</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="card">

<p style="text-align:center;">
Membros oficiais que fazem parte da comunidade WLF.
</p>

</div>
""", unsafe_allow_html=True)


# Lista de membros oficiais
membros_oficiais = [
    "Zanael",
    "Sym",
    "Skilla",
    "carlosz",
    "felt",
    "xerophytic (ninox)",
    "Kinas",
    "Gui",
    "Insonia",
    "Varao",
    "Dz7",
    "leal",
    "peka",
    "san",
    "android"
]


# Criar os membros automaticamente em 3 colunas
for i in range(0, len(membros_oficiais), 3):

    colunas = st.columns(3)

    for j, coluna in enumerate(colunas):

        indice = i + j

        if indice < len(membros_oficiais):

            with coluna:

                st.markdown(
                    f"""
                    <div class="membro">
                        🐺 {membros_oficiais[indice]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )




st.markdown(
    '<div class="secao">🔥 Membros Mais Ativos</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="card">

<p style="text-align:center;">
Membros que se destacam pela participação e atividade
dentro da comunidade WLF.
</p>

</div>
""", unsafe_allow_html=True)


membros_ativos = [
    "Apollo",
    "May",
    "Duda (Pudin)"
]


colunas_ativos = st.columns(3)


for i, membro in enumerate(membros_ativos):

    with colunas_ativos[i]:

        st.markdown(
            f"""
            <div class="membro">
                🔥 {membro}
            </div>
            """,
            unsafe_allow_html=True
        )

st.markdown(
    '<div class="secao">🚪 Como entrar na WLF?</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="card">

<h2>🐺 Faça parte da WLF</h2>

<p>
Quer fazer parte da comunidade?
Siga os passos abaixo:
</p>

<p>
<strong>1.</strong> Entre no Discord oficial da WLF.<br><br>

<strong>2.</strong> Leia as regras da comunidade.<br><br>

<strong>3.</strong> Procure o canal destinado ao recrutamento.<br><br>

<strong>4.</strong> Siga as instruções fornecidas pela equipe.<br><br>

<strong>5.</strong> Aguarde a avaliação da administração.
</p>

<p>
Após ser aprovado, você poderá fazer parte oficialmente
da comunidade WLF.
</p>

</div>
""", unsafe_allow_html=True)
st.link_button(
         "💬 Entrar no Discord",
         DISCORD_WLF,
         use_container_width=True
     )




st.markdown("""
<div class="rodape">

────────────────────────────────────────

<p>
<strong>🐺 WLF • Wolf Legion Family</strong>
</p>

<p>
Prison Life • América Latina
</p>

<p>
Unidos pela WLF
</p>

<p>
© 2026 WLF - Todos os direitos reservados
</p>

</div>
""", unsafe_allow_html=True)

