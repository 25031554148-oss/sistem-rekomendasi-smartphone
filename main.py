import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import time

# =========================================================
# CONFIG PAGE
# =========================================================

st.set_page_config(
    page_title="Sistem Rekomendasi Smartphone",
    page_icon="📱",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.title-text {
    font-size: 45px !important;
    font-weight: bold;
    color: #2E86C1;
}

.subtitle {
    font-size: 36px;
    color: #555;
}

.card {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.metric-card {
    background-color: #ffffff;
    padding: 18px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<h1 class="title-text">📱 Sistem Rekomendasi Smartphone</h1>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Membandingkan performa Bubble Sort, Selection Sort, dan Insertion Sort berdasarkan waktu eksekusi dan jumlah comparison.</p>',
    unsafe_allow_html=True
)

st.divider()

# =========================================================
# ALGORITMA SORTING
# =========================================================

# Bubble Sort
def bubble_sort(arr, descending=False):

    arr = arr.copy()
    n = len(arr)
    comparison = 0

    for i in range(n):

        swapped = False

        for j in range(0, n - i - 1):

            comparison += 1

            kondisi = arr[j][1] > arr[j + 1][1]

            if descending:
                kondisi = arr[j][1] < arr[j + 1][1]

            if kondisi:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr, comparison


# Selection Sort
def selection_sort(arr, descending=False):

    arr = arr.copy()
    n = len(arr)
    comparison = 0

    for i in range(n):

        idx = i

        for j in range(i + 1, n):

            comparison += 1

            kondisi = arr[j][1] < arr[idx][1]

            if descending:
                kondisi = arr[j][1] > arr[idx][1]

            if kondisi:
                idx = j

        arr[i], arr[idx] = arr[idx], arr[i]

    return arr, comparison


# Insertion Sort
def insertion_sort(arr, descending=False):

    arr = arr.copy()
    comparison = 0

    for i in range(1, len(arr)):

        key = arr[i]
        j = i - 1

        while j >= 0:

            comparison += 1

            kondisi = arr[j][1] > key[1]

            if descending:
                kondisi = arr[j][1] < key[1]

            if kondisi:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break

        arr[j + 1] = key

    return arr, comparison

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.header("⚙️ Pengaturan")

    uploaded_file = st.file_uploader(
        "Upload Dataset CSV",
        type=["csv"]
    )

    urutan = st.radio(
        "Urutan Harga",
        ["Ascending", "Descending"]
    )

    algoritma_pilihan = st.selectbox(
        "Algoritma Utama",
        [
            "Bubble Sort",
            "Selection Sort",
            "Insertion Sort"
        ]
    )

# =========================================================
# LOAD DATA
# =========================================================

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    # preprocessing
    df = df.dropna(subset=['Brand', 'Price', 'Name'])

    df['Price'] = pd.to_numeric(
        df['Price'],
        errors='coerce'
    )

    df = df.dropna(subset=['Price'])

    st.success("✅ Dataset berhasil dimuat!")

    # =====================================================
    # INPUT USER
    # =====================================================

    col1, col2 = st.columns(2)

    with col1:
        merk = st.text_input(
            "Masukkan Merk HP",
        )

    with col2:
        budget = st.number_input(
            "Masukkan Budget Maksimal (₹)",
            min_value=0,
            step=1000,
            value=None,
        )

    # =====================================================
    # BUTTON SEARCH
    # =====================================================

    if st.button("🔍 Cari Rekomendasi"):

        if not merk:
            st.warning("⚠️ Masukkan merk HP terlebih dahulu!")

        if not budget:
            st.warning("⚠️ Masukkan budget HP terlebih dahulu!")

        elif budget <= 0:
            st.warning("⚠️ Masukkan budget yang valid!")

        else:

            # =================================================
            # FILTER DATA
            # =================================================

            df_filter = df[
                (df['Brand'].str.lower() == merk.strip().lower()) &
                (df['Price'] <= budget)
            ][['Name', 'Price']]

            if df_filter.empty:

                st.error(
                    f"Tidak ada HP {merk} dengan harga di bawah ₹ {budget:,}"
                )

            else:

                data = list(zip(
                    df_filter['Name'],
                    df_filter['Price']
                ))

                descending = urutan == "Descending"

                # =============================================
                # BUBBLE SORT
                # =============================================

                start = time.perf_counter()

                hasil_bubble, comp_bubble = bubble_sort(
                    data,
                    descending,
                )

                waktu_bubble = round(
                    (time.perf_counter() - start) * 1000,
                    6
                )

                # =============================================
                # SELECTION SORT
                # =============================================

                start = time.perf_counter()

                hasil_selection, comp_selection = selection_sort(
                    data,
                    descending
                )

                waktu_selection = round(
                    (time.perf_counter() - start) * 1000,
                    6
                )

                # =============================================
                # INSERTION SORT
                # =============================================

                start = time.perf_counter()

                hasil_insertion, comp_insertion = insertion_sort(
                    data,
                    descending
                )

                waktu_insertion = round(
                    (time.perf_counter() - start) * 1000,
                    6
                )

                # =============================================
                # PILIH HASIL
                # =============================================

                if algoritma_pilihan == "Bubble Sort":
                    hasil_utama = hasil_bubble

                elif algoritma_pilihan == "Selection Sort":
                    hasil_utama = hasil_selection

                else:
                    hasil_utama = hasil_insertion

                # =============================================
                # METRIC CARDS
                # =============================================

                tercepat = min(
                    waktu_bubble,
                    waktu_selection,
                    waktu_insertion
                )

                comparison_terkecil = min(
                    comp_bubble,
                    comp_selection,
                    comp_insertion
                )

                c1, c2, c3 = st.columns(3)

                with c1:
                    st.metric(
                        "📦 Jumlah Data",
                        len(data)
                    )

                with c2:
                    st.metric(
                        "⚡ Waktu Tercepat",
                        f"{tercepat} ms"
                    )

                with c3:
                    st.metric(
                        "📉 Comparison Terkecil",
                        comparison_terkecil
                    )

                st.divider()

                # =============================================
                # HASIL REKOMENDASI
                # =============================================

                st.subheader("📱 Hasil Rekomendasi Smartphone")

                df_hasil = pd.DataFrame(
                    hasil_utama,
                    columns=['Nama HP', 'Harga']
                )

                df_hasil['Harga'] = df_hasil['Harga'].apply(
                    lambda x: f"₹ {int(x):,}"
                )

                st.dataframe(
                    df_hasil,
                    use_container_width=True
                )

                # =============================================
                # TABEL KOMPARASI
                # =============================================

                st.subheader("⚡ Perbandingan Algoritma")

                df_komparasi = pd.DataFrame({

                    'Algoritma': [
                        'Bubble Sort',
                        'Selection Sort',
                        'Insertion Sort'
                    ],

                    'Waktu Eksekusi (ms)': [
                        waktu_bubble,
                        waktu_selection,
                        waktu_insertion
                    ],

                    'Jumlah Comparison': [
                        comp_bubble,
                        comp_selection,
                        comp_insertion
                    ]
                })

                st.dataframe(
                    df_komparasi,
                    use_container_width=True
                )

                # =============================================
                # KESIMPULAN OTOMATIS
                # =============================================

                algoritma_tercepat = df_komparasi.loc[
                    df_komparasi['Waktu Eksekusi (ms)'].idxmin(),
                    'Algoritma'
                ]

                algoritma_efisien = df_komparasi.loc[
                    df_komparasi['Jumlah Comparison'].idxmin(),
                    'Algoritma'
                ]

                st.success(f"""
🚀 Algoritma tercepat adalah: {algoritma_tercepat}

📉 Algoritma dengan comparison paling sedikit adalah: {algoritma_efisien}
""")

                # =============================================
                # GRAFIK
                # =============================================

                st.subheader("📊 Visualisasi Perbandingan")

                col_grafik1, col_grafik2 = st.columns(2)

                # grafik waktu
                with col_grafik1:

                    fig1, ax1 = plt.subplots()

                    ax1.bar(
                        ['Bubble', 'Selection', 'Insertion'],
                        [
                            waktu_bubble,
                            waktu_selection,
                            waktu_insertion
                        ]
                    )

                    ax1.set_title("Waktu Eksekusi")
                    ax1.set_ylabel("ms")

                    st.pyplot(fig1)

                # grafik comparison
                with col_grafik2:

                    fig2, ax2 = plt.subplots()

                    ax2.bar(
                        ['Bubble', 'Selection', 'Insertion'],
                        [
                            comp_bubble,
                            comp_selection,
                            comp_insertion
                        ]
                    )

                    ax2.set_title("Jumlah Comparison")
                    ax2.set_ylabel("Comparison")

                    st.pyplot(fig2)

                # =============================================
                # KOMPLEKSITAS
                # =============================================

                st.subheader("📚 Kompleksitas Algoritma")

                kompleksitas = pd.DataFrame({

                    'Algoritma': [
                        'Bubble Sort',
                        'Selection Sort',
                        'Insertion Sort'
                    ],

                    'Best Case': [
                        'O(n)',
                        'O(n²)',
                        'O(n)'
                    ],

                    'Average Case': [
                        'O(n²)',
                        'O(n²)',
                        'O(n²)'
                    ],

                    'Worst Case': [
                        'O(n²)',
                        'O(n²)',
                        'O(n²)'
                    ]
                })

                st.table(kompleksitas)

                # =============================================
                # FOOTER
                # =============================================

                st.divider()

                st.caption("""
Project Struktur Data & Algoritma  
Implementasi Bubble Sort, Selection Sort, dan Insertion Sort menggunakan Python & Streamlit.
""")