# IPTV Playlist & EPG Automation 
# [ INDONESIAN CHANNEL ]

Sistem otomatisasi pembaruan playlist IPTV dan EPG Indonesia yang berjalan secara terpadu menggunakan GitHub Actions.

## 🚀 Arsitektur Pipeline

1. **Grabber Pintar & Filter Keyword (`grab_indo_m3u.py`)**
   - Menjalankan `discover_m3u_sources.py` untuk mencari repositori publik bertema IPTV Indonesia/Indo, lalu memeriksa isi playlist sebelum menyimpan sumber baru.
   - Menggabungkan sumber M3U nasional dan regional terkurasi di `m3u_source.txt` dengan hasil discovery di `m3u_discovered.txt`.
   - Menyaring kandidat berdasarkan `tvg-country`, akhiran `.id` pada `tvg-id`, nama stasiun yang dikenal, dan kata kunci berbatas kata.
   - Kategori `Lokal` dicadangkan untuk stasiun nasional utama; channel Indonesia lainnya masuk `Lokal (auto)`. Channel asing yang sebelumnya salah masuk grup lokal dipindahkan ke `Uncategorized`, bukan dihapus.

2. **Pengecek Link 2-Level & Pemulihan (`check_m3u.py`)**
   - Memvalidasi playlist HLS, mengambil salah satu segmen media, serta memeriksa respons langsung dan manifest DASH.
   - Menghormati header per-channel seperti User-Agent dan Referer.
   - Timeout, DNS, 401/403, 429, dan kegagalan server diperlakukan sebagai hasil sementara; 404/410/451 harus gagal keras berulang sebelum masuk arsip.
   - Riwayat kegagalan disimpan di `stream_health_state.json`; link yang kembali aktif dipulihkan dari `hapus.m3u`.

3. **Penyaring Blacklist Global (`apply_blacklist.py`)**
   - Membersihkan channel yang terdaftar di dalam daftar blokir (`blacklist_program.txt`) dari playlist utama maupun arsip link mati.

4. **Generator Laporan Program (`generate_program_list.py`)**
   - Membuat laporan rekapitulasi terstruktur per kategori ke dalam file `List_program.txt`.

5. **Generator EPG (`generate_epg.py`)**
   - Menjalankan `discover_epg_sources.py` untuk mencari repositori publik XMLTV Indonesia/Indo dan memeriksa bahwa file benar-benar berisi channel Indonesia serta programme.
   - Menggabungkan sumber terkurasi `epg_source.txt` dengan hasil discovery `epg_discovered.txt`, lalu mencocokkan channel dengan playlist.
   - Mengutamakan `tvg-id`, lalu nama channel dengan pencocokan ketat untuk mengurangi salah pemetaan.
   - Hanya channel yang memiliki programme valid dan belum kedaluwarsa yang dimasukkan ke EPG; channel dengan jadwal kosong dikeluarkan.
   - Jika seluruh hasil sumber kosong atau tidak valid, file EPG terakhir yang valid dipertahankan.

6. **Otomatisasi GitHub Actions (`update-m3u-epg.yml`)**
   - Menjalankan pembaruan setiap hari pukul 03:00 WIB (20:00 UTC hari sebelumnya) atau melalui *Run workflow* manual.
   - Melakukan validasi playlist dan XMLTV sebelum hasil di-commit.

---

## 📁 Struktur File Repository

- `List_program.txt` — Laporan rekapitulasi daftar channel dan grup.
- `keyword.txt` — Konfigurasi kata kunci pencarian channel.
- `blacklist_program.txt` — Daftar hitam channel/program yang ingin diabaikan.
- `m3u_source.txt` — Daftar sumber M3U eksternal terkurasi.
- `m3u_discovered.txt` — Sumber M3U baru hasil pencarian repositori publik dan pemeriksaan isi playlist.
- `youtube_source.txt` — Daftar tautan sumber playlist/live stream YouTube.
- `epg_source.txt` — Daftar sumber XMLTV EPG eksternal terkurasi.
- `epg_discovered.txt` — Sumber XMLTV hasil pencarian repositori publik yang memiliki jadwal Indonesia.
- `stream_health_state.json` — Riwayat kegagalan keras stream agar link tidak langsung diarsipkan akibat satu kegagalan.
- `tests/` — Pengujian otomatis untuk filter EPG, klasifikasi channel, pemeriksaan stream, dan blacklist.
- 
---

## 🚀 Cara Penggunaan di Aplikasi IPTV

Salin tautan *Raw* dari file berikut untuk dimasukkan ke aplikasi pemutar IPTV Anda (seperti TiviMate, OTT Navigator, dll.):
* **Link Playlist Utama (`ich-iptv.m3u`):** Cukup masukkan link ini ke aplikasi, maka daftar channel dan EPG akan otomatis tersinkronisasi.
  *https://raw.githubusercontent.com/ic-wan/iptv/refs/heads/main/ich-iptv.m3u*
  
