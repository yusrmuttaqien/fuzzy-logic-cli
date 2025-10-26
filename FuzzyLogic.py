import matplotlib.pyplot as plt
import numpy as np

def fuzzy_procurement_logic(quality, cost, delivery_time, reliability):
    """
    Implementasi Logika Fuzzy untuk evaluasi pengadaan produk dan layanan.
    Menilai pemasok berdasarkan kualitas, biaya, waktu pengiriman dan keandalan.
    
    Parameter:
    - quality: Skor kualitas pemasok (0-100)
    - cost: Skor biaya pemasok (0-100, semakin tinggi semakin baik nilainya)
    - delivery_time: Skor waktu pengiriman (0-100, semakin tinggi semakin andal waktunya)
    - reliability: Skor keandalan pemasok (0-100)
    
    Mengembalikan:
    - Daftar dengan [low_score, medium_score, high_score] yang mewakili tingkat rekomendasi
    """

    # Fungsi keanggotaan untuk setiap variabel input
    
    # Fungsi keanggotaan kualitas
    def quality_poor(x):
        if x <= 30: return 1
        elif x > 30 and x < 60: return (60 - x)/30
        else: return 0
    
    def quality_good(x):
        if x <= 30 or x >= 80: return 0
        elif x > 30 and x <= 55: return (x - 30)/25
        elif x > 55 and x < 80: return (80 - x)/25
    
    def quality_excellent(x):
        if x <= 50: return 0
        elif x > 50 and x < 75: return (x - 50)/25
        else: return 1

    # Fungsi keanggotaan biaya (skor lebih tinggi berarti nilai/biaya lebih baik)
    def cost_low(x):
        if x <= 30: return 1
        elif x > 30 and x < 60: return (60 - x)/30
        else: return 0
    
    def cost_medium(x):
        if x <= 30 or x >= 80: return 0
        elif x > 30 and x <= 55: return (x - 30)/25
        elif x > 55 and x < 80: return (80 - x)/25
    
    def cost_high(x):
        if x <= 50: return 0
        elif x > 50 and x < 75: return (x - 50)/25
        else: return 1

    # Fungsi keanggotaan waktu pengiriman (skor lebih tinggi berarti lebih andal)
    def delivery_slow(x):
        if x <= 30: return 1
        elif x > 30 and x < 60: return (60 - x)/30
        else: return 0
    
    def delivery_medium(x):
        if x <= 30 or x >= 80: return 0
        elif x > 30 and x <= 55: return (x - 30)/25
        elif x > 55 and x < 80: return (80 - x)/25
    
    def delivery_fast(x):
        if x <= 50: return 0
        elif x > 50 and x < 75: return (x - 50)/25
        else: return 1

    # Fungsi keanggotaan keandalan
    def reliability_low(x):
        if x <= 30: return 1
        elif x > 30 and x < 60: return (60 - x)/30
        else: return 0
    
    def reliability_medium(x):
        if x <= 30 or x >= 80: return 0
        elif x > 30 and x <= 55: return (x - 30)/25
        elif x > 55 and x < 80: return (80 - x)/25
    
    def reliability_high(x):
        if x <= 50: return 0
        elif x > 50 and x < 75: return (x - 50)/25
        else: return 1

    # Fungsi keanggotaan output untuk tingkat rekomendasi pengadaan
    def recommendation_low():
        return max(
            min(quality_poor(quality), cost_low(cost)),  # Kualitas buruk + biaya rendah tetap menghasilkan rekomendasi rendah
            min(quality_poor(quality), reliability_low(reliability)),
            min(delivery_slow(delivery_time), reliability_low(reliability))
        )
    
    def recommendation_medium():
        return max(
            min(quality_good(quality), cost_medium(cost)),
            min(quality_good(quality), delivery_medium(delivery_time)),
            min(reliability_medium(reliability), cost_medium(cost)),
            min(quality_poor(quality), cost_high(cost))  # Bahkan dengan kualitas buruk, jika biaya sangat tinggi, rekomendasi menengah
        )
    
    def recommendation_high():
        return max(
            min(quality_excellent(quality), cost_high(cost), reliability_high(reliability)),
            min(quality_excellent(quality), delivery_fast(delivery_time)),
            min(reliability_high(reliability), delivery_fast(delivery_time), cost_medium(cost))
        )
    
    return [recommendation_low(), recommendation_medium(), recommendation_high()]


