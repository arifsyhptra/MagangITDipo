from google import genai

client = genai.Client(api_key="AIzaSyAJIvQWntRQUwx6V75G3bbmXsmnRlrXQoA")

# ====== MASUKKAN 3 HAL YANG KAMU KERJAKAN DISINI ======
k1 = "input ke database perihal bpjs karyawan dari perusahan"
k2 = "bersih bersih kantor"
k3 = "buat laporan"
# ======================================================

keywords = f"{k1}, {k2}, {k3}"

prompt = f"""
Buatkan laporan magang harian yang akan di upload setiap hari  otomatis berdasarkan tiga kata kunci yang saya berikan.
Format laporan harus selalu terdiri dari 3 paragraf:

1. Paragraf pertama: jelaskan secara alami dan naratif tentang apa saja yang saya kerjakan berdasarkan tiga kata kunci tersebut. Jangan terlalu kaku seperti laporan akademik, buat bercampur dengan sentuhan teknologi seperti penggunaan AI/ML jika relevan. Panjang paragraf harus 100–200 kata.

2. Paragraf kedua: jelaskan manfaat, pembelajaran, dan hal positif yang saya dapatkan dari pekerjaan tersebut. Ceritakan seolah pengalaman nyata, dan boleh hubungkan dengan penggunaan teknologi, automation, atau AI jika masuk akal. Panjang paragraf 100–200 kata.

3. Paragraf ketiga: jelaskan kendala yang saya alami saat mengerjakan tugas tersebut beserta bagaimana saya mencoba mengatasinya. Jangan terlalu formal. Panjang paragraf 100–200 kata.

Teks final tidak boleh menyebut “kata kunci”, “paragraf 1”, “paragraf 2”, atau “paragraf 3”. Hanya langsung berupa tiga paragraf lengkap.

Kata kunci saya: {keywords}.
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print(response.text)
