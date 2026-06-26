# ============================================================
# E-Commerce Big Data Dashboard — Redesigned
# Jalankan: streamlit run streamlit_dashboard.py
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import warnings
warnings.filterwarnings('ignore')

# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="BIDAT — E-Commerce Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Global CSS ───────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Sora', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f0f1a 0%, #1a1a2e 50%, #16213e 100%);
    color: #e8e8f0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a2e 0%, #0f0f1a 100%);
    border-right: 1px solid #2a2a4a;
}
[data-testid="stSidebar"] * { color: #c8c8e8 !important; }

/* Hide default header */
header[data-testid="stHeader"] { background: transparent; }

/* Metric cards */
[data-testid="metric-container"] {
    background: linear-gradient(135deg, #1e1e3a 0%, #252545 100%);
    border: 1px solid #3a3a6a;
    border-radius: 16px;
    padding: 20px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.3);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
[data-testid="metric-container"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 32px rgba(99,102,241,0.2);
    border-color: #6366f1;
}
[data-testid="metric-container"] label {
    color: #9090c0 !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 1.8rem !important;
    font-weight: 700 !important;
    font-family: 'JetBrains Mono', monospace !important;
}
[data-testid="stMetricDelta"] { color: #6ee7b7 !important; }

/* Dataframe */
[data-testid="stDataFrame"] {
    border: 1px solid #2a2a4a;
    border-radius: 12px;
    overflow: hidden;
}

/* Buttons / radio */
.stRadio > div { gap: 8px; }
.stRadio label {
    background: #1e1e3a !important;
    border: 1px solid #2a2a4a !important;
    border-radius: 10px !important;
    padding: 8px 14px !important;
    transition: all 0.2s !important;
}
.stRadio label:hover {
    border-color: #6366f1 !important;
    background: #252545 !important;
}

/* Divider */
hr { border-color: #2a2a4a !important; }

/* Info/success boxes */
.stAlert { border-radius: 12px !important; border: none !important; }

/* Section header pill */
.section-pill {
    display: inline-block;
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    padding: 4px 16px;
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    margin-bottom: 8px;
}

/* Hero banner */
.hero-banner {
    background: linear-gradient(135deg, #1e1e3a 0%, #252550 60%, #1a1a3a 100%);
    border: 1px solid #3a3a6a;
    border-radius: 20px;
    padding: 36px 40px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 200px; height: 200px;
    background: radial-gradient(circle, rgba(99,102,241,0.15) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-title {
    font-size: 2.2rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0 0 6px 0;
    line-height: 1.2;
}
.hero-sub {
    font-size: 0.95rem;
    color: #9090c0;
    margin: 0;
}

/* Info card */
.info-card {
    background: #1e1e3a;
    border: 1px solid #2a2a4a;
    border-radius: 14px;
    padding: 20px 24px;
    margin-bottom: 16px;
}
.info-card-title {
    font-size: 0.7rem;
    font-weight: 700;
    color: #6366f1;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-bottom: 8px;
}
.info-card-body {
    font-size: 0.88rem;
    color: #c0c0e0;
    line-height: 1.7;
}

/* Step badge */
.step-badge {
    background: #6366f1;
    color: white;
    border-radius: 50%;
    width: 28px;
    height: 28px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 0.8rem;
    font-weight: 700;
    margin-right: 10px;
}

/* Tag */
.tag {
    display: inline-block;
    background: rgba(99,102,241,0.15);
    color: #a5b4fc;
    border: 1px solid rgba(99,102,241,0.3);
    border-radius: 6px;
    padding: 2px 10px;
    font-size: 0.75rem;
    font-weight: 600;
    margin: 2px;
}
.tag-green {
    background: rgba(16,185,129,0.12);
    color: #6ee7b7;
    border-color: rgba(16,185,129,0.3);
}
.tag-red {
    background: rgba(239,68,68,0.12);
    color: #fca5a5;
    border-color: rgba(239,68,68,0.3);
}
</style>
""", unsafe_allow_html=True)

# ── Plotly theme ─────────────────────────────────────────────
PLOTLY_TEMPLATE = dict(
    layout=dict(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(30,30,58,0.6)',
        font=dict(family='Sora, sans-serif', color='#c8c8e8', size=12),
        xaxis=dict(gridcolor='#2a2a4a', linecolor='#2a2a4a', tickcolor='#2a2a4a'),
        yaxis=dict(gridcolor='#2a2a4a', linecolor='#2a2a4a', tickcolor='#2a2a4a'),
        colorway=['#6366f1','#8b5cf6','#06b6d4','#10b981','#f59e0b','#ef4444','#ec4899'],
        margin=dict(l=16, r=16, t=48, b=16),
        title=dict(font=dict(size=14, color='#ffffff'), x=0.01),
        legend=dict(bgcolor='rgba(0,0,0,0)', bordercolor='#2a2a4a'),
        hoverlabel=dict(bgcolor='#1e1e3a', bordercolor='#6366f1', font_color='#ffffff'),
    )
)

COLOR_SALES   = '#6366f1'
COLOR_RETURN  = '#ef4444'
COLOR_GREEN   = '#10b981'
COLOR_YELLOW  = '#f59e0b'
COLOR_CYAN    = '#06b6d4'
SCALE_PURPLE  = [[0,'#1e1e3a'],[0.5,'#6366f1'],[1,'#a5b4fc']]
SCALE_GREEN   = [[0,'#1e1e3a'],[0.5,'#10b981'],[1,'#6ee7b7']]
SCALE_RED     = [[0,'#1e1e3a'],[0.5,'#ef4444'],[1,'#fca5a5']]

def apply_theme(fig, height=420):
    fig.update_layout(**PLOTLY_TEMPLATE['layout'], height=height)
    return fig

# ── Load Data ────────────────────────────────────────────────
@st.cache_data
def load_data():
    try:
        s = pd.read_csv(os.path.join("output","sales_cleaned.csv"))
        s['InvoiceDate'] = pd.to_datetime(s['InvoiceDate'])
        return s
    except:
        return None

@st.cache_data
def load_returns():
    try:
        r = pd.read_csv(os.path.join("output","returns_cleaned.csv"))
        r['InvoiceDate'] = pd.to_datetime(r['InvoiceDate'])
        return r
    except:
        return None

sales_df  = load_data()
return_df = load_returns()

if sales_df is None:
    st.markdown("""
    <div style="background:#1e1e3a;border:1px solid #ef4444;border-radius:16px;padding:32px;text-align:center;margin-top:60px;">
        <div style="font-size:3rem;margin-bottom:16px;">⚠️</div>
        <div style="font-size:1.3rem;font-weight:700;color:#fca5a5;margin-bottom:8px;">Data belum tersedia</div>
        <div style="color:#9090c0;">Jalankan notebook <code>bidat.ipynb</code> sampai Cell 12 selesai dulu,<br>
        baru jalankan dashboard ini lagi.</div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

# ── Sidebar ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:20px 0 28px;">
        <div style="font-size:2.4rem;margin-bottom:6px;">🛒</div>
        <div style="font-size:1rem;font-weight:700;color:#ffffff;">BIDAT Analytics</div>
        <div style="font-size:0.72rem;color:#6060a0;margin-top:4px;">E-Commerce Big Data Pipeline</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div style="font-size:0.68rem;font-weight:700;color:#6060a0;text-transform:uppercase;letter-spacing:0.1em;margin-bottom:12px;">MENU NAVIGASI</div>', unsafe_allow_html=True)

    page = st.radio("", [
        "🏠  Ringkasan Utama",
        "📊  Analisis Penjualan",
        "🔄  Analisis Retur",
        "🌍  Distribusi Negara",
        "📅  Tren Waktu",
        "✅  Kualitas Data",
    ], label_visibility="collapsed")

    st.markdown("---")
    st.markdown(f"""
    <div style="font-size:0.72rem;color:#6060a0;line-height:1.8;">
        <div>📦 <b style="color:#a0a0c0;">{len(sales_df):,}</b> data penjualan</div>
        <div>🔄 <b style="color:#a0a0c0;">{len(return_df) if return_df is not None else 0:,}</b> data retur</div>
        <div>🌐 <b style="color:#a0a0c0;">{sales_df['Country'].nunique()}</b> negara</div>
        <div>👥 <b style="color:#a0a0c0;">{sales_df['CustomerID'].nunique():,}</b> pelanggan</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.68rem;color:#6060a0;line-height:1.6;">
        🔧 Diproses dengan <b style="color:#8080c0;">Apache Spark</b><br>
        🗄️ Disimpan di <b style="color:#8080c0;">MySQL + MongoDB</b><br>
        📁 Dataset: <b style="color:#8080c0;">Kaggle E-Commerce</b>
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
# PAGE 1: RINGKASAN UTAMA
# ═══════════════════════════════════════════════════════════
if "Ringkasan" in page:

    # Hero banner
    total_rev = sales_df['TotalPrice'].sum()
    total_ret = len(return_df) if return_df is not None else 0
    ret_rate  = (total_ret / (len(sales_df) + total_ret) * 100) if total_ret > 0 else 0

    st.markdown(f"""
    <div class="hero-banner">
        <div class="section-pill">Dashboard Utama</div>
        <div class="hero-title">📊 E-Commerce Data Analytics</div>
        <div class="hero-sub">
            Hasil pemrosesan data menggunakan Apache PySpark · {len(sales_df):,} transaksi · {sales_df['Country'].nunique()} negara
        </div>
    </div>
    """, unsafe_allow_html=True)

    # KPI row
    c1,c2,c3,c4,c5 = st.columns(5)
    with c1: st.metric("💰 Total Revenue", f"£{total_rev:,.0f}", "dari semua transaksi")
    with c2: st.metric("📦 Data Penjualan", f"{len(sales_df):,}", "baris setelah cleaning")
    with c3: st.metric("🔄 Data Retur", f"{total_ret:,}", "transaksi dikembalikan")
    with c4: st.metric("📊 Return Rate", f"{ret_rate:.2f}%", "persentase retur")
    with c5: st.metric("🌍 Negara", f"{sales_df['Country'].nunique()}", "negara pembeli")

    st.markdown("---")

    # Charts row
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-pill">Distribusi</div>', unsafe_allow_html=True)
        st.markdown("#### 🥧 Sales vs Retur")
        st.caption("Perbandingan jumlah transaksi normal dengan transaksi retur/pembatalan.")

        fig = go.Figure(data=[go.Pie(
            labels=["Penjualan Normal", "Retur / Batal"],
            values=[len(sales_df), total_ret],
            marker=dict(colors=[COLOR_SALES, COLOR_RETURN],
                        line=dict(color='#0f0f1a', width=3)),
            textposition='inside',
            textinfo='label+percent',
            hole=0.45,
            textfont=dict(size=13, color='white')
        )])
        fig.add_annotation(text=f"<b>{len(sales_df)+total_ret:,}</b><br><span style='font-size:10px'>Total Data</span>",
                           x=0.5, y=0.5, showarrow=False, font=dict(size=14, color='white'))
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown('<div class="section-pill">Revenue Bulanan</div>', unsafe_allow_html=True)
        st.markdown("#### 📈 Pendapatan per Bulan")
        st.caption("Tren total pendapatan setiap bulan selama periode data.")

        monthly = sales_df.groupby(sales_df['InvoiceDate'].dt.to_period('M'))['TotalPrice'].sum().reset_index()
        monthly['InvoiceDate'] = monthly['InvoiceDate'].astype(str)

        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=monthly['InvoiceDate'], y=monthly['TotalPrice'],
            marker=dict(color=monthly['TotalPrice'],
                        colorscale=[[0,'#3730a3'],[0.5,'#6366f1'],[1,'#a5b4fc']]),
            name='Revenue'
        ))
        fig.update_layout(xaxis_tickangle=-40, yaxis_tickprefix='£',
                          xaxis_title="Bulan", yaxis_title="Revenue (£)")
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # Cleaning summary cards
    st.markdown('<div class="section-pill">Proses Cleaning</div>', unsafe_allow_html=True)
    st.markdown("#### 🧹 Apa yang Dilakukan Saat Data Cleaning?")
    st.caption("Data mentah dari Kaggle tidak langsung bisa dianalisis — harus dibersihkan dulu. Berikut langkah-langkahnya:")

    steps = [
        ("1", "Hapus Baris Kritis yang Kosong",
         "Baris yang tidak punya InvoiceNo, Quantity, atau UnitPrice langsung dihapus karena tidak berguna untuk analisis apapun.",
         "tag"),
        ("2", "Isi Nilai yang Hilang",
         "Kolom Description yang kosong diisi 'Unknown Product'. CustomerID yang kosong diisi 'GUEST' — transaksi tetap disimpan karena revenue-nya valid.",
         "tag-green"),
        ("3", "Pisahkan Data Retur",
         "Transaksi dengan InvoiceNo berawalan 'C' atau Quantity negatif = retur. Dipisahkan ke file tersendiri agar tidak campur dengan data penjualan.",
         "tag"),
        ("4", "Hapus Duplikat & Harga Tidak Valid",
         "Baris yang 100% sama dihapus. Harga ≤ 0 juga dihapus karena tidak masuk akal secara bisnis.",
         "tag-green"),
        ("5", "Tambah Kolom Analitik",
         "Ditambahkan: TotalPrice (Qty × Harga), Year, Month, DayOfWeek, YearMonth — untuk memudahkan analisis tren waktu.",
         "tag"),
    ]

    for num, title, desc, tag_cls in steps:
        st.markdown(f"""
        <div class="info-card">
            <div style="display:flex;align-items:flex-start;gap:14px;">
                <div class="step-badge">{num}</div>
                <div>
                    <div style="font-weight:700;color:#ffffff;margin-bottom:6px;">{title}</div>
                    <div class="info-card-body">{desc}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════
# PAGE 2: ANALISIS PENJUALAN
# ═══════════════════════════════════════════════════════════
elif "Penjualan" in page:

    st.markdown("""
    <div class="hero-banner">
        <div class="section-pill">Sales Analysis</div>
        <div class="hero-title">📊 Analisis Penjualan</div>
        <div class="hero-sub">Produk terlaris, pelanggan terbesar, dan distribusi harga & kuantitas</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 🏆 15 Produk Terlaris")
        st.caption("Produk dengan total kuantitas terjual terbanyak.")
        top_prod = sales_df.groupby('Description')['Quantity'].sum().nlargest(15).sort_values()
        fig = px.bar(x=top_prod.values, y=top_prod.index, orientation='h',
                     labels={'x':'Jumlah Terjual','y':'Produk'},
                     color=top_prod.values, color_continuous_scale=SCALE_PURPLE)
        fig.update_coloraxes(showscale=False)
        apply_theme(fig, 480)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### 🌍 15 Negara Paling Aktif")
        st.caption("Negara dengan jumlah transaksi terbanyak.")
        top_countries = sales_df['Country'].value_counts().head(15).sort_values()
        fig = px.bar(x=top_countries.values, y=top_countries.index, orientation='h',
                     labels={'x':'Jumlah Transaksi','y':'Negara'},
                     color=top_countries.values, color_continuous_scale=SCALE_PURPLE)
        fig.update_coloraxes(showscale=False)
        apply_theme(fig, 480)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 💷 Distribusi Harga Satuan")
        st.caption("Seberapa sering produk dijual di berbagai rentang harga.")
        fig = px.histogram(sales_df[sales_df['UnitPrice'] < 50],
                           x='UnitPrice', nbins=60,
                           labels={'UnitPrice':'Harga Satuan (£)','count':'Frekuensi'},
                           color_discrete_sequence=[COLOR_SALES])
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### 📦 Distribusi Kuantitas Order")
        st.caption("Seberapa banyak produk dipesan dalam satu transaksi.")
        fig = px.histogram(sales_df[(sales_df['Quantity']>0)&(sales_df['Quantity']<200)],
                           x='Quantity', nbins=60,
                           labels={'Quantity':'Kuantitas per Order','count':'Frekuensi'},
                           color_discrete_sequence=[COLOR_GREEN])
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("#### 👥 Top 20 Pelanggan Terbesar")
    st.caption("Pelanggan dengan total pengeluaran tertinggi. Warna menunjukkan jumlah transaksi.")

    top_cust = sales_df.groupby('CustomerID').agg(
        Total_Spent=('TotalPrice','sum'),
        Jumlah_Transaksi=('TotalPrice','count'),
        Negara=('Country','first')
    ).round(2).sort_values('Total_Spent', ascending=False).head(20).reset_index()

    fig = px.bar(top_cust, x='CustomerID', y='Total_Spent',
                 color='Jumlah_Transaksi', hover_data=['Negara'],
                 labels={'Total_Spent':'Total Belanja (£)','CustomerID':'ID Pelanggan'},
                 color_continuous_scale=SCALE_PURPLE)
    fig.update_layout(xaxis_tickangle=-45)
    apply_theme(fig, 420)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("**📋 Tabel Detail Pelanggan:**")
    top_cust.columns = ['ID Pelanggan','Total Belanja (£)','Jumlah Transaksi','Negara']
    st.dataframe(top_cust.style.format({'Total Belanja (£)': '£{:,.2f}'}),
                 use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════
# PAGE 3: ANALISIS RETUR
# ═══════════════════════════════════════════════════════════
elif "Retur" in page:

    st.markdown("""
    <div class="hero-banner">
        <div class="section-pill">Returns Analysis</div>
        <div class="hero-title">🔄 Analisis Retur & Pembatalan</div>
        <div class="hero-sub">Produk yang paling sering dikembalikan dan pola retur pelanggan</div>
    </div>
    """, unsafe_allow_html=True)

    if return_df is None or len(return_df) == 0:
        st.info("Tidak ada data retur yang tersedia.")
    else:
        ret_rate = (len(return_df)/(len(sales_df)+len(return_df))*100)

        c1,c2,c3,c4 = st.columns(4)
        with c1: st.metric("🔄 Total Retur", f"{len(return_df):,}")
        with c2: st.metric("📊 Return Rate", f"{ret_rate:.2f}%")
        with c3: st.metric("💸 Total Refund", f"£{abs(return_df['TotalPrice'].sum()):,.0f}")
        with c4: st.metric("📉 Rata-rata Refund", f"£{abs(return_df['TotalPrice'].mean()):.2f}")

        st.markdown("""
        <div class="info-card" style="margin-top:16px;">
            <div class="info-card-title">💡 Apa itu Retur?</div>
            <div class="info-card-body">
                Retur adalah transaksi di mana pelanggan mengembalikan barang. Dalam dataset ini, retur ditandai dengan
                <span class="tag-red" style="padding:1px 8px;border-radius:4px;font-size:0.8rem;">InvoiceNo berawalan "C"</span> atau
                <span class="tag-red" style="padding:1px 8px;border-radius:4px;font-size:0.8rem;">Quantity bernilai negatif</span>.
                Data retur dipisahkan dari penjualan agar analisis revenue tidak terdistorsi.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("#### 🏆 Produk Paling Sering Diretur")
            st.caption("Produk dengan total kuantitas retur terbanyak.")
            top_ret = return_df.groupby('Description')['Quantity'].sum().abs().nlargest(15).sort_values()
            fig = px.bar(x=top_ret.values, y=top_ret.index, orientation='h',
                         labels={'x':'Kuantitas Retur','y':'Produk'},
                         color=top_ret.values, color_continuous_scale=SCALE_RED)
            fig.update_coloraxes(showscale=False)
            apply_theme(fig, 480)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown("#### 🌍 Negara dengan Retur Terbanyak")
            st.caption("Negara yang paling sering melakukan retur.")
            ret_country = return_df['Country'].value_counts().head(15).sort_values()
            fig = px.bar(x=ret_country.values, y=ret_country.index, orientation='h',
                         labels={'x':'Jumlah Retur','y':'Negara'},
                         color_discrete_sequence=[COLOR_RETURN])
            apply_theme(fig, 480)
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")
        st.markdown("#### 📋 Pelanggan dengan Retur Terbanyak")
        top_ret_cust = return_df.groupby('CustomerID').agg(
            Total_Refund=('TotalPrice','sum'),
            Jumlah_Retur=('TotalPrice','count'),
            Negara=('Country','first')
        ).round(2).sort_values('Jumlah_Retur', ascending=False).head(15).reset_index()
        top_ret_cust.columns = ['ID Pelanggan','Total Refund (£)','Jumlah Retur','Negara']
        st.dataframe(top_ret_cust.style.format({'Total Refund (£)':'£{:,.2f}'}),
                     use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════
# PAGE 4: DISTRIBUSI NEGARA
# ═══════════════════════════════════════════════════════════
elif "Negara" in page:

    st.markdown("""
    <div class="hero-banner">
        <div class="section-pill">Geographic Analysis</div>
        <div class="hero-title">🌍 Distribusi per Negara</div>
        <div class="hero-sub">Revenue, jumlah pelanggan, dan rata-rata transaksi berdasarkan negara asal pembeli</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 💰 20 Negara dengan Revenue Tertinggi")
    st.caption("Negara Inggris mendominasi karena toko ini berbasis di UK.")
    rev_country = sales_df.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False).head(20)
    fig = px.bar(x=rev_country.values, y=rev_country.index, orientation='h',
                 labels={'x':'Total Revenue (£)','y':'Negara'},
                 color=rev_country.values, color_continuous_scale=SCALE_GREEN)
    fig.update_coloraxes(showscale=False)
    apply_theme(fig, 500)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("#### 👥 Pelanggan Unik per Negara")
        st.caption("Jumlah pelanggan berbeda yang pernah bertransaksi.")
        cust_country = sales_df.groupby('Country')['CustomerID'].nunique().sort_values(ascending=False).head(15)
        fig = px.bar(x=cust_country.values, y=cust_country.index, orientation='h',
                     labels={'x':'Pelanggan Unik','y':'Negara'},
                     color_discrete_sequence=[COLOR_CYAN])
        apply_theme(fig, 440)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### 📦 Jumlah Transaksi per Negara")
        st.caption("Total order yang masuk dari setiap negara.")
        tx_country = sales_df['Country'].value_counts().head(15)
        fig = px.bar(x=tx_country.values, y=tx_country.index, orientation='h',
                     labels={'x':'Jumlah Transaksi','y':'Negara'},
                     color_discrete_sequence=[COLOR_SALES])
        apply_theme(fig, 440)
        st.plotly_chart(fig, use_container_width=True)

    with col3:
        st.markdown("#### 💳 Rata-rata Transaksi per Negara")
        st.caption("Berapa rata-rata nilai setiap transaksi dari negara tersebut.")
        avg_country = sales_df.groupby('Country')['TotalPrice'].mean().sort_values(ascending=False).head(15)
        fig = px.bar(x=avg_country.values, y=avg_country.index, orientation='h',
                     labels={'x':'Rata-rata Transaksi (£)','y':'Negara'},
                     color_discrete_sequence=['#8b5cf6'])
        apply_theme(fig, 440)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("#### 📋 Tabel Ringkasan per Negara (Top 20)")
    country_stats = sales_df.groupby('Country').agg(
        Total_Revenue=('TotalPrice','sum'),
        Rata_Rata_Transaksi=('TotalPrice','mean'),
        Jumlah_Transaksi=('TotalPrice','count'),
        Pelanggan_Unik=('CustomerID','nunique')
    ).round(2).sort_values('Total_Revenue', ascending=False).head(20).reset_index()
    country_stats.columns = ['Negara','Total Revenue (£)','Rata-rata Transaksi (£)','Jumlah Transaksi','Pelanggan Unik']
    st.dataframe(country_stats.style.format({
        'Total Revenue (£)':'£{:,.2f}',
        'Rata-rata Transaksi (£)':'£{:,.2f}'
    }), use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════
# PAGE 5: TREN WAKTU
# ═══════════════════════════════════════════════════════════
elif "Tren" in page:

    st.markdown("""
    <div class="hero-banner">
        <div class="section-pill">Time Series</div>
        <div class="hero-title">📅 Tren Penjualan dari Waktu ke Waktu</div>
        <div class="hero-sub">Lihat kapan penjualan ramai, kapan sepi, dan hari apa yang paling produktif</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 📈 Revenue Harian")
    st.caption("Grafik ini menunjukkan total pendapatan setiap hari. Lonjakan tajam biasanya tanda hari besar / musim belanja.")

    daily = sales_df.groupby(sales_df['InvoiceDate'].dt.date)['TotalPrice'].agg(['sum','count']).reset_index()
    daily.columns = ['Tanggal','Revenue','Transaksi']

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=daily['Tanggal'], y=daily['Revenue'],
        mode='lines', name='Revenue',
        line=dict(color=COLOR_SALES, width=2),
        fill='tozeroy',
        fillcolor='rgba(99,102,241,0.1)'
    ))
    fig.update_layout(xaxis_title="Tanggal", yaxis_title="Revenue (£)",
                      yaxis_tickprefix='£', hovermode='x unified')
    apply_theme(fig, 380)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 📊 Revenue per Bulan")
        st.caption("Pendapatan total setiap bulan. Desember 2011 biasanya paling tinggi karena musim natal.")
        monthly = sales_df.groupby(sales_df['InvoiceDate'].dt.to_period('M'))['TotalPrice'].sum().reset_index()
        monthly['InvoiceDate'] = monthly['InvoiceDate'].astype(str)
        fig = px.bar(monthly, x='InvoiceDate', y='TotalPrice',
                     labels={'InvoiceDate':'Bulan','TotalPrice':'Revenue (£)'},
                     color='TotalPrice', color_continuous_scale=SCALE_PURPLE)
        fig.update_layout(xaxis_tickangle=-40, yaxis_tickprefix='£')
        fig.update_coloraxes(showscale=False)
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### 🔢 Jumlah Transaksi per Bulan")
        st.caption("Berapa kali transaksi terjadi setiap bulannya.")
        monthly_cnt = sales_df.groupby(sales_df['InvoiceDate'].dt.to_period('M'))['TotalPrice'].count().reset_index()
        monthly_cnt['InvoiceDate'] = monthly_cnt['InvoiceDate'].astype(str)
        fig = px.bar(monthly_cnt, x='InvoiceDate', y='TotalPrice',
                     labels={'InvoiceDate':'Bulan','TotalPrice':'Jumlah Transaksi'},
                     color_discrete_sequence=[COLOR_GREEN])
        fig.update_layout(xaxis_tickangle=-40)
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("#### 📅 Pola Transaksi per Hari dalam Seminggu")
    st.caption("Hari apa yang paling banyak transaksi terjadi? (1=Senin, 7=Minggu)")

    dow_map = {1:'Senin',2:'Selasa',3:'Rabu',4:'Kamis',5:'Jumat',6:'Sabtu',7:'Minggu'}
    dow = sales_df.groupby('DayOfWeek').agg(
        Revenue=('TotalPrice','sum'),
        Transaksi=('TotalPrice','count')
    ).reset_index()
    dow['Hari'] = dow['DayOfWeek'].map(dow_map)
    dow = dow.sort_values('DayOfWeek')

    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(dow, x='Hari', y='Revenue',
                     labels={'Revenue':'Total Revenue (£)','Hari':'Hari'},
                     color='Revenue', color_continuous_scale=SCALE_PURPLE)
        fig.update_layout(yaxis_tickprefix='£', title="Revenue per Hari")
        fig.update_coloraxes(showscale=False)
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.line(dow, x='Hari', y='Transaksi', markers=True,
                      labels={'Transaksi':'Jumlah Transaksi','Hari':'Hari'},
                      color_discrete_sequence=[COLOR_YELLOW])
        fig.update_traces(line=dict(width=3), marker=dict(size=10))
        fig.update_layout(title="Jumlah Transaksi per Hari")
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)


# ═══════════════════════════════════════════════════════════
# PAGE 6: KUALITAS DATA
# ═══════════════════════════════════════════════════════════
elif "Kualitas" in page:

    st.markdown("""
    <div class="hero-banner">
        <div class="section-pill">Data Quality</div>
        <div class="hero-title">✅ Laporan Kualitas Data</div>
        <div class="hero-sub">Bukti bahwa data sudah bersih dan siap untuk analisis</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-card">
        <div class="info-card-title">💡 Mengapa Kualitas Data Penting?</div>
        <div class="info-card-body">
            Data mentah dari dunia nyata hampir selalu "kotor" — ada nilai kosong, duplikat, atau angka tidak masuk akal.
            Jika langsung dianalisis tanpa dibersihkan, hasilnya bisa menyesatkan. Halaman ini membuktikan bahwa
            data sudah melewati proses cleaning yang benar menggunakan Apache PySpark.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Quality checks
    null_inv   = sales_df['InvoiceNo'].isna().sum()
    null_price = sales_df['UnitPrice'].isna().sum()
    inv_price  = (sales_df['UnitPrice'] <= 0).sum()
    dupes      = len(sales_df) - len(sales_df.drop_duplicates())

    c1,c2,c3,c4 = st.columns(4)
    with c1: st.metric("Null InvoiceNo", str(null_inv), "✅ Bersih" if null_inv==0 else "⚠️ Ada masalah")
    with c2: st.metric("Null UnitPrice", str(null_price), "✅ Bersih" if null_price==0 else "⚠️ Ada masalah")
    with c3: st.metric("Harga Tidak Valid (≤0)", str(inv_price), "✅ Bersih" if inv_price==0 else "⚠️ Ada masalah")
    with c4: st.metric("Baris Duplikat", str(dupes), "✅ Bersih" if dupes==0 else "⚠️ Ada masalah")

    st.markdown("---")
    st.markdown("#### 📊 Kelengkapan Data per Kolom")
    st.caption("Bar hijau = data lengkap 100%. Semakin pendek, semakin banyak nilai yang hilang.")

    completeness = pd.DataFrame({
        'Kolom': sales_df.columns,
        'Terisi (%)': [(sales_df[c].notna().sum() / len(sales_df) * 100) for c in sales_df.columns],
        'Jumlah Terisi': [sales_df[c].notna().sum() for c in sales_df.columns],
        'Jumlah Kosong': [sales_df[c].isna().sum() for c in sales_df.columns],
    })

    fig = px.bar(completeness, x='Kolom', y='Terisi (%)',
                 color='Terisi (%)', color_continuous_scale=[[0,'#ef4444'],[0.9,'#f59e0b'],[1,'#10b981']],
                 labels={'Terisi (%)':'Kelengkapan (%)','Kolom':'Nama Kolom'})
    fig.add_hline(y=100, line_dash="dot", line_color="#ffffff", opacity=0.3,
                  annotation_text="100% lengkap", annotation_position="top right")
    fig.update_layout(yaxis_range=[0,105])
    apply_theme(fig, 380)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("**📋 Detail per Kolom:**")
    st.dataframe(completeness.style.format({
        'Terisi (%)':'{:.2f}%',
        'Jumlah Terisi':'{:,}',
        'Jumlah Kosong':'{:,}'
    }), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("""
    <div class="info-card">
        <div class="info-card-title">✅ Ringkasan Hasil Cleaning</div>
        <div class="info-card-body">
            <span class="tag tag-green">✓ Tidak ada null di kolom kritis</span>
            <span class="tag tag-green">✓ Semua harga bernilai positif</span>
            <span class="tag tag-green">✓ Tidak ada baris duplikat</span>
            <span class="tag tag-green">✓ Tanggal sudah format Timestamp</span>
            <span class="tag tag-green">✓ Data retur sudah dipisahkan</span>
            <span class="tag tag-green">✓ Kolom analitik sudah ditambahkan</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Footer ───────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center;padding:16px 0;font-size:0.75rem;color:#4040608;">
    <span style="color:#6060a0;">🛒 BIDAT E-Commerce Analytics</span>
    &nbsp;·&nbsp;
    <span style="color:#6060a0;">Apache PySpark + MySQL + MongoDB</span>
    &nbsp;·&nbsp;
    <span style="color:#6060a0;">Institut Teknologi Del</span>
</div>
""", unsafe_allow_html=True)