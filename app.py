import streamlit as st
from ultralytics import YOLO
import cv2
import tempfile
from PIL import Image
import numpy as np
# Library requests dan streamlit_lottie SUDAH DIHAPUS karena tidak dipakai lagi
from streamlit_option_menu import option_menu

# ==========================================
# 1. KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="SafeRide AI Nexus",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- FUNGSI HELPER LOAD MODEL ---
@st.cache_resource
def load_model():
    try:
        # Ganti dengan path model kamu
        return YOLO('best.pt')
    except: return None

model = load_model()

# --- CSS STYLING (CYBER THEME + GUIDE CARDS) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    /* GLOBAL FONT & COLOR */
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    .stApp { background-color: #0E1117; color: #FAFAFA; }
    
    /* HIDE DEFAULT ELEMENTS */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* CUSTOM HEADERS */
    h1, h2, h3 { letter-spacing: 1px; color: #FAFAFA; text-shadow: 0 0 10px rgba(0, 255, 163, 0.2); }
    
    /* INFO CARDS (INTRO) */
    .info-card {
        background-color: #1A1D24;
        padding: 25px;
        border-radius: 12px;
        border-left: 5px solid #00FFA3;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        margin-bottom: 20px;
    }
    
    /* --- GUIDE CARD STYLE --- */
    .guide-card {
        background-color: #161920; /* Navy Dark Background */
        border: 1px solid rgba(255, 255, 255, 0.1); /* Frame Putih Tipis */
        border-radius: 15px;
        height: 100%;
        transition: all 0.3s ease;
        overflow: hidden;
    }
    .guide-card:hover {
        border-color: #00FFA3; /* Nyala Neon saat Hover */
        box-shadow: 0 0 20px rgba(0, 255, 163, 0.15);
        transform: translateY(-5px);
    }
    
    /* Bagian Header Kartu (Judul & Ikon) */
    .guide-header {
        background-color: rgba(255, 255, 255, 0.05);
        padding: 15px 20px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        display: flex;
        align-items: center;
        gap: 15px;
    }
    .guide-icon {
        font-size: 24px;
        background-color: rgba(0, 255, 163, 0.1);
        padding: 8px;
        border-radius: 8px;
        line-height: 1;
    }
    .guide-title {
        font-weight: 700;
        color: #00FFA3;
        font-size: 1.1rem;
        margin: 0;
    }
    
    /* Bagian Body Kartu (Langkah-langkah) */
    .guide-body {
        padding: 20px;
    }
    .guide-steps {
        font-size: 0.9rem;
        color: #C0C0C0;
        margin: 0;
        padding-left: 20px;
        line-height: 1.8;
    }
    .guide-steps li {
        margin-bottom: 5px;
    }
    
    /* BUTTON STYLING */
    div.stButton > button {
        background-color: transparent;
        color: #00FFA3;
        border: 1px solid #00FFA3;
        border-radius: 8px;
        transition: all 0.3s;
    }
    div.stButton > button:hover {
        background-color: #00FFA3;
        color: #000;
        box-shadow: 0 0 15px rgba(0, 255, 163, 0.5);
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. SIDEBAR KEREN
# ==========================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/9309/9309579.png", width=50)
    st.markdown("<h3 style='margin-top:0;'>SafeRide AI</h3>", unsafe_allow_html=True)
    st.markdown("---")
    
    selected = option_menu(
        menu_title="Main Menu",
        options=["Dashboard", "Deteksi Foto", "Deteksi Video", "Live Webcam"],
        icons=["house-door-fill", "camera-fill", "film", "broadcast"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#00FFA3", "font-size": "18px"}, 
            "nav-link": {
                "font-size": "16px", 
                "text-align": "left", 
                "margin": "5px", 
                "color": "#FAFAFA",
            },
            "nav-link-selected": {
                "background-color": "#1A1D24", 
                "border-left": "5px solid #00FFA3",
                "color": "#00FFA3",
                "font-weight": "bold"
            },
        }
    )
    
    st.markdown("---")
    st.caption("© 2025 SafeRide System v2.0")

# ==========================================
# 3. LOGIC HALAMAN
# ==========================================

# --- HALAMAN 1: DASHBOARD ---
if selected == "Dashboard":
    col_intro, col_img = st.columns([5, 4]) # Ubah nama variabel col_anim jadi col_img
    
    with col_intro:
        st.title("Selamat Datang")
        st.markdown("### Helmet Detection System")
        st.markdown("""
        <div class="info-card">
            <p style="font-size: 1.1rem; line-height: 1.6;">
            <b>SafeRide AI</b> adalah sistem pengawasan cerdas berbasis <b>YOLOv8</b> yang dirancang untuk mendeteksi penggunaan helm pengendara sepeda motor secara real-time.
            <br><br>
            Teknologi ini membantu menciptakan lingkungan lalu lintas yang lebih aman dengan memantau kepatuhan secara otomatis dan akurat.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # BAGIAN GANTI GAMBAR
    with col_img:
        try:
            # Mencoba memuat gambar lokal 'hero_image.png'
            hero_img = Image.open("hero_image.png")
            st.image(hero_img, use_container_width=True)
        except FileNotFoundError:
            # Placeholder jika file belum ada
            st.warning("⚠️ File 'hero_image.png' tidak ditemukan. Silakan letakkan gambar transparan Anda di folder aplikasi.")
            # Tampilkan icon sementara agar tidak kosong melompong
            st.image("https://cdn-icons-png.flaticon.com/512/11698/11698445.png", width=200, caption="Placeholder Image")

    # --- PANDUAN AKSES ---
    st.markdown("### 🚀 Panduan Akses Fitur")
    st.markdown("<br>", unsafe_allow_html=True) 
    
    c1, c2, c3 = st.columns(3)
    
    # KARTU 1: FOTO
    with c1:
        st.markdown("""
        <div class="guide-card">
            <div class="guide-header">
                <div class="guide-icon">📸</div>
                <div class="guide-title">Mode Foto</div>
            </div>
            <div class="guide-body">
                <ol class="guide-steps">
                    <li>Buka menu <b>Deteksi Foto</b> di sidebar kiri.</li>
                    <li>Klik tombol <b>Browse File</b> untuk upload.</li>
                    <li>Tekan tombol <b>Scan</b> untuk memulai.</li>
                    <li>Hasil analisis muncul di layar.</li>
                </ol>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
    # KARTU 2: VIDEO
    with c2:
        st.markdown("""
        <div class="guide-card">
            <div class="guide-header">
                <div class="guide-icon">🎥</div>
                <div class="guide-title">Mode Video</div>
            </div>
            <div class="guide-body">
                <ol class="guide-steps">
                    <li>Pilih menu <b>Deteksi Video</b>.</li>
                    <li>Unggah file video (MP4/AVI).</li>
                    <li>Video akan otomatis diproses.</li>
                    <li>Pantau status objek secara real-time.</li>
                </ol>
            </div>
        </div>
        """, unsafe_allow_html=True)

    # KARTU 3: WEBCAM
    with c3:
        st.markdown("""
        <div class="guide-card">
            <div class="guide-header">
                <div class="guide-icon">📡</div>
                <div class="guide-title">Live Webcam</div>
            </div>
            <div class="guide-body">
                <ol class="guide-steps">
                    <li>Masuk ke menu <b>Live Webcam</b>.</li>
                    <li>Izinkan akses kamera di browser.</li>
                    <li>Klik tombol kamera untuk <i>Snapshot</i>.</li>
                    <li>Sistem memberikan status kepatuhan.</li>
                </ol>
            </div>
        </div>
        """, unsafe_allow_html=True)


# --- HALAMAN 2: DETEKSI FOTO ---
elif selected == "Deteksi Foto":
    st.title("📸 Analisis Foto")
    st.markdown("Unggah foto jalan raya untuk mendeteksi pelanggaran.")
    
    col_upload, col_res = st.columns(2)
    with col_upload:
        uploaded_file = st.file_uploader("Pilih File Gambar", type=['jpg', 'png'])
        if uploaded_file:
            image = Image.open(uploaded_file)
            st.image(image, caption="Preview Gambar", use_container_width=True)
            
            if st.button("🔍 Scan Sekarang"):
                if model:
                    res = model.predict(image, conf=0.4)
                    res_plotted = res[0].plot()[:, :, ::-1]
                    with col_res:
                        st.success("✅ Analisis Selesai")
                        st.image(res_plotted, use_container_width=True)
                else: st.error("Model Error")

# --- HALAMAN 3: DETEKSI VIDEO ---
elif selected == "Deteksi Video":
    st.title("🎥 Analisis Video")
    uploaded_video = st.file_uploader("Upload File Video (MP4)", type=['mp4'])
    
    if uploaded_video:
        tfile = tempfile.NamedTemporaryFile(delete=False)
        tfile.write(uploaded_video.read())
        vf = cv2.VideoCapture(tfile.name)
        
        col_v1, col_v2 = st.columns([3, 1])
        with col_v1: st_frame = st.empty()
        with col_v2: 
            st.markdown("**Status Monitor**")
            kpi = st.empty()
            btn_stop = st.button("Stop")
            
        while vf.isOpened() and not btn_stop:
            ret, frame = vf.read()
            if not ret: break
            
            frame = cv2.resize(frame, (640, 640))
            if model:
                results = model.predict(frame, conf=0.4, verbose=False)
                st_frame.image(results[0].plot(), channels="BGR", use_container_width=True)
                kpi.metric("Objek Terdeteksi", len(results[0].boxes))
        vf.release()

# --- HALAMAN 4: LIVE WEBCAM ---
elif selected == "Live Webcam":
    st.title("📡 Live Scanner")
    st.warning("Pastikan Anda memberikan izin akses kamera pada browser.")
    
    col_cam, col_info = st.columns([2, 1])
    with col_cam:
        img_buffer = st.camera_input("Scanner Aktif", label_visibility="collapsed")
    
    with col_info:
        if img_buffer:
            img = Image.open(img_buffer)
            if model:
                res = model.predict(img, conf=0.4)
                st.image(res[0].plot()[:, :, ::-1], use_container_width=True)
                
                cls_list = [model.names[int(c)] for c in res[0].boxes.cls]
                if 'no_helmet' in cls_list:
                    st.error("🚨 PELANGGARAN! (Tidak Pakai Helm)")
                elif 'helmet' in cls_list:
                    st.success("✅ PATUH (Memakai Helm)")
                else:
                    st.info("Menunggu objek...")