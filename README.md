# IPTV Playlist & EPG Automation 
# [ INDONESIAN CHANNEL ]

Sistem otomatisasi pembaruan playlist IPTV dan EPG Indonesia yang berjalan secara terpadu menggunakan GitHub Actions.

## 🚀 Arsitektur Pipeline

1. **Grabber Pintar & Filter Keyword (`grab_indo_m3u.py`)**
   - Mengambil tautan sumber M3U mentah yang terdaftar di `m3u_source.txt`.
   - Menyaring channel lokal berdasarkan daftar kata kunci fleksibel di `keyword.txt`.
   - Menyeragamkan atribut grup secara bersih menjadi `Lokal (auto)` dan mencegah duplikasi URL.

2. **Pengecek Link 2-Level & Pemulihan (`check_m3u.py`)**
   - **Level 1 (Quick Check):** Memastikan server merespons dengan status HTTP `200 OK`.
   - **Level 2 (Deep Check):** Memeriksa isi payload stream `.m3u8` agar bebas dari halaman error atau blokir.
   - Memindahkan link mati ke `hapus.m3u` serta otomatis memulihkan (*revival*) link yang kembali aktif.

3. **Penyaring Blacklist Global (`apply_blacklist.py`)**
   - Membersihkan channel yang terdaftar di dalam daftar blokir (`blacklist_program.txt`) dari playlist utama maupun arsip link mati.

4. **Generator Laporan Program (`generate_program_list.py`)**
   - Membuat laporan rekapitulasi terstruktur per kategori ke dalam file `List_program.txt`.

5. **Otomatisasi GitHub Actions (`update-m3u-epg.yml`)**
   - Menjalankan seluruh rangkaian skrip secara otomatis setiap hari sekali pada pukul 09:00 WIB (02:00 UTC) atau via tombol *Run workflow* manual.

---

## 📁 Struktur File Repository

