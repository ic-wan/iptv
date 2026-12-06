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
    15. Pontv (720p)
    16. R tv
    17. Radio kita tv (1080p)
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

  📁 Grup: [Lokal (auto)] (279 Channel)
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
    14. Al Ekhbariya
    15. Al Qamar TV (1080p)
    16. Al Wafa Tarim
    17. American Gladiators
    18. An Ninh TV HD (1080p)
    19. Anadolu Net TV (1080p)
    20. Angel TV Indonesia (720p)
    21. Animal Planet
    22. Ashiil TV (480p)
    23. Astro Blitar TV
    24. Astro Blitar TV (720p)
    25. Atomic Academy TV (480p)
    26. Atomic TV (360p)
    27. Azan TV
    28. BBC LIFESTYLE
    29. BBC Lifestyle
    30. BET Cinema
    31. BMS TV
    32. BN Channel (ChannelFeed)
    33. BRTV
    34. BRTV (720p)
    35. BTV
    36. BTV (Channel Feed)
    37. BTV (V+)
    38. Baan Baan TV 73
    39. Bad Girls Club
    40. Balapan HD (1080p)
    41. Balikpapan TV (720p)
    42. Bandung TV (360p)
    43. Banjar TV
    44. Banjar TV (720p) [Not 24/7]
    45. Banten TV
    46. Batam TV (480p) [Not 24/7]
    47. Berita Satu
    48. Berita Satu (DensTV)
    49. Binh Thuan TV (720p)
    50. Bir TV (720p)
    51. Bungo TV
    52. CNBC
    53. CNBC Indonesia (ChannelFeed)
    54. CNN
    55. CRTV
    56. CTV Dla Ciebie TV
    57. Cao Bằng TV (720p)
    58. Caruban TV
    59. Channel Jowo (DensTV)
    60. Clan Internacional Americas (1080p) [Geo-blocked]
    61. Cooking TV
    62. Crema TV
    63. DAAI TV
    64. DAAI TV (Dens)
    65. DENS Show Bizz
    66. DIM TV
    67. DMI TV (2)
    68. DMI TV (576i)
    69. Dhoho TV
    70. Discovery Channel
    71. Distretto di Polizia
    72. Dunia Lain
    73. Duta TV
    74. Eat N Go
    75. Efarina TV
    76. Elshinta TV
    77. EmanTv (1080p)
    78. Familien fra Bryggen
    79. Fashion TV
    80. Ficom Channel
    81. France 24
    82. GTV
    83. Garuda TV (1080p)
    84. Garuda TV (ChannelFeed)
    85. Garuda TV (Flashcon)
    86. Hmong Star TV (720p) [Not 24/7]
    87. Home for the Holidays
    88. Hyder TV (720p)
    89. I Am Channel (2)
    90. I Am Channel (576p)
    91. Indonesiana TV (ChannelFeed)
    92. Indosiar HD
    93. Inter TV (1080p)
    94. Iunior TV (1080p)
    95. JTV (720p)
    96. JTV Kediri (1080p) [Not 24/7]
    97. JTV Madiun
    98. JTV Malang (480p)
    99. Jagantara TV
    100. Jambi TV
    101. Jawa Pos TV Jakarta (720p)
    102. Jogja TV (720p) [Not 24/7]
    103. Kenan y Kel
    104. Kilisuci TV
    105. Knowledge+
    106. Kordia TV (1080p)
    107. La 2
    108. Lingkar TV
    109. LingkarTV
    110. Love Nature V+
    111. Love the Planet (1080p)
    112. MAGNA Channel (DensTV)
    113. MAGNA TV (ChannelFeed)
    114. MBG TV (1080p)
    115. MDTV
    116. MDTV (DensTV)
    117. MNC Entertainment
    118. MQTV
    119. MTV Ridiculousness
    120. MTV Ridiculousness (United States) LatAm (720p)
    121. Madani TV
    122. Madani TV (720p)
    123. Madu TV
    124. Magna Channel
    125. Magna Channel (1080p)
    126. Medicine Woman
    127. Metro TV
    128. MetroTV (DensTV)
    129. MetroTV (Flashcon)
    130. Most Haunted
    131. Mr. Bean Animated
    132. Music TV
    133. Myanmar International TV
    134. Mystery & Paranormal-Geo
    135. NET TV
    136. NHK World Premium
    137. NatureTime
    138. Naturescape
    139. Nick Jr. Club
    140. Nordisk krim fra Viaplay
    141. Nusantara TV (2)
    142. Nusantara TV (ChannelFeed)
    143. Omid e Iran TV
    144. Peer TV Sudtirol (1080p)
    145. Pluto TV Aventure
    146. Pluto TV Brigade Criminelle
    147. Pluto TV Competencias
    148. Pluto TV Documentari
    149. Pluto TV Film Storici
    150. Pluto TV Harlequin
    151. Pluto TV KFOOD
    152. Pluto TV Retro Crime Action
    153. Pluto TV Sci-fi Series
    154. Pluto TV Sports
    155. Qui veut gagner des millions?
    156. RCTV
    157. RCTV (Indonesia) (720p) [Not 24/7]
    158. Radio 51 TV
    159. Rajawali TV
    160. Rede Impacto Gospel TV (720p)
    161. Rinjani TV
    162. Rodja.tv
    163. Romance 365
    164. Ryan and Friends
    165. SMTV (2)
    166. SMTV (720p)
    167. Salam TV (2)
    168. Salam TV (720p)
    169. Salira TV
    170. Sam and Colby
    171. Sangaji TV (2)
    172. Sangaji TV (720p)
    173. Settimo Cielo
    174. SindoNews
    175. SindoNews (V+)
    176. Sketchy AF
    177. Slager TV
    178. Sriwijaya TV (720p) [Not 24/7]
    179. Stara TV
    180. Stara TV Bojonegoro (720p)
    181. Stara TV Jakarta (1080p)
    182. Stara TV Parahyangan (720p)
    183. Superyacht TV
    184. Surau TV (720p)
    185. Survivor
    186. Szlagier TV
    187. Sí quiero ese vestido
    188. TATV
    189. TLC HD
    190. TV Aldeia
    191. TV Mu
    192. TV Mu (720p) [Not 24/7]
    193. TV5 Monde
    194. TV9 Nusantara
    195. TVE Internacional America (576p) [Geo-blocked]
    196. TVE Star (576p)
    197. TVE Star HD (1080p)
    198. TVOne (DensTV)
    199. TVRI
    200. TVRI (1080i)
    201. TVRI Aceh
    202. TVRI Aceh (720p)
    203. TVRI Ambon
    204. TVRI Babel
    205. TVRI Bali
    206. TVRI Bali (480p)
    207. TVRI Bangka Belitung (480p)
    208. TVRI Bengkulu
    209. TVRI Bengkulu (480p)
    210. TVRI DKI
    211. TVRI Gorontalo
    212. TVRI Gorontalo (480p)
    213. TVRI Jabar
    214. TVRI Jakarta (576i) [Not 24/7]
    215. TVRI Jambi
    216. TVRI Jambi (720p) [Not 24/7]
    217. TVRI Jateng
    218. TVRI Jatim
    219. TVRI Jawa Tengah (720p)
    220. TVRI Jawa Timur (720p)
    221. TVRI Jogja
    222. TVRI Kalbar
    223. TVRI Kalimantan Barat (480p)
    224. TVRI Kalimantan Selatan (720p)
    225. TVRI Kalimantan Tengah (480p)
    226. TVRI Kalimantan Timur (720p)
    227. TVRI Kalsel
    228. TVRI Kalteng
    229. TVRI Kaltim
    230. TVRI Lampung
    231. TVRI Lampung (720p)
    232. TVRI Maluku (480p)
    233. TVRI NTB
    234. TVRI NTT
    235. TVRI Nasional
    236. TVRI North Sulawesi (1080p)
    237. TVRI North Sumatra (1080p)
    238. TVRI Nusa Tenggara Barat (720p)
    239. TVRI Nusa Tenggara Timur (480p)
    240. TVRI Papua
    241. TVRI Papua (480p)
    242. TVRI Papua barat
    243. TVRI Riau
    244. TVRI Riau (720p) [Not 24/7]
    245. TVRI Sulawesi Barat (720p)
    246. TVRI Sulawesi Selatan (480p)
    247. TVRI Sulawesi Tengah (720p)
    248. TVRI Sulawesi Tenggara (480p)
    249. TVRI Sulbar
    250. TVRI Sulsel
    251. TVRI Sulteng
    252. TVRI Sultra
    253. TVRI Sulut
    254. TVRI Sumatera Barat (720p)
    255. TVRI Sumatera Selatan (480p)
    256. TVRI Sumbar
    257. TVRI Sumsel
    258. TVRI Sumut
    259. TVRI West Papua (1080p)
    260. TVRI Yogyakarta (720p)
    261. The Indonesia Channel (1080p)
    262. The Indonesia Channel (2)
    263. The L Word
    264. Trans7 (Transcorp)
    265. Trans7 HD
    266. TransTV (Transcorp)
    267. TransTV HD
    268. Tropical Moon Urban TV [Not 24/7]
    269. U Channel
    270. UG.tv
    271. UGTV (720p)
    272. USM TV
    273. Warner TV Asia (720p)
    274. X-Factor: Das Unfassbare
    275. YOY International
    276. Z Nation
    277. iLol Funny
    278. iNews HD
    279. Хузур ТВ (1080p) [Not 24/7]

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
