import streamlit as st
import datetime
from services.llm_client import generate_horoscope
from services.llm_client import generate_horoscope, generate_compatibility


# list of zodiac signs
ZODIAC_SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer",
    "Leo", "Virgo", "Libra", "Scorpio",
    "Sagittarius", "Capricorn", "Aquarius", "Pisces"
]

# setup page
st.set_page_config(page_title="AI Astrology Factory", layout="centered")
st.title("🌟 AI Daily Horoscope Generator 🌟")

today = datetime.date.today().strftime("%B %d, %Y")
st.write(f"Horoscopes for **{today}**")

# show horoscopes
for sign in ZODIAC_SIGNS:
    with st.expander(sign):
        if st.button(f"Generate Horoscope for {sign}", key=sign):
            horoscope = generate_horoscope(sign, today)
            st.write(horoscope)

st.subheader("💞 Compatibility Report Generator")

sign1 = st.selectbox("Choose first sign", ZODIAC_SIGNS, key="comp1")
sign2 = st.selectbox("Choose second sign", ZODIAC_SIGNS, key="comp2")

if st.button("Generate Compatibility Report"):
    report = generate_compatibility(sign1, sign2)
    st.write(report)
