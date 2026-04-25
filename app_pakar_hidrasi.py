from flask import Flask, render_template, request, session
import os

BASEDIR = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=os.path.join(BASEDIR, 'templates'))
app.secret_key = 'secret_key_sistem_pakar_hidrasi_2024'

questions = [
    {"id": 1, "text": "Berapa gelas air putih yang Anda minum dalam sehari?", "options": [
        {"text": "Kurang dari 4 gelas", "value": 20},
        {"text": "4-6 gelas", "value": 50},
        {"text": "7-8 gelas", "value": 80},
        {"text": "Lebih dari 8 gelas", "value": 100}
    ]},
    {"id": 2, "text": "Seberapa sering Anda merasa haus?", "options": [
        {"text": "Sangat sering, hampir sepanjang waktu", "value": 20},
        {"text": "Cukup sering", "value": 50},
        {"text": "Jarang", "value": 80},
        {"text": "Hampir tidak pernah", "value": 100}
    ]},
    {"id": 3, "text": "Warna urine Anda biasanya?", "options": [
        {"text": "Kuning tua / oranye", "value": 20},
        {"text": "Kuning agak pekat", "value": 50},
        {"text": "Kuning jernih", "value": 80},
        {"text": "Bening seperti air", "value": 100}
    ]},
    {"id": 4, "text": "Seberapa sering Anda berolahraga dalam seminggu?", "options": [
        {"text": "Tidak pernah", "value": 100},
        {"text": "1-2 kali", "value": 80},
        {"text": "3-4 kali", "value": 50},
        {"text": "5 kali atau lebih", "value": 20}
    ]},
    {"id": 5, "text": "Durasi olahraga Anda setiap kali?", "options": [
        {"text": "Tidak olahraga", "value": 100},
        {"text": "Kurang dari 30 menit", "value": 80},
        {"text": "30-60 menit", "value": 50},
        {"text": "Lebih dari 60 menit", "value": 20}
    ]},
    {"id": 6, "text": "Apakah Anda sering berkeringat banyak?", "options": [
        {"text": "Sangat sering", "value": 30},
        {"text": "Cukup sering", "value": 50},
        {"text": "Jarang", "value": 80},
        {"text": "Tidak pernah", "value": 100}
    ]},
    {"id": 7, "text": "Apakah Anda sering merasa mulut kering?", "options": [
        {"text": "Selalu", "value": 20},
        {"text": "Sering", "value": 40},
        {"text": "Kadang-kadang", "value": 70},
        {"text": "Tidak pernah", "value": 100}
    ]},
    {"id": 8, "text": "Apakah Anda sering merasa pusing?", "options": [
        {"text": "Sangat sering", "value": 20},
        {"text": "Sering", "value": 45},
        {"text": "Jarang", "value": 75},
        {"text": "Tidak pernah", "value": 100}
    ]},
    {"id": 9, "text": "Seberapa lelah yang Anda rasakan dalam sehari-hari?", "options": [
        {"text": "Sangat lelah", "value": 30},
        {"text": "Cukup lelah", "value": 50},
        {"text": "Normal", "value": 80},
        {"text": "Sangat bugar", "value": 100}
    ]},
    {"id": 10, "text": "Apakah Anda sering mengalami sakit kepala?", "options": [
        {"text": "Sangat sering", "value": 25},
        {"text": "Sering", "value": 45},
        {"text": "Jarang", "value": 75},
        {"text": "Tidak pernah", "value": 100}
    ]},
    {"id": 11, "text": "Apakah kulit Anda terasa kering?", "options": [
        {"text": "Sangat kering", "value": 30},
        {"text": "Agak kering", "value": 55},
        {"text": "Normal", "value": 80},
        {"text": "Lembab", "value": 100}
    ]},
    {"id": 12, "text": "Seberapa sering Anda minum kopi atau teh?", "options": [
        {"text": "Lebih dari 4 cangkir per hari", "value": 30},
        {"text": "2-4 cangkir per hari", "value": 55},
        {"text": "1 cangkir per hari", "value": 80},
        {"text": "Jarang atau tidak pernah", "value": 100}
    ]},
    {"id": 13, "text": "Apakah Anda mengonsumsi minuman manis bersoda?", "options": [
        {"text": "Setiap hari", "value": 35},
        {"text": "3-5 kali per minggu", "value": 55},
        {"text": "1-2 kali per minggu", "value": 80},
        {"text": "Jarang atau tidak pernah", "value": 100}
    ]},
    {"id": 14, "text": "Apakah Anda sedang dalam kondisi sakit (demam, diare, muntah)?", "options": [
        {"text": "Ya, sedang", "value": 20},
        {"text": "Baru saja sembuh", "value": 50},
        {"text": "Tidak", "value": 100}
    ]},
    {"id": 15, "text": "Seberapa sering Anda buang air kecil?", "options": [
        {"text": "Kurang dari 3 kali per hari", "value": 25},
        {"text": "3-5 kali per hari", "value": 60},
        {"text": "6-8 kali per hari", "value": 85},
        {"text": "Lebih dari 8 kali per hari", "value": 100}
    ]},
    {"id": 16, "text": "Di mana lokasi kerja Anda sehari-hari?", "options": [
        {"text": "Luar ruangan (panas/terik)", "value": 40},
        {"text": "Dalam ruangan ber-AC", "value": 80},
        {"text": "Campuran keduanya", "value": 65}
    ]},
    {"id": 17, "text": "Apakah Anda mengonsumsi suplemen atau vitamin?", "options": [
        {"text": "Tidak", "value": 80},
        {"text": "Kadang-kadang", "value": 90},
        {"text": "Ya, rutin", "value": 100}
    ]},
    {"id": 18, "text": "Bagaimana pola makan Anda sehari-hari?", "options": [
        {"text": "Banyak makanan asin atau berminyak", "value": 40},
        {"text": "Cukup seimbang", "value": 70},
        {"text": "Banyak buah dan sayur", "value": 100}
    ]},
    {"id": 19, "text": "Apakah Anda sering begadang?", "options": [
        {"text": "Sering (setiap hari)", "value": 40},
        {"text": "Kadang-kadang", "value": 70},
        {"text": "Jarang atau tidak pernah", "value": 100}
    ]},
    {"id": 20, "text": "Bagaimana tingkat energi Anda sepanjang hari?", "options": [
        {"text": "Sangat rendah", "value": 25},
        {"text": "Rendah", "value": 50},
        {"text": "Cukup baik", "value": 75},
        {"text": "Sangat baik", "value": 100}
    ]}
]

