import streamlit as st
import os

# Sahifa sozlamalari
st.set_page_config(page_title="Fizika: Linzalar Testi", page_icon="🔍", layout="centered")

st.title(" Fizika fanidan ovozli test")
st.subheader("Mavzu: Linzalar (Kamera nazorati bilan)")
st.markdown("---")

# 1. FOYDALANUVCHI MA'LUMOTLARINI SO'RASH QISMI
st.markdown("### 📋 1-Qadam: O'quvchi ma'lumotlari")
st.write("Testni boshlashdan oldin ma'lumotlaringizni kiriting:")

col1, col2 = st.columns(2)
with col1:
    ism = st.text_input("Ismingiz:", placeholder="Masalan: Sohiba")
    familiya = st.text_input("Familiyangiz:", placeholder="Masalan: Aliyeva")
with col2:
    sinf = st.text_input("Sinfingiz:", placeholder="Masalan: 9-B")

st.markdown("---")

# Linzalar mavzusidagi savollar bazasi (Sizning MP3 audio nomlaringiz bilan)
savollar_bazasi = [
    {
        "id": 1,
        "savol": "1-savol: Yorug‘lik nurlarini yig‘uvchi linza qanday nomlanadi?",
        "variantlar": ["Qavariq linza.", "Botiq linza.", "Tekis linza.", "Tarqatuvchi linza."],
        "togri_javob": "Qavariq linza.",
        "audio": "savol_1.mp3"
    },
    {
        "id": 2,
        "savol": "2-savol: Sinf xonasidagi proyektorda qanday linza ishlatiladi?",
        "variantlar": ["Tarqatuvchi.", "Yig‘uvchi.", "Botiq.", "Silindrik."],
        "togri_javob": "Yig‘uvchi.",
        "audio": "savol_2.mp3"
    },
    {
        "id": 3,
        "savol": "3-savol: Optik kuchning xalqaro birliklar sistemasidagi o‘lchov birligini ko‘rsating.",
        "variantlar": ["Metr.", "Nyuton.", "Dioptriya.", "Vatt."],
        "togri_javob": "Dioptriya.",
        "audio": "savol_3.mp3"
    },
    {
        "id": 4,
        "savol": "4-savol: Fokus masofasi 0.5 metr bo‘lgan linzaning optik kuchini toping.",
        "variantlar": ["Nol butun o‘ndan besh dioptriya.", "Ikki dioptriya.", "Besh dioptriya.", "Nol butun o‘ndan ikki dioptriya."],
        "togri_javob": "Ikki dioptriya.",
        "audio": "savol_4.mp3"
    },
    {
        "id": 5,
        "savol": "5-savol: Tarqatuvchi linzaning optik kuchi qanday ishoraga ega bo‘ladi?",
        "variantlar": ["Har doim musbat.", "Har doim manfiy.", "Nolga teng.", "Vaziyatga qarab o‘zgaradi."],
        "togri_javob": "Har doim manfiy.",
        "audio": "savol_5.mp3"
    },
    {
        "id": 6,
        "savol": "6-savol: Linza markazidan o‘tuvchi va uning sirtlariga perpendikulyar bo‘lgan to‘g‘ri chiziq nima deyiladi?",
        "variantlar": ["Bosh optik o‘q.", "Fokus masofasi.", "Optik markaz.", "Qo‘shimcha o‘q."],
        "togri_javob": "Bosh optik o‘q.",
        "audio": "savol_6.mp3"
    },
    {
        "id": 7,
        "savol": "7-savol: Yig‘uvchi linzada buyum fokus masofasidan uzoqroqda joylashgan. Hosil bo‘lgan tasvir qanday xarakterga ega?",
        "variantlar": ["Haqiqiy.", "Mavhum.", "Tasvir hosil bo‘lmaydi.", "To‘g‘ri va kattalashgan."],
        "togri_javob": "Haqiqiy.",
        "audio": "savol_7.mp3"
    },
    {
        "id": 8,
        "savol": "8-savol: Ko‘zning yaqindan ko‘ra olmaslik nuqsonini tuzatish uchun qanday linzali ko‘zoynakdan foydalaniladi?",
        "variantlar": ["Tarqatuvchi.", "Botiq.", "Yig‘uvchi.", "Tekis-botiq."],
        "togri_javob": "Yig‘uvchi.",
        "audio": "savol_8.mp3"
    },
    {
        "id": 9,
        "savol": "9-savol: Buyum yig‘uvchi linzaning fokusi va optik markazi orasida joylashsa, uning tasviri qanday bo‘ladi?",
        "variantlar": ["Haqiqiy va ag‘darilgan.", "Mavhum va to‘g‘ri.", "Haqiqiy va kichiklashgan.", "Tasvir umuman hosil bo‘lmaydi."],
        "togri_javob": "Mavhum va to‘g‘ri.",
        "audio": "savol_9.mp3"
    },
    {
        "id": 10,
        "savol": "10-savol: Linza deb nimaga aytiladi?",
        "variantlar": [
            "Ikki tomoni sferik sirt bilan chegaralangan, yorugʻlik nurlarini sindiradigan shaffof jismga.",
            "Yorug‘lik nurlarini faqat qaytaradigan silliq va yaltiroq sirtga.",
            "Quyosh nurlarini toʻliq yutadigan qora rangli jismga.",
            "Yorug‘likni oʻzidan mutlaqo o‘tkazmaydigan shaffof bo‘lmagan to‘siqqa."
        ],
        "togri_javob": "Ikki tomoni sferik sirt bilan chegaralangan, yorugʻlik nurlarini sindiradigan shaffof jismga.",
        "audio": "savol_10.mp3"
    }
]

