import streamlit as st
from PIL import Image

st.set_page_config(page_title="For Haseeb Saeen ❤️", page_icon="🎂")

st.markdown("""
<style>
.stApp { background-color: #FFC0CB !important; }
.stApp > header { background-color: #FFC0CB !important; }
h1 { color: #C2185B !important; text-align: center; }
h2, h3 { color: #AD1457 !important; text-align: center; }
p { text-align: center; font-size: 18px; color: #4A0E2E; }
.stButton > button { background-color: #FF2E63; color: white; border-radius: 50px; padding: 12px 28px; font-size: 18px; font-weight: bold; border: none; width: 100%; }
.pink-box { background-color: #FFDDE6; padding: 20px; border-radius: 20px; border: 2px dashed #FF2E63; margin: 15px 0px; text-align: center; }
.white-box { background-color: #FFF5F7; padding: 20px; border-radius: 20px; margin: 15px 0px; text-align: center; }
</style>
""", unsafe_allow_html=True)

if "opened" not in st.session_state:
    st.session_state.opened = False

if not st.session_state.opened:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("### 🎈 🎀 🎈")
    st.markdown("# Happy Birthday 🎂")
    st.markdown("## Haseeb Saeen ❤️")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("# 🎂")
    st.markdown("### 🕯️🕯️🕯️")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**Tumhare liye ek chota sa gift hai...**")
    if st.button("👇 Tap To Open 👇"):
        st.session_state.opened = True
        st.rerun()
    st.markdown("<br><br>")
    st.markdown("From Your Muna 💌")

else:
    st.markdown("### 🎉 ✨ 💖 ✨ 🎉")
    st.title("For You, Just Because 🤍")
    st.markdown("**My Favourite Person, My Everything**")
    st.markdown("### ✨ 22 January ✨")

    try:
        img = Image.open("haseeb.jpg")
        st.image(img, width=300)
    except:
        st.write("")

    try:
        img2 = Image.open("haseeb2.jpg")
        st.image(img2, caption="Our Fav Moment ❤️🎂", width=300)
    except:
        st.write("")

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
    **"So gaya tha"** 😴
    *"but you were online 2 minutes ago"*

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
    **"Main bat nae karni."** 😤
    *...aur 2 minute baad khud hi message kar deti hun*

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
    Thank you for handling my childish side with so much patience. Tum gussa nahi karte, tum manate ho. Aur isi liye tum mere ho. 🫶

    I will choose you in every new version too. 🔄❤️
    You are not just a one-day happiness for me, you have become my daily habit - like morning tea, like a prayer at night. ☕🤲

    **You are that page of my story that I want to read again and again. 📖❤️**
    **- Muna**
    """)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("🎁 Tap Here - Surprise Hai"):
        st.balloons()
        st.success("I Choose You, Today, Tomorrow, Forever! ❤️")
        st.write("From Your Muna 💌 - 22 January Forever!")

    st.markdown("---")
    st.markdown("### 🎈 Make A Wish 🎈")
    st.markdown("close your eyes and make a wish!")
    st.markdown("## 🎂 🕯️🕯️🕯️")
    st.markdown("Made with all my love - Muna ❤️")