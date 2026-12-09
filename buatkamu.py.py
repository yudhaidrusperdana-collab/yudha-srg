import streamlit as st
import os

st.set_page_config(
    page_title="Untuk Kamu ❤️",
    page_icon="❤️",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ff9a9e, #fecfef, #ffe4e1);
}
h1, h2, h3 {
    color: #b22255;
    text-align: center;
}
.surat {
    background: white;
    padding: 30px;
    border-radius: 20px;
    line-height: 2;
    color: #5a2a3a;
    font-size: 17px;
}
.kotak {
    background: #fff0f5;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

st.title("❤️ Allow Sayangg cuu❤️")
st.subheader("Abangg buat ini khusus buat Dedee")
st.write("---")

st.header("📸 Foto Kenangan Kita")

col1, col2 = st.columns(2)
with col1:
    if os.path.exists("foto1.jpeg"):
        st.image("foto1.jpeg", caption="foto kita di tor sibohi ❤️", use_container_width=True)
    else:
        st.warning("Masukin foto1.jpeg dulu di folder yang sama")
with col2:
    if os.path.exists("foto2.jpeg"):
        st.image("foto2.jpeg", caption="Photobooth pertama kita sayangg 💕", use_container_width=True)
    else:
        st.warning("Masukin foto2.jpeg dulu di folder yang sama")

col3, col4 = st.columns(2)
with col3:
    if os.path.exists("foto3.jpeg"):
        st.image("foto3.jpeg", caption="Fotbar pertama kali kitaa sayangg cuu 🥰", use_container_width=True)
with col4:
    if os.path.exists("foto4.jpeg"):
        st.image("foto4.jpeg", caption="Semoga kita terus bareng ya 🌹", use_container_width=True)

st.write("---")

st.header("💌 Surat Panjang Untukmu")

st.markdown("""
<div class="surat">
Allow sayangg cuu❤️<br><br>

Kalau dedee lagi baca ini, berarti abangg berhasil bikin dedee senyum dulu sebelum dedee baca suratnya. Hehe.<br><br>

Sejak dedee hadir, hari-hari abangg berubah total. Yang tadinya biasa aja, jadi berasa lebih berwarna. Chat dedee bisa bikin abangg ketawa sendiri kayak orang gila.<br><br>

Abangg tau abangg nggak sempurna. abangg sering beda pendapat, kadang saling diem-dieman, kadang juga ngambek gara-gara hal kecil. Tapi setiap kali kita berantem, abangg malah makin sadar kalau abangg nggak mau kehilangan dedee.<br><br>

Abangg nggak janji bakal selalu bikin dedee bahagia terus, karena abangg juga manusia biasa yang kadang bikin salah. Tapi abangg janji satu hal: <b>abangg bakal selalu berusaha.</b><br><br>

Terima kasih ya, udah mau hadir di hidup abangg, abangg bahagia banget. Terima kasih udah mau sabar ngadepin abangg yang kadang nyebelin.<br><br>

Abangg nggak butuh yang sempurna. Abanggg cuma butuh dedee.<br><br>

Semoga foto-foto di atas jadi pengingat, kalau kita pernah punya banyak kenangan indah. Dan semoga ke depannya, masih ada ribuan foto lagi yang bisa kita tambahin bareng-bareng.<br><br>

Abangg sayang banget sama dedee, hari ini, besok, dan seterusnya sayangg banyak banyak buat dedee wopyuu sayangg hug virtual sayangg cuu mwah mwah.<br><br>

<b>- Dari seseorang yang paling beruntung karena punya kamu ❤️</b>

</div>
""", unsafe_allow_html=True)

st.write("---")

st.header("🥰 5 Alasan Kenapa Aku Sayang Kamu")

st.markdown('<div class="kotak">1. Senyum kamu bisa bikin hari burukku jadi baik lagi</div>', unsafe_allow_html=True)
st.markdown('<div class="kotak">2. Kamu selalu ada, di saat aku lagi seneng ataupun lagi down</div>', unsafe_allow_html=True)
st.markdown('<div class="kotak">3. Cara kamu ketawa, itu candu banget!</div>', unsafe_allow_html=True)
st.markdown('<div class="kotak">4. Kamu ngertiin aku, bahkan saat aku sendiri aja bingung sama diriku</div>', unsafe_allow_html=True)
st.markdown('<div class="kotak">5. Karena kamu ya kamu. Nggak ada yang bisa gantiin ❤️</div>', unsafe_allow_html=True)

st.write("---")

st.header("💘 Pertanyaan Terakhir")

jawaban = st.radio(
    "Kamu mau tetap sama aku terus?",
    ["Mauuu ❤️", "Mau banget 💗", "Mau selamanya 🥰"]
)

if st.button("Kirim Jawaban ❤️"):
    st.balloons()
    st.success("YEAY! Makasih udah mau tetap sama aku! I LOVE YOU ❤️")

st.write("---")
st.caption("Dibuat dengan ❤️ khusus untuk kamu, yang paling spesial")