def visualize_membership_functions():
    """
    Memvisualisasikan fungsi keanggotaan untuk setiap variabel input dan tingkat rekomendasi output.
    """
    # Membuat subplot
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Fungsi Keanggotaan Logika Fuzzy untuk Pengadaan Produk dan Layanan', fontsize=16)
    
    # Mendefinisikan rentang sumbu x untuk setiap variabel
    x_quality = np.linspace(0, 100, 400)
    x_cost = np.linspace(0, 100, 400)
    x_delivery = np.linspace(0, 100, 400)
    x_reliability = np.linspace(0, 100, 400)
    
    # Menghitung nilai keanggotaan untuk kualitas
    quality_poor_vals = [1 if x <= 30 else (60 - x)/30 if 30 < x < 60 else 0 for x in x_quality]
    quality_good_vals = [0 if x <= 30 or x >= 80 else (x - 30)/25 if 30 < x <= 55 else (80 - x)/25 for x in x_quality]
    quality_excellent_vals = [0 if x <= 50 else (x - 50)/25 if 50 < x < 75 else 1 for x in x_quality]
    
    # Plot fungsi keanggotaan kualitas
    ax1.plot(x_quality, quality_poor_vals, label='Buruk', linestyle='--')
    ax1.plot(x_quality, quality_good_vals, label='Baik', linestyle='-.')
    ax1.plot(x_quality, quality_excellent_vals, label='Sangat Baik')
    ax1.set_title('Fungsi Keanggotaan Kualitas')
    ax1.set_xlabel('Skor Kualitas')
    ax1.set_ylabel('Nilai Keanggotaan')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Menghitung nilai keanggotaan untuk biaya
    cost_low_vals = [1 if x <= 30 else (60 - x)/30 if 30 < x < 60 else 0 for x in x_cost]
    cost_medium_vals = [0 if x <= 30 or x >= 80 else (x - 30)/25 if 30 < x <= 55 else (80 - x)/25 for x in x_cost]
    cost_high_vals = [0 if x <= 50 else (x - 50)/25 if 50 < x < 75 else 1 for x in x_cost]
    
    # Plot fungsi keanggotaan biaya
    ax2.plot(x_cost, cost_low_vals, label='Rendah', linestyle='--')
    ax2.plot(x_cost, cost_medium_vals, label='Sedang', linestyle='-.')
    ax2.plot(x_cost, cost_high_vals, label='Tinggi')
    ax2.set_title('Fungsi Keanggotaan Biaya')
    ax2.set_xlabel('Skor Efektivitas Biaya')
    ax2.set_ylabel('Nilai Keanggotaan')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # Menghitung nilai keanggotaan untuk waktu pengiriman
    delivery_slow_vals = [1 if x <= 30 else (60 - x)/30 if 30 < x < 60 else 0 for x in x_delivery]
    delivery_medium_vals = [0 if x <= 30 or x >= 80 else (x - 30)/25 if 30 < x <= 55 else (80 - x)/25 for x in x_delivery]
    delivery_fast_vals = [0 if x <= 50 else (x - 50)/25 if 50 < x < 75 else 1 for x in x_delivery]
    
    # Plot fungsi keanggotaan waktu pengiriman
    ax3.plot(x_delivery, delivery_slow_vals, label='Lambat', linestyle='--')
    ax3.plot(x_delivery, delivery_medium_vals, label='Sedang', linestyle='-.')
    ax3.plot(x_delivery, delivery_fast_vals, label='Cepat')
    ax3.set_title('Fungsi Keanggotaan Waktu Pengiriman')
    ax3.set_xlabel('Skor Keandalan Waktu Pengiriman')
    ax3.set_ylabel('Nilai Keanggotaan')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # Menghitung nilai keanggotaan untuk keandalan
    reliability_low_vals = [1 if x <= 30 else (60 - x)/30 if 30 < x < 60 else 0 for x in x_reliability]
    reliability_medium_vals = [0 if x <= 30 or x >= 80 else (x - 30)/25 if 30 < x <= 55 else (80 - x)/25 for x in x_reliability]
    reliability_high_vals = [0 if x <= 50 else (x - 50)/25 if 50 < x < 75 else 1 for x in x_reliability]
    
    # Plot fungsi keanggotaan keandalan
    ax4.plot(x_reliability, reliability_low_vals, label='Rendah', linestyle='--')
    ax4.plot(x_reliability, reliability_medium_vals, label='Sedang', linestyle='-.')
    ax4.plot(x_reliability, reliability_high_vals, label='Tinggi')
    ax4.set_title('Fungsi Keanggotaan Keandalan')
    ax4.set_xlabel('Skor Keandalan')
    ax4.set_ylabel('Nilai Keanggotaan')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()


