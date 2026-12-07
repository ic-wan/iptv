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
    7. Jowo
    8. Kawanua tv (720p)
    9. Kompas tv
    10. Madu tv (576p)
    11. Moji tv
    12. Mqtv (720p) [not 24/7]
    13. Nhk world japan
    14. Padang tv (720p) [not 24/7]
    15. Pontv (720p)
    16. R tv
    17. Radar tasikmalaya tv (720p) [not 24/7]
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

  📁 Grup: [Lokal (auto)] (296 Channel)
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
    10. ATV (Turkiye) (1080p)
    11. AXN
    12. Aathavan TV (720p)
    13. Abadan
    14. Ahsan TV
    15. Ajman TV (1080p)
    16. Al Ekhbariya
    17. Al Qamar TV (1080p)
    18. Al Wafa Tarim
    19. American Gladiators
    20. An Ninh TV HD (1080p)
    21. Anadolu Net TV (1080p)
    22. Angel TV Indonesia (720p)
    23. Animal Planet
    24. Ashiil TV (480p)
    25. Astro Blitar TV (720p)
    26. Atomic Academy TV (480p)
    27. Atomic TV (360p)
    28. Azan TV
    29. BBC LIFESTYLE
    30. BBC Lifestyle
    31. BET Cinema
    32. BMS TV
    33. BN Channel (ChannelFeed)
    34. BRTV
    35. BRTV (720p)
    36. BTV
    37. BTV (Channel Feed)
    38. BTV (V+)
    39. Baan Baan TV 73
    40. Bad Girls Club
    41. Balapan HD (1080p)
    42. Balapan International (1080p)
    43. Balikpapan TV (720p)
    44. Bandung TV (360p)
    45. Banjar TV
    46. Banjar TV (720p) [Not 24/7]
    47. Banten TV
    48. Batam TV (480p) [Not 24/7]
    49. Berita Satu
    50. Berita Satu (DensTV)
    51. Binh Thuan TV (720p)
    52. Bungo TV
    53. CNBC
    54. CNBC Indonesia (ChannelFeed)
    55. CNN
    56. CNN Indonesia (ChannelFeed)
    57. CRTV
    58. CTV Dla Ciebie TV
    59. Cao Bằng TV (720p)
    60. Caruban TV
    61. Channel Jowo (DensTV)
    62. Clan Internacional Americas (1080p) [Geo-blocked]
    63. Cooking TV
    64. Crema TV
    65. DAAI TV
    66. DAAI TV (Dens)
    67. DENS Show Bizz
    68. DIM TV
    69. DMI TV (2)
    70. DMI TV (576i)
    71. Dhoho TV
    72. Discovery Channel
    73. Distretto di Polizia
    74. Dunia Lain
    75. Duta TV
    76. Eat N Go
    77. Efarina TV
    78. Elshinta TV
    79. EmanTv (1080p)
    80. Empeños a lo bestia
    81. Familien fra Bryggen
    82. Fashion TV
    83. Ficom Channel
    84. France 24
    85. GTV
    86. Garuda TV (1080p)
    87. Garuda TV (ChannelFeed)
    88. Garuda TV (Flashcon)
    89. Hmong Star TV (720p) [Not 24/7]
    90. Home for the Holidays
    91. Hyder TV (720p)
    92. I Am Channel (2)
    93. I Am Channel (576p)
    94. INSERT
    95. Indonesia Movie Channel (Vision+)
    96. Indonesiana TV (ChannelFeed)
    97. Indosiar HD
    98. Inter TV (1080p)
    99. Iunior TV (1080p)
    100. JAKTV (Vision +)
    101. JTV (720p)
    102. JTV Kediri (1080p) [Not 24/7]
    103. JTV Madiun
    104. JTV Malang (480p)
    105. Jambi TV
    106. Jawa Pos TV Jakarta (720p)
    107. Jogja TV (720p) [Not 24/7]
    108. Kenan y Kel
    109. Kilisuci TV
    110. Knowledge+
    111. Kordia TV (1080p)
    112. La 2
    113. Lingkar TV
    114. LingkarTV
    115. Love Nature V+
    116. Love the Planet (1080p)
    117. MAGNA Channel (DensTV)
    118. MAGNA TV (ChannelFeed)
    119. MBG TV (1080p)
    120. MDTV
    121. MDTV (DensTV)
    122. MNC Entertainment
    123. MNC TV (Vision+)
    124. MNCTV
    125. MQTV
    126. MTV Ridiculousness
    127. MTV Ridiculousness (United States) LatAm (720p)
    128. Madani TV
    129. Madani TV (720p)
    130. Madu TV
    131. Magna Channel
    132. Magna Channel (1080p)
    133. MasterChef México
    134. Medicine Woman
    135. Metro TV
    136. MetroTV (DensTV)
    137. MetroTV (Flashcon)
    138. Most Haunted
    139. Mr. Bean Animated
    140. Music TV
    141. Mystery & Paranormal-Geo
    142. NET TV
    143. NHK World Premium
    144. NatureTime
    145. Naturescape
    146. Nick Jr. Club
    147. Nordisk krim fra Viaplay
    148. Nusantara TV (2)
    149. Nusantara TV (ChannelFeed)
    150. Omid e Iran TV
    151. Peer TV Sudtirol (1080p)
    152. Pluto TV Aventure
    153. Pluto TV Brigade Criminelle
    154. Pluto TV Competencias
    155. Pluto TV Crime
    156. Pluto TV Documentari
    157. Pluto TV Film Storici
    158. Pluto TV Harlequin
    159. Pluto TV Investigação
    160. Pluto TV KFOOD
    161. Pluto TV Retro Crime Action
    162. Pluto TV Sci-fi Series
    163. Pluto TV Sports
    164. Qui veut gagner des millions?
    165. RCTI (Vision+)
    166. RCTV
    167. RCTV (Indonesia) (720p) [Not 24/7]
    168. Radio 51 TV
    169. Red Shoe Diaries
    170. Rede Impacto Gospel TV (720p)
    171. Riau TV (1080p) [Not 24/7]
    172. Rinjani TV
    173. Rodja.tv
    174. Romance 365
    175. Ryan and Friends
    176. SCTV HD
    177. SMTV (2)
    178. SMTV (720p)
    179. Salam TV (2)
    180. Salam TV (720p)
    181. Salira TV
    182. Sam and Colby
    183. Sangaji TV (2)
    184. Sangaji TV (720p)
    185. Series made in Spain de Pluto TV
    186. Settimo Cielo
    187. SindoNews
    188. SindoNews (V+)
    189. Sketchy AF
    190. Slager TV
    191. Sriwijaya TV (720p) [Not 24/7]
    192. Star Trek Movies
    193. Stara TV
    194. Stara TV Bojonegoro (720p)
    195. Stara TV Jakarta (1080p)
    196. Stara TV Parahyangan (720p)
    197. Superyacht TV
    198. Surau TV (720p)
    199. Survivor
    200. Szlagier TV
    201. Sí quiero ese vestido
    202. TATV
    203. TLC HD
    204. TV Aldeia
    205. TV Mu
    206. TV Mu (720p) [Not 24/7]
    207. TV5 Monde
    208. TV9 Nusantara
    209. TVE Internacional America (576p) [Geo-blocked]
    210. TVE Star (576p)
    211. TVE Star HD (1080p)
    212. TVOne (DensTV)
    213. TVRI
    214. TVRI (1080i)
    215. TVRI Aceh
    216. TVRI Aceh (720p)
    217. TVRI Ambon
    218. TVRI Babel
    219. TVRI Bali
    220. TVRI Bali (480p)
    221. TVRI Bangka Belitung (480p)
    222. TVRI Bengkulu
    223. TVRI Bengkulu (480p)
    224. TVRI DKI
    225. TVRI Gorontalo
    226. TVRI Gorontalo (480p)
    227. TVRI Jabar
    228. TVRI Jakarta (576i) [Not 24/7]
    229. TVRI Jambi
    230. TVRI Jambi (720p) [Not 24/7]
    231. TVRI Jateng
    232. TVRI Jatim
    233. TVRI Jawa Tengah (720p)
    234. TVRI Jawa Timur (720p)
    235. TVRI Jogja
    236. TVRI Kalbar
    237. TVRI Kalimantan Barat (480p)
    238. TVRI Kalimantan Selatan (720p)
    239. TVRI Kalimantan Tengah (480p)
    240. TVRI Kalimantan Timur (720p)
    241. TVRI Kalsel
    242. TVRI Kalteng
    243. TVRI Kaltim
    244. TVRI Lampung
    245. TVRI Lampung (720p)
    246. TVRI Maluku (480p)
    247. TVRI NTB
    248. TVRI NTT
    249. TVRI Nasional
    250. TVRI North Sulawesi (1080p)
    251. TVRI North Sumatra (1080p)
    252. TVRI Nusa Tenggara Barat (720p)
    253. TVRI Nusa Tenggara Timur (480p)
    254. TVRI Papua
    255. TVRI Papua (480p)
    256. TVRI Papua barat
    257. TVRI Riau
    258. TVRI Riau (720p) [Not 24/7]
    259. TVRI Sulawesi Barat (720p)
    260. TVRI Sulawesi Selatan (480p)
    261. TVRI Sulawesi Tengah (720p)
    262. TVRI Sulawesi Tenggara (480p)
    263. TVRI Sulbar
    264. TVRI Sulsel
    265. TVRI Sulteng
    266. TVRI Sultra
    267. TVRI Sulut
    268. TVRI Sumatera Barat (720p)
    269. TVRI Sumatera Selatan (480p)
    270. TVRI Sumbar
    271. TVRI Sumsel
    272. TVRI Sumut
    273. TVRI West Papua (1080p)
    274. TVRI Yogyakarta (720p)
    275. The Indonesia Channel (1080p)
    276. The Indonesia Channel (2)
    277. The L Word
    278. Timor TV
    279. Trans7 (Transcorp)
    280. Trans7 HD
    281. TransTV (Transcorp)
    282. TransTV HD
    283. Tropical Moon Urban TV [Not 24/7]
    284. U Channel
    285. UG.tv
    286. UGTV (720p)
    287. USM TV
    288. Warner TV
    289. Warner TV Asia (720p)
    290. X-Factor: Das Unfassbare
    291. YOY International
    292. Z Nation
    293. chien flic
    294. iLol Funny
    295. iNews HD
    296. Хузур ТВ (1080p) [Not 24/7]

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
