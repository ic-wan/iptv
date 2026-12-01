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
    19. Rodja tv (720p)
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

  📁 Grup: [Lokal (auto)] (259 Channel)
  ----------------------------------------
    1. !nsert
    2. 24 Horas (720p)
    3. 24 Канал (1080p)
    4. A Spor SD (1080p)
    5. ABC Australia
    6. ALJAZEERA
    7. AXN
    8. Aathavan TV (720p)
    9. Abadan
    10. Ahsan TV
    11. Ajman TV (1080p)
    12. Al Qamar TV (1080p)
    13. Al Wafa Tarim
    14. An Ninh TV HD (1080p)
    15. Anadolu Net TV (1080p)
    16. Angel TV Indonesia (720p)
    17. Animal Planet
    18. Ashiil TV
    19. Ashiil TV (2)
    20. Ashiil TV (480p)
    21. Astro Blitar TV
    22. Astro Blitar TV (720p)
    23. Atomic Academy TV (480p)
    24. Atomic TV (360p)
    25. Azan TV
    26. BBC LIFESTYLE
    27. BMS TV
    28. BN Channel (ChannelFeed)
    29. BRTV
    30. BRTV (720p)
    31. BTV
    32. BTV (Channel Feed)
    33. BTV (V+)
    34. Baan Baan TV 73
    35. Balapan HD (1080p)
    36. Balapan International (1080p)
    37. Balikpapan TV (720p)
    38. Bandung TV
    39. Bandung TV (360p)
    40. Banjar TV
    41. Banjar TV (720p) [Not 24/7]
    42. Berita Satu
    43. Berita Satu (DensTV)
    44. CNBC
    45. CNBC Indonesia (ChannelFeed)
    46. CNN
    47. CNN Indonesia (ChannelFeed)
    48. CTV Dla Ciebie TV
    49. Cao Bằng TV (720p)
    50. Caruban TV
    51. Celestial Movies
    52. Channel Jowo (DensTV)
    53. Clan Internacional Americas (1080p) [Geo-blocked]
    54. Cooking TV
    55. Crema TV
    56. DAAI TV
    57. DAAI TV (Dens)
    58. DENS Play Channel
    59. DENS Show Bizz
    60. DIM TV
    61. DIRECTV
    62. DMI TV
    63. DMI TV (2)
    64. DMI TV (576i)
    65. DUNIA ANAK
    66. DUNIA LAIN
    67. Dhoho TV
    68. Dunia Lain
    69. Duta TV
    70. Eat N Go
    71. Efarina TV
    72. Elshinta TV
    73. Fashion TV
    74. Ficom Channel
    75. France 24
    76. GTV
    77. Gaming TV
    78. Garuda TV (1080p)
    79. Garuda TV (ChannelFeed)
    80. Garuda TV (Flashcon)
    81. Hmong Star TV (720p) [Not 24/7]
    82. Hyder TV (720p)
    83. I Am Channel
    84. I Am Channel (2)
    85. I Am Channel (576p)
    86. INSERT
    87. Indonesiana TV (ChannelFeed)
    88. Indosiar HD
    89. Inter TV (1080p)
    90. Iunior TV (1080p)
    91. JAKTV (Vision +)
    92. JTV (720p)
    93. JTV Kediri (1080p) [Not 24/7]
    94. JTV Madiun
    95. JTV Malang (480p)
    96. Jagantara TV
    97. Jambi TV
    98. Jawa Pos TV Jakarta (720p)
    99. Kilisuci TV
    100. Knowledge+
    101. Kordia TV (1080p)
    102. La 2
    103. Love Nature V+
    104. Love the Planet (1080p)
    105. MAGNA Channel (DensTV)
    106. MAGNA TV (ChannelFeed)
    107. MBG TV (1080p)
    108. MDTV
    109. MDTV (DensTV)
    110. MNC Entertainment
    111. MNCTV
    112. MOVIES NEWS
    113. MQTV
    114. MTV Ridiculousness
    115. MTV Ridiculousness (United States) LatAm (720p)
    116. Madani TV
    117. Madani TV (720p)
    118. Madu TV
    119. Magna Channel
    120. Magna Channel (1080p)
    121. Metro TV
    122. MetroTV (DensTV)
    123. MetroTV (Flashcon)
    124. Music TV
    125. Myanmar International TV
    126. NET TV
    127. NHK World Premium
    128. Nusantara TV
    129. Nusantara TV (2)
    130. Nusantara TV (ChannelFeed)
    131. PKTV
    132. PKTV (2)
    133. PKTV (480p)
    134. Peer TV Sudtirol (1080p)
    135. Premiere Brazil 4
    136. RCTV
    137. RCTV (Indonesia) (720p) [Not 24/7]
    138. Radio 51 TV
    139. Rajawali TV
    140. Rede Impacto Gospel TV (720p)
    141. Riau TV (1080p) [Not 24/7]
    142. Rinjani TV
    143. Rodja.tv
    144. SMTV
    145. SMTV (2)
    146. SMTV (720p)
    147. Salam TV
    148. Salam TV (2)
    149. Salam TV (720p)
    150. Salira TV
    151. Sangaji TV
    152. Sangaji TV (2)
    153. Sangaji TV (720p)
    154. SindoNews
    155. SindoNews (V+)
    156. Slager TV
    157. SporTV BR 1
    158. SporTV BR 2
    159. SporTV BR 3
    160. Sportdigital Fussball
    161. Stara TV
    162. Stara TV Bojonegoro (720p)
    163. Stara TV Jakarta (1080p)
    164. Stara TV Parahyangan (720p)
    165. Superyacht TV
    166. Surau TV (720p)
    167. Szlagier TV
    168. TATV
    169. TLC HD
    170. TV5 Monde
    171. TV9 Nusantara
    172. TVE Internacional America (576p) [Geo-blocked]
    173. TVE Star (576p)
    174. TVE Star HD (1080p)
    175. TVOne (DensTV)
    176. TVRI
    177. TVRI (1080i)
    178. TVRI Aceh
    179. TVRI Aceh (720p)
    180. TVRI Ambon
    181. TVRI Babel
    182. TVRI Bali
    183. TVRI Bali (480p)
    184. TVRI Bangka Belitung (480p)
    185. TVRI Bengkulu
    186. TVRI Bengkulu (480p)
    187. TVRI DKI
    188. TVRI Gorontalo
    189. TVRI Gorontalo (480p)
    190. TVRI Jabar
    191. TVRI Jakarta (576i) [Not 24/7]
    192. TVRI Jambi
    193. TVRI Jambi (720p) [Not 24/7]
    194. TVRI Jateng
    195. TVRI Jatim
    196. TVRI Jawa Tengah (720p)
    197. TVRI Jawa Timur (720p)
    198. TVRI Jogja
    199. TVRI Kalbar
    200. TVRI Kalimantan Barat (480p)
    201. TVRI Kalimantan Selatan (720p)
    202. TVRI Kalimantan Tengah (480p)
    203. TVRI Kalimantan Timur (720p)
    204. TVRI Kalsel
    205. TVRI Kalteng
    206. TVRI Kaltim
    207. TVRI Lampung
    208. TVRI Lampung (720p)
    209. TVRI Maluku (480p)
    210. TVRI NTB
    211. TVRI NTT
    212. TVRI Nasional
    213. TVRI North Sulawesi (1080p)
    214. TVRI North Sumatra (1080p)
    215. TVRI Nusa Tenggara Barat (720p)
    216. TVRI Nusa Tenggara Timur (480p)
    217. TVRI Papua
    218. TVRI Papua (480p)
    219. TVRI Papua barat
    220. TVRI Riau
    221. TVRI Riau (720p) [Not 24/7]
    222. TVRI Sulawesi Barat (720p)
    223. TVRI Sulawesi Selatan (480p)
    224. TVRI Sulawesi Tengah (720p)
    225. TVRI Sulawesi Tenggara (480p)
    226. TVRI Sulbar
    227. TVRI Sulsel
    228. TVRI Sulteng
    229. TVRI Sultra
    230. TVRI Sulut
    231. TVRI Sumatera Barat (720p)
    232. TVRI Sumatera Selatan (480p)
    233. TVRI Sumbar
    234. TVRI Sumsel
    235. TVRI Sumut
    236. TVRI West Papua (1080p)
    237. TVRI World
    238. TVRI Yogyakarta (720p)
    239. The Indonesia Channel
    240. The Indonesia Channel (1080p)
    241. The Indonesia Channel (2)
    242. Trans TV HD (720p)
    243. Trans7 (Transcorp)
    244. Trans7 HD
    245. TransTV (Transcorp)
    246. TransTV HD
    247. Tropical Moon Urban TV [Not 24/7]
    248. U Channel
    249. UG.tv
    250. UGTV (720p)
    251. USM TV
    252. VIVO D-Sports 1 UR
    253. Warner TV Asia (720p)
    254. Xtrem Sports
    255. YOY International
    256. fubo SPORTS 4
    257. iLol Funny
    258. iNews HD
    259. Хузур ТВ (1080p) [Not 24/7]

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
