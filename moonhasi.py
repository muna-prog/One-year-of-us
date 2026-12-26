import streamlit as st
from PIL import Image

st.set_page_config(page_title="For Haseeb Saeen ❤️", page_icon="🎂")

hide_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.stApp { background-color: #FFC0CB !important; }
h1 { color: #C2185B !important; text-align: center; }
h2, h3 { color: #AD1457 !important; text-align: center; }
p { text-align: center; font-size: 18px; color: #4A0E2E; }
.stButton > button { background-color: #FF2E63; color: white; border-radius: 50px; padding: 12px 28px; font-size: 18px; font-weight: bold; border: none; width: 100%; }
.pink-box { background-color: #FFDDE6; padding: 20px; border-radius: 20px; border: 2px dashed #FF2E63; margin: 15px 0px; text-align: center; }
.white-box { background-color: #FFF5F7; padding: 20px; border-radius: 20px; margin: 15px 0px; text-align: center; }
</style>
"""
st.markdown(hide_style, unsafe_allow_html=True)

# --- SESSION STATES ---
if "unlocked" not in st.session_state:
    st.session_state.unlocked = False
if "intro_seen" not in st.session_state:
    st.session_state.intro_seen = False
if "opened" not in st.session_state:
    st.session_state.opened = False

# ================= PAGE 1: PASSWORD =================
if not st.session_state.unlocked:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("### 🔒💖")
    st.markdown("# For Hasi Only 🥺")
    st.markdown("### From Your Muna 💌")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**Enter Our Secret Password...**")
    password = st.text_input("Password", type="password", placeholder="Enter password...")
    if st.button("UNLOCK 💖"):
        if password == "moonhasi":
            st.session_state.unlocked = True
            st.rerun()
        else:
            st.error("Wrong password 🥺 Try again!")
    st.markdown("<br><p>Hint: Our names 🫣</p>", unsafe_allow_html=True)

# ================= PAGE 2: HEY LISTEN =================
elif not st.session_state.intro_seen:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### ✨ Hey Listen... ✨")
    st.markdown("# I Want To Tell You Something About Us 💖")
    st.markdown("<br>", unsafe_allow_html=True)

    # Couple photo - pehle us.jpg try karega, warna haseeb3.jpg
    try:
        img = Image.open("us.jpg")
        st.image(img, caption=" ❤️ - You're mine forever", use_container_width=True)
    except:
        try:
            img = Image.open("haseeb3.jpg")
            st.image(img, caption="Us ❤️ - My Favourite Us", use_container_width=True)
        except:
            st.markdown("### 🫶🏻👦🏻❤️👧🏻🫶🏻")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="white-box">', unsafe_allow_html=True)
    st.markdown("""
    **Apko pata haii?**
    Ye ek saal sirf ek saal nahi tha...
    Ye meri zindagi ka sab se khoobsurat saal tha. 🥺
    Apse milne se pehle mujhe nahi pata tha ke koi insaan itna apna bhi lag sakta hai.
    Aage jo kuch hai, wo sab Apky liye hai💍🤍🌸...
    """)
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("👇 Continue... I Have More To Tell You 👇"):
        st.session_state.intro_seen = True
        st.rerun()

# ================= PAGE 3: ONE YEAR OF US (Purana wala) =================
elif not st.session_state.opened:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("### 🎈 🎀 🎈")
    st.markdown("# Happy one year of us 🎂")
    st.markdown("## MOONHASI ❤️")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("# 🎂")
    st.markdown("### 🕯️🕯️🕯️")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**SURPRISE FOR YOU...**")
    if st.button("👇 Tap To Open 👇"):
        st.session_state.opened = True
        st.rerun()
    st.markdown("From Your Muna 💌")

else:
    st.markdown("### 🎉 ✨ 💖 ✨ 🎉")
    st.title("For You, Just Because 🤍")
    st.markdown("** You're My Favourite Person🌸🎀, My Everything💍🤍**")
    st.markdown("### ✨ 10 January ✨")

    st.markdown('<div class="white-box">', unsafe_allow_html=True)
    st.markdown("""
    Do you know, sometimes I think about how I was before I met you? 🤔
    Maybe I was just going on with my life, laughing, everything was fine... but there was something incomplete that even I didn't know about. 🫥
    Then you came. And I understood what was missing. 🧩
    There is one habit of yours that I love the most - you try. ✨
    In everything, in every little thing. You don't pretend to be perfect, you just try with a sincere heart, and that is what makes you different from everyone else. 💎
    With you, I am not scared that I will talk too much or feel too much. You don't judge me, you understand me. And isn't understanding the biggest form of love? 🫂
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="pink-box">', unsafe_allow_html=True)
    st.markdown("### Texts That Make Me Laugh 😂📱")
    st.markdown("""
    **"So gaya tha"** 😴 *"but you were online 2 minutes ago"*

    
    **"Bhool gaya tha"** 🙄

    
    **"Abi call nae kar sakta"** 📵

    
    **"Mobile mama k pass tha net k liye"** 📶😂

    
    **"Main dost k saath hun"** 👬


    
    **"Kaam kar raha"** 💼

    
    **"Call?"** 📞

    
    **"1 sec ki video call"** 🥹📹

    
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="pink-box">', unsafe_allow_html=True)
    st.markdown("### Texts That Show My Childish Behaviour 🙈💕")
    st.markdown("""
    **"Main bat nae karni."** 😤 *...aur 2 minute baad khud hi message kar deti hun*

    
    **"Mujhe photos share karain"** 📸

    
    **"Main nae bol rhi ap se"** 🙊

    
    **"Main naraz hun"** 😡

    
    **"Ap mera khayal nae rakhte"** 🥺

    
    **"Ap ignore karte"** 😒

    
    **"Online ho kar bhi mere msgs seen nae karte"** 👀💔

    
    **"Agr apne meri bat nae maani tu main ro parun gi"** 😭

    
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="white-box">', unsafe_allow_html=True)
    st.markdown("""
    I know, I am a little childish sometimes. Thori si ziddi, thori si drama wali. Lekin ye sab isliye hai kyunki tum mere liye itne important ho. 🫠❤️
    Thank you for handling my childish side with so much patience. Ap gussa nahi karte, Ap manate bhi nae ho. Aur fr bhi ap mere ho. 🫶
    I will choose you in every new version too. 🔄❤️
    You are not just a one-day happiness for me, you have become my daily habit - like morning tea, like a prayer at night. ☕🤲

    
    **You are that page of my story that I want to read again and again. 📖❤️**
    **- Muna**
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("🎁 Tap To Open your gift"):
        st.markdown("""
        <style>
        @keyframes fall { 0% { transform: translateY(-100px) rotate(0deg); opacity: 1; } 100% { transform: translateY(600px) rotate(360deg); opacity: 0; } }
        .heart { position: fixed; top: -50px; font-size: 35px; animation: fall 3s linear infinite; z-index: 9999; }
        </style>
        <div class="heart" style="left:10%">💖</div><div class="heart" style="left:25%; animation-delay:0.5s">💗</div><div class="heart" style="left:40%; animation-delay:1s">💕</div><div class="heart" style="left:55%; animation-delay:0.2s">💖</div><div class="heart" style="left:70%; animation-delay:0.8s">💗</div><div class="heart" style="left:85%; animation-delay:0.4s">💕</div><div class="heart" style="left:50%; animation-delay:1.2s">❤️</div>
        """, unsafe_allow_html=True)
        try:
            st.audio("alfaaz.mp3", autoplay=True)
        except:
            st.write("Music nahi mili 🥺")
        st.markdown("### 🎵 Alfaaz - For Hasi 💖")
        st.write("Unki tareef mein kahein kya, Alfaaz hi nahi hain")
        st.write("Jo kuch mera hai sab kuch, unka")
        st.write("Unse zyada kasam se humko, Koi khaas hi nahi hai")
        st.write("Khayaal hai bada, unka ✨")
        st.write("---")
        try:
            img = Image.open("haseeb3.jpg")
            st.image(img, caption="Our Fav Moment ❤️🎂", width=300)
        except:
            st.write("")
        st.success("I Choose You, Today, Tomorrow, Forever! ❤️")
        st.write("From Your Muna 💌 - 10 January Forever!")
    st.markdown("---")
    st.markdown("Made with all my love - Muna ❤️")
