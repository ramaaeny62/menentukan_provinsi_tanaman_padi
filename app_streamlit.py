import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
	page_title = "Menentukan provinsi hasil panen padi",
	page_icon = ":rice:"
)

model = joblib.load("prediksi_provinsi_padi.joblib")

st.title(":rice: Prediksi Provinsi Asal Padi")
st.markdown("Aplikasi mechine lerning untuk menentukan provinsi hasil tanaman padi")

tahun = st.slider ("Tahun", 1993,2022,2000)
produksi = st.slider ("Produksi",1329536.00,2604913.29,1368074.00)
luas_panen = st.slider ("Luas Panen", 323589.00, 545149.05,337561.00)
curah_hujan = st.slider ("Curah Hujan", 3396.0,2211.3,1339.0)
kelembapan = st.slider ("Kelembapan",75.80,84.00,83.80)
suhu_rata_rata = st.slider ("Suhu rata-rata", 24.58,27.10,26.70)

if st.button("Prediksi", type="primary"):
	data_baru = pd.DataFrame([[tahun,produksi,luas_panen,curah_hujan,kelembapan,suhu_rata_rata]], columns=["Tahun","Produksi","Luas Panen","Curah hujan","Kelembapan","Suhu rata-rata"])
	prediksi = model.predict(data_baru)[0]
	presentase = max(model.predict_proba(data_baru)[0])
	st.success(f"hasil prediksi **{prediksi}** dengan tingkat keyakinan **{presentase*100:.2f}%**")