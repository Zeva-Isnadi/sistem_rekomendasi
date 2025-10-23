import streamlit as st
import pandas as pd
import numpy as np
import os
from model.knn_model import KNNRecommender
from model.data_handler import DataHandler

# Set page config
st.set_page_config(page_title="Sistem Rekomendasi Ekstrakurikuler", layout="wide")

# Load CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Footer function untuk identitas sekolah
def add_school_footer():
    st.markdown("""
    <div class='school-footer'>
        <div class='footer-content'>
            <div class='footer-section'>
                <h4>SMA Muhammadiyah 4 Margahayu</h4>
                <p>Jl. Raya Margahayu No. 123<br>
                Margahayu, Bandung, Jawa Barat 40226<br>
                Telp: (022) 1234567 | Email: info@sma4margahayu.sch.id</p>
            </div>
            <div class='footer-section'>
                <h4>Sistem Rekomendasi Ekstrakurikuler</h4>
                <p>Menggunakan Algoritma K-Nearest Neighbor (KNN)<br>
                untuk membantu siswa memilih ekstrakurikuler yang sesuai</p>
            </div>
            <div class='footer-section'>
                <h4>Ekstrakurikuler Tersedia</h4>
                <p>• Futsal<br>
                • Hizbul Wathan<br>
                • Tapak Suci<br>
                • Tahfizh Quran</p>
            </div>
        </div>
        <div class='footer-bottom'>
            <p>&copy; 2024 SMA Muhammadiyah 4 Margahayu. All rights reserved.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

local_css("assets/style.css")

# Initialize session state
if 'page' not in st.session_state:
    st.session_state['page'] = 'main'
if 'role' not in st.session_state:
    st.session_state['role'] = None
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

# Main page
def main_page():
    # Add wrapper untuk halaman utama
    st.markdown("""
    <div class='main-page'>
    """, unsafe_allow_html=True)
    
    # Add logo
    st.markdown("""
    <div class='logo-container'>
        <img src='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQSNnMYq5TiRtFqAgRCGmgeLT18rv5E-U6msw&s' 
             alt='Logo SMA Muhammadiyah 4 Margahayu' class='logo-image'>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div class='main-header'><h1>Sistem Rekomendasi Ekstrakurikuler</h1><p>SMA Muhammadiyah 4 Margahayu</p></div>", unsafe_allow_html=True)
    
    st.markdown("""
    <div class='card'>
        <h3>Selamat Datang di Sistem Rekomendasi Ekstrakurikuler</h3>
        <p>Sistem ini membantu siswa menemukan ekstrakurikuler yang sesuai dengan minat dan bakat mereka menggunakan metode K-Nearest Neighbor (KNN).</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Siswa", key="siswa_btn"):
            st.session_state['role'] = 'siswa'
            st.session_state['page'] = 'recommend'
            st.rerun()
    
    with col2:
        if st.button("Kesiswaan", key="kesiswaan_btn"):
            st.session_state['role'] = 'kesiswaan'
            st.session_state['page'] = 'kesiswaan_login'
            st.rerun()
    
    # Close main-page wrapper
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Add school footer
    add_school_footer()

# Kesiswaan login page
def kesiswaan_login_page():
    # Add logo
    st.markdown("""
    <div class='logo-container'>
        <img src='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQSNnMYq5TiRtFqAgRCGmgeLT18rv5E-U6msw&s' 
             alt='Logo SMA Muhammadiyah 4 Margahayu' class='logo-image'>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div class='main-header'><h1>Login Kesiswaan</h1></div>", unsafe_allow_html=True)
    
    # Back button
    if st.button("Kembali ke Halaman Utama", key="back_from_login"):
        st.session_state['page'] = 'main'
        st.rerun()
    
    st.markdown("""
    <div class='card'>
        <h3>Masuk ke Dashboard Kesiswaan</h3>
        <p>Silakan masukkan username dan password untuk mengakses dashboard kesiswaan.</p>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("login_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            username = st.text_input("Username", placeholder="Masukkan username")
        
        with col2:
            password = st.text_input("Password", type="password", placeholder="Masukkan password")
        
        login_button = st.form_submit_button("Login")
    
    # Simple authentication (in real app, use proper authentication)
    if login_button:
        if username == "admin" and password == "kesiswaan123":
            st.session_state['logged_in'] = True
            st.session_state['page'] = 'kesiswaan_dashboard'
            st.success("Login berhasil! Mengalihkan ke dashboard...")
            st.rerun()
        else:
            st.error("Username atau password salah. Silakan coba lagi.")
    
    # Add school footer
    add_school_footer()

# Recommendation page for students
def recommendation_page():
    # Add logo
    st.markdown("""
    <div class='logo-container'>
        <img src='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQSNnMYq5TiRtFqAgRCGmgeLT18rv5E-U6msw&s' 
             alt='Logo SMA Muhammadiyah 4 Margahayu' class='logo-image'>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div class='main-header'><h1>Rekomendasi Ekstrakurikuler untuk Siswa</h1></div>", unsafe_allow_html=True)
    
    # Back button
    if st.button("Kembali ke Halaman Utama", key="back_from_rec"):
        st.session_state['page'] = 'main'
        st.rerun()
    
    # Initialize data handler and model
    data_handler = DataHandler()
    data = data_handler.load_data()
    model = KNNRecommender(k=3)
    model.train(data)
    
    st.markdown("<div class='card'><h3>Isi Data Diri dan Minat Anda</h3></div>", unsafe_allow_html=True)
    
    # Input form
    with st.form("recommendation_form"):
        # Student identity
        col1, col2 = st.columns(2)
        with col1:
            nama_siswa = st.text_input("Nama Lengkap", placeholder="Masukkan nama lengkap")
        with col2:
            kelas_siswa = st.selectbox("Kelas", ["X IPA 1", "X IPA 2", "X IPS 1", "X IPS 2", "XI IPA 1", "XI IPA 2", "XI IPS 1", "XI IPS 2", "XII IPA 1", "XII IPA 2", "XII IPS 1", "XII IPS 2"])
        
        st.markdown("---")
        
        # Interest inputs
        st.markdown("<h4>Data Minat Siswa</h4>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        with col1:
            minat_olahraga = st.slider("Minat Olahraga", 1, 5, 3)
        with col2:
            minat_keorganisasian = st.slider("Minat Keorganisasian", 1, 5, 3)
        with col3:
            minat_keagamaan = st.slider("Minat Keagamaan", 1, 5, 3)
        
        st.markdown("---")
        
        # Activity inputs
        st.markdown("<h4>Data Aktivitas Siswa</h4>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)
        with col1:
            aktivitas_olahraga = st.slider("Frekuensi Olahraga per Minggu", 0, 7, 2)
        with col2:
            aktivitas_organisasi = st.slider("Keaktifan dalam Organisasi", 0, 5, 1)
        with col3:
            aktivitas_keagamaan = st.slider("Frekuensi Kegiatan Keagamaan per Minggu", 0, 7, 2)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            prestasi_akademik = st.slider("Rata-rata Nilai Akademik", 1, 5, 3)
        with col2:
            kepemimpinan = st.slider("Kemampuan Kepemimpinan", 1, 5, 3)
        with col3:
            kreativitas = st.slider("Tingkat Kreativitas", 1, 5, 3)
        
        komunikasi = st.slider("Kemampuan Komunikasi", 1, 5, 3)
        
        submit_button = st.form_submit_button("Dapatkan Rekomendasi")
    
    if submit_button:
        if not nama_siswa:
            st.error("Nama lengkap harus diisi!")
        else:
            # Get recommendation
            ekskul_rekomendasi = model.predict(minat_olahraga, minat_keorganisasian, minat_keagamaan,
                                             aktivitas_olahraga, aktivitas_organisasi, aktivitas_keagamaan,
                                             prestasi_akademik, kepemimpinan, kreativitas, komunikasi)
            
            # Save student data with "Pending" status
            new_id = f"S{len(data) + 1}"  # Generate new ID
            data_handler.add_data_with_status(
                id_siswa=new_id,
                nama=nama_siswa,
                kelas=kelas_siswa,
                minat_olahraga=minat_olahraga,
                minat_keorganisasian=minat_keorganisasian,
                minat_keagamaan=minat_keagamaan,
                aktivitas_olahraga=aktivitas_olahraga,
                aktivitas_organisasi=aktivitas_organisasi,
                aktivitas_keagamaan=aktivitas_keagamaan,
                prestasi_akademik=prestasi_akademik,
                kepemimpinan=kepemimpinan,
                kreativitas=kreativitas,
                komunikasi=komunikasi,
                ekskul_pilihan=ekskul_rekomendasi,
                status="Menunggu Konfirmasi"
            )
            
            # Display recommendation
            st.markdown(f"<div class='stSuccess'><h3>Rekomendasi: {ekskul_rekomendasi}</h3></div>", unsafe_allow_html=True)
            
            # Display explanation
            st.markdown("<div class='card'><h3>Penjelasan Rekomendasi</h3></div>", unsafe_allow_html=True)
            
            st.write("Berdasarkan perhitungan jarak Euclidean, berikut adalah 3 tetangga terdekat:")
            
            # Get explanation
            nearest_neighbors = model.get_distance_explanation(minat_olahraga, minat_keorganisasian, minat_keagamaan,
                                                            aktivitas_olahraga, aktivitas_organisasi, aktivitas_keagamaan,
                                                            prestasi_akademik, kepemimpinan, kreativitas, komunikasi, data)
            
            # Format nearest neighbors for display
            display_neighbors = nearest_neighbors[['ID', 'Nama', 'Minat Olahraga', 'Minat Keorganisasian', 'Minat Keagamaan', 
                                                 'Aktivitas Olahraga', 'Aktivitas Organisasi', 'Aktivitas Keagamaan', 
                                                 'Prestasi Akademik', 'Kepemimpinan', 'Kreativitas', 'Komunikasi', 'Ekskul Pilihan', 'Jarak']]
            st.dataframe(display_neighbors)
            
            st.markdown(f"""
            <div class='card'>
                <h4>Data Anda telah tersimpan!</h4>
                <p><strong>Nama:</strong> {nama_siswa}</p>
                <p><strong>Kelas:</strong> {kelas_siswa}</p>
                <p><strong>Rekomendasi Ekstrakurikuler:</strong> {ekskul_rekomendasi}</p>
                <p><em>Data Anda sedang menunggu konfirmasi dari kesiswaan. Silakan hubungi kesiswaan untuk konfirmasi pilihan ekstrakurikuler.</em></p>
            </div>
            """, unsafe_allow_html=True)
    
    # Add school footer
    add_school_footer()

# Kesiswaan dashboard
def kesiswaan_dashboard():
    # Check if logged in
    if not st.session_state['logged_in']:
        st.session_state['page'] = 'kesiswaan_login'
        st.rerun()
    
    # Add logo
    st.markdown("""
    <div class='logo-container'>
        <img src='https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQSNnMYq5TiRtFqAgRCGmgeLT18rv5E-U6msw&s' 
             alt='Logo SMA Muhammadiyah 4 Margahayu' class='logo-image'>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div class='main-header'><h1>Dashboard Kesiswaan</h1></div>", unsafe_allow_html=True)
    
    # Logout button
    if st.button("Logout", key="logout_btn"):
        st.session_state['logged_in'] = False
        st.session_state['page'] = 'main'
        st.rerun()
    
    # Initialize data handler
    data_handler = DataHandler()
    data = data_handler.load_data()
    
    # Sidebar menu
    st.sidebar.title("Menu Kesiswaan")
    menu = ["Rekomendasi", "Konfirmasi Data Siswa", "Laporan", "Informasi"]  # Hapus "Tambah Data"
    choice = st.sidebar.selectbox("Pilih Menu", menu)
    
    if choice == "Rekomendasi":
        st.markdown("<div class='card'><h3>Rekomendasi Ekstrakurikuler</h3></div>", unsafe_allow_html=True)
        
        # Initialize model
        model = KNNRecommender(k=3)
        model.train(data)
        
        # Input form
        with st.form("kesiswaan_recommendation_form"):
            st.markdown("<h4>Data Minat Siswa</h4>", unsafe_allow_html=True)
            col1, col2, col3 = st.columns(3)
            
            with col1:
                minat_olahraga = st.slider("Minat Olahraga", 1, 5, 3, key="kesiswaan_olahraga")
            
            with col2:
                minat_keorganisasian = st.slider("Minat Keorganisasian", 1, 5, 3, key="kesiswaan_keorganisasian")
            
            with col3:
                minat_keagamaan = st.slider("Minat Keagamaan", 1, 5, 3, key="kesiswaan_keagamaan")
            
            st.markdown("<h4>Data Aktivitas Siswa</h4>", unsafe_allow_html=True)
            col1, col2, col3 = st.columns(3)
            
            with col1:
                aktivitas_olahraga = st.slider("Frekuensi Olahraga per Minggu", 0, 7, 2, key="kesiswaan_aktivitas_olahraga")
            
            with col2:
                aktivitas_organisasi = st.slider("Keaktifan dalam Organisasi", 0, 5, 1, key="kesiswaan_aktivitas_organisasi")
            
            with col3:
                aktivitas_keagamaan = st.slider("Frekuensi Kegiatan Keagamaan per Minggu", 0, 7, 2, key="kesiswaan_aktivitas_keagamaan")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                prestasi_akademik = st.slider("Rata-rata Nilai Akademik", 1, 5, 3, key="kesiswaan_prestasi")
            
            with col2:
                kepemimpinan = st.slider("Kemampuan Kepemimpinan", 1, 5, 3, key="kesiswaan_kepemimpinan")
            
            with col3:
                kreativitas = st.slider("Tingkat Kreativitas", 1, 5, 3, key="kesiswaan_kreativitas")
            
            komunikasi = st.slider("Kemampuan Komunikasi", 1, 5, 3, key="kesiswaan_komunikasi")
            
            submit_button = st.form_submit_button("Dapatkan Rekomendasi")
        
        if submit_button:
            # Get recommendation
            ekskul_rekomendasi = model.predict(minat_olahraga, minat_keorganisasian, minat_keagamaan,
                                             aktivitas_olahraga, aktivitas_organisasi, aktivitas_keagamaan,
                                             prestasi_akademik, kepemimpinan, kreativitas, komunikasi)
            
            # Display recommendation
            st.markdown(f"<div class='stSuccess'><h3>Rekomendasi: {ekskul_rekomendasi}</h3></div>", unsafe_allow_html=True)
            
            # Get explanation
            nearest_neighbors = model.get_distance_explanation(minat_olahraga, minat_keorganisasian, minat_keagamaan,
                                                            aktivitas_olahraga, aktivitas_organisasi, aktivitas_keagamaan,
                                                            prestasi_akademik, kepemimpinan, kreativitas, komunikasi, data)
            
            # Display explanation
            st.write("Berdasarkan perhitungan jarak Euclidean, berikut adalah 3 tetangga terdekat:")
            
            # Format nearest neighbors for display
            display_neighbors = nearest_neighbors[['ID', 'Nama', 'Kelas', 'Minat Olahraga', 'Minat Keorganisasian', 'Minat Keagamaan', 
                                                 'Aktivitas Olahraga', 'Aktivitas Organisasi', 'Aktivitas Keagamaan', 
                                                 'Prestasi Akademik', 'Kepemimpinan', 'Kreativitas', 'Komunikasi', 'Ekskul Pilihan', 'Jarak']]
            st.dataframe(display_neighbors)
    
    elif choice == "Konfirmasi Data Siswa":
        st.markdown("<div class='card'><h3>Konfirmasi/Hapus Data Siswa</h3></div>", unsafe_allow_html=True)
        
        # Filter data yang menunggu konfirmasi
        pending_data = data[data['Status'] == 'Menunggu Konfirmasi']
        
        if pending_data.empty:
            st.info("Tidak ada data siswa yang menunggu konfirmasi.")
        else:
            st.write(f"Terdapat {len(pending_data)} data siswa yang menunggu konfirmasi:")
            
            # Display pending data
            st.dataframe(pending_data[['ID', 'Nama', 'Kelas', 'Minat Olahraga', 'Minat Keorganisasian', 'Minat Keagamaan', 'Ekskul Pilihan']])
            
            # Confirmation form
            st.markdown("---")
            st.markdown("<div class='card'><h3>Konfirmasi atau Hapus Data</h3></div>", unsafe_allow_html=True)
            
            with st.form("confirmation_form"):
                # Select student
                student_options = pending_data['ID'].tolist()
                selected_student = st.selectbox("Pilih Siswa", student_options)
                
                # Get student data
                student_data = pending_data[pending_data['ID'] == selected_student].iloc[0]
                
                # Display student info
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Nama:** {student_data['Nama']}")
                    st.write(f"**Kelas:** {student_data['Kelas']}")
                with col2:
                    st.write(f"**Minat Olahraga:** {student_data['Minat Olahraga']}")
                    st.write(f"**Minat Keorganisasian:** {student_data['Minat Keorganisasian']}")
                    st.write(f"**Minat Keagamaan:** {student_data['Minat Keagamaan']}")
                
                st.write(f"**Rekomendasi Sistem:** {student_data['Ekskul Pilihan']}")
                
                # Two buttons: Confirm and Delete
                col1, col2 = st.columns(2)
                with col1:
                    confirm_button = st.form_submit_button("Konfirmasi Tanpa Ubah")
                with col2:
                    delete_button = st.form_submit_button("Hapus Data")
                
                if confirm_button:
                    # Update status tanpa ubah ekstrakurikuler
                    data_handler.update_status(selected_student, "Terkonfirmasi")
                    st.success(f"Data siswa {student_data['Nama']} telah dikonfirmasi!")
                    st.rerun()
                
                if delete_button:
                    # Hapus data siswa
                    data_handler.delete_student(selected_student)
                    st.success(f"Data siswa {student_data['Nama']} telah dihapus!")
                    st.rerun()
    
    elif choice == "Laporan":
        st.markdown("<div class='card'><h3>Laporan Data Siswa</h3></div>", unsafe_allow_html=True)
        
        # Statistik umum
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Siswa", len(data))
        
        with col2:
            terkonfirmasi = len(data[data['Status'] == 'Terkonfirmasi'])
            st.metric("Terkonfirmasi", terkonfirmasi)
        
        with col3:
            menunggu = len(data[data['Status'] == 'Menunggu Konfirmasi'])
            st.metric("Menunggu", menunggu)
        
        with col4:
            persentase = (terkonfirmasi / len(data) * 100) if len(data) > 0 else 0
            st.metric("Persentase", f"{persentase:.1f}%")
        
        # Grafik distribusi ekstrakurikuler
        st.markdown("<div class='card'><h3>Distribusi Ekstrakurikuler</h3></div>", unsafe_allow_html=True)
        
        ekskul_counts = data['Ekskul Pilihan'].value_counts()
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Bar chart
            st.bar_chart(ekskul_counts)
        
        with col2:
            # Pie chart
            st.markdown("**Distribusi Persentase:**")
            for ekskul, count in ekskul_counts.items():
                persentase = (count / len(data)) * 100
                st.write(f"• {ekskul}: {count} siswa ({persentase:.1f}%)")
        
        # Grafik distribusi kelas
        st.markdown("<div class='card'><h3>Distribusi Kelas</h3></div>", unsafe_allow_html=True)
        
        kelas_counts = data['Kelas'].value_counts().sort_index()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.bar_chart(kelas_counts)
        
        with col2:
            st.markdown("**Jumlah Siswa per Kelas:**")
            for kelas, count in kelas_counts.items():
                st.write(f"• {kelas}: {count} siswa")
        
        # Grafik minat siswa
        st.markdown("<div class='card'><h3>Analisis Minat Siswa</h3></div>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            avg_olahraga = data['Minat Olahraga'].mean()
            st.metric("Rata-rata Minat Olahraga", f"{avg_olahraga:.1f}")
        
        with col2:
            avg_organisasi = data['Minat Keorganisasian'].mean()
            st.metric("Rata-rata Minat Organisasi", f"{avg_organisasi:.1f}")
        
        with col3:
            avg_agama = data['Minat Keagamaan'].mean()
            st.metric("Rata-rata Minat Agama", f"{avg_agama:.1f}")
        
        # Tabel data lengkap
        st.markdown("<div class='card'><h3>Data Lengkap Siswa</h3></div>", unsafe_allow_html=True)
        
        st.dataframe(data)
        
        # Option to download dataset
        csv = data.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download Laporan",
            data=csv,
            file_name='laporan_ekskul.csv',
            mime='text/csv'
        )
    
    elif choice == "Informasi":
        st.markdown("<div class='card'><h3>Kelola Akun Kesiswaan</h3></div>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class='card'>
            <h4>Informasi Akun</h4>
            <p><strong>Username:</strong> admin</p>
            <p><strong>Role:</strong> Kesiswaan</p> 
            <p><strong>Status:</strong> Aktif</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown(f"""
<div class='card'>
    <h4>Statistik Sistem</h4>
    <p><strong>Total Siswa:</strong> {len(data)}</p>
    <p><strong>Siswa Terkonfirmasi:</strong> {len(data[data['Status'] == 'Terkonfirmasi'])}</p>
    <p><strong>Menunggu Konfirmasi:</strong> {len(data[data['Status'] == 'Menunggu Konfirmasi'])}</p>
</div>
""", unsafe_allow_html=True)


# Navigation
if st.session_state['page'] == 'main':
    main_page()
elif st.session_state['page'] == 'recommend':
    recommendation_page()
elif st.session_state['page'] == 'kesiswaan_login':
    kesiswaan_login_page()
elif st.session_state['page'] == 'kesiswaan_dashboard':
    kesiswaan_dashboard()