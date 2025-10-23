import pandas as pd
import os

class DataHandler:
    def __init__(self, data_path='data/dataset.csv'):
        self.data_path = data_path
        self.data = None
        
    def load_data(self):
        # Cek apakah folder data ada, jika tidak buat
        os.makedirs(os.path.dirname(self.data_path), exist_ok=True)
        
        # Cek apakah file ada
        if not os.path.exists(self.data_path):
            # Buat dataset sintetis jika belum ada
            self.create_synthetic_data()
        
        # Muat data
        try:
            self.data = pd.read_csv(self.data_path)
            # Jika data kosong, buat ulang
            if self.data.empty:
                self.create_synthetic_data()
                self.data = pd.read_csv(self.data_path)
        except pd.errors.EmptyDataError:
            # Jika file ada tapi kosong, buat ulang
            self.create_synthetic_data()
            self.data = pd.read_csv(self.data_path)
        
        return self.data
    
    def create_synthetic_data(self):
        # Dataset sintetis berdasarkan hasil kuesioner siswa SMA Muhammadiyah 4 Margahayu
        data = {
            'ID': ['S001', 'S002', 'S003', 'S004', 'S005', 'S006', 'S007', 'S008', 'S009', 'S010',
                   'S011', 'S012', 'S013', 'S014', 'S015', 'S016', 'S017', 'S018', 'S019', 'S020',
                   'S021', 'S022', 'S023', 'S024', 'S025', 'S026', 'S027', 'S028', 'S029', 'S030'],
            'Nama': ['Ahmad Rizki', 'Budi Santoso', 'Citra Dewi', 'Dewi Lestari', 'Eko Prasetyo',
                    'Fajar Nugroho', 'Gita Maharani', 'Hendra Wijaya', 'Indah Sari', 'Joko Susilo',
                    'Kartika Putri', 'Lina Marlina', 'Muhammad Ali', 'Nina Sari', 'Omar Abdullah',
                    'Putri Ayu', 'Qori Sandria', 'Rizki Pratama', 'Sari Indah', 'Tono Wijaya',
                    'Umi Kulsum', 'Vina Sari', 'Wahyu Nugroho', 'Xena Putri', 'Yoga Pratama',
                    'Zahra Maharani', 'Ahmad Fauzi', 'Bella Sari', 'Candra Wijaya', 'Dina Maharani'],
            'Kelas': ['X IPA 1', 'X IPA 2', 'X IPS 1', 'X IPS 2', 'XI IPA 1', 'XI IPA 2', 'XI IPS 1', 'XI IPS 2', 
                     'XII IPA 1', 'XII IPA 2', 'XII IPS 1', 'XII IPS 2', 'X IPA 1', 'X IPA 2', 'X IPS 1',
                     'X IPS 2', 'XI IPA 1', 'XI IPA 2', 'XI IPS 1', 'XI IPS 2', 'XII IPA 1', 'XII IPA 2',
                     'XII IPS 1', 'XII IPS 2', 'X IPA 1', 'X IPA 2', 'X IPS 1', 'X IPS 2', 'XI IPA 1', 'XI IPA 2'],
            'Minat Olahraga': [5, 2, 4, 1, 3, 5, 3, 4, 2, 5, 4, 1, 3, 5, 2, 4, 3, 5, 1, 4, 2, 3, 5, 4, 1, 3, 5, 2, 4, 3],
            'Minat Keorganisasian': [1, 5, 2, 1, 4, 3, 4, 2, 5, 1, 3, 5, 2, 1, 4, 3, 5, 1, 4, 2, 5, 3, 1, 4, 5, 2, 1, 4, 3, 5],
            'Minat Keagamaan': [2, 3, 5, 5, 4, 2, 4, 3, 5, 2, 4, 5, 3, 2, 5, 4, 2, 3, 5, 4, 3, 5, 2, 4, 3, 5, 2, 4, 5, 3],
            'Aktivitas Olahraga': [4, 1, 3, 1, 2, 4, 2, 3, 1, 4, 3, 1, 2, 4, 1, 3, 2, 4, 1, 3, 1, 2, 4, 3, 1, 2, 4, 1, 3, 2],
            'Aktivitas Organisasi': [1, 4, 1, 0, 3, 2, 3, 1, 4, 1, 2, 4, 1, 0, 3, 2, 4, 1, 3, 1, 4, 2, 1, 3, 4, 1, 0, 3, 2, 4],
            'Aktivitas Keagamaan': [2, 2, 4, 5, 3, 1, 3, 2, 4, 2, 3, 4, 2, 1, 4, 3, 2, 3, 4, 3, 2, 4, 1, 3, 2, 4, 1, 3, 4, 2],
            'Prestasi Akademik': [3, 4, 5, 4, 3, 3, 4, 3, 5, 3, 4, 5, 3, 3, 4, 4, 3, 4, 5, 3, 4, 4, 3, 4, 4, 3, 3, 4, 5, 3],
            'Kepemimpinan': [2, 5, 2, 1, 4, 3, 4, 2, 5, 2, 3, 5, 2, 1, 4, 3, 5, 2, 4, 2, 5, 3, 1, 4, 5, 2, 1, 4, 3, 5],
            'Kreativitas': [3, 2, 4, 3, 2, 4, 3, 4, 2, 4, 3, 2, 4, 3, 2, 4, 3, 4, 2, 4, 3, 2, 4, 3, 2, 4, 3, 2, 4, 3],
            'Komunikasi': [3, 5, 3, 2, 4, 3, 4, 3, 5, 3, 4, 5, 3, 2, 4, 3, 5, 3, 4, 3, 5, 3, 2, 4, 5, 3, 2, 4, 3, 5],
            'Ekskul Pilihan': ['Futsal', 'Hizbul Wathan', 'Tapak Suci', 'Tahfizh Quran', 'Hizbul Wathan', 'Futsal',
                              'Tapak Suci', 'Futsal', 'Hizbul Wathan', 'Futsal', 'Tapak Suci', 'Hizbul Wathan',
                              'Futsal', 'Futsal', 'Tahfizh Quran', 'Tapak Suci', 'Hizbul Wathan', 'Futsal',
                              'Tahfizh Quran', 'Tapak Suci', 'Hizbul Wathan', 'Futsal', 'Futsal', 'Tapak Suci',
                              'Hizbul Wathan', 'Tapak Suci', 'Futsal', 'Tahfizh Quran', 'Tapak Suci', 'Hizbul Wathan'],
            'Status': ['Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi',
                      'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi',
                      'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi',
                      'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi',
                      'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi', 'Terkonfirmasi']
        }
        
        df = pd.DataFrame(data)
        df.to_csv(self.data_path, index=False)
        return df
    
    def add_data(self, id_siswa, minat_olahraga, minat_keorganisasian, minat_keagamaan, ekskul_pilihan):
        # Muat data yang ada
        if self.data is None:
            self.load_data()
        
        # Buat data baru
        new_data = pd.DataFrame({
            'ID': [id_siswa],
            'Nama': ['Unknown'],
            'Kelas': ['Unknown'],
            'Minat Olahraga': [minat_olahraga],
            'Minat Keorganisasian': [minat_keorganisasian],
            'Minat Keagamaan': [minat_keagamaan],
            'Ekskul Pilihan': [ekskul_pilihan],
            'Status': ['Terkonfirmasi']
        })
        
        # Gabungkan dengan data lama
        self.data = pd.concat([self.data, new_data], ignore_index=True)
        
        # Simpan kembali
        self.data.to_csv(self.data_path, index=False)
        
        return self.data
    
    def add_data_with_status(self, id_siswa, nama, kelas, minat_olahraga, minat_keorganisasian, minat_keagamaan, 
                           aktivitas_olahraga, aktivitas_organisasi, aktivitas_keagamaan, prestasi_akademik, 
                           kepemimpinan, kreativitas, komunikasi, ekskul_pilihan, status):
        # Muat data yang ada
        if self.data is None:
            self.load_data()
        
        # Buat data baru
        new_data = pd.DataFrame({
            'ID': [id_siswa],
            'Nama': [nama],
            'Kelas': [kelas],
            'Minat Olahraga': [minat_olahraga],
            'Minat Keorganisasian': [minat_keorganisasian],
            'Minat Keagamaan': [minat_keagamaan],
            'Aktivitas Olahraga': [aktivitas_olahraga],
            'Aktivitas Organisasi': [aktivitas_organisasi],
            'Aktivitas Keagamaan': [aktivitas_keagamaan],
            'Prestasi Akademik': [prestasi_akademik],
            'Kepemimpinan': [kepemimpinan],
            'Kreativitas': [kreativitas],
            'Komunikasi': [komunikasi],
            'Ekskul Pilihan': [ekskul_pilihan],
            'Status': [status]
        })
        
        # Gabungkan dengan data lama
        self.data = pd.concat([self.data, new_data], ignore_index=True)
        
        # Simpan kembali
        self.data.to_csv(self.data_path, index=False)
        
        return self.data
    
    def update_status(self, id_siswa, new_status, new_ekskul=None):
        # Muat data yang ada
        if self.data is None:
            self.load_data()
        
        # Update status
        self.data.loc[self.data['ID'] == id_siswa, 'Status'] = new_status
        
        # Update ekskul jika ada perubahan
        if new_ekskul:
            self.data.loc[self.data['ID'] == id_siswa, 'Ekskul Pilihan'] = new_ekskul
        
        # Simpan kembali
        self.data.to_csv(self.data_path, index=False)
        
        return self.data
    
    def delete_student(self, id_siswa):
        # Load data yang ada
        if self.data is None:
            self.load_data()
        
        # Hapus baris data siswa
        self.data = self.data[self.data['ID'] != id_siswa]
        
        # Simpan kembali
        self.data.to_csv(self.data_path, index=False)
        
        return self.data