* **Link EPG Utama (`epg-ich.xml.gz`):** Dapat digunakan secara terpisah apabila aplikasi IPTV Anda memerlukan pengaturan EPG secara manual.
  *https://raw.githubusercontent.com/ic-wan/iptv/main/epg-ich.xml.gz*


---

## 📺 Daftar Channel Aktif & Rekap Program


> *Catatan: Daftar di bawah ini diperbarui secara otomatis oleh sistem.*

<!-- START_PROGRAM_LIST -->
```text
========================================
 DAFTAR PROGRAM / CHANNEL IPTV
========================================

📂 SUMBER FILE: Playlist Utama (ich-iptv.m3u)
=============================================

  📁 Grup: [Adhimix] (3 Channel)
  ----------------------------------------
    1. Adhimix (360p)
    2. Adhimix (720p)
    3. Indonesia raya

  📁 Grup: [Entertainment] (1 Channel)
  ----------------------------------------
    1. Just for laughs gags (720p)

  📁 Grup: [Kids] (5 Channel)
  ----------------------------------------
    1. 3abn kids network
    2. Baby shark tv (720p)
    3. Kidsflix (1080p) [not 24/7]
    4. Moonbug kids (1080p)
    5. Pbs kids

  📁 Grup: [Lokal] (26 Channel)
  ----------------------------------------
    1. Bandung tv (360p)
    2. Banyumas tv (720p) [not 24/7]
    3. Caruban tv (1080p)
    4. Duta tv (360p) [not 24/7]
    5. Efarina tv (720p)
    6. Indonesiana tv
    7. Jowo
    8. Kompas tv
    9. Madu tv (576p)
    10. Moji tv
    11. Mqtv (720p) [not 24/7]
    12. Nhk world japan
    13. Pontv (720p)
    14. R tv
    15. Radar tasikmalaya tv (720p) [not 24/7]
    16. Salira tv (720p)
    17. Stara tv (720p)
    18. Stara tv bandung (1080p)
    19. Stara tv cianjur (720p)
    20. Stara tv malang (1080p)
    21. Tatv (720p) [not 24/7]
    22. Tv one
    23. Tv tabalong (720p) [not 24/7]
    24. Tv9 nusantara (720p)
    25. Tvri jawa barat (480p)
    26. Tvri world

  📁 Grup: [Lokal (auto)] (171 Channel)
  ----------------------------------------
    1. !nsert
    2. 24 Horas (720p)
    3. 24 Канал (1080p)
    4. 9 Crime
    5. A Para (1080p)
    6. A Spor SD (1080p)
    7. ABC Australia
    8. ALJAZEERA
    9. ATV (Turkiye) (1080p)
    10. Aathavan TV (720p)
    11. Abadan
    12. Ahsan TV
    13. Ajman TV (1080p)
    14. Al Qamar TV (1080p)
    15. Al Wafa Tarim
    16. Anadolu Net TV (1080p)
    17. Angel TV Indonesia (720p)
    18. Animal Planet
    19. Ashiil TV
    20. Ashiil TV (480p)
    21. Atomic Academy TV (480p)
    22. Atomic TV (360p)
    23. Azan TV
    24. BBC LIFESTYLE
    25. BN Channel (ChannelFeed)
    26. BN Channel (DensTV)
    27. BRTV (720p)
    28. BTV (Channel Feed)
    29. BTV (V+)
    30. Baan Baan TV 73
    31. Balapan HD (1080p)
    32. Banjar TV (720p) [Not 24/7]
    33. Berita Satu
    34. Berita Satu (DensTV)
    35. Binh Thuan TV (720p)
    36. CNBC
    37. CNBC Indonesia (ChannelFeed)
    38. CRTV
    39. CTV Dla Ciebie TV
    40. Cao Bằng TV (720p)
    41. Clan Internacional Americas (1080p) [Geo-blocked]
    42. Cooking TV
    43. DAAI TV
    44. DAAI TV (Dens)
    45. DENS Play Channel
    46. DENS Show Bizz
    47. DIM TV
    48. DIRECTV
    49. DMI TV (576i)
    50. Dhoho TV
    51. Efarina TV
    52. EmanTv (1080p)
    53. Fashion TV
    54. Ficom Channel
    55. France 24
    56. GTV
    57. Gaming TV
    58. Garuda TV (Flashcon)
    59. Hmong Star TV (720p) [Not 24/7]
    60. Hyder TV (720p)
    61. I Am Channel (576p)
    62. Indonesia Movie Channel (Vision+)
    63. Indosiar HD
    64. Inter TV (1080p)
    65. Iunior TV (1080p)
    66. JAKTV (Vision +)
    67. JTV Kediri (1080p) [Not 24/7]
    68. Jawa Pos TV Jakarta (720p)
    69. Jordan Sport
    70. Kilisuci TV
    71. Knowledge+
    72. Kordia TV (1080p)
    73. La 2
    74. Lingkar TV
    75. Love Nature V+
    76. Love the Planet (1080p)
    77. MAGNA Channel (DensTV)
    78. MAGNA TV (ChannelFeed)
    79. MBG TV (1080p)
    80. MDTV
    81. MDTV (DensTV)
    82. MTV Ridiculousness
    83. MTV Ridiculousness (United States) LatAm (720p)
    84. MTV Ridiculousness LatAm (720p)
    85. MaEzer Semay TV (1080p)
    86. Madani TV (720p)
    87. Magna Channel (1080p)
    88. Metro TV
    89. MetroTV (DensTV)
    90. MetroTV (Flashcon)
    91. Music TV
    92. Mystery & Paranormal-Geo
    93. NET
    94. Nusantara TV (ChannelFeed)
    95. Nusantara TV (DensTV)
    96. Omid e Iran TV
    97. PKTV (480p)
    98. Peer TV Sudtirol (1080p)
    99. RCTV
    100. RCTV (Indonesia) (720p) [Not 24/7]
    101. Radio 51 TV
    102. Rajawali TV
    103. Rede Impacto Gospel TV (720p)
    104. Rodja.tv
    105. SCTV
    106. Salam TV (720p)
    107. Sangaji TV (720p)
    108. SindoNews
    109. SindoNews (V+)
    110. Slager TV
    111. SportOutdoor.tv
    112. Stara TV Bojonegoro (720p)
    113. Stara TV Jakarta (1080p)
    114. Stara TV Parahyangan (720p)
    115. Superyacht TV
    116. Surau TV (720p)
    117. TLC HD
    118. TV Mu (720p) [Not 24/7]
    119. TV Rio Preto
    120. TV5 Monde
    121. TVE Internacional America (576p) [Geo-blocked]
    122. TVE Star (576p)
    123. TVE Star HD (1080p)
    124. TVOne (DensTV)
    125. TVRI
    126. TVRI (1080i)
    127. TVRI Aceh (720p)
    128. TVRI Bali (480p)
    129. TVRI Bangka Belitung (480p)
    130. TVRI Bengkulu (480p)
    131. TVRI Gorontalo (480p)
    132. TVRI Jakarta (576i) [Not 24/7]
    133. TVRI Jambi (720p) [Not 24/7]
    134. TVRI Jawa Tengah (720p)
    135. TVRI Jawa Timur (720p)
    136. TVRI Kalimantan Barat (480p)
    137. TVRI Kalimantan Selatan (720p)
    138. TVRI Kalimantan Tengah (480p)
    139. TVRI Kalimantan Timur (720p)
    140. TVRI Maluku (480p)
    141. TVRI North Sulawesi (1080p)
    142. TVRI North Sumatra (1080p)
    143. TVRI Nusa Tenggara Barat (720p)
    144. TVRI Nusa Tenggara Timur (480p)
    145. TVRI Papua (480p)
    146. TVRI Riau
    147. TVRI Riau (720p) [Not 24/7]
    148. TVRI Sulawesi Barat (720p)
    149. TVRI Sulawesi Selatan (480p)
    150. TVRI Sulawesi Tengah (720p)
    151. TVRI Sulawesi Tenggara (480p)
    152. TVRI Sumatera Barat (720p)
    153. TVRI Sumatera Selatan (480p)
    154. TVRI West Papua (1080p)
    155. TVRI Yogyakarta (720p)
    156. Teledeporte
    157. The Indonesia Channel (1080p)
    158. The Indonesia Channel (2)
    159. Trans7 (Transcorp)
    160. Trans7 HD
    161. TransTV (Transcorp)
    162. TransTV HD
    163. Tropical Moon Urban TV [Not 24/7]
    164. U Channel
    165. UG.tv
    166. UGTV (720p)
    167. Warner TV
    168. Warner TV Asia (720p)
    169. Xtrem Sports
    170. iNews HD
    171. Хузур ТВ (1080p) [Not 24/7]

  📁 Grup: [Radio] (4 Channel)
  ----------------------------------------
    1. Prambors fm
    2. Rodja fm
    3. The rockin life
    4. The rockin life (indirect)

  📁 Grup: [Travels] (4 Channel)
  ----------------------------------------
    1. Dronetv (1080p)
    2. Intravel (1080p)
    3. Travel escapes (1080p)
    4. Travel tv (576p)

  📁 Grup: [Youtube Music] (1 Channel)
  ----------------------------------------
    1. YouTube Stream (DNL6Wy6IstE)

=============================================
```
<!-- END_PROGRAM_LIST -->