def hitung_skor_hidrasi(jawaban):
    total_skor = 0
    total_bobot = 0
    
    for i in range(1, 21):
        if str(i) in jawaban:
            total_skor += int(jawaban[str(i)])
            total_bobot += 100
    
    if total_bobot == 0:
        return 0
    return (total_skor / total_bobot) * 100

def tentukan_status_dan_rekomendasi(skor):
    if skor >= 85:
        return {
            "status": "Sangat Terhidrasi",
            "warna": "success",
            "rekomendasi": """
            <strong>✓ Status Optimal - Lanjutkan!</strong><br><br>
            Tingkat hidrasi tubuh Anda berada pada kondisi sangat baik. Pertahankan kebiasaan minum air putih secara konsisten.<br><br>
            <strong>Rekomendasi Detail:</strong>
            <ul style="margin-left: 1rem; margin-top: 0.5rem;">
                <li>Lanjutkan konsumsi <strong>8-10 gelas air putih per hari</strong> (2-3 liter)</li>
                <li>Tingkatkan asupan air sebelum, selama, dan sesudah berolahraga</li>
                <li>Perbanyak konsumsi buah dan sayur berair seperti mentimun, semangka, jeruk</li>
                <li>Batasi minuman berkafein dan bersoda yang dapat mengurangi kadar hidrasi</li>
                <li>Minum air hangat di pagi hari setelah bangun tidur untuk memicu metabolisme</li>
                <li>Pantau warna urine - harus tetap jernih atau kuning pucat</li>
            </ul><br>
            <strong>Manfaat yang Anda Rasakan:</strong>
            <ul style="margin-left: 1rem;">
                <li>Kulit tampak lebih cerah dan lembab</li>
                <li>Energi dan daya konsentrasi meningkat sepanjang hari</li>
                <li>Sistem pencernaan berfungsi optimal</li>
                <li>Daya tahan tubuh terhadap penyakit lebih baik</li>
            </ul>
            """,
            "pesan": """
            Tubuh Anda dalam kondisi prima. Fungsi kognitif, metabolisme, dan sistem imun bekerja optimal. 
            Teruskan pola hidup sehat Anda dan jadilah teladan bagi keluarga dalam menjaga hidrasi tubuh.
            """
        }
    elif skor >= 70:
        return {
            "status": "Terhidrasi Baik",
            "warna": "success",
            "rekomendasi": """
            <strong>✓ Status Baik - Perhatikan Detail</strong><br><br>
            Tingkat hidrasi Anda dalam kategori baik, namun masih ada ruang untuk optimasi.<br><br>
            <strong>Rekomendasi Detail:</strong>
            <ul style="margin-left: 1rem; margin-top: 0.5rem;">
                <li>Pertahankan pola minum saat ini dan tingkatkan 1-2 gelas lagi per hari</li>
                <li><strong>Sangat penting:</strong> Tambah asupan air saat berolahraga atau cuaca panas</li>
                <li>Atur pengingat minum setiap 2 jam untuk konsistensi</li>
                <li>Minum air segera setelah merasa haus (jangan menunggu terlalu lama)</li>
                <li>Mulai hari dengan segelas air hangat sebagai rutinitas</li>
                <li>Perhatikan kondisi setelah berolahraga - tambah minum 1-2 gelas</li>
            </ul><br>
            <strong>Tanda-tanda Perlu Ditingkatkan:</strong>
            <ul style="margin-left: 1rem;">
                <li>Jika merasa sering haus di siang hari</li>
                <li>Jika urine mulai berwarna kuning atau kuning tua</li>
                <li>Jika merasakan kelelahan yang tidak biasa</li>
            </ul>
            """,
            "pesan": """
            Kebutuhan cairan tubuh Anda terpenuhi dengan cukup baik. Terus jaga keseimbangan cairan harian dengan 
            meningkatkan sedikit asupan air dan lebih peka terhadap sinyal-sinyal tubuh yang memerlukan hidrasi ekstra.
            """
        }
    elif skor >= 55:
        return {
            "status": "Cukup Terhidrasi",
            "warna": "warning",
            "rekomendasi": """
            <strong>⚠ Status Cukup - Perlu Perhatian Lebih</strong><br><br>
            Hidrasi Anda cukup namun ada indikasi bahwa tubuh memerlukan lebih banyak cairan. Mulai ambil tindakan sekarang.<br><br>
            <strong>Rekomendasi Detail:</strong>
            <ul style="margin-left: 1rem; margin-top: 0.5rem;">
                <li>Tingkatkan frekuensi minum menjadi <strong>2-3 gelas lagi per hari</strong> secara bertahap</li>
                <li>Targetkan minimal 7-8 gelas air putih per hari (2 liter)</li>
                <li>Kurangi secara signifikan minuman berkafein (kopi, teh) yang meningkatkan dehidrasi</li>
                <li>Hindari atau kurangi minuman bersoda dan beralkohol</li>
                <li>Minum air sebelum merasa haus - jangan tunggu sinyal haus</li>
                <li>Bawa botol air kemana-mana sebagai pengingat untuk minum</li>
                <li>Konsumsi buah dan sayur berair setiap hari (minimal 3-5 porsi)</li>
            </ul><br>
            <strong>Gejala yang Perlu Diwaspadai:</strong>
            <ul style="margin-left: 1rem;">
                <li>Sering merasa haus tetapi belum minum cukup</li>
                <li>Urine berwarna kuning atau kuning tua</li>
                <li>Mulut terasa kering</li>
                <li>Pusing atau sakit kepala ringan</li>
                <li>Kulit terasa sedikit kering</li>
            </ul>
            """,
            "pesan": """
            Ada indikasi ketidakseimbangan cairan yang perlu segera diatasi. Mulai perbanyak minum air putih secara 
            bertahap untuk menghindari gejala dehidrasi yang lebih serius. Perubahan kebiasaan harian sangat penting sekarang.
            """
        }
    elif skor >= 40:
        return {
            "status": "Kurang Terhidrasi",
            "warna": "warning",
            "rekomendasi": """
            <strong>⚠ Status Kurang - Tindakan Segera Diperlukan</strong><br><br>
            Tubuh Anda menunjukkan tanda-tanda kekurangan cairan yang perlu segera ditangani dengan tindakan konkret.<br><br>
            <strong>Rekomendasi Detail - PRIORITAS TINGGI:</strong>
            <ul style="margin-left: 1rem; margin-top: 0.5rem;">
                <li><strong>SEGERA minum 2-3 gelas air putih sekarang</strong></li>
                <li>Target: tingkatkan asupan air menjadi <strong>10-12 gelas per hari</strong> (3-4 liter)</li>
                <li>Minum air setiap 1-2 jam, jangan pernah menunggu hingga haus</li>
                <li><strong>HINDARI aktivitas berat di luar ruangan</strong> sampai hidrasi membaik</li>
                <li>Kurangi drastis minuman berkafein dan bersoda</li>
                <li>Minum air hangat di pagi hari untuk merangsang rehidrasi</li>
                <li>Konsumsi makanan berair: buah-buahan, sayuran, dan sup</li>
                <li>Jangan lewatkan waktu minum - ciptakan jadwal ketat</li>
            </ul><br>
            <strong>Gejala Dehidrasi Ringan yang Sering Dialami:</strong>
            <ul style="margin-left: 1rem;">
                <li>Mulut dan tenggorokan terasa sangat kering</li>
                <li>Urine berwarna kuning gelap/oranye</li>
                <li>Pusing atau ringan kepala</li>
                <li>Kelelahan dan kurang energi</li>
                <li>Kesulitan berkonsentrasi</li>
                <li>Kulit kering dan bibir pecah-pecah</li>
            </ul><br>
            <strong>Aksi yang Harus Dilakukan:</strong>
            <ul style="margin-left: 1rem;">
                <li>Buat pengingat alarm di ponsel untuk minum setiap jam</li>
                <li>Siapkan botol air di tempat kerja, mobil, dan rumah</li>
                <li>Monitor perubahan gejala setelah 2-3 hari</li>
                <li>Konsultasi dokter jika gejala tidak membaik</li>
            </ul>
            """,
            "pesan": """
            Mulai perhatikan sinyal tubuh dengan serius. Gejala seperti mulut kering dan urine gelap adalah tanda awal 
            dehidrasi yang harus segera diatasi. Jangan abaikan sinyal-sinyal ini karena dapat mempengaruhi produktivitas 
            dan kesehatan Anda secara keseluruhan. Ambil tindakan sekarang dengan meningkatkan asupan air secara signifikan.
            """
        }
    else:
        return {
            "status": "Dehidrasi",
            "warna": "danger",
            "rekomendasi": """
            <strong>🚨 KONDISI SERIUS - Segera Ambil Tindakan</strong><br><br>
            Anda mengalami dehidrasi yang memerlukan perhatian medis dan tindakan perbaikan segera.<br><br>
            <strong>Rekomendasi Detail - SEGERA LAKUKAN:</strong>
            <ul style="margin-left: 1rem; margin-top: 0.5rem;">
                <li><strong style="color: #E76F51;">MINUM AIR PUTIH 2-3 GELAS SEKARANG JUGA</strong></li>
                <li>Minum air setiap 15-30 menit untuk rehidrasi cepat</li>
                <li>Target: konsumsi <strong>12-16 gelas air per hari</strong> sampai kondisi membaik</li>
                <li>Minum cairan elektrolit (oralit, air kelapa) untuk pemulihan lebih cepat</li>
                <li><strong>HENTIKAN semua aktivitas fisik berat</strong> hingga kondisi membaik</li>
                <li>Istirahat di tempat sejuk dan teduh</li>
                <li>Hindari paparan sinar matahari langsung</li>
                <li>Tidak boleh mengonsumsi kafein, alkohol, dan minuman bersoda</li>
                <li>Makanan lembut dan bergizi untuk membantu pemulihan</li>
            </ul><br>
            <strong>Gejala Dehidrasi Sedang yang Dialami:</strong>
            <ul style="margin-left: 1rem;">
                <li>Mulut dan tenggorokan sangat kering</li>
                <li>Urine sangat gelap atau hampir tidak ada</li>
                <li>Pusing atau sakit kepala parah</li>
                <li>Kelelahan ekstrem</li>
                <li>Kulit terasa sangat kering dan mengerut</li>
                <li>Sering merasa dingin meski dalam cuaca panas</li>
                <li>Sulit berkonsentrasi atau kebingungan</li>
            </ul><br>
            <strong>⚠ SEGERA HUBUNGI TENAGA MEDIS JIKA:</strong>
            <ul style="margin-left: 1rem; color: #E76F51;">
                <li>Pusing yang sangat parah atau tidak hilang setelah minum air</li>
                <li>Kebingungan atau disorientasi</li>
                <li>Kehilangan kesadaran atau kesulitan bangun</li>
                <li>Detak jantung yang sangat cepat atau tidak teratur</li>
                <li>Kejang atau tremor</li>
                <li>Suhu tubuh sangat tinggi</li>
                <li>Gejala tidak membaik dalam 1 jam setelah minum air</li>
            </ul><br>
            <strong>Pencegahan Jangka Panjang:</strong>
            <ul style="margin-left: 1rem;">
                <li>Jangan pernah menunda-nunda rehidrasi</li>
                <li>Buat jadwal minum air yang ketat dan konsisten</li>
                <li>Selalu bawa botol air ke mana pun Anda pergi</li>
                <li>Pantau warna urine setiap hari - target: jernih sampai kuning pucat</li>
                <li>Dalam cuaca panas, tambah asupan air 50%</li>
            </ul>
            """,
            "pesan": """
            <strong style="color: #E76F51;">Tubuh Anda sangat membutuhkan cairan SEKARANG.</strong> Dehidrasi sedang dapat mengganggu 
            fungsi ginjal, sistem kardiovaskular, dan proses kognitif. Ini bukan kondisi yang boleh diabaikan. Minum air segera, 
            istirahat di tempat sejuk, dan segera hubungi tenaga medis jika gejala parah muncul. Kesehatan Anda adalah prioritas utama.
            """
        }

@app.route('/')
def index():
    return render_template('pakar_hidrasi_index.html', questions=questions)

@app.route('/diagnose', methods=['POST'])
def diagnose():
    jawaban = request.form.to_dict()
    
    for i in range(1, 21):
        if str(i) not in jawaban:
            return render_template('pakar_hidrasi_index.html', 
                                 questions=questions, 
                                 error=f"Silakan jawab pertanyaan {i} terlebih dahulu.")
    
    skor = hitung_skor_hidrasi(jawaban)
    hasil = tentukan_status_dan_rekomendasi(skor)
    
    return render_template('pakar_hidrasi_result.html', 
                         skor=round(skor, 1),
                         status=hasil['status'],
                         warna=hasil['warna'],
                         rekomendasi=hasil['rekomendasi'],
                         pesan=hasil['pesan'],
                         jawaban=jawaban)

if __name__ == '__main__':
    app.run(debug=True, port=5003)