# 2. KAMERA BILAN SHAXSNI TASDIQLASH QISMI
if ism.strip() and familiya.strip() and sinf.strip():
    st.markdown("### 📸 2-Qadam: Face ID (Identifikatsiya)")
    st.write("Imtihon shaffofligini ta'minlash uchun pastdagi tugmani bosib, kameraga qarab rasmga tushing:")
    
    # Kamera komponenti
    rasm_fayli = st.camera_input("Kameraga qarang va rasmga tushish tugmasini bosing")
    
    if rasm_fayli is not None:
        st.success("Face ID tasdiqlandi! Pastga tushib test savollariga javob berishingiz mumkin.")
        st.markdown("---")
        
        # 3. TEST SAVOLLARINI KO'RSATISH
        st.markdown("### 📝 3-Qadam: Test savollari")
        user_answers = {}

        for item in savollar_bazasi:
            st.markdown(f"#### {item['savol']}")
            
            audio_path = os.path.join("audio_files", item["audio"])
            if os.path.exists(audio_path):
                # Format audio/mp3 qilib o'zgartirildi
                st.audio(audio_path, format="audio/mp3")
            else:
                st.warning(f"Audio fayl topilmadi: {item['audio']}")
                
            izoh = f"Savol-{item['id']} uchun javob"
            user_answers[item["id"]] = st.radio(izoh, item["variantlar"], index=None, key=f"linza_{item['id']}", label_visibility="collapsed")
            st.markdown("---")

        # Tekshirish tugmasi
        if st.button("Testni yakunlash va Natijani ko'rish", type="primary"):
            belgilanmaganlar = any(user_answers[item["id"]] is None for item in savollar_bazasi)
            
            if belgilanmaganlar:
                st.error("Iltimos, barcha savollarga javob belgilang, keyin testni yakunlang!")
            else:
                togri_javoblar_soni = 0
                
                # Natijalar paneli
                st.markdown("## 📊 IMTIHON NATIJALARI")
                st.info(f"👤 **O'quvchi:** {familiya} {ism} | 🏫 **Sinf:** {sinf}")
                
                # O'quvchining rasmini ko'rsatish
                st.image(rasm_fayli, caption=f"{ism} {familiya} imtihon vaqtidagi surati", width=250)
                st.markdown("---")
                
                for item in savollar_bazasi:
                    u_ans = user_answers[item["id"]]
                    t_ans = item["togri_javob"]
                    
                    if u_ans == t_ans:
                        togri_javoblar_soni += 1
                        st.success(f"✅ **Savol {item['id']}: TO'G'RI.** \n\n Sizning javobingiz: {u_ans}")
                    else:
                        st.error(f"❌ **Savol {item['id']}: NOTO'G'RI.** \n\n *Siz belgilagan javob:* {u_ans} \n\n *To'g'ri javob:* {t_ans}")
                    st.markdown(" ")
                
                # Yakuniy natija hisobi
                foiz = (togri_javoblar_soni / len(savollar_bazasi)) * 100
                st.balloons()
                
                st.markdown("### 🏆 Yakuniy Ko'rsatkich:")
                st.metric(label="To'g'ri javoblar", value=f"{togri_javoblar_soni} / {len(savollar_bazasi)}", delta=f"{foiz}% natija")
    else:
        st.info("ℹ️ Savollar ochilishi uchun iltimos yuqoridagi kamera orqali rasmga tushing.")
else:
    st.warning("⚠️ Testni boshlash uchun avval Ismingiz, Familiyangiz va Sinfingizni to'liq kiriting!")