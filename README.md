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

  📁 Grup: [Lokal] (32 Channel)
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
    20. Rodja tv (720p)
    21. Salira tv (720p)
    22. Smtv (720p) [not 24/7]
    23. Stara tv (720p)
    24. Stara tv bandung (1080p)
    25. Stara tv cianjur (720p)
    26. Stara tv malang (1080p)
    27. Tatv (720p) [not 24/7]
    28. Tv one
    29. Tv tabalong (720p) [not 24/7]
    30. Tv9 nusantara (720p)
    31. Tvri jawa barat (480p)
    32. Tvri world

  📁 Grup: [Lokal (auto)] (258 Channel)
  ----------------------------------------
    1. !nsert
    2. 24 Horas (720p)
    3. 24 Канал (1080p)
    4. A Spor SD (1080p)
    5. ABC Australia
    6. AKTV
    7. ALJAZEERA
    8. ANTV HD
    9. AXN
    10. AXN Asia Indonesia (720p)
    11. Aathavan TV (720p)
    12. Abadan
    13. Ahsan TV
    14. Ajman TV (1080p)
    15. Al Ekhbariya
    16. Al Qamar TV (1080p)
    17. Al Wafa Tarim
    18. An Ninh TV HD (1080p)
    19. Anadolu Net TV (1080p)
    20. Angel TV Indonesia (720p)
    21. Ashiil TV
    22. Ashiil TV (480p)
    23. Astro Blitar TV
    24. Astro Blitar TV (720p)
    25. Atomic Academy TV (480p)
    26. Atomic TV (360p)
    27. Azan TV
    28. BBC LIFESTYLE
    29. BMS TV
    30. BN Channel (ChannelFeed)
    31. BRTV
    32. BRTV (720p)
    33. BTV
    34. BTV (Channel Feed)
    35. BTV (V+)
    36. Baan Baan TV 73
    37. Balapan HD (1080p)
    38. Bali TV (Vision+)
    39. Balikpapan TV (720p)
    40. Bandung TV
    41. Banjar TV
    42. Banjar TV (720p) [Not 24/7]
    43. Banten TV
    44. Batam TV (480p) [Not 24/7]
    45. Berita Satu
    46. Berita Satu (DensTV)
    47. Bir TV (720p)
    48. CNBC
    49. CNBC Indonesia
    50. CNBC Indonesia (ChannelFeed)
    51. CNN
    52. CNN Indonesia (ChannelFeed)
    53. CTV Dla Ciebie TV
    54. Cao Bằng TV (720p)
    55. Caruban TV
    56. Channel Jowo (DensTV)
    57. Clan Internacional Americas (1080p) [Geo-blocked]
    58. DAAI TV
    59. DAAI TV (Dens)
    60. DMI TV
    61. DMI TV (576i)
    62. Davika TV (480p)
    63. DensKnowledge
    64. DensLifeandStyle
    65. DensPlay
    66. Dhoho TV
    67. Dunia Lain
    68. Duta TV
    69. Eat N Go
    70. Efarina TV
    71. Elshinta TV
    72. EmanTv (1080p)
    73. Fashion TV
    74. Ficom Channel
    75. GTV
    76. Garuda TV (1080p)
    77. Garuda TV (ChannelFeed)
    78. Garuda TV (Flashcon)
    79. HBO Cinemax
    80. Hanacaraka TV
    81. Hmong Star TV (720p) [Not 24/7]
    82. Hyder TV (720p)
    83. I Am Channel
    84. I Am Channel (576p)
    85. Indonesia Movie Channel (Vision+)
    86. Indonesiana TV (ChannelFeed)
    87. Indosiar HD
    88. Inter TV (1080p)
    89. Iunior TV (1080p)
    90. JAKTV (Vision +)
    91. JTV (720p)
    92. JTV Kediri (1080p) [Not 24/7]
    93. JTV Madiun
    94. JTV Malang (480p)
    95. Jambi TV
    96. Jawa Pos TV Jakarta (720p)
    97. Jogja TV (720p) [Not 24/7]
    98. Kordia TV (1080p)
    99. La 2
    100. Love Nature V+
    101. Love the Planet (1080p)
    102. MAGNA Channel (DensTV)
    103. MAGNA TV (ChannelFeed)
    104. MBG TV (1080p)
    105. MDTV
    106. MDTV (DensTV)
    107. MNC Entertainment
    108. MNC TV (Vision+)
    109. MNCTV
    110. MQTV
    111. MTV Ridiculousness
    112. MTV Ridiculousness (United States) LatAm (720p)
    113. Madani TV
    114. Madani TV (720p)
    115. Madu TV
    116. Magna Channel
    117. Magna Channel (1080p)
    118. Metro TV
    119. Metro TV HD
    120. MetroTV (DensTV)
    121. MetroTV (Flashcon)
    122. Music TV
    123. Myanmar International TV
    124. NET
    125. Nickelodeon Asia Indonesia (720p)
    126. Nusantara TV
    127. Nusantara TV (ChannelFeed)
    128. OKTV
    129. Omid e Iran TV
    130. PKTV
    131. PKTV (480p)
    132. Peer TV Sudtirol (1080p)
    133. Premiere Brazil 4
    134. Quran TV
    135. RCTI
    136. RCTV
    137. RCTV (Indonesia) (720p) [Not 24/7]
    138. Radio 51 TV
    139. Rajawali TV
    140. Rede Impacto Gospel TV (720p)
    141. Riau TV (1080p) [Not 24/7]
    142. Rinjani TV
    143. Rodja.tv
    144. SCTV (Vidio)
    145. SMTV
    146. SMTV (720p)
    147. STV (Indonesia) (720p) [Not 24/7]
    148. Salam TV
    149. Salam TV (720p)
    150. Salira TV
    151. Sangaji TV
    152. Sangaji TV (720p)
    153. SindoNews
    154. SindoNews (V+)
    155. Slager TV
    156. SporTV BR 1
    157. SporTV BR 2
    158. SporTV BR 3
    159. Sportdigital Fussball
    160. Sriwijaya TV (720p) [Not 24/7]
    161. Stara TV
    162. Stara TV Bojonegoro (720p)
    163. Stara TV Jakarta (1080p)
    164. Stara TV Parahyangan (720p)
    165. Surau TV (720p)
    166. TLC HD
    167. TV Mu
    168. TV Mu (720p) [Not 24/7]
    169. TV9 Nusantara
    170. TVE Internacional America (576p) [Geo-blocked]
    171. TVE Star (576p)
    172. TVE Star HD (1080p)
    173. TVOne (DensTV)
    174. TVOne (V+)
    175. TVRI
    176. TVRI (1080i)
    177. TVRI Aceh
    178. TVRI Aceh (720p)
    179. TVRI Ambon
    180. TVRI Babel
    181. TVRI Bali
    182. TVRI Bali (480p)
    183. TVRI Bangka Belitung (480p)
    184. TVRI Bengkulu
    185. TVRI Bengkulu (480p)
    186. TVRI DKI
    187. TVRI Gorontalo
    188. TVRI Gorontalo (480p)
    189. TVRI Jabar
    190. TVRI Jakarta (576i) [Not 24/7]
    191. TVRI Jambi
    192. TVRI Jambi (720p) [Not 24/7]
    193. TVRI Jateng
    194. TVRI Jatim
    195. TVRI Jawa Tengah (720p)
    196. TVRI Jawa Timur (720p)
    197. TVRI Jogja
    198. TVRI Kalbar
    199. TVRI Kalimantan Barat (480p)
    200. TVRI Kalimantan Selatan (720p)
    201. TVRI Kalimantan Tengah (480p)
    202. TVRI Kalimantan Timur (720p)
    203. TVRI Kalsel
    204. TVRI Kalteng
    205. TVRI Kaltim
    206. TVRI Lampung
    207. TVRI Lampung (720p)
    208. TVRI Maluku (480p)
    209. TVRI NTB
    210. TVRI NTT
    211. TVRI Nasional
    212. TVRI North Sulawesi (1080p)
    213. TVRI North Sumatra (1080p)
    214. TVRI Nusa Tenggara Barat (720p)
    215. TVRI Nusa Tenggara Timur (480p)
    216. TVRI Papua
    217. TVRI Papua (480p)
    218. TVRI Papua barat
    219. TVRI Riau
    220. TVRI Riau (720p) [Not 24/7]
    221. TVRI Sulawesi Barat (720p)
    222. TVRI Sulawesi Selatan (480p)
    223. TVRI Sulawesi Tengah (720p)
    224. TVRI Sulawesi Tenggara (480p)
    225. TVRI Sulbar
    226. TVRI Sulsel
    227. TVRI Sulteng
    228. TVRI Sultra
    229. TVRI Sulut
    230. TVRI Sumatera Barat (720p)
    231. TVRI Sumatera Selatan (480p)
    232. TVRI Sumbar
    233. TVRI Sumsel
    234. TVRI Sumut
    235. TVRI West Papua (1080p)
    236. TVRI World
    237. TVRI Yogyakarta (720p)
    238. The Indonesia Channel
    239. The Indonesia Channel (1080p)
    240. Timor TV
    241. Trans7 (Transcorp)
    242. Trans7 HD
    243. Trans7 HD (720p)
    244. TransTV (Transcorp)
    245. TransTV HD
    246. Tropical Moon Urban TV [Not 24/7]
    247. U Channel
    248. UGTV (720p)
    249. USM TV
    250. VIVO D-Sports 1 UR
    251. Warner TV
    252. Warner TV Asia (720p)
    253. YOY International
    254. fubo SPORTS 4
    255. iLol Funny
    256. iNews HD
    257. tVN Movies
    258. Хузур ТВ (1080p) [Not 24/7]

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