- `List_program.txt` — Laporan rekapitulasi daftar channel dan grup.
- `keyword.txt` — Konfigurasi kata kunci pencarian channel.
- `blacklist_program.txt` — Daftar hitam channel/program yang ingin diabaikan.
- `m3u_source.txt` — Daftar tautan sumber M3U eksternal.
- `youtube_source.txt` — Daftar tautan sumber playlist/live stream YouTube.
- `epg_source.txt` — Daftar tautan atau sumber data EPG eksternal.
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

  📁 Grup: [Lokal] (31 Channel)
  ----------------------------------------
    1. Bandung tv (360p)
    2. Banyumas tv (720p) [not 24/7]
    3. Caruban tv (1080p)
    4. Duta tv (360p) [not 24/7]
    5. Efarina tv (720p)
    6. Indonesiana tv
    7. Izzah tv (480p)
    8. Jowo
    9. Kawanua tv (720p)
    10. Kompas tv
    11. Madu tv (576p)
    12. Moji tv
    13. Mqtv (720p) [not 24/7]
    14. Nhk world japan
    15. Padang tv (720p) [not 24/7]
    16. Pontv (720p)
    17. R tv
    18. Radar tasikmalaya tv (720p) [not 24/7]
    19. Radio kita tv (1080p)
    20. Salira tv (720p)
    21. Smtv (720p) [not 24/7]
    22. Stara tv (720p)
    23. Stara tv bandung (1080p)
    24. Stara tv cianjur (720p)
    25. Stara tv malang (1080p)
    26. Tatv (720p) [not 24/7]
    27. Tv one
    28. Tv tabalong (720p) [not 24/7]
    29. Tv9 nusantara (720p)
    30. Tvri jawa barat (480p)
    31. Tvri world

  📁 Grup: [Lokal (auto)] (171 Channel)
  ----------------------------------------
    1. !nsert
    2. 24 Horas (720p)
    3. 24 Канал (1080p)
    4. A Spor SD (1080p)
    5. ABC Australia
    6. AKTV
    7. ATV (Turkiye) (1080p)
    8. AXN
    9. Aathavan TV (720p)
    10. Abadan
    11. Ahsan TV
    12. Ajman TV (1080p)
    13. Al Ekhbariya
    14. Al Qamar TV (1080p)
    15. An Ninh TV HD (1080p)
    16. Anadolu Net TV (1080p)
    17. Angel TV Indonesia (720p)
    18. Ashiil TV (480p)
    19. Astro Blitar TV (720p)
    20. Atomic Academy TV (480p)
    21. Atomic TV (360p)
    22. Azan TV
    23. BBC LIFESTYLE
    24. BN Channel (ChannelFeed)
    25. BRTV (720p)
    26. BTV
    27. BTV (Channel Feed)
    28. BTV (V+)
    29. Baan Baan TV 73
    30. Balapan HD (1080p)
    31. Balapan International (1080p)
    32. Balikpapan TV (720p)
    33. Bandung TV (360p)
    34. Banjar TV
    35. Banjar TV (720p) [Not 24/7]
    36. Banten TV
    37. Berita Satu
    38. Berita Satu (DensTV)
    39. Bungo TV
    40. CNBC Indonesia
    41. CNBC Indonesia (ChannelFeed)
    42. CNN Indonesia (ChannelFeed)
    43. CTV Dla Ciebie TV
    44. Cao Bằng TV (720p)
    45. Caruban TV
    46. Celestial Movies
    47. Channel Jowo (DensTV)
    48. Clan Internacional Americas (1080p) [Geo-blocked]
    49. DAAI TV
    50. DAAI TV (Dens)
    51. DMI TV (576i)
    52. Dhoho TV
    53. Dunia Lain
    54. Duta TV
    55. Eat N Go
    56. Elshinta TV
    57. Fashion TV
    58. Ficom Channel
    59. GTV
    60. Garuda TV (1080p)
    61. Garuda TV (ChannelFeed)
    62. Garuda TV (Flashcon)
    63. Hmong Star TV (720p) [Not 24/7]
    64. Hyder TV (720p)
    65. I Am Channel (576p)
    66. Indonesia Movie Channel (Vision+)
    67. Indosiar HD
    68. Inter TV (1080p)
    69. Iunior TV (1080p)
    70. JAKTV (Vision +)
    71. JTV (720p)
    72. JTV Kediri (1080p) [Not 24/7]
    73. JTV Madiun
    74. JTV Malang (480p)
    75. Jagantara TV
    76. Jambi TV
    77. Jawa Pos TV Jakarta (720p)
    78. Kilisuci TV
    79. Kordia TV (1080p)
    80. La 2
    81. Lingkar TV
    82. LingkarTV
    83. Love the Planet (1080p)
    84. MAGNA Channel (DensTV)
    85. MAGNA TV (ChannelFeed)
    86. MBG TV (1080p)
    87. MDTV
    88. MDTV (DensTV)
    89. MTV Ridiculousness
    90. MTV Ridiculousness (United States) LatAm (720p)
    91. Madani TV (720p)
    92. Madu TV
    93. Magna Channel (1080p)
    94. Metro TV
    95. MetroTV (DensTV)
    96. MetroTV (Flashcon)
    97. Nusantara TV (2)
    98. Nusantara TV (ChannelFeed)
    99. Omid e Iran TV
    100. PKTV (2)
    101. PKTV (480p)
    102. Peer TV Sudtirol (1080p)
    103. RCTV (Indonesia) (720p) [Not 24/7]
    104. Radio 51 TV
    105. Rajawali TV
    106. Rede Impacto Gospel TV (720p)
    107. Rinjani TV
    108. SMTV (720p)
    109. Salam TV (2)
    110. Salam TV (720p)
    111. Sangaji TV (720p)
    112. SindoNews
    113. SindoNews (V+)
    114. Slager TV
    115. Stara TV Bojonegoro (720p)
    116. Stara TV Jakarta (1080p)
    117. Stara TV Parahyangan (720p)
    118. Surau TV (720p)
    119. Szlagier TV
    120. TLC HD
    121. TV Mu
    122. TV Mu (720p) [Not 24/7]
    123. TVE Internacional America (576p) [Geo-blocked]
    124. TVE Star (576p)
    125. TVE Star HD (1080p)
    126. TVOne (DensTV)
    127. TVRI
    128. TVRI (1080i)
    129. TVRI Aceh (720p)
    130. TVRI Bali (480p)
    131. TVRI Bangka Belitung (480p)
    132. TVRI Bengkulu (480p)
    133. TVRI Gorontalo (480p)
    134. TVRI Jakarta (576i) [Not 24/7]
    135. TVRI Jambi (720p) [Not 24/7]
    136. TVRI Jawa Tengah (720p)
    137. TVRI Jawa Timur (720p)
    138. TVRI Kalimantan Barat (480p)
    139. TVRI Kalimantan Selatan (720p)
    140. TVRI Kalimantan Tengah (480p)
    141. TVRI Kalimantan Timur (720p)
    142. TVRI Lampung (720p)
    143. TVRI Maluku (480p)
    144. TVRI North Sulawesi (1080p)
    145. TVRI North Sumatra (1080p)
    146. TVRI Nusa Tenggara Barat (720p)
    147. TVRI Nusa Tenggara Timur (480p)
    148. TVRI Papua (480p)
    149. TVRI Riau
    150. TVRI Riau (720p) [Not 24/7]
    151. TVRI Sulawesi Barat (720p)
    152. TVRI Sulawesi Selatan (480p)
    153. TVRI Sulawesi Tengah (720p)
    154. TVRI Sulawesi Tenggara (480p)
    155. TVRI Sumatera Barat (720p)
    156. TVRI Sumatera Selatan (480p)
    157. TVRI West Papua (1080p)
    158. TVRI Yogyakarta (720p)
    159. The Indonesia Channel (1080p)
    160. Trans7 (Transcorp)
    161. Trans7 HD
    162. Trans7 HD (720p)
    163. TransTV (Transcorp)
    164. TransTV HD
    165. Tropical Moon Urban TV [Not 24/7]
    166. U Channel
    167. UGTV (720p)
    168. Warner TV
    169. Warner TV Asia (720p)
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
