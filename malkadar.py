import speedtest

# Membuat objek Speedtest
st = speedtest.Speedtest()

# Mendapatkan server terbaik berdasarkan lokasi
st.get_best_server()

# Mengukur kecepatan unduh dan unggah
download_speed = st.download() / 1_000_000  # Konversi ke Mbps
upload_speed = st.upload() / 1_000_000  # Konversi ke Mbps

# Mengukur latensi (ping)
ping = st.results.ping

# Menampilkan hasil
print(f"Kecepatan Unduh: {download_speed:.2f} Mbps")
print(f"Kecepatan Unggah: {upload_speed:.2f} Mbps")
print(f"Ping: {ping:.2f} ms")
