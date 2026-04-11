import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Simulasi Proyek Gedung FITE",
    layout="wide"
)

st.title("🏗️ Simulasi Monte Carlo Proyek Gedung FITE")

st.markdown("""
<style>
.card {
    padding: 20px;
    border-radius: 15px;
    color: white;
    text-align: center;
    font-weight: bold;
    margin: 10px 0;
    box-shadow: 0 4px 10px rgba(0,0,0,0.2);
}

.gradient1 {
    background: linear-gradient(135deg, #5f9cff, #6a5acd);
}

.gradient2 {
    background: linear-gradient(135deg, #4facfe, #7b68ee);
}

.gradient3 {
    background: linear-gradient(135deg, #667eea, #764ba2);
}

.gradient4 {
    background: linear-gradient(135deg, #6a5acd, #483d8b);
}

.big {
    font-size: 28px;
}

.small {
    font-size: 14px;
    opacity: 0.9;
}
</style>
""", unsafe_allow_html=True)

# =========================
# INPUT DATA PROYEK
# =========================
st.sidebar.header("Input Durasi (bulan)")

perencanaan = st.sidebar.slider("Perencanaan & Desain", 1, 4, 2)
lahan = st.sidebar.slider("Persiapan Lahan", 1, 3, 1)
pondasi = st.sidebar.slider("Pondasi", 1, 4, 2)
struktur = st.sidebar.slider("Struktur", 3, 8, 6)
arsitektur = st.sidebar.slider("Arsitektur", 2, 5, 3)
mep = st.sidebar.slider("Instalasi MEP", 2, 5, 3)
finishing = st.sidebar.slider("Finishing", 1, 4, 2)
serah = st.sidebar.slider("Serah Terima", 1, 2, 1)

iterasi = st.sidebar.slider("Jumlah Simulasi", 100, 5000, 1000)

# =========================
# SIMULASI MONTE CARLO
# =========================
hasil = []

hasil = []

for i in range(iterasi):

    # Variasi durasi utama
    durasi_pondasi = np.random.normal(pondasi, 0.3)
    durasi_struktur = np.random.normal(struktur, 0.5)
    durasi_arsitektur = np.random.normal(arsitektur, 0.3)
    durasi_mep = np.random.normal(mep, 0.4)
    durasi_finishing = np.random.normal(finishing, 0.2)

    # RISIKO NYATA
    cuaca = np.random.choice([0, 0.5, 1], p=[0.6, 0.3, 0.1])
    material = np.random.choice([0, 1, 2], p=[0.7, 0.2, 0.1])
    desain = np.random.choice([0, 1.5], p=[0.8, 0.2])
    produktivitas = np.random.choice([-0.5, 0, 0.5], p=[0.2, 0.6, 0.2])

    total = (
        perencanaan +
        lahan +
        durasi_pondasi +
        durasi_struktur +
        durasi_arsitektur +
        durasi_mep +
        durasi_finishing +
        serah +
        cuaca +
        material +
        desain +
        produktivitas
    )

    hasil.append(total)

hasil = np.array(hasil)

# =========================
# STATISTIK
# =========================
rata = np.mean(hasil)
minimum = np.min(hasil)
maksimum = np.max(hasil)

st.subheader("📊 Statistik Utama Proyek")

median = np.median(hasil)
p80_low, p80_high = np.percentile(hasil, [10, 90])
p95_low, p95_high = np.percentile(hasil, [2.5, 97.5])

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="card gradient1">
        <div class="big">{rata:.1f}</div>
        <div class="small">Rata-rata Durasi (bulan)</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card gradient2">
        <div class="big">{median:.1f}</div>
        <div class="small">Median Durasi (bulan)</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="card gradient3">
        <div class="big">{p80_low:.1f} - {p80_high:.1f}</div>
        <div class="small">80% Confidence Interval</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="card gradient4">
        <div class="big">{p95_low:.1f} - {p95_high:.1f}</div>
        <div class="small">95% Confidence Interval</div>
    </div>
    """, unsafe_allow_html=True)

# =========================
# PROBABILITAS DEADLINE
# =========================
st.subheader("🎯 Probabilitas Penyelesaian")

deadline_16 = np.mean(hasil <= 16) * 100
deadline_20 = np.mean(hasil <= 20) * 100
deadline_24 = np.mean(hasil <= 24) * 100

col1, col2, col3 = st.columns(3)
col1.metric("≤ 16 bulan", f"{deadline_16:.1f}%")
col2.metric("≤ 20 bulan", f"{deadline_20:.1f}%")
col3.metric("≤ 24 bulan", f"{deadline_24:.1f}%")

# =========================
# HISTOGRAM
# =========================
st.subheader("📈 Distribusi Durasi Proyek")

fig = px.histogram(
    hasil,
    nbins=30,
    title="Distribusi Total Durasi Proyek"
)

st.plotly_chart(fig, use_container_width=True)

# =========================
# CRITICAL PATH INFO
# =========================
st.subheader("🛠️ Critical Path")

st.subheader("🛠️ Critical Path Analysis")

# Rata-rata durasi tiap tahap dari simulasi
avg_pondasi = np.mean([np.random.normal(pondasi, 0.3) for _ in range(100)])
avg_struktur = np.mean([np.random.normal(struktur, 0.5) for _ in range(100)])
avg_mep = np.mean([np.random.normal(mep, 0.4) for _ in range(100)])
avg_finishing = np.mean([np.random.normal(finishing, 0.2) for _ in range(100)])

tahapan = {
    "Perencanaan": perencanaan,
    "Pondasi": avg_pondasi,
    "Struktur": avg_struktur,
    "MEP": avg_mep,
    "Finishing": avg_finishing,
    "Serah Terima": serah
}

# Cari tahap paling lama (critical)
critical = max(tahapan, key=tahapan.get)

st.write("Durasi rata-rata tiap tahap:")
st.write(tahapan)

st.error(f"⚠️ Tahap paling kritis: {critical}")

# =========================
# DAMPAK RESOURCE
# =========================
st.subheader("⚡ Simulasi Penambahan Resource")

if st.button("Tambahkan Resource (Percepat Struktur & MEP)"):
    hasil_resource = []

    for i in range(iterasi):
        total = (
            perencanaan +
            lahan +
            np.random.normal(pondasi, 0.3) +
            np.random.normal(struktur * 0.8, 0.4) +
            np.random.normal(arsitektur, 0.3) +
            np.random.normal(mep * 0.8, 0.3) +
            np.random.normal(finishing, 0.2) +
            serah
        )
        hasil_resource.append(total)

    hasil_resource = np.array(hasil_resource)

    rata_baru = np.mean(hasil_resource)

    st.success(f"Durasi rata-rata setelah optimasi: {rata_baru:.2f} bulan")

    fig2 = px.histogram(
        hasil_resource,
        nbins=30,
        title="Distribusi Setelah Penambahan Resource"
    )

    st.plotly_chart(fig2, use_container_width=True)
