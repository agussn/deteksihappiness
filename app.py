import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load('model_happiness.pkl')

st.title("Deteksi Tingkat Kebahagiaan di Kota")

# Mapping per atribut
def map_infoavail(val):
    return {
        1: "Terbaik",
        2: "Baik",
        3: "Cukup baik",
        4: "Buruk",
        5: "Sangat buruk"
    }.get(val, "Tidak Diketahui")

def map_housecost(val):
    return {
        1:"Terbaik",
        2: "Baik",
        3: "Cukup baik",
        4: "Buruk",
        5: "Sangat buruk"
    }.get(val, "Tidak Diketahui")

def map_schoolquality(val):
    return {
        1: "Terbaik",
        2: "Baik",
        3: "Cukup baik",
        4: "Buruk",
        5: "Sangat buruk"
    }.get(val, "Tidak Diketahui")

def map_policetrust(val):
    return {
        1: "Terbaik",
        2: "Baik",
        3: "Cukup baik",
        4: "Buruk",
        5: "Sangat buruk"
    }.get(val, "Tidak Diketahui")

def map_streetquality(val):
    return {
        1: "Terbaik",
        2: "Baik",
        3: "Cukup baik",
        4: "Buruk",
        5: "Sangat buruk"
    }.get(val, "Tidak Diketahui")

def map_events(val):
    return {
        1: "Terbaik",
        2: "Baik",
        3: "Cukup baik",
        4: "Buruk",
        5: "Sangat buruk"
    }.get(val, "Tidak Diketahui")

# Fungsi untuk mapping seluruh kolom
def map_all_attributes(df):
    df['infoavail'] = df['infoavail'].map(map_infoavail)
    df['housecost'] = df['housecost'].map(map_housecost)
    df['schoolquality'] = df['schoolquality'].map(map_schoolquality)
    df['policetrust'] = df['policetrust'].map(map_policetrust)
    df['streetquality'] = df['streetquality'].map(map_streetquality)
    df['events'] = df['events'].map(map_events)
    return df

# Upload file
uploaded_file = st.file_uploader("Upload file Excel berisi data", type=["xlsx"])

if uploaded_file is not None:
    # Baca file Excel
    data = pd.read_excel(uploaded_file)

    st.write("Data yang diunggah:")
    st.dataframe(data)

    if st.button("Prediksi"):
        # Salin data asli untuk ditampilkan setelah mapping
        data_asli = data.copy()

        # Prediksi dengan model
        prediction = model.predict(data)

        # Tambahkan hasil prediksi
        data_asli['Hasil Prediksi'] = prediction
        data_asli['Hasil Prediksi'] = data_asli['Hasil Prediksi'].map({1: 'Happy', 0: 'Unhappy'})

        # Mapping nilai atribut agar lebih mudah dipahami
        data_asli = map_all_attributes(data_asli)

        st.write("Hasil Prediksi dengan Nilai Atribut Terbaca:")
        st.dataframe(data_asli)
