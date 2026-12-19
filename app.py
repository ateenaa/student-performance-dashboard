
# ============================================================
# UAS VISUALISASI DATA
# STUDENT PERFORMANCE - MATHEMATICS
# FINAL DASHBOARD - FRESH BOTANICAL
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import io

# ============================================================
# 1. KONFIGURASI HALAMAN
# ============================================================

st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. PALET WARNA
# ============================================================

BG = "#F3F8F5"
WHITE = "#FFFFFF"
DARK = "#244B3F"
GREEN = "#548675"
SAGE = "#A9CDBD"
MINT = "#DDEEE6"
BLUE = "#A9C9DC"
CORAL = "#E6A58F"
MUTED = "#71817B"
BORDER = "#DFE9E3"

CHART_COLORS = [
    "#548675",
    "#A9C9DC",
    "#E6A58F",
    "#A9CDBD",
    "#8C9FB7",
    "#D5C49B"
]

GENDER_COLORS = {
    "Perempuan": "#D58F7B",
    "Laki-laki": "#548675"
}

# ============================================================
# 3. CSS DESAIN DASHBOARD
# ============================================================

st.markdown("""
<style>
.stApp {
    background-color: #F3F8F5;
    color: #263D38;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* TYPOGRAPHY */
h1, h2, h3, h4 {
    color: #244B3F;
    font-weight: 750;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #E3F0E8 0%,
        #F2F7F4 100%
    );
    border-right: 1px solid #D8E6DD;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #244B3F;
}

/* HEADER FRESH BOTANICAL */
.hero-header {
    background: linear-gradient(
        120deg,
        #D5EADF 0%,
        #E7F2EA 48%,
        #D8E9EF 100%
    );
    border: 1px solid #C6DDD0;
    border-radius: 22px;
    padding: 38px 42px;
    margin: 8px 0 30px 0;
    box-shadow: 0 8px 24px rgba(48, 86, 69, 0.09);
}

.hero-label {
    display: inline-block;
    background: #C1DCCB;
    color: #315E4B;
    padding: 8px 15px;
    border-radius: 8px;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 18px;
}

.hero-title {
    color: #244B3F;
    font-size: 35px;
    line-height: 1.3;
    font-weight: 800;
    margin: 0 0 12px 0;
}

.hero-subtitle {
    color: #496B5C;
    font-size: 15px;
    line-height: 1.7;
    margin: 0;
}

.hero-source {
    color: #688477;
    font-size: 12px;
    margin-top: 12px;
    font-weight: 650;
}

.hero-accent {
    width: 70px;
    height: 5px;
    background: #548675;
    border-radius: 10px;
    margin-top: 22px;
}

/* KPI CARDS */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DFE9E3;
    border-radius: 16px;
    padding: 18px 20px;
    box-shadow: 0 4px 14px rgba(45, 83, 68, 0.05);
    min-height: 120px;
}

[data-testid="stMetricLabel"] {
    color: #71817B !important;
    font-size: 12px !important;
    font-weight: 650 !important;
}

[data-testid="stMetricValue"] {
    color: #244B3F !important;
    font-size: 29px !important;
    font-weight: 800 !important;
}

/* CONTAINERS */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border-color: #DFE9E3 !important;
    border-radius: 16px;
}

[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #DFE9E3;
    border-radius: 13px;
}

/* LINKS */
.stLinkButton a {
    background-color: #548675;
    color: white !important;
    border-radius: 10px;
    border: none;
    font-weight: 650;
}

.stLinkButton a:hover {
    background-color: #386B59;
    color: white !important;
}

/* DIVIDER */
hr {
    border-color: #DFE9E3;
}

/* RESPONSIVE */
@media (max-width: 768px) {
    .block-container {
        padding-top: 1rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero-header {
        padding: 24px 20px;
        border-radius: 17px;
    }

    .hero-title {
        font-size: 27px;
    }
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 4. MEMUAT DATASET
# ============================================================

DATA_PATH = Path(__file__).parent / "student-mat.csv"


@st.cache_data
def read_dataset(file_bytes):

    data = pd.read_csv(
        io.BytesIO(file_bytes),
        sep=";"
    )

    if data.shape[1] == 1:
        data = pd.read_csv(
            io.BytesIO(file_bytes),
            sep=None,
            engine="python"
        )

    data.columns = data.columns.astype(str).str.strip()

    return data


# ============================================================
# 5. SIDEBAR DAN IDENTITAS
# ============================================================

st.sidebar.title("📚 Student Performance")
st.sidebar.caption("Dashboard Analisis Akademik Siswa")
st.sidebar.divider()

st.sidebar.subheader("👩‍🎓 Identitas Pembuat")

st.sidebar.markdown("""
**Nama:** Tabi'atin Nafila

**NIM:** 23090250019

**Program Studi:** Sains Data
""")

st.sidebar.divider()

# ============================================================
# 6. MEMBACA DATASET
# ============================================================

uploaded_file = st.sidebar.file_uploader(
    "Unggah dataset jika diperlukan",
    type=["csv"]
)

try:

    if uploaded_file is not None:
        file_bytes = uploaded_file.getvalue()

    elif DATA_PATH.exists():
        file_bytes = DATA_PATH.read_bytes()

    else:
        st.error(
            "File student-mat.csv tidak ditemukan. "
            "Letakkan file tersebut satu folder dengan app.py "
            "atau unggah melalui sidebar."
        )
        st.stop()

    df_original = read_dataset(file_bytes)

except Exception as error:

    st.error(f"Dataset gagal dibaca: {error}")
    st.stop()

# ============================================================
# 7. VALIDASI DATASET
# ============================================================

required_columns = [
    "school", "sex", "age", "address", "famsize",
    "Pstatus", "Medu", "Fedu", "Mjob", "Fjob",
    "reason", "guardian", "traveltime", "studytime",
    "failures", "schoolsup", "famsup", "paid",
    "activities", "nursery", "higher", "internet",
    "romantic", "famrel", "freetime", "goout",
    "Dalc", "Walc", "health", "absences",
    "G1", "G2", "G3"
]

missing_columns = [
    column for column in required_columns
    if column not in df_original.columns
]

if missing_columns:

    st.error(
        "Kolom dataset tidak lengkap: "
        + ", ".join(missing_columns)
    )

    st.stop()

df = df_original.copy()

# ============================================================
# 8. TRANSFORMASI DATA
# ============================================================

numeric_columns = [
    "age", "Medu", "Fedu", "traveltime",
    "studytime", "failures", "famrel",
    "freetime", "goout", "Dalc", "Walc",
    "health", "absences", "G1", "G2", "G3"
]

for column in numeric_columns:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

df["Jenis_Kelamin"] = df["sex"].map({
    "F": "Perempuan",
    "M": "Laki-laki"
})

df["Waktu_Belajar"] = df["studytime"].map({
    1: "< 2 jam",
    2: "2–5 jam",
    3: "5–10 jam",
    4: "> 10 jam"
})

df["Jumlah_Kegagalan"] = df["failures"].map({
    0: "Tidak pernah",
    1: "1 kali",
    2: "2 kali",
    3: "3 kali atau lebih"
})

# ============================================================
# 9. FILTER SIDEBAR
# ============================================================

st.sidebar.subheader("🔎 Filter Data")

gender_options = sorted(
    df["Jenis_Kelamin"].dropna().unique().tolist()
)

study_order = [
    "< 2 jam",
    "2–5 jam",
    "5–10 jam",
    "> 10 jam"
]

selected_gender = st.sidebar.multiselect(
    "Jenis Kelamin",
    options=gender_options,
    default=gender_options
)

selected_study = st.sidebar.multiselect(
    "Waktu Belajar per Minggu",
    options=study_order,
    default=study_order
)

min_age = int(df["age"].min())
max_age = int(df["age"].max())

selected_age = st.sidebar.slider(
    "Rentang Usia",
    min_value=min_age,
    max_value=max_age,
    value=(min_age, max_age)
)

st.sidebar.divider()

st.sidebar.caption(
    "Sumber dataset: UCI Machine Learning Repository"
)

st.sidebar.link_button(
    "Buka Sumber Dataset",
    "https://archive.ics.uci.edu/dataset/320/student+performance"
)

# ============================================================
# 10. MENERAPKAN FILTER
# ============================================================

filtered_df = df[
    df["Jenis_Kelamin"].isin(selected_gender)
    & df["Waktu_Belajar"].isin(selected_study)
    & df["age"].between(
        selected_age[0],
        selected_age[1]
    )
].copy()

if filtered_df.empty:

    st.warning(
        "Tidak ada data yang sesuai dengan filter. "
        "Silakan ubah pilihan filter."
    )

    st.stop()

# ============================================================
# 11. FUNGSI FORMAT GRAFIK
# ============================================================

def format_chart(fig, height=420):

    fig.update_layout(
        height=height,
        paper_bgcolor=WHITE,
        plot_bgcolor=WHITE,
        font=dict(
            family="Arial, sans-serif",
            color=DARK,
            size=11
        ),
        title=dict(
            font=dict(
                size=16,
                color=DARK
            ),
            x=0.02,
            xanchor="left"
        ),
        margin=dict(
            l=45,
            r=30,
            t=65,
            b=55
        ),
        legend=dict(
            bgcolor="rgba(255,255,255,0.8)",
            font=dict(size=10)
        ),
        hoverlabel=dict(
            bgcolor=WHITE,
            font_color=DARK
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor=BORDER,
        tickfont=dict(color=MUTED)
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#EDF1EE",
        zeroline=False,
        linecolor=BORDER,
        tickfont=dict(color=MUTED)
    )

    return fig


def show_chart(fig, key):

    st.plotly_chart(
        fig,
        width="stretch",
        key=key,
        config={
            "displayModeBar": False,
            "scrollZoom": False
        }
    )


def show_interpretation(text):

    with st.container(border=True):

        st.markdown("**📝 Interpretasi Grafik**")
        st.write(text)


# ============================================================
# 12. HEADER UTAMA - FRESH BOTANICAL
# ============================================================

st.html("""
<div class="hero-header">
    <div class="hero-label">STUDENT PERFORMANCE DASHBOARD</div>
    <div class="hero-title">
        Analisis Faktor-Faktor yang Berkaitan
        dengan Performa Akademik Siswa
    </div>
    <p class="hero-subtitle">
        Dashboard Visualisasi Data Nilai Matematika Siswa
    </p>
    <div class="hero-source">
        Student Performance Dataset
        &nbsp;·&nbsp;
        UCI Machine Learning Repository
    </div>
    <div class="hero-accent"></div>
</div>
""")

# ============================================================
# 13. DESKRIPSI DATASET
# ============================================================

st.header("📖 Deskripsi Dataset")

with st.container(border=True):

    st.write(
        "Dataset Student Performance – Mathematics berasal "
        "dari UCI Machine Learning Repository dan dikumpulkan "
        "oleh Paulo Cortez dan Alice Silva. Dataset ini berisi "
        f"{len(df_original)} data siswa dengan "
        f"{len(df_original.columns)} atribut. Atribut tersebut "
        "mencakup karakteristik pribadi siswa, kondisi keluarga, "
        "kebiasaan belajar, lingkungan sosial, serta capaian "
        "akademik."
    )

    st.write(
        "Analisis ini bertujuan mengeksplorasi keterkaitan "
        "berbagai karakteristik dan kebiasaan siswa dengan "
        "performa akademik, khususnya nilai akhir Matematika "
        "(G3). Hasil analisis disajikan melalui lima visualisasi "
        "interaktif untuk membantu memahami distribusi nilai, "
        "perbandingan kelompok, dan hubungan antarvariabel."
    )

    st.caption(
        "Sumber: UCI Machine Learning Repository · "
        "Student Performance Dataset"
    )

# ============================================================
# 14. RINGKASAN DATA
# ============================================================

st.divider()

st.header("Ringkasan Data")

st.caption(
    "Indikator utama berdasarkan data yang sedang ditampilkan."
)

jumlah_siswa = len(filtered_df)
rata_g3 = filtered_df["G3"].mean()
nilai_tertinggi = filtered_df["G3"].max()
rata_absensi = filtered_df["absences"].mean()

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    st.metric(
        "👩‍🎓 Jumlah Siswa",
        f"{jumlah_siswa:,}"
    )

with kpi2:
    st.metric(
        "📊 Rata-rata Nilai Akhir",
        f"{rata_g3:.2f}"
    )

with kpi3:
    st.metric(
        "🏆 Nilai Tertinggi",
        f"{nilai_tertinggi:.0f}"
    )

with kpi4:
    st.metric(
        "📅 Rata-rata Absensi",
        f"{rata_absensi:.2f}"
    )

# ============================================================
# 15. GRAFIK 1 - DISTRIBUSI NILAI AKHIR
# ============================================================

st.divider()

st.subheader("01. Distribusi Nilai Akhir Siswa")

st.caption(
    "Diagram batang untuk melihat persebaran nilai akhir Matematika (G3)."
)

grade_counts = (
    filtered_df["G3"]
    .value_counts()
    .sort_index()
    .reset_index()
)

grade_counts.columns = [
    "Nilai G3",
    "Jumlah Siswa"
]

fig1 = px.bar(
    grade_counts,
    x="Nilai G3",
    y="Jumlah Siswa",
    text="Jumlah Siswa",
    color="Jumlah Siswa",
    color_continuous_scale=[
        "#DDEEE6",
        "#79A995",
        "#315E4E"
    ],
    title="Distribusi Frekuensi Nilai Akhir Matematika (G3)"
)

fig1.update_traces(
    textposition="outside",
    textfont=dict(color=DARK)
)

fig1.update_layout(
    coloraxis_showscale=False,
    xaxis_title="Nilai Akhir (G3)",
    yaxis_title="Jumlah Siswa"
)

show_chart(
    format_chart(fig1),
    "chart_distribusi_nilai"
)

modus = filtered_df["G3"].mode().iloc[0]

jumlah_modus = int(
    (filtered_df["G3"] == modus).sum()
)

jumlah_nol = int(
    (filtered_df["G3"] == 0).sum()
)

interpretasi1 = (
    f"Grafik pertama menampilkan distribusi frekuensi nilai akhir "
    f"Matematika (G3) menggunakan diagram batang. Tujuannya adalah "
    f"mengetahui persebaran nilai dan mengidentifikasi nilai yang "
    f"paling sering diperoleh siswa. Variabel yang digunakan adalah "
    f"nilai G3 dan jumlah siswa pada setiap nilai. Diagram batang "
    f"dipilih karena memudahkan perbandingan frekuensi antar nilai "
    f"diskrit. Pada data terpilih, nilai yang paling sering muncul "
    f"adalah {modus:.0f}, dengan jumlah {jumlah_modus} siswa. "
    f"Terdapat {jumlah_nol} siswa yang memperoleh nilai nol. "
    f"Temuan ini menunjukkan variasi capaian akademik. Nilai nol "
    f"perlu diperhatikan lebih lanjut agar konteksnya dapat dipahami "
    f"dan pendampingan akademik dapat diberikan sesuai kebutuhan."
)

show_interpretation(interpretasi1)

# ============================================================
# 16. GRAFIK 2 - NILAI BERDASARKAN JENIS KELAMIN
# ============================================================

st.divider()

st.subheader(
    "02. Perbandingan Nilai Berdasarkan Jenis Kelamin"
)

st.caption(
    "Perbandingan rata-rata nilai periode pertama, kedua, dan akhir."
)

gender_grade = (
    filtered_df
    .groupby("Jenis_Kelamin")[["G1", "G2", "G3"]]
    .mean()
    .reset_index()
)

gender_long = gender_grade.melt(
    id_vars="Jenis_Kelamin",
    value_vars=["G1", "G2", "G3"],
    var_name="Periode Nilai",
    value_name="Rata-rata Nilai"
)

fig2 = px.bar(
    gender_long,
    x="Jenis_Kelamin",
    y="Rata-rata Nilai",
    color="Periode Nilai",
    barmode="group",
    text_auto=".2f",
    color_discrete_map={
        "G1": CORAL,
        "G2": GREEN,
        "G3": BLUE
    },
    title="Rata-rata Nilai G1, G2, dan G3 Berdasarkan Jenis Kelamin"
)

fig2.update_traces(
    textposition="outside",
    cliponaxis=False
)

fig2.update_layout(
    xaxis_title="Jenis Kelamin",
    yaxis_title="Rata-rata Nilai",
    yaxis_range=[
        0,
        max(20, gender_long["Rata-rata Nilai"].max() + 3)
    ]
)

show_chart(
    format_chart(fig2),
    "chart_nilai_gender"
)

gender_avg = (
    filtered_df
    .groupby("Jenis_Kelamin")["G3"]
    .mean()
)

if (
    "Laki-laki" in gender_avg.index
    and "Perempuan" in gender_avg.index
):

    male_avg = gender_avg["Laki-laki"]
    female_avg = gender_avg["Perempuan"]

    gender_diff = abs(male_avg - female_avg)

    if male_avg > female_avg:

        gender_result = (
            f"Rata-rata nilai tertinggi terdapat pada kelompok "
            f"Laki-laki, dengan selisih {gender_diff:.2f} poin."
        )

    elif female_avg > male_avg:

        gender_result = (
            f"Rata-rata nilai tertinggi terdapat pada kelompok "
            f"Perempuan, dengan selisih {gender_diff:.2f} poin."
        )

    else:

        gender_result = (
            "Kedua kelompok memiliki rata-rata yang sama."
        )

else:

    gender_result = (
        "Perbandingan kedua kelompok belum dapat dilakukan "
        "karena salah satu kelompok tidak terdapat dalam filter."
    )

interpretasi2 = (
    f"Grafik kedua menggunakan diagram batang berkelompok untuk "
    f"membandingkan rata-rata nilai akademik berdasarkan jenis "
    f"kelamin. Variabel yang digunakan adalah jenis kelamin serta "
    f"nilai G1, G2, dan G3. Diagram batang berkelompok dipilih "
    f"karena menunjukkan perbedaan nilai pada tiga periode "
    f"penilaian secara berdampingan. {gender_result} Perubahan "
    f"nilai dari G1 hingga G3 dapat diamati untuk memahami "
    f"perkembangan capaian akademik. Perbedaan rata-rata ini "
    f"merupakan gambaran deskriptif, bukan bukti bahwa jenis "
    f"kelamin menyebabkan perbedaan prestasi. Hasilnya dapat "
    f"menjadi bahan evaluasi agar setiap siswa memperoleh "
    f"dukungan belajar yang sesuai."
)

show_interpretation(interpretasi2)

# ============================================================
# 17. GRAFIK 3 - WAKTU BELAJAR DAN NILAI
# ============================================================

st.divider()

st.subheader(
    "03. Hubungan Waktu Belajar dengan Nilai Akhir"
)

st.caption(
    "Perbandingan rata-rata nilai akhir berdasarkan kategori waktu belajar mingguan."
)

study_grade = (
    filtered_df
    .groupby("Waktu_Belajar")["G3"]
    .mean()
    .reindex(study_order)
    .dropna()
    .reset_index()
)

fig3 = px.bar(
    study_grade,
    x="Waktu_Belajar",
    y="G3",
    text="G3",
    color="Waktu_Belajar",
    color_discrete_sequence=CHART_COLORS,
    category_orders={
        "Waktu_Belajar": study_order
    },
    title="Rata-rata Nilai Akhir Berdasarkan Waktu Belajar"
)

fig3.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside"
)

fig3.update_layout(
    showlegend=False,
    xaxis_title="Waktu Belajar per Minggu",
    yaxis_title="Rata-rata Nilai G3",
    yaxis_range=[
        0,
        max(20, study_grade["G3"].max() + 3)
    ]
)

show_chart(
    format_chart(fig3),
    "chart_waktu_belajar"
)

best_study = study_grade.loc[
    study_grade["G3"].idxmax()
]

lowest_study = study_grade.loc[
    study_grade["G3"].idxmin()
]

interpretasi3 = (
    f"Grafik ketiga menggunakan diagram batang untuk memperlihatkan "
    f"rata-rata nilai akhir berdasarkan kategori waktu belajar siswa "
    f"per minggu. Variabel yang digunakan adalah kategori waktu "
    f"belajar dan nilai akhir G3. Diagram batang dipilih karena "
    f"memudahkan perbandingan nilai rata-rata antar kelompok kategori. "
    f"Rata-rata tertinggi terdapat pada kategori "
    f"{best_study['Waktu_Belajar']} sebesar {best_study['G3']:.2f}, "
    f"sedangkan rata-rata terendah terdapat pada kategori "
    f"{lowest_study['Waktu_Belajar']} sebesar "
    f"{lowest_study['G3']:.2f}. Pola perlu diamati secara hati-hati "
    f"karena peningkatan waktu belajar tidak selalu diikuti "
    f"peningkatan nilai secara berurutan. Performa akademik mungkin "
    f"berkaitan pula dengan kualitas belajar, pemahaman materi, "
    f"dan faktor lainnya. Sekolah dapat mendorong kebiasaan belajar "
    f"yang teratur dan efektif, bukan hanya menambah durasi."
)

show_interpretation(interpretasi3)

# ============================================================
# 18. GRAFIK 4 - ABSENSI DAN NILAI AKHIR
# ============================================================

st.divider()

st.subheader(
    "04. Hubungan Absensi dengan Nilai Akhir"
)

st.caption(
    "Scatter plot untuk mengamati pola hubungan ketidakhadiran dengan nilai akhir."
)

fig4 = px.scatter(
    filtered_df,
    x="absences",
    y="G3",
    color="Jenis_Kelamin",
    color_discrete_map=GENDER_COLORS,
    opacity=0.75,
    hover_data=["age", "G1", "G2"],
    title="Hubungan Jumlah Absensi dengan Nilai Akhir Siswa"
)

fig4.update_traces(
    marker=dict(
        size=9,
        line=dict(
            width=0.5,
            color=WHITE
        )
    )
)

fig4.update_layout(
    xaxis_title="Jumlah Absensi",
    yaxis_title="Nilai Akhir (G3)"
)

show_chart(
    format_chart(fig4),
    "chart_absensi_nilai"
)

if (
    filtered_df["absences"].nunique() > 1
    and filtered_df["G3"].nunique() > 1
):

    abs_corr = filtered_df["absences"].corr(
        filtered_df["G3"]
    )

else:

    abs_corr = np.nan

if pd.notna(abs_corr):

    if abs(abs_corr) < 0.10:
        corr_strength = "sangat lemah atau mendekati nol"

    elif abs(abs_corr) < 0.30:
        corr_strength = "lemah"

    elif abs(abs_corr) < 0.50:
        corr_strength = "sedang"

    elif abs(abs_corr) < 0.70:
        corr_strength = "kuat"

    else:
        corr_strength = "sangat kuat"

    corr_direction = (
        "positif" if abs_corr > 0
        else "negatif" if abs_corr < 0
        else "nol"
    )

    abs_result = (
        f"Koefisien korelasi Pearson antara absensi dan G3 adalah "
        f"{abs_corr:.3f}, yang menunjukkan hubungan "
        f"{corr_strength} dengan arah {corr_direction}."
    )

else:

    abs_result = (
        "Korelasi belum dapat dihitung karena variasi data "
        "tidak mencukupi."
    )

interpretasi4 = (
    f"Grafik keempat menggunakan scatter plot atau diagram pencar "
    f"untuk mengamati hubungan antara jumlah absensi dan nilai "
    f"akhir Matematika. Variabel yang digunakan adalah jumlah "
    f"ketidakhadiran pada sumbu horizontal dan nilai G3 pada "
    f"sumbu vertikal, sedangkan warna membedakan jenis kelamin "
    f"siswa. Scatter plot dipilih karena memperlihatkan pola "
    f"sebaran dan kemungkinan hubungan antara dua variabel numerik. "
    f"{abs_result} Sebaran titik membantu melihat apakah terdapat "
    f"pola yang jelas antara ketidakhadiran dan nilai. Absensi "
    f"saja belum cukup untuk menjelaskan seluruh variasi nilai "
    f"akhir. Evaluasi akademik sebaiknya juga mempertimbangkan "
    f"perkembangan nilai sebelumnya dan kebiasaan belajar. "
    f"Korelasi tidak dapat diartikan sebagai hubungan sebab-akibat."
)

show_interpretation(interpretasi4)

# ============================================================
# 19. GRAFIK 5 - HEATMAP KORELASI
# ============================================================

st.divider()

st.subheader(
    "05. Korelasi Antarvariabel Numerik"
)

st.caption(
    "Heatmap untuk mengidentifikasi kekuatan dan arah korelasi antarvariabel numerik."
)

corr_columns = [
    "age", "Medu", "Fedu", "studytime", "failures",
    "famrel", "freetime", "goout", "Dalc", "Walc",
    "health", "absences", "G1", "G2", "G3"
]

corr_data = filtered_df[corr_columns].corr()

display_labels = {
    "age": "Age",
    "Medu": "Medu",
    "Fedu": "Fedu",
    "studytime": "Studytime",
    "failures": "Failures",
    "famrel": "Famrel",
    "freetime": "Freetime",
    "goout": "Goout",
    "Dalc": "Dalc",
    "Walc": "Walc",
    "health": "Health",
    "absences": "Absences",
    "G1": "G1",
    "G2": "G2",
    "G3": "G3"
}

corr_display = corr_data.rename(
    index=display_labels,
    columns=display_labels
)

fig5 = go.Figure(
    data=go.Heatmap(
        z=corr_display.values,
        x=corr_display.columns,
        y=corr_display.index,
        colorscale=[
            [0.0, "#D99582"],
            [0.5, "#F4F8F5"],
            [1.0, "#548675"]
        ],
        zmin=-1,
        zmax=1,
        text=np.round(corr_display.values, 2),
        texttemplate="%{text:.2f}",
        textfont=dict(size=9),
        colorbar=dict(
            title="Korelasi",
            thickness=13
        ),
        hovertemplate=(
            "%{y} dan %{x}<br>"
            "Korelasi: %{z:.3f}<extra></extra>"
        )
    )
)

fig5.update_layout(
    title="Matriks Korelasi Antarvariabel Numerik",
    xaxis_title="Variabel",
    yaxis_title="Variabel",
    xaxis=dict(side="bottom"),
    yaxis=dict(autorange="reversed")
)

show_chart(
    format_chart(fig5, 570),
    "chart_heatmap_korelasi"
)

corr_g2 = corr_data.loc["G3", "G2"]
corr_g1 = corr_data.loc["G3", "G1"]
corr_failures = corr_data.loc["G3", "failures"]

interpretasi5 = (
    f"Grafik kelima menggunakan heatmap untuk menampilkan matriks "
    f"korelasi antarvariabel numerik. Visualisasi ini bertujuan "
    f"mengidentifikasi arah dan kekuatan hubungan linear "
    f"antarvariabel dalam dataset. Variabel yang digunakan "
    f"mencakup karakteristik numerik siswa, kebiasaan belajar, "
    f"absensi, serta nilai G1, G2, dan G3. Heatmap dipilih karena "
    f"warna dan angka pada setiap sel memudahkan pembacaan pola "
    f"korelasi secara menyeluruh. Korelasi G2 terhadap G3 adalah "
    f"{corr_g2:.3f}, sedangkan korelasi G1 terhadap G3 adalah "
    f"{corr_g1:.3f}. Korelasi failures terhadap G3 adalah "
    f"{corr_failures:.3f}. Temuan ini dapat membantu menentukan "
    f"variabel yang perlu diperhatikan dalam analisis akademik "
    f"lebih lanjut. Namun, korelasi tidak membuktikan hubungan "
    f"sebab-akibat."
)

show_interpretation(interpretasi5)

# ============================================================
# 20. KESIMPULAN DAN TEMUAN UTAMA
# ============================================================

st.divider()

st.header("Kesimpulan dan Temuan Utama")

st.caption(
    "Rangkuman informasi yang diperoleh dari visualisasi data."
)

with st.container(border=True):

    st.markdown("**📌 1. Gambaran Performa Akademik**")

    st.write(
        f"Rata-rata nilai akhir siswa pada data terpilih adalah "
        f"{rata_g3:.2f} dengan jumlah siswa sebanyak "
        f"{jumlah_siswa}. Informasi ini memberikan gambaran umum "
        f"mengenai capaian akademik siswa dalam dataset."
    )

with st.container(border=True):

    st.markdown("**📌 2. Perkembangan Nilai**")

    st.write(
        f"Korelasi G2 terhadap G3 adalah {corr_g2:.3f}, "
        f"sedangkan korelasi G1 terhadap G3 adalah "
        f"{corr_g1:.3f}. Nilai tersebut dapat digunakan untuk "
        f"melihat keterkaitan antara nilai pada periode "
        f"sebelumnya dengan nilai akhir."
    )

with st.container(border=True):

    st.markdown("**📌 3. Riwayat Kegagalan Akademik**")

    st.write(
        f"Korelasi jumlah kegagalan sebelumnya (failures) "
        f"terhadap nilai akhir adalah {corr_failures:.3f}. "
        f"Hubungan ini dapat menjadi salah satu aspek yang "
        f"perlu diperhatikan dalam pendampingan akademik."
    )

with st.container(border=True):

    st.markdown("**📌 4. Rekomendasi**")

    st.write(
        "Hasil visualisasi dapat dimanfaatkan sebagai bahan "
        "evaluasi untuk memahami kondisi akademik siswa. "
        "Sekolah dapat memperhatikan perkembangan nilai, "
        "kebiasaan belajar, riwayat kegagalan, dan kebutuhan "
        "pendampingan setiap siswa. Interpretasi hasil tetap "
        "perlu mempertimbangkan faktor lain di luar variabel "
        "yang tersedia dalam dataset."
    )

# ============================================================
# 21. KESIMPULAN UMUM
# ============================================================

st.divider()

st.header("Kesimpulan Umum")

with st.container(border=True):

    st.write(
        "Berdasarkan hasil eksplorasi dan visualisasi, performa "
        "akademik siswa memiliki keterkaitan dengan sejumlah "
        "karakteristik dan variabel dalam dataset. Nilai pada "
        "periode sebelumnya, kebiasaan belajar, riwayat kegagalan, "
        "serta karakteristik siswa dapat menjadi aspek yang "
        "dipertimbangkan dalam memahami variasi nilai akhir."
    )

    st.write(
        "Hasil analisis ini bersifat deskriptif dan korelasional, "
        "sehingga tidak dapat digunakan untuk menyimpulkan "
        "hubungan sebab-akibat secara langsung."
    )

# ============================================================
# 22. INFORMASI DATASET
# ============================================================

st.divider()

with st.expander("📂 Lihat Informasi Dataset"):

    st.subheader("Sumber Dataset")

    st.write(
        "**Student Performance Dataset - Mathematics "
        "(student-mat.csv)**"
    )

    st.write("**Sumber:** UCI Machine Learning Repository")
    st.write("**Peneliti:** Paulo Cortez dan Alice Silva")

    st.write(
        f"**Jumlah data awal:** {len(df_original)} baris"
    )

    st.write(
        f"**Jumlah atribut:** {len(df_original.columns)} kolom"
    )

    st.write(
        f"**Jumlah data setelah filter:** {len(filtered_df)} baris"
    )

    st.link_button(
        "Kunjungi Sumber Dataset",
        "https://archive.ics.uci.edu/dataset/320/student+performance"
    )

    st.subheader("Pratinjau Data")

    preview_columns = [
        "Jenis_Kelamin",
        "age",
        "Waktu_Belajar",
        "failures",
        "absences",
        "G1",
        "G2",
        "G3"
    ]

    st.dataframe(
        filtered_df[preview_columns],
        width="stretch",
        hide_index=True
    )

# ============================================================
# 23. FOOTER
# ============================================================

st.divider()

st.caption(
    "Student Performance Dashboard | UAS Visualisasi Data"
)

st.caption(
    "Program Studi Sains Data · "
    "Python · Streamlit · Pandas · Plotly"
)

st.caption(
    "Dataset: Student Performance - Mathematics, "
    "UCI Machine Learning Repository"
)
