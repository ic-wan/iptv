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

  📁 Grup: [Lokal] (28 Channel)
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
    17. Radar tasikmalaya tv (720p) [not 24/7]
    18. Salira tv (720p)
    19. Stara tv (720p)
    20. Stara tv bandung (1080p)
    21. Stara tv cianjur (720p)
    22. Stara tv malang (1080p)
    23. Tatv (720p) [not 24/7]
    24. Tv one
    25. Tv tabalong (720p) [not 24/7]
    26. Tv9 nusantara (720p)
    27. Tvri jawa barat (480p)
    28. Tvri world

  📁 Grup: [Lokal (auto)] (330 Channel)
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
    44. Bahrain Sports 2
    45. Balapan HD (1080p)
    46. Balapan International (1080p)
    47. Balikpapan TV (720p)
    48. Bandung TV (360p)
    49. Banjar TV
    50. Banjar TV (720p) [Not 24/7]
    51. Banten TV
    52. Batam TV (480p) [Not 24/7]
    53. Berita Satu
    54. Berita Satu (DensTV)
    55. Binh Thuan TV (720p)
    56. Bungo TV
    57. CNBC
    58. CNBC Indonesia (ChannelFeed)
    59. CRTV
    60. CTV Dla Ciebie TV
    61. Canal Rural
    62. Cao Bằng TV (720p)
    63. Caruban TV
    64. Casual Golf
    65. Channel Jowo (DensTV)
    66. Clan Internacional Americas (1080p) [Geo-blocked]
    67. Cooking TV
    68. Crema TV
    69. Crime Up Close
    70. DAAI TV
    71. DAAI TV (Dens)
    72. DENS Show Bizz
    73. DIM TV
    74. DMI TV (2)
    75. DMI TV (576i)
    76. Der Denver-Clan
    77. Dhoho TV
    78. Die Addams Family
    79. Discovery Channel
    80. Distretto di Polizia
    81. Dragon Ball Z
    82. Dunia Lain
    83. Duta TV
    84. Eat N Go
    85. Efarina TV
    86. El Capo
    87. Elshinta TV
    88. Empeños a lo bestia
    89. FOX Deportes
    90. Fajar TV (720p) [Not 24/7]
    91. Familien fra Bryggen
    92. Fashion TV
    93. Ficom Channel
    94. France 24
    95. Frusna Vägar
    96. GTV
    97. Garuda TV (1080p)
    98. Garuda TV (ChannelFeed)
    99. Garuda TV (Flashcon)
    100. Gigolos
    101. Hmong Star TV (720p) [Not 24/7]
    102. Home for the Holidays
    103. Hyder TV (720p)
    104. I Am Channel (2)
    105. I Am Channel (576p)
    106. I Puffi
    107. I soliti idioti
    108. Indonesia Movie Channel (Vision+)
    109. Indonesiana TV (ChannelFeed)
    110. Indosiar
    111. Indosiar HD
    112. Inter TV (1080p)
    113. Iunior TV (1080p)
    114. JTV (720p)
    115. JTV Kediri (1080p) [Not 24/7]
    116. JTV Madiun
    117. JTV Madura (480p) [Not 24/7]
    118. JTV Malang (480p)
    119. Jakt är Jakt
    120. Jambi TV
    121. Jawa Pos TV Jakarta (720p)
    122. Jogja TV (720p) [Not 24/7]
    123. Kenan y Kel
    124. Knowledge+
    125. Kordia TV (1080p)
    126. La 2
    127. La novia de Estambul
    128. Lingkar TV
    129. LingkarTV
    130. Love After Lock Up
    131. Love Nature V+
    132. Love the Planet (1080p)
    133. MAGNA Channel (DensTV)
    134. MAGNA TV (ChannelFeed)
    135. MBG TV (1080p)
    136. MDTV
    137. MDTV (DensTV)
    138. MLB
    139. MNC Entertainment
    140. MNC TV (RCTI+)
    141. MQTV
    142. MTV Ridiculousness
    143. MTV Ridiculousness (United States) LatAm (720p)
    144. MaEzer Semay TV (1080p)
    145. Madu TV
    146. Magna Channel
    147. Magna Channel (1080p)
    148. Married to Medicine
    149. MasterChef México
    150. Medicine Woman
    151. Metro TV
    152. MetroTV (DensTV)
    153. MetroTV (Flashcon)
    154. Moranguinho
    155. Most Haunted
    156. Mr. Bean Animated
    157. Music TV
    158. Myanmar International TV
    159. Mystery & Paranormal-Geo
    160. NET
    161. NHK World Premium
    162. NatureTime
    163. Naturescape
    164. Nick Jr. Club
    165. Nickelodeon en español
    166. Nordisk krim fra Viaplay
    167. Nusantara TV (2)
    168. Nusantara TV (ChannelFeed)
    169. Nusantara TV (DensTV)
    170. Omid e Iran TV
    171. Peer TV Sudtirol (1080p)
    172. Pluto TV 90s Hit Comedy
    173. Pluto TV Adult Animation
    174. Pluto TV Aventure
    175. Pluto TV Brigade Criminelle
    176. Pluto TV Competencias
    177. Pluto TV Comédie
    178. Pluto TV Crime
    179. Pluto TV Documentari
    180. Pluto TV Explore
    181. Pluto TV Family Movie Club
    182. Pluto TV Film Storici
    183. Pluto TV Harlequin
    184. Pluto TV Håndbold Highlights
    185. Pluto TV Investigação
    186. Pluto TV KFOOD
    187. Pluto TV Kultfilmer
    188. Pluto TV Retro Crime Action
    189. Pluto TV Sci-fi Series
    190. Pluto TV Sports
    191. Pluto TV Tecknat
    192. Pokémon
    193. Qui veut gagner des millions?
    194. RCTI (RCTI+)
    195. RCTV
    196. RCTV (Indonesia) (720p) [Not 24/7]
    197. Radio 51 TV
    198. Rajawali TV
    199. Red Shoe Diaries
    200. Rede Impacto Gospel TV (720p)
    201. Rodja.tv
    202. Romance 365
    203. Ryan and Friends
    204. SCTV
    205. SMTV (2)
    206. SMTV (720p)
    207. Salam TV (2)
    208. Salam TV (720p)
    209. Salira TV
    210. Sam and Colby
    211. Sangaji TV (2)
    212. Sangaji TV (720p)
    213. Series made in Spain de Pluto TV
    214. Settimo Cielo
    215. SindoNews
    216. SindoNews (V+)
    217. Sketchy AF
    218. Slager TV
    219. Sriwijaya TV (720p) [Not 24/7]
    220. Star Trek Movies
    221. Stara TV
    222. Stara TV Bojonegoro (720p)
    223. Stara TV Jakarta (1080p)
    224. Stara TV Parahyangan (720p)
    225. Superyacht TV
    226. Surau TV (720p)
    227. Survivor
    228. Szlagier TV
    229. Sí quiero ese vestido
    230. TATV
    231. TLC HD
    232. TV Aldeia
    233. TV Mu
    234. TV Mu (720p) [Not 24/7]
    235. TV5 Monde
    236. TV9 Nusantara
    237. TVE Internacional America (576p) [Geo-blocked]
    238. TVE Star (576p)
    239. TVE Star HD (1080p)
    240. TVNBN
    241. TVOne (DensTV)
    242. TVRI
    243. TVRI (1080i)
    244. TVRI Aceh
    245. TVRI Aceh (720p)
    246. TVRI Ambon
    247. TVRI Babel
    248. TVRI Bali
    249. TVRI Bali (480p)
    250. TVRI Bangka Belitung (480p)
    251. TVRI Bengkulu
    252. TVRI Bengkulu (480p)
    253. TVRI DKI
    254. TVRI Gorontalo
    255. TVRI Gorontalo (480p)
    256. TVRI Jabar
    257. TVRI Jakarta (576i) [Not 24/7]
    258. TVRI Jambi
    259. TVRI Jambi (720p) [Not 24/7]
    260. TVRI Jateng
    261. TVRI Jatim
    262. TVRI Jawa Tengah (720p)
    263. TVRI Jawa Timur (720p)
    264. TVRI Jogja
    265. TVRI Kalbar
    266. TVRI Kalimantan Barat (480p)
    267. TVRI Kalimantan Selatan (720p)
    268. TVRI Kalimantan Tengah (480p)
    269. TVRI Kalimantan Timur (720p)
    270. TVRI Kalsel
    271. TVRI Kalteng
    272. TVRI Kaltim
    273. TVRI Lampung
    274. TVRI Lampung (720p)
    275. TVRI Maluku (480p)
    276. TVRI NTB
    277. TVRI NTT
    278. TVRI Nasional
    279. TVRI North Sulawesi (1080p)
    280. TVRI North Sumatra (1080p)
    281. TVRI Nusa Tenggara Barat (720p)
    282. TVRI Nusa Tenggara Timur (480p)
    283. TVRI Papua
    284. TVRI Papua (480p)
    285. TVRI Papua barat
    286. TVRI Riau
    287. TVRI Riau (720p) [Not 24/7]
    288. TVRI Sulawesi Barat (720p)
    289. TVRI Sulawesi Selatan (480p)
    290. TVRI Sulawesi Tengah (720p)
    291. TVRI Sulawesi Tenggara (480p)
    292. TVRI Sulbar
    293. TVRI Sulsel
    294. TVRI Sulteng
    295. TVRI Sultra
    296. TVRI Sulut
    297. TVRI Sumatera Barat (720p)
    298. TVRI Sumatera Selatan (480p)
    299. TVRI Sumbar
    300. TVRI Sumsel
    301. TVRI Sumut
    302. TVRI West Papua (1080p)
    303. TVRI Yogyakarta (720p)
    304. Tastemade Casa
    305. Tempero de Fim de Ano
    306. The Amazing Race
    307. The Bob Ross Channel
    308. The Indonesia Channel (1080p)
    309. The Indonesia Channel (2)
    310. The L Word
    311. Timor TV
    312. Trans7 (Transcorp)
    313. Trans7 HD
    314. TransTV (Transcorp)
    315. TransTV HD
    316. Tropical Moon Urban TV [Not 24/7]
    317. U Channel
    318. UG.tv
    319. UGTV (720p)
    320. USM TV
    321. Warner TV
    322. Warner TV Asia (720p)
    323. Wrestling Legends TV
    324. X-Factor: Das Unfassbare
    325. YOY International
    326. Z Nation
    327. chien flic
    328. iLol Funny
    329. iNews HD
    330. Хузур ТВ (1080p) [Not 24/7]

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
