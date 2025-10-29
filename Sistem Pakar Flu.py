# Definisi Penyakit (P)
PENYAKIT = {
    "P1": "Influenza (Flu)",
    "P2": "Pilek (cold)"
}

# Definisi Gejala (G)
GEJALA = {
    "G1": "Sakit Tenggorokan",
    "G2": "Hidung Tersumbat atau Meler",
    "G3": "Batuk",
    "G4": "Bersin",
    "G5": "Sakit Kepala Ringan",
    "G6": "Badan Lemas",
    "G7": "Demam",
    "G8": "Sakit Kepala Berat",
    "G9": "Badan Gemetar dan Menggigil",
    "G10": "Nyeri otot",
    "G11": "Kelelahan Parah",
    "G12": "Mual dan Muntah",
    "G13": "Batuk Kering",
    "G14": "Sakit Tenggorokan",
}

# Definisi Penanganan Awal (PA)
PENANGANAN = {
    "PA1": "Istirahat cukup, konsumsi makanan bergizi, obat antivirus, obat flu, obat antitusif",
    "PA2": "Istirahat dan konsumsi makanan yang dapat meningkatkan sistem imunitas tubuh dapat membantu proses penyembuhan"
}

# Definisi Obat (OB)
OBAT = {
    "OB1": "Obat antivirus (Oseltamivir, Zanamivir), Analgetik/antipiretik (Paracetamol), OAINS (Natrium Diclofenac, Asam Mefenamat, Ibuprofen), Obat flu, dan obat antitusif (Dekstrometorfan, Kodein Fosfat)",
    "OB2": "Obat-obatan dekongestan dan paracetamol dan minum suplemen vitamin C secara rutin"
}

# Definisi Aturan (Rules)
RULES = {
    "R1": {
        "IF": ["G1", "G2", "G3", "G4", "G5", "G6"],
        "THEN": "P1",
        "TREATMENT": "PA1",
        "MEDICATION": "OB1"
    },
    "R2": {
        "IF": ["G7", "G8", "G9", "G10", "G11", "G12", "G13", "G14"],
        "THEN": "P2",
        "TREATMENT": "PA2",
        "MEDICATION": "OB2"
    }
}

def forward_chaining(fakta_awal):
    """
    Menerapkan metode Forward Chaining untuk diagnosis.
    Dimulai dari fakta (gejala) menuju konklusi (diagnosis).

    Args:
        fakta_awal (set): Set gejala yang dialami oleh pengguna.

    Returns:
        tuple: (diagnosis_code, diagnosis_name, treatment, medication) atau None jika tidak ada diagnosis.
    """
    # Menyalin fakta_awal menjadi basis fakta yang terus bertambah
    fakta_saat_ini = set(fakta_awal)
    
    # Menjaga loop tetap berjalan selama ada aturan baru yang berhasil diaktifkan
    changed = True
    while changed:
        changed = False
        
        # Iterasi melalui setiap aturan dalam basis pengetahuan
        for rule_code, rule in RULES.items():
            premis = rule["IF"]
            konklusi = rule["THEN"]
            
            # Cek apakah konklusi sudah ada di fakta_saat_ini
            if konklusi not in fakta_saat_ini:
                
                # Cek apakah semua premis (gejala) aturan terpenuhi oleh fakta_saat_ini
                if all(g in fakta_saat_ini for g in premis):
                    
                    fakta_saat_ini.add(konklusi)
                    changed = True
                    
                    diagnosis_name = PENYAKIT.get(konklusi)
                    treatment = PENANGANAN.get(rule["TREATMENT"])
                    medication = OBAT.get(rule["MEDICATION"])
                    
                    print(f"\n--- LOG INFERENSI ({rule_code}) ---")
                    print(f"Semua gejala ({', '.join(premis)}) terpenuhi.")
                    print(f"Kesimpulan: {diagnosis_name} ditambahkan ke basis fakta.")
                    print("---------------------------------")
                    
                    return (konklusi, diagnosis_name, treatment, medication)

    return None, "Tidak ada diagnosis yang cocok dengan aturan yang tersedia.", None, None


def input_gejala():
    """Mengambil input gejala dari pengguna."""
    fakta_pasien = set()
    print("=============================================")
    print("Sistem Pakar Diagnosa Flu dan Pilek")
    print("=============================================")
    print("Jawab 'y' (ya) atau 't' (tidak) untuk gejala yang Anda alami:")
    
    for kode, deskripsi in GEJALA.items():
        while True:
            jawaban = input(f"Apakah Anda mengalami '{deskripsi}' ({kode})? (y/t): ").lower()
            if jawaban in ['y', 't']:
                if jawaban == 'y':
                    fakta_pasien.add(kode)
                break
            else:
                print("Input tidak valid. Mohon jawab 'y' atau 't'.")
                
    return fakta_pasien

# --- PROGRAM UTAMA ---

if __name__ == "__main__":
    # 1. Input Gejala dari User
    gejala_input_user = input_gejala()

    # 2. Proses Inferensi
    kode_diagnosis, nama_diagnosis, penanganan, obat = forward_chaining(gejala_input_user)

    # 3. Tampilkan Hasil
    print("\n=============================================")
    print("             HASIL DIAGNOSIS SISTEM PAKAR            ")
    print("=============================================")

    if kode_diagnosis:
        print(f"Diagnosis Akhir: {nama_diagnosis} ({kode_diagnosis})")
        print("\n--- Penanganan Awal ---")
        print(penanganan)
        print("\n--- Saran Obat ---")
        print(obat)
    else:
        print(nama_diagnosis)

    print("=============================================")