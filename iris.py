import streamlit as st
import pickle
import numpy as np

# Judul Aplikasi
st.title("🌸 Prediksi Kategori Bunga Iris")
st.write("Masukkan nilai fitur berikut untuk memprediksi jenis bunga iris.")

# Load model dari file .pkl
model_path = "mining.pkcls"  # Ganti sesuai nama file model kamu
with open(model_path, "rb") as file:
    model = pickle.load(file)

# Input fitur dari pengguna
sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, max_value=10.0, step=0.1)
sepal_width = st.number_input("Sepal Width (cm)", min_value=0.0, max_value=10.0, step=0.1)
petal_length = st.number_input("Petal Length (cm)", min_value=0.0, max_value=10.0, step=0.1)
petal_width = st.number_input("Petal Width (cm)", min_value=0.0, max_value=10.0, step=0.1)

# Tombol prediksi
if st.button("Prediksi"):
    # Mengubah input menjadi array numpy
    features = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    prediction = model.predict(features)

    # Menampilkan hasil
    st.success(f"🌼 Model memprediksi bunga tersebut adalah: **{prediction[0]}**")

st.markdown("---")
st.caption("Dibuat dengan ❤️ menggunakan Streamlit dan Python")