def visualize_recommendation_levels():
    """
    Memvisualisasikan fungsi keanggotaan output untuk tingkat rekomendasi.
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    x = np.linspace(0, 1, 400)
    low_vals = [1 if val <= 0.3 else (0.6 - val)/0.3 if 0.3 < val < 0.6 else 0 for val in x]
    medium_vals = [0 if val <= 0.3 or val >= 0.8 else (val - 0.3)/0.3 if 0.3 < val <= 0.5 else (0.8 - val)/0.3 for val in x]
    high_vals = [0 if val <= 0.5 else (val - 0.5)/0.3 if 0.5 < val < 0.8 else 1 for val in x]
    
    ax.plot(x, low_vals, label='Rekomendasi Rendah', linestyle='--')
    ax.plot(x, medium_vals, label='Rekomendasi Sedang', linestyle='-.')
    ax.plot(x, high_vals, label='Rekomendasi Tinggi')
    
    ax.set_title('Fungsi Keanggotaan Output untuk Tingkat Rekomendasi')
    ax.set_xlabel('Skor Rekomendasi')
    ax.set_ylabel('Nilai Keanggotaan')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

if __name__ == '__main__':
    import sys
    
    # Periksa apakah matplotlib tersedia
    try:
        import matplotlib.pyplot as plt
        matplotlib_available = True
    except ImportError:
        matplotlib_available = False
        print("Matplotlib tidak ditemukan. Instal dengan 'pip install matplotlib' untuk fitur visualisasi.")
    
    # Periksa argumen baris perintah
    if len(sys.argv) > 1:
        if sys.argv[1] == "--visualize" and matplotlib_available:
            print("Menghasilkan visualisasi untuk fungsi keanggotaan...")
            visualize_membership_functions()
            visualize_recommendation_levels()
        elif sys.argv[1] == "--test":
            # Kasus uji untuk evaluasi pemasok
            print("Evaluasi Pengadaan Produk dan Layanan menggunakan Logika Fuzzy")
            print("="*60)
            
            # Uji profil pemasok yang berbeda
            suppliers = [
                {"name": "Pemasok A", "quality": 85, "cost": 70, "delivery_time": 90, "reliability": 85},
                {"name": "Pemasok B", "quality": 45, "cost": 85, "delivery_time": 60, "reliability": 75},
                {"name": "Pemasok C", "quality": 90, "cost": 60, "delivery_time": 70, "reliability": 90},
                {"name": "Pemasok D", "quality": 30, "cost": 40, "delivery_time": 50, "reliability": 30}
            ]
            
            for supplier in suppliers:
                result = fuzzy_procurement_logic(
                    supplier["quality"], 
                    supplier["cost"], 
                    supplier["delivery_time"], 
                    supplier["reliability"]
                )
                
                print(f'Pemasok: {supplier["name"]}')
                print(f'  Kualitas: {supplier["quality"]}, Biaya: {supplier["cost"]}, Waktu Pengiriman: {supplier["delivery_time"]}, Keandalan: {supplier["reliability"]}')
                print(f'  Rekomendasi --> Rendah: {result[0]:.3f}, Sedang: {result[1]:.3f}, Tinggi: {result[2]:.3f}')
                
                max_recommendation = max(result)
                if result.index(max_recommendation) == 0:
                    level = "Rendah"
                elif result.index(max_recommendation) == 1:
                    level = "Sedang"
                else:
                    level = "Tinggi"
                    
                print(f'  Tingkat Rekomendasi Keseluruhan: {level} ({max_recommendation:.3f})')
                print()
        else:
            print("Penggunaan: python FuzzyLogic.py [--visualize | --test]")
            print("  --visualize : Tampilkan grafik fungsi keanggotaan")
            print("  --test      : Jalankan uji evaluasi pemasok")
            print("  Tanpa argumen: Jalankan kedua visualisasi dan uji jika matplotlib tersedia")
    else:
        # Perilaku default: jalankan uji dan tampilkan visualisasi jika matplotlib tersedia
        print("Evaluasi Pengadaan Produk dan Layanan menggunakan Logika Fuzzy")
        print("="*60)
        
        # Uji profil pemasok yang berbeda
        suppliers = [
            {"name": "Pemasok A", "quality": 85, "cost": 70, "delivery_time": 90, "reliability": 85},
            {"name": "Pemasok B", "quality": 45, "cost": 85, "delivery_time": 60, "reliability": 75},
            {"name": "Pemasok C", "quality": 90, "cost": 60, "delivery_time": 70, "reliability": 90},
            {"name": "Pemasok D", "quality": 30, "cost": 40, "delivery_time": 50, "reliability": 30}
        ]
        
        for supplier in suppliers:
            result = fuzzy_procurement_logic(
                supplier["quality"], 
                supplier["cost"], 
                supplier["delivery_time"], 
                supplier["reliability"]
            )
            
            print(f'Pemasok: {supplier["name"]}')
            print(f'  Kualitas: {supplier["quality"]}, Biaya: {supplier["cost"]}, Waktu Pengiriman: {supplier["delivery_time"]}, Keandalan: {supplier["reliability"]}')
            print(f'  Rekomendasi --> Rendah: {result[0]:.3f}, Sedang: {result[1]:.3f}, Tinggi: {result[2]:.3f}')
            
            max_recommendation = max(result)
            if result.index(max_recommendation) == 0:
                level = "Rendah"
            elif result.index(max_recommendation) == 1:
                level = "Sedang"
            else:
                level = "Tinggi"
                
            print(f'  Tingkat Rekomendasi Keseluruhan: {level} ({max_recommendation:.3f})')
            print()
        
        if matplotlib_available:
            print("\nMenghasilkan visualisasi untuk fungsi keanggotaan...")
            visualize_membership_functions()
            visualize_recommendation_levels()
        else:
            print("\nMatplotlib tidak ditemukan. Instal dengan 'pip install matplotlib' untuk melihat visualisasi.")