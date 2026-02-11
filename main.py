import time
import random
import sys

# ASCII ART
ASCII_LOGO = """
╔════════════════════════════════════════════════════════════╗
║         🌊 PULAU ARUNIKA: MISTERI KRISTAL CAHAYA 🌊       ║
║                  PETUALAANGAN YANG MEMILIH                 ║
╚════════════════════════════════════════════════════════════╝
"""

ASCII_WIN = """
    @@@@@@@@
   @@@@@@@@@@
  @@@@@@@@@@@@
  @@@  ★  @@@  ← KEMENANGAN!
  @@@@@@@@@@@@
   @@@@@@@@@@
    @@@@@@@@
"""

ASCII_LOSE = """
    💀💀💀
  💀 KALAH 💀
    💀💀💀
"""

ASCII_CRYSTAL = """
    ◆ ◇ ◆
   ◇ ◆ ◇ ◆
  ◆ KRISTAL ◆
   ◇ ◆ ◇ ◆
    ◆ ◇ ◆
"""

ASCII_ISLAND = """
     △ △
    △△△△△
   ▓▓▓▓▓▓▓▓▓
   ≈ PULAU ≈
   ≈≈≈≈≈≈≈≈≈
"""

# FUNGSI DRAMATIS
def cetak_lambat(text, delay=0.05):
    """Cetak text dengan efek dramatis (lambat)"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def cetak_headline(text):
    """Cetak headline dengan delay yang lebih panjang"""
    print("\n" + "="*60)
    cetak_lambat(text, delay=0.03)
    print("="*60 + "\n")

def tunggu_input(prompt):
    """Input dengan jeda sebelumnya"""
    time.sleep(0.5)
    return input(prompt)

# PROLOG
def prolog():
    """Cerita pembuka yang dramatis"""
    cetak_headline("🌊 PROLOG: BADAI YANG MEMILIH")
    
    cetak_lambat("Langit berubah gelap lebih cepat dari biasanya.", 0.04)
    time.sleep(1)
    
    cetak_lambat("Aren berdiri di geladak kapal kecilnya ketika angin tiba-tiba berhenti.", 0.04)
    time.sleep(1)
    
    cetak_lambat("Laut yang tadi bergelombang kini diam... terlalu diam.", 0.04)
    time.sleep(1)
    
    cetak_lambat("Dalam keheningan itu, cahaya biru muncul dari bawah permukaan air...", 0.04)
    print(ASCII_CRYSTAL)
    time.sleep(2)
    
    cetak_lambat("⚡ PETIR MENYAMBAR!", 0.1)
    time.sleep(0.5)
    cetak_lambat("💧 OMBAK MENELAN KAPAL...", 0.1)
    time.sleep(0.5)
    cetak_lambat("🌀 KESADARAN HILANG...", 0.1)
    time.sleep(2)
    
    cetak_headline("⟡ AREN TERBANGUN DI TEPI PANTAI ⟡")
    
    cetak_lambat("Pasir hitam di bawah. Langit cerah di atas.", 0.04)
    time.sleep(1)
    
    cetak_lambat("Tidak ada badai. Tidak ada kapal. Hanya suara angin yang berbisik.", 0.04)
    time.sleep(1)
    
    print(ASCII_ISLAND)
    time.sleep(1)
    
    cetak_lambat("Di tangannya... sebuah PECAHAN KRISTAL KECIL yang memancarkan cahaya redup.", 0.04)
    print(ASCII_CRYSTAL)
    time.sleep(2)
    
    cetak_lambat("`\"Pulau ini tidak menerima tamu... kecuali yang dipilih.\"`", 0.04)
    time.sleep(1)
    
    cetak_lambat("ⓘ Suara itu... datang dari dalam kristal.", 0.04)
    time.sleep(1)
    
    cetak_lambat("Saat ia berdiri, hanya ada satu arah untuk melangkah:", 0.04)
    cetak_lambat("→ MEMASUKI HUTAN LEBAT", 0.05)
    time.sleep(2)

# GAME LOGIC
def game_utama():
    """Main game loop"""
    print(ASCII_LOGO)
    time.sleep(1)
    
    # Intro
    tunggu_input("\n[Tekan ENTER untuk memulai...]")
    prolog()
    
    # Profile pemain
    cetak_headline("🎮 PROFIL PETUALANG")
    print("Nama karakter: Aren")
    nyawa = 100
    corruption = 0
    fragmen_terkumpul = 0
    ending_path = None
    
    print(f"❤️  Nyawa: {nyawa}/100")
    print(f"🔴 Korupsi: {corruption}%")
    print(f"✨ Fragmen Kristal: {fragmen_terkumpul}/3")
    time.sleep(1)
    
    tunggu_input("\n[Tekan ENTER untuk memulai petualangan...]")
    
    # SCENE 1: Lembah vs Gunung
    while True:
        cetak_headline("📍 PERTIGAAN PERTAMA")
        cetak_lambat("Aren berdiri di depan dua jalur:", 0.04)
        print()
        print("1️⃣  LEMBAH CODING - Terlihat aman, tapi gelap")
        print("    (Moral: Netral, Risk: Rendah)")
        print()
        print("2️⃣  GUNUNG BUG - Menantang, penuh kejutan")
        print("    (Moral: Berani, Risk: Tinggi)")
        print()
        
        pilihan = tunggu_input("Pilih jalur (1/2): ")
        
        if pilihan == "1":
            cetak_headline("🌿 LEMBAH CODING")
            cetak_lambat("Aren memilih jalur yang lebih aman.", 0.04)
            time.sleep(1)
            
            if random.random() < 0.6:  # 60% success
                cetak_lambat("Di tengah lembah, ia menemukan...", 0.04)
                print(ASCII_CRYSTAL)
                cetak_lambat("✨ FRAGMEN KRISTAL PERTAMA DITEMUKAN!", 0.05)
                fragmen_terkumpul += 1
                print(f"Fragmen: {fragmen_terkumpul}/3")
                time.sleep(1)
            else:
                cetak_lambat("Tiba-tiba... MAKHLUK BAYANGAN menyerang!", 0.05)
                print(ASCII_LOSE)
                cetak_lambat("Aren mengalami luka serius...", 0.04)
                nyawa -= 20
                corruption += 10
                print(f"❤️  Nyawa: {nyawa}/100")
                print(f"🔴 Korupsi: {corruption}%")
                time.sleep(1)
            break
            
        elif pilihan == "2":
            cetak_headline("⛏️  GUNUNG BUG")
            cetak_lambat("Aren memilih jalur yang menantang.", 0.04)
            time.sleep(1)
            
            if random.random() < 0.5:  # 50% success
                cetak_lambat("Setelah panjat membahayakan, Aren menemukan...", 0.04)
                print(ASCII_CRYSTAL)
                cetak_lambat("✨ FRAGMEN KRISTAL PERTAMA DITEMUKAN!", 0.05)
                fragmen_terkumpul += 1
                corruption += 5
                print(f"Fragmen: {fragmen_terkumpul}/3")
                print(f"🔴 Korupsi: {corruption}%")
                time.sleep(1)
            else:
                cetak_lambat("⚠️  BATU BESAR JATUH!", 0.05)
                print(ASCII_LOSE)
                cetak_lambat("Aren terjatuh dan terluka parah...", 0.04)
                nyawa -= 30
                corruption += 15
                print(f"❤️  Nyawa: {nyawa}/100")
                print(f"🔴 Korupsi: {corruption}%")
                time.sleep(1)
            break
        else:
            cetak_lambat("Pilihan tidak valid! Coba lagi.", 0.04)
    
    # CHECK: Nyawa 0 = Game Over
    if nyawa <= 0:
        cetak_headline("☠️  GAME OVER - AREN KALAH")
        cetak_lambat("Kristal cahaya padam di tangan Aren...", 0.04)
        print(ASCII_LOSE)
        cetak_lambat("Petualangan berakhir di sini.", 0.05)
        time.sleep(1)
        return
    
    # SCENE 2: Dialog dengan Roh Penjaga
    cetak_headline("🌳 PERTEMUAN DENGAN ROH PENJAGA")
    cetak_lambat("Dari balik pohon besar, muncul sosok bersinar semi-transparan...", 0.04)
    time.sleep(1)
    
    cetak_lambat("`\"Akhirnya ada yang tiba...\"`", 0.04)
    cetak_lambat("`\"Aku adalah penjaga hutan ini. Pulau Arunika memilihmu.\"` ", 0.04)
    cetak_lambat("`\"Tapi... setiap pilihan memiliki harga.\"`", 0.04)
    time.sleep(1)
    
    print()
    print("1️⃣  'Aku hanya ingin pulang ke rumah!'")
    print("    → Jalur: PULANG DENGAN HARGA (Egois)")
    print()
    print("2️⃣  'Ceritakan kepadaku tentang pulau ini.'")
    print("    → Jalur: PENJAGA BARU (Baik)")
    print()
    print("3️⃣  'Berikan kepadaku kekuatan Kristal!'")
    print("    → Jalur: KEKUATAN ABSOLUT (Jahat)")
    print()
    
    pilihan_jalur = tunggu_input("Pilih respon (1/2/3): ")
    
    if pilihan_jalur == "1":
        ending_path = "PULANG"
        jalur_pulang(nyawa, corruption, fragmen_terkumpul)
    elif pilihan_jalur == "2":
        ending_path = "PENJAGA"
        jalur_penjaga_baru(nyawa, corruption, fragmen_terkumpul)
    elif pilihan_jalur == "3":
        ending_path = "KEKUATAN"
        jalur_kekuatan_absolut(nyawa, corruption, fragmen_terkumpul)
    else:
        cetak_lambat("Pilihan tidak valid! Memulai ulang...", 0.04)
        return
    
    # PLAY AGAIN?
    cetak_headline("🎮 PERMAINAN SELESAI")
    tanya = tunggu_input("Main lagi? (y/n): ").lower()
    if tanya == "y":
        print("\n\n")
        game_utama()
    else:
        cetak_lambat("Terima kasih telah bermain! Sampai jumpa kembali di Pulau Arunika.", 0.04)
        print(ASCII_LOGO)

# ENDING JALUR 1: PULANG DENGAN HARGA
def jalur_pulang(nyawa, corruption, fragmen):
    """Ending egois - Aren hanya ingin pulang"""
    cetak_headline("😤 JALUR: PULANG DENGAN HARGA")
    cetak_lambat("Aren mengabaikan peringatan penjaga.", 0.04)
    cetak_lambat("Ia hanya fokus mengumpulkan 3 Fragmen Kristal...", 0.04)
    time.sleep(1)
    
    cetak_lambat("Setelah perjalanan keras, Aren berhasil mengumpulkan semuanya.", 0.04)
    print(ASCII_CRYSTAL)
    time.sleep(1)
    
    cetak_lambat("💔 Tapi harganya... ROH PENJAGA HARUS MENGORBANKAN DIRINYA.", 0.05)
    time.sleep(1)
    
    cetak_lambat("Portal cahaya terbuka. Aren kembali ke kapalnya.", 0.04)
    cetak_lambat("✅ MISI BERHASIL - Aren pulang ke rumah.", 0.05)
    time.sleep(1)
    
    cetak_headline("❌ TAPI...", 0.04)
    cetak_lambat("Pulau Arunika mulai runtuh. Kristal cahaya hilang.", 0.04)
    cetak_lambat("Dunia nyata pun mulai mengalami fenomena aneh...", 0.04)
    time.sleep(1)
    
    print(ASCII_LOSE)
    cetak_lambat("🔴 ENDING: KEMENANGAN EMAS YANG PAHIT - 40%", 0.05)
    time.sleep(2)

# ENDING JALUR 2: PENJAGA BARU
def jalur_penjaga_baru(nyawa, corruption, fragmen):
    """Ending baik - Aren menjadi penjaga baru"""
    cetak_headline("💚 JALUR: PENJAGA BARU (TRUE ENDING)")
    cetak_lambat("Aren mendengarkan cerita penjaga dengan seksama.", 0.04)
    cetak_lambat("Ia memahami bahwa Pulau Arunika adalah mahkluk hidup.", 0.04)
    time.sleep(1)
    
    cetak_lambat("Dengan hati yang tulus, Aren membantu roh-roh yang terjebak.", 0.04)
    cetak_lambat("Ia menyelesaikan teka-teki tanpa merusak alam.", 0.04)
    time.sleep(1)
    
    cetak_lambat("Makhluk Bayangan pun ia sucikan, bukan bunuh.", 0.04)
    cetak_lambat("Ternyata itu adalah penjaga lama yang gagal.", 0.04)
    time.sleep(1)
    
    print(ASCII_WIN)
    cetak_lambat("✨ Kristal cahaya memancarkan cahaya terang.", 0.05)
    time.sleep(1)
    
    cetak_lambat("Aren memilih untuk tinggal di Pulau Arunika.", 0.04)
    cetak_lambat("Ia menjadi penjaga baru Kristal Cahaya.", 0.04)
    cetak_lambat("Pulau kembali damai. Dunia kembali seimbang.", 0.04)
    time.sleep(1)
    
    cetak_headline("💫 ENDING: PENJAGA CAHAYA - 100%", 0.05)
    time.sleep(2)

# ENDING JALUR 3: KEKUATAN ABSOLUT
def jalur_kekuatan_absolut(nyawa, corruption, fragmen):
    """Ending jahat - Aren dikuasai oleh ambisi"""
    cetak_headline("🔥 JALUR: KEKUATAN ABSOLUT")
    cetak_lambat("Kristal cahaya merespons keserakahan Aren.", 0.04)
    cetak_lambat("Kekuatan besar mengalir ke dalamnya...", 0.04)
    time.sleep(1)
    
    cetak_lambat("Aren mengalahkan semua musuh dengan brutal.", 0.05)
    cetak_lambat("Makhluk Bayangan? DIHANCURKAN!", 0.05)
    cetak_lambat("Penjaga hutan? DIREDAM!", 0.05)
    time.sleep(1)
    
    cetak_lambat("Kristal memperbesar ambisi dalam hati Aren.", 0.04)
    cetak_lambat("Ia kembali ke dunia luar dengan kekuatan supranatural.", 0.04)
    time.sleep(1)
    
    print(ASCII_LOSE)
    cetak_lambat("Dalam adegan akhir... matanya bersinar BIRU.", 0.05)
    cetak_lambat("Aren bukan lagi manusia sepenuhnya.", 0.05)
    time.sleep(2)
    
    cetak_headline("⚫ ENDING: TERKUTUK - 0%", 0.05)
    time.sleep(2)

if __name__ == "__main__":
    game_utama()

