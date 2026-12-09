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

  📁 Grup: [Lokal] (26 Channel)
  ----------------------------------------
    1. Bandung tv (360p)
    2. Banyumas tv (720p) [not 24/7]
    3. Caruban tv (1080p)
    4. Efarina tv (720p)
    5. Indonesiana tv
    6. Izzah tv (480p)
    7. Jowo
    8. Kawanua tv (720p)
    9. Kompas tv
    10. Moji tv
    11. Mqtv (720p) [not 24/7]
    12. Nhk world japan
    13. Pontv (720p)
    14. R tv
    15. Radio kita tv (1080p)
    16. Salira tv (720p)
    17. Smtv (720p) [not 24/7]
    18. Stara tv (720p)
    19. Stara tv bandung (1080p)
    20. Stara tv cianjur (720p)
    21. Stara tv malang (1080p)
    22. Tv one
    23. Tv tabalong (720p) [not 24/7]
    24. Tv9 nusantara (720p)
    25. Tvri jawa barat (480p)
    26. Tvri world

  📁 Grup: [Lokal (auto)] (319 Channel)
  ----------------------------------------
    1. !nsert
    2. 24 Horas (720p)
    3. 24 Канал (1080p)
    4. 9 Crime
    5. A Para (1080p)
    6. A Spor SD (1080p)
    7. ABC Australia
    8. ALJAZEERA
    9. ANTV HD (Vision+)
    10. AXN
    11. Aathavan TV (720p)
    12. Abadan
    13. Ahsan TV
    14. Ajman TV (1080p)
    15. Al Ekhbariya
    16. Al Qamar TV (1080p)
    17. Al Wafa Tarim
    18. American Gladiators
    19. An Ninh TV HD (1080p)
    20. Anadolu Net TV (1080p)
    21. Angel TV Indonesia (720p)
    22. Animal Planet
    23. Antiques Road Trip
    24. Ashiil TV (480p)
    25. Astro Blitar TV
    26. Astro Blitar TV (720p)
    27. Atomic Academy TV (480p)
    28. Atomic TV (360p)
    29. Azan TV
    30. BBC LIFESTYLE
    31. BBC Lifestyle
    32. BET Cinema
    33. BM&amp;C News
    34. BMS TV
    35. BN Channel (ChannelFeed)
    36. BN Channel (DensTV)
    37. BRTV
    38. BRTV (720p)
    39. BTV
    40. BTV (Channel Feed)
    41. BTV (V+)
    42. Baan Baan TV 73
    43. Bad Girls Club
    44. Balapan HD (1080p)
    45. Balapan International (1080p)
    46. Balikpapan TV (720p)
    47. Bandung TV (360p)
    48. Banjar TV
    49. Banjar TV (720p) [Not 24/7]
    50. Banten TV
    51. Berita Satu
    52. Berita Satu (DensTV)
    53. Binh Thuan TV (720p)
    54. Bungo TV
    55. CNBC
    56. CNBC Indonesia
    57. CNBC Indonesia (ChannelFeed)
    58. CNN Indonesia
    59. CNN Indonesia (ChannelFeed)
    60. CRTV
    61. CTV Dla Ciebie TV
    62. Cao Bằng TV (720p)
    63. Caruban TV
    64. Channel Jowo (DensTV)
    65. Clan Internacional Americas (1080p) [Geo-blocked]
    66. Cooking TV
    67. Crema TV
    68. Crime Up Close
    69. DAAI TV
    70. DAAI TV (Dens)
    71. DENS Show Bizz
    72. DIM TV
    73. DMI TV (2)
    74. DMI TV (576i)
    75. Die Addams Family
    76. Discovery Channel
    77. Distretto di Polizia
    78. Dunia Lain
    79. Eat N Go
    80. Efarina TV
    81. El Capo
    82. Elshinta TV
    83. EmanTv (1080p)
    84. Empeños a lo bestia
    85. Familien fra Bryggen
    86. Fashion TV
    87. France 24
    88. Frusna Vägar
    89. GTV
    90. Garuda TV (1080p)
    91. Garuda TV (ChannelFeed)
    92. Garuda TV (Flashcon)
    93. Hmong Star TV (720p) [Not 24/7]
    94. Home for the Holidays
    95. Hyder TV (720p)
    96. I Am Channel (2)
    97. I Am Channel (576p)
    98. Indonesia Movie Channel (Vision+)
    99. Indonesiana TV (ChannelFeed)
    100. Indosiar
    101. Indosiar HD
    102. Inter TV (1080p)
    103. Iunior TV (1080p)
    104. JTV (720p)
    105. JTV Kediri (1080p) [Not 24/7]
    106. JTV Madiun
    107. JTV Malang (480p)
    108. Jagantara TV
    109. Jambi TV
    110. Jawa Pos TV Jakarta (720p)
    111. Jogja TV (720p) [Not 24/7]
    112. Kenan y Kel
    113. Kilisuci TV
    114. Knowledge+
    115. Kordia TV (1080p)
    116. La 2
    117. Lingkar TV
    118. LingkarTV
    119. Love After Lock Up
    120. Love Nature V+
    121. Love the Planet (1080p)
    122. MAGNA Channel (DensTV)
    123. MAGNA TV (ChannelFeed)
    124. MBG TV (1080p)
    125. MDTV
    126. MDTV (DensTV)
    127. MLB
    128. MNC Entertainment
    129. MNC TV (RCTI+)
    130. MNC TV (Vision+)
    131. MQTV
    132. MTV Ridiculousness
    133. MTV Ridiculousness (United States) LatAm (720p)
    134. MaEzer Semay TV (1080p)
    135. Madani TV
    136. Madani TV (720p)
    137. Magna Channel
    138. Magna Channel (1080p)
    139. MasterChef México
    140. Medicine Woman
    141. Metro TV
    142. MetroTV (DensTV)
    143. MetroTV (Flashcon)
    144. Moranguinho
    145. Most Haunted
    146. Mr. Bean Animated
    147. Music TV
    148. Myanmar International TV
    149. Mystery & Paranormal-Geo
    150. NET
    151. NET TV
    152. NHK World Premium
    153. NatureTime
    154. Naturescape
    155. Nick Jr. Club
    156. Nickelodeon en español
    157. Nordisk krim fra Viaplay
    158. Nusantara TV (DensTV)
    159. Omid e Iran TV
    160. Peer TV Sudtirol (1080p)
    161. Pluto TV 90s Hit Comedy
    162. Pluto TV Adult Animation
    163. Pluto TV Aventure
    164. Pluto TV Brigade Criminelle
    165. Pluto TV Competencias
    166. Pluto TV Crime
    167. Pluto TV Documentari
    168. Pluto TV Film Storici
    169. Pluto TV Harlequin
    170. Pluto TV Investigação
    171. Pluto TV KFOOD
    172. Pluto TV Kultfilmer
    173. Pluto TV Retro Crime Action
    174. Pluto TV Sci-fi Series
    175. Pluto TV Sports
    176. Pokémon
    177. Qui veut gagner des millions?
    178. RCTI (RCTI+)
    179. RCTI (Vision+)
    180. RCTV
    181. RCTV (Indonesia) (720p) [Not 24/7]
    182. Radar Lampung TV (480p)
    183. Radio 51 TV
    184. Rajawali TV
    185. Red Shoe Diaries
    186. Rede Impacto Gospel TV (720p)
    187. Riau TV (1080p) [Not 24/7]
    188. Rodja.tv
    189. Romance 365
    190. Ryan and Friends
    191. SCTV
    192. SCTV (Vidio)
    193. SCTV HD
    194. SMTV (2)
    195. SMTV (720p)
    196. Salam TV (2)
    197. Salam TV (720p)
    198. Salira TV
    199. Sam and Colby
    200. Sangaji TV (2)
    201. Sangaji TV (720p)
    202. Series made in Spain de Pluto TV
    203. Settimo Cielo
    204. SindoNews
    205. SindoNews (V+)
    206. Sketchy AF
    207. Slager TV
    208. Star Trek Movies
    209. Stara TV
    210. Stara TV Bojonegoro (720p)
    211. Stara TV Jakarta (1080p)
    212. Stara TV Parahyangan (720p)
    213. Superyacht TV
    214. Surau TV (720p)
    215. Survivor
    216. Szlagier TV
    217. Sí quiero ese vestido
    218. TLC HD
    219. TV Aldeia
    220. TV Mu
    221. TV Mu (720p) [Not 24/7]
    222. TV5 Monde
    223. TV9 Nusantara
    224. TVE Internacional America (576p) [Geo-blocked]
    225. TVE Star (576p)
    226. TVE Star HD (1080p)
    227. TVOne (DensTV)
    228. TVRI
    229. TVRI (1080i)
    230. TVRI (1080p)
    231. TVRI Aceh
    232. TVRI Aceh (720p)
    233. TVRI Ambon
    234. TVRI Babel
    235. TVRI Bali
    236. TVRI Bali (480p)
    237. TVRI Bangka Belitung (480p)
    238. TVRI Bengkulu
    239. TVRI Bengkulu (480p)
    240. TVRI DKI
    241. TVRI Gorontalo
    242. TVRI Gorontalo (480p)
    243. TVRI Jabar
    244. TVRI Jakarta (576i) [Not 24/7]
    245. TVRI Jambi
    246. TVRI Jambi (720p) [Not 24/7]
    247. TVRI Jateng
    248. TVRI Jatim
    249. TVRI Jawa Tengah (720p)
    250. TVRI Jawa Timur (720p)
    251. TVRI Jogja
    252. TVRI Kalbar
    253. TVRI Kalimantan Barat (480p)
    254. TVRI Kalimantan Selatan (720p)
    255. TVRI Kalimantan Tengah (480p)
    256. TVRI Kalimantan Timur (720p)
    257. TVRI Kalsel
    258. TVRI Kalteng
    259. TVRI Kaltim
    260. TVRI Lampung
    261. TVRI Lampung (720p)
    262. TVRI Maluku (480p)
    263. TVRI NTB
    264. TVRI NTT
    265. TVRI Nasional
    266. TVRI North Sulawesi (1080p)
    267. TVRI North Sumatra (1080p)
    268. TVRI Nusa Tenggara Barat (720p)
    269. TVRI Nusa Tenggara Timur (480p)
    270. TVRI Papua
    271. TVRI Papua (480p)
    272. TVRI Papua barat
    273. TVRI Riau
    274. TVRI Riau (720p) [Not 24/7]
    275. TVRI Sulawesi Barat (720p)
    276. TVRI Sulawesi Selatan (480p)
    277. TVRI Sulawesi Tengah (720p)
    278. TVRI Sulawesi Tenggara (480p)
    279. TVRI Sulbar
    280. TVRI Sulsel
    281. TVRI Sulteng
    282. TVRI Sultra
    283. TVRI Sulut
    284. TVRI Sumatera Barat (720p)
    285. TVRI Sumatera Selatan (480p)
    286. TVRI Sumbar
    287. TVRI Sumsel
    288. TVRI Sumut
    289. TVRI West Papua (1080p)
    290. TVRI Yogyakarta (720p)
    291. Tempero de Fim de Ano
    292. The Bob Ross Channel
    293. The Indonesia Channel (1080p)
    294. The Indonesia Channel (2)
    295. The L Word
    296. Timor TV
    297. Trans TV HD (720p)
    298. Trans7 (Transcorp)
    299. Trans7 HD
    300. Trans7 HD (720p)
    301. TransTV (Transcorp)
    302. TransTV HD
    303. Tropical Moon Urban TV [Not 24/7]
    304. U Channel
    305. UG.tv
    306. UGTV (720p)
    307. USM TV
    308. VTV
    309. VTV (Indonesia) HD (1080p)
    310. Warner TV
    311. Warner TV Asia (720p)
    312. Wrestling Legends TV
    313. X-Factor: Das Unfassbare
    314. YOY International
    315. Z Nation
    316. chien flic
    317. iLol Funny
    318. iNews HD
    319. Хузур ТВ (1080p) [Not 24/7]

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
