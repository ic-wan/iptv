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

  📁 Grup: [Lokal] (29 Channel)
  ----------------------------------------
    1. Bandung tv (360p)
    2. Caruban tv (1080p)
    3. Duta tv (360p) [not 24/7]
    4. Efarina tv (720p)
    5. Indonesiana tv
    6. Izzah tv (480p)
    7. Jowo
    8. Kawanua tv (720p)
    9. Kompas tv
    10. Madu tv (576p)
    11. Moji tv
    12. Mqtv (720p) [not 24/7]
    13. Nhk world japan
    14. Pontv (720p)
    15. R tv
    16. Radio kita tv (1080p)
    17. Rodja tv (720p)
    18. Salira tv (720p)
    19. Smtv (720p) [not 24/7]
    20. Stara tv (720p)
    21. Stara tv bandung (1080p)
    22. Stara tv cianjur (720p)
    23. Stara tv malang (1080p)
    24. Tatv (720p) [not 24/7]
    25. Tv one
    26. Tv tabalong (720p) [not 24/7]
    27. Tv9 nusantara (720p)
    28. Tvri jawa barat (480p)
    29. Tvri world

  📁 Grup: [Lokal (auto)] (261 Channel)
  ----------------------------------------
    1. !nsert
    2. 24 Horas (720p)
    3. 24 Канал (1080p)
    4. 9 Crime
    5. A Para (1080p)
    6. A Spor SD (1080p)
    7. ABC Australia
    8. AKTV
    9. ALJAZEERA
    10. AXN
    11. Aathavan TV (720p)
    12. Abadan
    13. Ahsan TV
    14. Ajman TV (1080p)
    15. Al Ekhbariya
    16. Al Qamar TV (1080p)
    17. Al Wafa Tarim
    18. Anadolu Net TV (1080p)
    19. Angel TV Indonesia (720p)
    20. Animal Planet
    21. Ashiil TV (2)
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
    38. Balikpapan TV (720p)
    39. Bandung TV (360p)
    40. Banjar TV
    41. Banjar TV (720p) [Not 24/7]
    42. Banten TV
    43. Batam TV (480p) [Not 24/7]
    44. Berita Satu
    45. Berita Satu (DensTV)
    46. Bir TV (720p)
    47. Bungo TV
    48. CNBC
    49. CNBC Indonesia
    50. CNBC Indonesia (ChannelFeed)
    51. CNN
    52. CNN Indonesia
    53. CNN Indonesia (ChannelFeed)
    54. CRTV
    55. CTV Dla Ciebie TV
    56. Cao Bằng TV (720p)
    57. Caruban TV
    58. Channel Jowo (DensTV)
    59. Clan Internacional Americas (1080p) [Geo-blocked]
    60. Cooking TV
    61. Crema TV
    62. DAAI TV
    63. DAAI TV (Dens)
    64. DENS Show Bizz
    65. DIM TV
    66. DMI TV (2)
    67. DMI TV (576i)
    68. Dhoho TV
    69. Discovery Channel
    70. Dunia Lain
    71. Duta TV
    72. Eat N Go
    73. Efarina TV
    74. Elshinta TV
    75. Fashion TV
    76. Ficom Channel
    77. France 24
    78. GTV
    79. Garuda TV (1080p)
    80. Garuda TV (ChannelFeed)
    81. Garuda TV (Flashcon)
    82. Hmong Star TV (720p) [Not 24/7]
    83. Hyder TV (720p)
    84. I Am Channel (2)
    85. I Am Channel (576p)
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
    98. Kilisuci TV
    99. Knowledge+
    100. Kordia TV (1080p)
    101. La 2
    102. Lingkar TV
    103. LingkarTV
    104. Love Nature V+
    105. Love the Planet (1080p)
    106. MAGNA Channel (DensTV)
    107. MAGNA TV (ChannelFeed)
    108. MBG TV (1080p)
    109. MDTV
    110. MDTV (DensTV)
    111. MNC Entertainment
    112. MQTV
    113. MTV Ridiculousness
    114. MTV Ridiculousness (United States) LatAm (720p)
    115. Madani TV
    116. Madani TV (720p)
    117. Madu TV
    118. Magna Channel
    119. Magna Channel (1080p)
    120. Metro TV
    121. MetroTV (DensTV)
    122. MetroTV (Flashcon)
    123. Music TV
    124. Myanmar International TV
    125. Mystery & Paranormal-Geo
    126. NET TV
    127. NHK World Premium
    128. Naturescape
    129. Nusantara TV (2)
    130. Nusantara TV (ChannelFeed)
    131. Omid e Iran TV
    132. PKTV (2)
    133. PKTV (480p)
    134. Peer TV Sudtirol (1080p)
    135. Pluto TV Documentari
    136. Pluto TV Film Storici
    137. Pluto TV Retro Crime Action
    138. Pluto TV Sci-fi Series
    139. RCTV
    140. RCTV (Indonesia) (720p) [Not 24/7]
    141. Radio 51 TV
    142. Rajawali TV
    143. Rede Impacto Gospel TV (720p)
    144. Riau TV (1080p) [Not 24/7]
    145. Rinjani TV
    146. Rodja.tv
    147. Ryan and Friends
    148. SCTV (DASH/MPD)
    149. SMTV (2)
    150. SMTV (720p)
    151. Salam TV (2)
    152. Salam TV (720p)
    153. Salira TV
    154. Sangaji TV (2)
    155. Sangaji TV (720p)
    156. SindoNews
    157. SindoNews (V+)
    158. Slager TV
    159. Sriwijaya TV (720p) [Not 24/7]
    160. Stara TV
    161. Stara TV Bojonegoro (720p)
    162. Stara TV Jakarta (1080p)
    163. Stara TV Parahyangan (720p)
    164. Superyacht TV
    165. Surau TV (720p)
    166. Szlagier TV
    167. TATV
    168. TLC HD
    169. TV Aldeia
    170. TV Mu
    171. TV Mu (720p) [Not 24/7]
    172. TV5 Monde
    173. TV9 Nusantara
    174. TVE Internacional America (576p) [Geo-blocked]
    175. TVE Star (576p)
    176. TVE Star HD (1080p)
    177. TVOne (DensTV)
    178. TVRI
    179. TVRI (1080i)
    180. TVRI (1080p)
    181. TVRI Aceh
    182. TVRI Aceh (720p)
    183. TVRI Ambon
    184. TVRI Babel
    185. TVRI Bali
    186. TVRI Bali (480p)
    187. TVRI Bangka Belitung (480p)
    188. TVRI Bengkulu
    189. TVRI Bengkulu (480p)
    190. TVRI DKI
    191. TVRI Gorontalo
    192. TVRI Gorontalo (480p)
    193. TVRI Jabar
    194. TVRI Jakarta (576i) [Not 24/7]
    195. TVRI Jambi
    196. TVRI Jambi (720p) [Not 24/7]
    197. TVRI Jateng
    198. TVRI Jatim
    199. TVRI Jawa Tengah (720p)
    200. TVRI Jawa Timur (720p)
    201. TVRI Jogja
    202. TVRI Kalbar
    203. TVRI Kalimantan Barat (480p)
    204. TVRI Kalimantan Selatan (720p)
    205. TVRI Kalimantan Tengah (480p)
    206. TVRI Kalimantan Timur (720p)
    207. TVRI Kalsel
    208. TVRI Kalteng
    209. TVRI Kaltim
    210. TVRI Lampung
    211. TVRI Lampung (720p)
    212. TVRI Maluku (480p)
    213. TVRI NTB
    214. TVRI NTT
    215. TVRI Nasional
    216. TVRI North Sulawesi (1080p)
    217. TVRI North Sumatra (1080p)
    218. TVRI Nusa Tenggara Barat (720p)
    219. TVRI Nusa Tenggara Timur (480p)
    220. TVRI Papua
    221. TVRI Papua (480p)
    222. TVRI Papua barat
    223. TVRI Riau
    224. TVRI Riau (720p) [Not 24/7]
    225. TVRI Sulawesi Barat (720p)
    226. TVRI Sulawesi Selatan (480p)
    227. TVRI Sulawesi Tengah (720p)
    228. TVRI Sulawesi Tenggara (480p)
    229. TVRI Sulbar
    230. TVRI Sulsel
    231. TVRI Sulteng
    232. TVRI Sultra
    233. TVRI Sulut
    234. TVRI Sumatera Barat (720p)
    235. TVRI Sumatera Selatan (480p)
    236. TVRI Sumbar
    237. TVRI Sumsel
    238. TVRI Sumut
    239. TVRI West Papua (1080p)
    240. TVRI Yogyakarta (720p)
    241. The Indonesia Channel (1080p)
    242. The Indonesia Channel (2)
    243. Timor TV
    244. Trans TV HD (720p)
    245. Trans7 (Transcorp)
    246. Trans7 HD
    247. Trans7 HD (720p)
    248. TransTV (Transcorp)
    249. TransTV HD
    250. Tropical Moon Urban TV [Not 24/7]
    251. U Channel
    252. UG.tv
    253. UGTV (720p)
    254. USM TV
    255. VTV
    256. VTV (Indonesia) HD (1080p)
    257. Warner TV Asia (720p)
    258. YOY International
    259. iLol Funny
    260. iNews HD
    261. Хузур ТВ (1080p) [Not 24/7]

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
