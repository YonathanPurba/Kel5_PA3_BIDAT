# ============================================================
# E-Commerce Big Data Dashboard — Fixed & Enhanced
# Jalankan: streamlit run streamlit_dashboard.py
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import warnings
warnings.filterwarnings('ignore')

st.set_page_config(
    page_title="BIDAT — E-Commerce Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap');

html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }

.stApp { background: #f5f6fa; color: #1a1a2e; }

[data-testid="stSidebar"] {
    background: linear-gradient(160deg, #ff6b35 0%, #f7931e 40%, #ffcd3c 100%);
    border-right: none;
    box-shadow: 4px 0 24px rgba(255,107,53,0.25);
}
[data-testid="stSidebar"] * { color: #fff !important; }
[data-testid="stSidebar"] .stRadio [data-testid="stWidgetLabel"] { display: none !important; }
[data-testid="stSidebar"] .stRadio > div { gap: 6px !important; flex-direction: column !important; }
[data-testid="stSidebar"] .stRadio input[type="radio"] { display: none !important; }
[data-testid="stSidebar"] .stRadio label {
    background: rgba(255,255,255,0.15) !important;
    border: 1.5px solid rgba(255,255,255,0.25) !important;
    border-radius: 14px !important;
    padding: 11px 18px !important;
    color: #fff !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    display: flex !important;
    align-items: center !important;
    width: 100% !important;
    margin: 0 !important;
}
[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(255,255,255,0.30) !important;
    border-color: rgba(255,255,255,0.5) !important;
    transform: translateX(5px) !important;
    box-shadow: 0 4px 12px rgba(0,0,0,0.10) !important;
}
[data-testid="stSidebar"] .stRadio label > div:first-child { display: none !important; }
[data-testid="stSidebar"] .stRadio label > div { margin-left: 0 !important; }

header[data-testid="stHeader"] { background: transparent; }
#MainMenu, footer { visibility: hidden; }

[data-testid="metric-container"] {
    background: #ffffff;
    border: none;
    border-radius: 20px;
    padding: 24px 20px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.07);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
    border-left: 5px solid #ff6b35;
}
[data-testid="metric-container"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 32px rgba(255,107,53,0.18);
}
[data-testid="metric-container"] label {
    color: #888 !important;
    font-size: 0.72rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.10em !important;
    text-transform: uppercase !important;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #1a1a2e !important;
    font-size: 1.9rem !important;
    font-weight: 800 !important;
    font-family: 'Space Mono', monospace !important;
}
[data-testid="stMetricDelta"] { color: #16a34a !important; font-weight: 600 !important; }

[data-testid="stDataFrame"] {
    border: none; border-radius: 16px; overflow: hidden;
    box-shadow: 0 2px 16px rgba(0,0,0,0.07);
}

hr { border-color: #e8e8f0 !important; }
.stAlert { border-radius: 16px !important; border: none !important; }

.section-pill {
    display: inline-block;
    background: linear-gradient(90deg, #ff6b35, #f7931e);
    color: white; padding: 4px 18px; border-radius: 999px;
    font-size: 0.68rem; font-weight: 700; letter-spacing: 0.14em;
    text-transform: uppercase; margin-bottom: 8px;
    box-shadow: 0 2px 8px rgba(255,107,53,0.3);
}

.hero-banner {
    background: linear-gradient(135deg, #ff6b35 0%, #f7931e 45%, #ffcd3c 100%);
    border-radius: 24px; padding: 40px 44px; margin-bottom: 28px;
    position: relative; overflow: hidden;
    box-shadow: 0 8px 40px rgba(255,107,53,0.30);
}
.hero-banner::before {
    content: ''; position: absolute; top: -80px; right: -80px;
    width: 280px; height: 280px; background: rgba(255,255,255,0.12); border-radius: 50%;
}
.hero-banner::after {
    content: ''; position: absolute; bottom: -60px; left: 30%;
    width: 200px; height: 200px; background: rgba(255,255,255,0.08); border-radius: 50%;
}
.hero-title {
    font-size: 2.4rem; font-weight: 800; color: #ffffff;
    margin: 0 0 8px 0; line-height: 1.2; text-shadow: 0 2px 12px rgba(0,0,0,0.15);
}
.hero-sub { font-size: 0.95rem; color: rgba(255,255,255,0.88); margin: 0; font-weight: 500; }

.info-card {
    background: #ffffff; border: none; border-radius: 18px;
    padding: 22px 26px; margin-bottom: 16px;
    box-shadow: 0 2px 16px rgba(0,0,0,0.06); border-left: 4px solid #ff6b35;
}
.info-card-title {
    font-size: 0.7rem; font-weight: 700; color: #ff6b35;
    text-transform: uppercase; letter-spacing: 0.12em; margin-bottom: 10px;
}
.info-card-body { font-size: 0.88rem; color: #555; line-height: 1.75; }

.step-badge {
    background: linear-gradient(135deg, #ff6b35, #f7931e);
    color: white; border-radius: 50%; width: 32px; height: 32px;
    display: inline-flex; align-items: center; justify-content: center;
    font-size: 0.85rem; font-weight: 800; margin-right: 12px; flex-shrink: 0;
    box-shadow: 0 2px 8px rgba(255,107,53,0.35);
}

.tag {
    display: inline-block; background: rgba(255,107,53,0.10); color: #ff6b35;
    border: 1px solid rgba(255,107,53,0.25); border-radius: 8px;
    padding: 3px 12px; font-size: 0.75rem; font-weight: 600; margin: 3px;
}
.tag-green { background: rgba(22,163,74,0.10); color: #16a34a; border-color: rgba(22,163,74,0.25); }
.tag-red   { background: rgba(220,38,38,0.10); color: #dc2626; border-color: rgba(220,38,38,0.25); }
</style>
""", unsafe_allow_html=True)

# ── Plotly theme ──────────────────────────────────────────────
LAYOUT_BASE = dict(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(245,246,250,0.7)',
    font=dict(family='Poppins, sans-serif', color='#444', size=12),
    xaxis=dict(gridcolor='#e8e8f0', linecolor='#e8e8f0', tickcolor='#e8e8f0'),
    yaxis=dict(gridcolor='#e8e8f0', linecolor='#e8e8f0', tickcolor='#e8e8f0'),
    colorway=['#ff6b35','#f7931e','#ffcd3c','#16a34a','#06b6d4','#8b5cf6','#ec4899'],
    margin=dict(l=16, r=16, t=10, b=16),   # ← t=10, bukan 52, supaya tidak ada ruang untuk "undefined"
    title=dict(text='', font=dict(size=14, color='#1a1a2e', family='Poppins'), x=0.01),
    legend=dict(bgcolor='rgba(255,255,255,0.85)', bordercolor='#e8e8f0'),
    hoverlabel=dict(bgcolor='#1a1a2e', bordercolor='#ff6b35', font_color='#ffffff'),
)

C_ORANGE = '#ff6b35'
C_GREEN  = '#16c47f'
C_RED    = '#e11d48'
C_YELLOW = '#ffb200'
C_CYAN   = '#00b8d9'
C_PURPLE = '#8b5cf6'

SCALE_ORANGE = [[0,'#ffd6c7'],[0.4,'#ff8a66'],[0.7,'#ff6b35'],[1,'#d9480f']]
SCALE_GREEN  = [[0,'#d1fae5'],[0.4,'#4ade80'],[0.7,'#16c47f'],[1,'#15803d']]
SCALE_RED    = [[0,'#ffe4e6'],[0.4,'#fb7185'],[0.7,'#e11d48'],[1,'#9f1239']]
SCALE_YELLOW = [[0,'#fff7cc'],[0.4,'#ffd43b'],[0.7,'#ffb200'],[1,'#d97706']]

def apply_theme(fig, height=420):
    fig.update_layout(**LAYOUT_BASE, height=height)
    # Paksa title kosong agar "undefined" tidak muncul
    fig.update_layout(title_text='')
    return fig

apply_theme_bar  = apply_theme
apply_theme_line = apply_theme

# ── Load Data ─────────────────────────────────────────────────
@st.cache_data
def load_data():
    try:
        df = pd.read_csv(os.path.join("output", "sales_cleaned.csv"))
        df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
        return df
    except Exception:
        return None

@st.cache_data
def load_returns():
    try:
        df = pd.read_csv(os.path.join("output", "returns_cleaned.csv"))
        df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
        return df
    except Exception:
        return None

sales_df  = load_data()
return_df = load_returns()

if sales_df is None:
    st.markdown("""
    <div style="background:white;border:2px dashed #ffb347;border-radius:20px;
                padding:3rem;text-align:center;max-width:600px;margin:4rem auto;
                box-shadow:0 8px 40px rgba(0,0,0,0.08);">
        <div style="font-size:3.5rem;margin-bottom:1rem;">🛒</div>
        <div style="font-size:1.4rem;font-weight:800;color:#ff6b35;margin-bottom:0.5rem;">Data Belum Tersedia</div>
        <div style="font-size:0.9rem;color:#777;line-height:1.8;">
            Jalankan <code style="background:#fff0eb;color:#ff6b35;padding:2px 8px;border-radius:6px;">bidat.ipynb</code>
            sampai Cell 12 selesai, lalu jalankan ulang dashboard ini.
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.stop()

total_ret   = len(return_df) if return_df is not None else 0
total_all   = len(sales_df) + total_ret
total_rev   = sales_df['TotalPrice'].sum() if 'TotalPrice' in sales_df.columns else 0
ret_rate    = (total_ret / total_all * 100) if total_all > 0 else 0
n_countries = sales_df['Country'].nunique()
n_customers = sales_df['CustomerID'].nunique()

# ── Sidebar ───────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:28px 0 20px;">
        <div style="display:inline-flex;align-items:center;justify-content:center;
                    width:68px;height:68px;border-radius:20px;
                    background:rgba(255,255,255,0.25);
                    box-shadow:0 4px 20px rgba(0,0,0,0.15);
                    font-size:2rem;margin-bottom:14px;">🛒</div>
        <div style="font-size:1.15rem;font-weight:800;color:#fff;line-height:1.3;">BIDAT Analytics</div>
        <div style="display:inline-block;margin-top:6px;font-size:0.68rem;
                    color:rgba(255,255,255,0.8);font-weight:500;
                    background:rgba(255,255,255,0.18);padding:3px 12px;border-radius:999px;">
            E-Commerce Big Data
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="font-size:0.65rem;font-weight:700;color:rgba(255,255,255,0.55);
                text-transform:uppercase;letter-spacing:0.14em;
                margin-bottom:10px;padding-left:2px;">Navigasi</div>
    """, unsafe_allow_html=True)

    page = st.radio("", [
        "🏠  Ringkasan Utama",
        "📊  Analisis Penjualan",
        "🔄  Analisis Retur",
        "🌍  Distribusi Negara",
        "📅  Tren Waktu",
        "✅  Kualitas Data",
    ], label_visibility="collapsed")

    st.markdown("<div style='margin-top:20px;'></div>", unsafe_allow_html=True)
    st.markdown(f"""
    <div style="background:rgba(255,255,255,0.15);border-radius:16px;
                padding:16px 18px;border:1px solid rgba(255,255,255,0.2);margin-bottom:14px;">
        <div style="font-size:0.65rem;font-weight:700;color:rgba(255,255,255,0.55);
                    text-transform:uppercase;letter-spacing:0.12em;margin-bottom:14px;">
            📊 Statistik Dataset
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;
                    padding:7px 0;border-bottom:1px solid rgba(255,255,255,0.12);">
            <span style="font-size:0.78rem;color:rgba(255,255,255,0.85);">📦 Data Penjualan</span>
            <span style="font-size:0.85rem;font-weight:800;color:#fff;font-family:'Space Mono',monospace;">{len(sales_df):,}</span>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;
                    padding:7px 0;border-bottom:1px solid rgba(255,255,255,0.12);">
            <span style="font-size:0.78rem;color:rgba(255,255,255,0.85);">🔄 Data Retur</span>
            <span style="font-size:0.85rem;font-weight:800;color:#fff;font-family:'Space Mono',monospace;">{total_ret:,}</span>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;
                    padding:7px 0;border-bottom:1px solid rgba(255,255,255,0.12);">
            <span style="font-size:0.78rem;color:rgba(255,255,255,0.85);">📊 Return Rate</span>
            <span style="font-size:0.85rem;font-weight:800;color:#fff;font-family:'Space Mono',monospace;">{ret_rate:.1f}%</span>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;
                    padding:7px 0;border-bottom:1px solid rgba(255,255,255,0.12);">
            <span style="font-size:0.78rem;color:rgba(255,255,255,0.85);">💰 Total Revenue</span>
            <span style="font-size:0.85rem;font-weight:800;color:#fff;font-family:'Space Mono',monospace;">£{total_rev/1e6:.2f}M</span>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;
                    padding:7px 0;border-bottom:1px solid rgba(255,255,255,0.12);">
            <span style="font-size:0.78rem;color:rgba(255,255,255,0.85);">🌐 Negara</span>
            <span style="font-size:0.85rem;font-weight:800;color:#fff;font-family:'Space Mono',monospace;">{n_countries}</span>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;padding:7px 0;">
            <span style="font-size:0.78rem;color:rgba(255,255,255,0.85);">👥 Pelanggan</span>
            <span style="font-size:0.85rem;font-weight:800;color:#fff;font-family:'Space Mono',monospace;">{n_customers:,}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background:rgba(255,255,255,0.10);border-radius:14px;
                padding:14px 18px;border:1px solid rgba(255,255,255,0.15);">
        <div style="font-size:0.65rem;font-weight:700;color:rgba(255,255,255,0.55);
                    text-transform:uppercase;letter-spacing:0.12em;margin-bottom:10px;">
            ⚙️ Tech Stack
        </div>
        <div style="font-size:0.76rem;color:rgba(255,255,255,0.85);line-height:2.1;">
            🔧 <b>Apache PySpark 3.5.1</b><br>
            🗄️ <b>MySQL + MongoDB</b><br>
            📁 <b>Kaggle Dataset</b><br>
            📊 <b>Streamlit + Plotly</b>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# PAGE 1 — RINGKASAN UTAMA
# ═══════════════════════════════════════════════════════════════
if "Ringkasan" in page:

    st.markdown(f"""
    <div class="hero-banner">
        <div class="section-pill">Dashboard Utama</div>
        <div class="hero-title">📊 E-Commerce Analytics</div>
        <div class="hero-sub">
            Pemrosesan data dengan Apache PySpark &nbsp;·&nbsp;
            {len(sales_df):,} transaksi &nbsp;·&nbsp; {n_countries} negara
        </div>
    </div>
    """, unsafe_allow_html=True)

    c1,c2,c3,c4,c5 = st.columns(5)
    with c1: st.metric("💰 Total Revenue",  f"£{total_rev:,.0f}",  "dari semua transaksi")
    with c2: st.metric("📦 Data Penjualan", f"{len(sales_df):,}",  "baris setelah cleaning")
    with c3: st.metric("🔄 Data Retur",     f"{total_ret:,}",      "transaksi dikembalikan")
    with c4: st.metric("📊 Return Rate",    f"{ret_rate:.2f}%",    "persentase retur")
    with c5: st.metric("🌍 Negara",         f"{n_countries}",      "negara pembeli")

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-pill">Distribusi</div>', unsafe_allow_html=True)
        st.markdown("#### 🥧 Sales vs Retur")
        st.caption("Perbandingan jumlah transaksi normal dengan transaksi retur/pembatalan.")
        fig = go.Figure(data=[go.Pie(
            labels=["Penjualan Normal", "Retur / Batal"],
            values=[len(sales_df), total_ret],
            marker=dict(colors=[C_ORANGE, C_RED], line=dict(color='#ffffff', width=3)),
            textposition='inside', textinfo='label+percent', hole=0.50,
            textfont=dict(size=13, color='white', family='Poppins')
        )])
        fig.add_annotation(
            text=f"<b>{total_all:,}</b><br><span style='font-size:11px;color:#888'>Total</span>",
            x=0.5, y=0.5, showarrow=False,
            font=dict(size=15, color='#1a1a2e', family='Poppins')
        )
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown('<div class="section-pill">Revenue Bulanan</div>', unsafe_allow_html=True)
        st.markdown("#### 📈 Pendapatan per Bulan")
        st.caption("Tren total pendapatan setiap bulan selama periode data.")
        monthly = sales_df.groupby(
            sales_df['InvoiceDate'].dt.to_period('M')
        )['TotalPrice'].sum().reset_index()
        monthly['Bulan'] = monthly['InvoiceDate'].astype(str)
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=monthly['Bulan'], y=monthly['TotalPrice'],
            marker=dict(
                color=monthly['TotalPrice'],
                colorscale=[[0,'#ffcd3c'],[0.5,'#f7931e'],[1,'#ff6b35']],
                line=dict(color='white', width=1)
            ), name='Revenue'
        ))
        fig.update_layout(xaxis_tickangle=-40, yaxis_tickprefix='£',
                          xaxis_title="Bulan", yaxis_title="Revenue (£)")
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown('<div class="section-pill">Proses Cleaning</div>', unsafe_allow_html=True)
    st.markdown("#### 🧹 Langkah-langkah Data Cleaning")
    st.caption("Data mentah dari Kaggle harus dibersihkan dulu sebelum bisa dianalisis.")

    for num, title, desc in [
        ("1","Hapus Baris Kritis yang Kosong",
         "Baris tanpa InvoiceNo, Quantity, atau UnitPrice langsung dihapus karena tidak berguna untuk analisis apapun."),
        ("2","Isi Nilai yang Hilang",
         "Description kosong → 'Unknown Product'. CustomerID kosong → 'GUEST'. Transaksi tetap disimpan karena revenue-nya valid."),
        ("3","Pisahkan Data Retur",
         "InvoiceNo berawalan 'C' atau Quantity negatif = retur. Dipisahkan ke file tersendiri agar tidak campur dengan data penjualan."),
        ("4","Hapus Duplikat & Harga Tidak Valid",
         "Baris yang 100% sama dihapus. Harga ≤ 0 juga dihapus karena tidak masuk akal secara bisnis."),
        ("5","Tambah Kolom Analitik",
         "Ditambahkan: TotalPrice (Qty × Harga), Year, Month, DayOfWeek, YearMonth — untuk analisis tren waktu."),
    ]:
        st.markdown(f"""
        <div class="info-card">
            <div style="display:flex;align-items:flex-start;gap:14px;">
                <div class="step-badge">{num}</div>
                <div>
                    <div style="font-weight:700;color:#1a1a2e;margin-bottom:6px;font-size:0.95rem;">{title}</div>
                    <div class="info-card-body">{desc}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
# PAGE 2 — ANALISIS PENJUALAN
# ═══════════════════════════════════════════════════════════════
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
                     color=top_prod.values, color_continuous_scale=SCALE_ORANGE)
        fig.update_coloraxes(showscale=False)
        apply_theme(fig, 480)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### 🌍 15 Negara Paling Aktif")
        st.caption("Negara dengan jumlah transaksi terbanyak.")
        top_countries = sales_df['Country'].value_counts().head(15).sort_values()
        fig = px.bar(x=top_countries.values, y=top_countries.index, orientation='h',
                     labels={'x':'Jumlah Transaksi','y':'Negara'},
                     color=top_countries.values, color_continuous_scale=SCALE_YELLOW)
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
                           color_discrete_sequence=[C_ORANGE])
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### 📦 Distribusi Kuantitas Order")
        st.caption("Berapa banyak produk dipesan dalam satu transaksi.")
        fig = px.histogram(sales_df[(sales_df['Quantity']>0)&(sales_df['Quantity']<200)],
                           x='Quantity', nbins=60,
                           labels={'Quantity':'Kuantitas per Order','count':'Frekuensi'},
                           color_discrete_sequence=[C_GREEN])
        apply_theme(fig, 380)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("#### 👥 Top 20 Pelanggan Terbesar")
    st.caption("Pelanggan dengan total pengeluaran tertinggi.")
    top_cust = sales_df.groupby('CustomerID').agg(
        Total_Spent=('TotalPrice','sum'),
        Jumlah_Transaksi=('TotalPrice','count'),
        Negara=('Country','first')
    ).round(2).sort_values('Total_Spent', ascending=False).head(20).reset_index()
    fig = px.bar(top_cust, x='CustomerID', y='Total_Spent',
                 color='Total_Spent', hover_data=['Negara'],
                 labels={'Total_Spent':'Total Belanja (£)','CustomerID':'ID Pelanggan'},
                 color_continuous_scale=SCALE_ORANGE)
    fig.update_layout(xaxis_tickangle=-45)
    fig.update_coloraxes(showscale=False)
    apply_theme(fig, 420)
    st.plotly_chart(fig, use_container_width=True)
    top_cust.columns = ['ID Pelanggan','Total Belanja (£)','Jumlah Transaksi','Negara']
    st.dataframe(top_cust.style.format({'Total Belanja (£)':'£{:,.2f}'}),
                 use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════════
# PAGE 3 — ANALISIS RETUR
# ═══════════════════════════════════════════════════════════════
elif "Retur" in page:

    st.markdown("""
    <div class="hero-banner">
        <div class="section-pill">Returns Analysis</div>
        <div class="hero-title">🔄 Analisis Retur & Pembatalan</div>
        <div class="hero-sub">Produk paling sering dikembalikan, distribusi refund, dan pola retur pelanggan</div>
    </div>
    """, unsafe_allow_html=True)

    if return_df is None or len(return_df) == 0:
        st.info("Data retur tidak tersedia. Pastikan notebook sudah dijalankan sampai Cell 12.")
    else:
        ret_rate_page = len(return_df)/(len(sales_df)+len(return_df))*100
        total_refund  = abs(return_df['TotalPrice'].sum())
        avg_refund    = abs(return_df['TotalPrice'].mean())

        c1,c2,c3,c4 = st.columns(4)
        with c1: st.metric("🔄 Total Retur",      f"{len(return_df):,}")
        with c2: st.metric("📊 Return Rate",      f"{ret_rate_page:.2f}%")
        with c3: st.metric("💸 Total Refund",     f"£{total_refund:,.0f}")
        with c4: st.metric("📉 Rata-rata Refund", f"£{avg_refund:.2f}")

        st.markdown("""
        <div class="info-card" style="margin-top:16px;">
            <div class="info-card-title">💡 Apa itu Retur?</div>
            <div class="info-card-body">
                Retur = pelanggan mengembalikan barang. Dalam dataset ini ditandai dengan
                <span class="tag-red">InvoiceNo berawalan "C"</span> atau
                <span class="tag-red">Quantity bernilai negatif</span>.
                Data retur dipisahkan agar analisis revenue tidak terdistorsi.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### 🏆 Produk Paling Sering Diretur")
            st.caption("Produk dengan jumlah retur tertinggi.")
            top_ret = return_df.groupby('Description')['Quantity'].sum().abs().nlargest(15).sort_values()
            fig = px.bar(x=top_ret.values, y=top_ret.index, orientation='h',
                         labels={'x':'Jumlah Retur','y':'Produk'},
                         color=top_ret.values, color_continuous_scale=SCALE_RED)
            fig.update_coloraxes(showscale=False)
            apply_theme(fig, 480)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown("#### 🌍 Negara dengan Retur Terbanyak")
            st.caption("Negara dengan jumlah transaksi retur tertinggi.")
            ret_country = return_df['Country'].value_counts().head(15).sort_values()
            fig = px.bar(x=ret_country.values, y=ret_country.index, orientation='h',
                         labels={'x':'Jumlah Retur','y':'Negara'},
                         color=ret_country.values, color_continuous_scale=SCALE_RED)
            fig.update_coloraxes(showscale=False)
            apply_theme(fig, 480)
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")
        st.markdown("#### 💸 Distribusi Nilai Refund")
        st.caption("Sebaran nilai refund dari seluruh transaksi retur.")
        fig = px.histogram(x=abs(return_df['TotalPrice']), nbins=60,
                           labels={'x':'Nilai Refund (£)','count':'Jumlah Retur'},
                           color_discrete_sequence=[C_RED])
        apply_theme(fig, 380)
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


# ═══════════════════════════════════════════════════════════════
# PAGE 4 — DISTRIBUSI NEGARA
# ═══════════════════════════════════════════════════════════════
elif "Negara" in page:

    st.markdown("""
    <div class="hero-banner">
        <div class="section-pill">Geographic Analysis</div>
        <div class="hero-title">🌍 Distribusi per Negara</div>
        <div class="hero-sub">Revenue, jumlah pelanggan, dan rata-rata transaksi berdasarkan negara asal pembeli</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 💰 20 Negara dengan Revenue Tertinggi")
    st.caption("UK mendominasi karena toko ini berbasis di Inggris.")
    rev_country = sales_df.groupby('Country')['TotalPrice'].sum().sort_values(ascending=False).head(20)
    fig = px.bar(x=rev_country.values, y=rev_country.index, orientation='h',
                 labels={'x':'Total Revenue (£)','y':'Negara'},
                 color=rev_country.values, color_continuous_scale=SCALE_GREEN)
    fig.update_layout(xaxis_tickprefix='£')
    fig.update_coloraxes(showscale=False)
    apply_theme(fig, 500)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("#### 👥 Pelanggan Unik")
        st.caption("Jumlah pelanggan berbeda per negara.")
        cust_c = sales_df.groupby('Country')['CustomerID'].nunique().sort_values(ascending=False).head(15)
        fig = px.bar(x=cust_c.values, y=cust_c.index, orientation='h',
                     labels={'x':'Pelanggan Unik','y':'Negara'},
                     color_discrete_sequence=[C_CYAN])
        apply_theme(fig, 440)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### 📦 Jumlah Transaksi")
        st.caption("Total order per negara.")
        tx_c = sales_df['Country'].value_counts().head(15)
        fig = px.bar(x=tx_c.values, y=tx_c.index, orientation='h',
                     labels={'x':'Jumlah Transaksi','y':'Negara'},
                     color_discrete_sequence=[C_ORANGE])
        apply_theme(fig, 440)
        st.plotly_chart(fig, use_container_width=True)

    with col3:
        st.markdown("#### 💳 Rata-rata Transaksi")
        st.caption("Nilai rata-rata per transaksi.")
        avg_c = sales_df.groupby('Country')['TotalPrice'].mean().sort_values(ascending=False).head(15)
        fig = px.bar(x=avg_c.values, y=avg_c.index, orientation='h',
                     labels={'x':'Rata-rata (£)','y':'Negara'},
                     color_discrete_sequence=[C_PURPLE])
        fig.update_layout(xaxis_tickprefix='£')
        apply_theme(fig, 440)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("#### 📋 Tabel Ringkasan per Negara (Top 20)")
    country_stats = sales_df.groupby('Country').agg(
        Total_Revenue=('TotalPrice','sum'),
        Rata_Rata=('TotalPrice','mean'),
        Jumlah_Transaksi=('TotalPrice','count'),
        Pelanggan_Unik=('CustomerID','nunique')
    ).round(2).sort_values('Total_Revenue', ascending=False).head(20).reset_index()
    country_stats.columns = ['Negara','Total Revenue (£)','Rata-rata (£)','Transaksi','Pelanggan Unik']
    st.dataframe(country_stats.style.format({
        'Total Revenue (£)':'£{:,.2f}','Rata-rata (£)':'£{:,.2f}'
    }), use_container_width=True, hide_index=True)


# ═══════════════════════════════════════════════════════════════
# PAGE 5 — TREN WAKTU
# ═══════════════════════════════════════════════════════════════
elif "Tren" in page:

    st.markdown("""
    <div class="hero-banner">
        <div class="section-pill">Time Series</div>
        <div class="hero-title">📅 Tren Penjualan dari Waktu ke Waktu</div>
        <div class="hero-sub">Kapan penjualan ramai, kapan sepi, dan hari apa yang paling produktif</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("#### 📈 Revenue Harian")
    st.caption("Total pendapatan setiap hari. Lonjakan biasanya tanda hari besar atau musim belanja.")
    daily = sales_df.groupby(sales_df['InvoiceDate'].dt.date)['TotalPrice'].sum().reset_index()
    daily.columns = ['Tanggal','Revenue']
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=daily['Tanggal'], y=daily['Revenue'],
        mode='lines', name='Revenue',
        line=dict(color=C_ORANGE, width=2.5),
        fill='tozeroy', fillcolor='rgba(255,107,53,0.10)'
    ))
    fig.update_layout(xaxis_title="Tanggal", yaxis_title="Revenue (£)",
                      yaxis_tickprefix='£', hovermode='x unified')
    apply_theme(fig, 380)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### 📊 Revenue per Bulan")
        st.caption("Total pendapatan setiap bulan.")
        monthly = sales_df.groupby(sales_df['InvoiceDate'].dt.to_period('M'))['TotalPrice'].sum().reset_index()
        monthly['Bulan'] = monthly['InvoiceDate'].astype(str)
        fig = px.bar(monthly, x='Bulan', y='TotalPrice',
                     labels={'Bulan':'Bulan','TotalPrice':'Revenue (£)'},
                     color='TotalPrice', color_continuous_scale=SCALE_ORANGE)
        fig.update_layout(xaxis_tickangle=-40, yaxis_tickprefix='£')
        fig.update_coloraxes(showscale=False)
        apply_theme(fig, 360)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown("#### 🔢 Transaksi per Bulan")
        st.caption("Berapa kali transaksi terjadi setiap bulan.")
        monthly_cnt = sales_df.groupby(sales_df['InvoiceDate'].dt.to_period('M'))['TotalPrice'].count().reset_index()
        monthly_cnt['Bulan'] = monthly_cnt['InvoiceDate'].astype(str)
        fig = px.bar(monthly_cnt, x='Bulan', y='TotalPrice',
                     labels={'Bulan':'Bulan','TotalPrice':'Jumlah Transaksi'},
                     color_discrete_sequence=[C_GREEN])
        fig.update_layout(xaxis_tickangle=-40)
        apply_theme(fig, 360)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("#### 📅 Pola Transaksi per Hari dalam Seminggu")
    st.caption("Hari apa yang paling banyak transaksi? (Spark: 1=Minggu, 2=Senin, ..., 7=Sabtu)")
    dow_map = {1:'Minggu',2:'Senin',3:'Selasa',4:'Rabu',5:'Kamis',6:'Jumat',7:'Sabtu'}
    dow = sales_df.groupby('DayOfWeek').agg(
        Revenue=('TotalPrice','sum'), Transaksi=('TotalPrice','count')
    ).reset_index()
    dow['Hari'] = dow['DayOfWeek'].map(dow_map)
    dow = dow.sort_values('DayOfWeek')

    col1, col2 = st.columns(2)
    with col1:
        fig = px.bar(dow, x='Hari', y='Revenue',
                     labels={'Revenue':'Total Revenue (£)','Hari':'Hari'},
                     color='Revenue', color_continuous_scale=SCALE_ORANGE)
        fig.update_layout(yaxis_tickprefix='£')
        fig.update_coloraxes(showscale=False)
        apply_theme(fig, 360)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.line(dow, x='Hari', y='Transaksi', markers=True,
                      labels={'Transaksi':'Jumlah Transaksi','Hari':'Hari'},
                      color_discrete_sequence=[C_YELLOW])
        fig.update_traces(line=dict(width=3), marker=dict(size=10, color=C_YELLOW))
        apply_theme(fig, 360)
        st.plotly_chart(fig, use_container_width=True)


# ═══════════════════════════════════════════════════════════════
# PAGE 6 — KUALITAS DATA
# ═══════════════════════════════════════════════════════════════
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
            Data mentah hampir selalu "kotor" — ada nilai kosong, duplikat, atau angka tidak masuk akal.
            Jika langsung dianalisis tanpa dibersihkan, hasilnya bisa menyesatkan. Halaman ini membuktikan
            bahwa data sudah melewati proses cleaning yang benar menggunakan Apache PySpark.
        </div>
    </div>
    """, unsafe_allow_html=True)

    null_inv   = sales_df['InvoiceNo'].isna().sum()
    null_price = sales_df['UnitPrice'].isna().sum()
    inv_price  = (sales_df['UnitPrice'] <= 0).sum()
    dupes      = len(sales_df) - len(sales_df.drop_duplicates())

    c1,c2,c3,c4 = st.columns(4)
    with c1: st.metric("Null InvoiceNo",    str(null_inv),   "✅ Bersih" if null_inv==0   else "⚠️ Masalah")
    with c2: st.metric("Null UnitPrice",    str(null_price), "✅ Bersih" if null_price==0 else "⚠️ Masalah")
    with c3: st.metric("Harga Tidak Valid", str(inv_price),  "✅ Bersih" if inv_price==0  else "⚠️ Masalah")
    with c4: st.metric("Baris Duplikat",    str(dupes),      "✅ Bersih" if dupes==0      else "⚠️ Masalah")

    st.markdown("---")
    st.markdown("#### 📊 Kelengkapan Data per Kolom")
    st.caption("100% = semua baris terisi. Semakin rendah, semakin banyak nilai hilang.")
    completeness = pd.DataFrame({
        'Kolom':         list(sales_df.columns),
        'Terisi (%)':    [round(sales_df[c].notna().sum()/len(sales_df)*100,2) for c in sales_df.columns],
        'Jumlah Terisi': [sales_df[c].notna().sum() for c in sales_df.columns],
        'Jumlah Kosong': [sales_df[c].isna().sum()  for c in sales_df.columns],
    })
    fig = px.bar(completeness, x='Kolom', y='Terisi (%)',
                 color='Terisi (%)',
                 color_continuous_scale=[[0,C_RED],[0.9,C_YELLOW],[1,C_GREEN]],
                 labels={'Terisi (%)':'Kelengkapan (%)','Kolom':'Nama Kolom'})
    fig.add_hline(y=100, line_dash="dot", line_color="#888", opacity=0.5,
                  annotation_text="100% lengkap", annotation_position="top right")
    fig.update_layout(yaxis_range=[0,105])
    fig.update_coloraxes(showscale=False)
    apply_theme(fig, 360)
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(completeness.style.format({
        'Terisi (%)':'{:.2f}%','Jumlah Terisi':'{:,}','Jumlah Kosong':'{:,}'
    }), use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("""
    <div class="info-card" style="border-left-color:#16a34a;">
        <div class="info-card-title" style="color:#16a34a;">✅ Ringkasan Hasil Cleaning</div>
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


# ── Footer ────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center;padding:20px 0 8px;font-size:0.78rem;color:#aaa;">
    🛒 <b style="color:#ff6b35;">BIDAT E-Commerce Analytics</b>
    &nbsp;·&nbsp; Apache PySpark + MySQL + MongoDB
    &nbsp;·&nbsp; Institut Teknologi Del
</div>
""", unsafe_allow_html=True)