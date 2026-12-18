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
    16. Radar tasikmalaya tv (720p) [not 24/7]
    17. Radio kita tv (1080p)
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

  📁 Grup: [Lokal (auto)] (333 Channel)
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
    10. ATV (Turkiye) (1080p)
    11. AXN
    12. Aathavan TV (720p)
    13. Abadan
    14. Ahsan TV
    15. Ajman TV (1080p)
    16. Al Ekhbariya
    17. Al Qamar TV (1080p)
    18. Al Wafa Tarim
    19. Alerte Cobra
    20. American Gladiators
    21. An Ninh TV HD (1080p)
    22. Anadolu Net TV (1080p)
    23. Angel TV Indonesia (720p)
    24. Animal Planet
    25. Antiques Road Trip
    26. Ashiil TV (480p)
    27. Astro Blitar TV
    28. Astro Blitar TV (720p)
    29. Atomic Academy TV (480p)
    30. Atomic TV (360p)
    31. Azan TV
    32. BBC LIFESTYLE
    33. BBC Lifestyle
    34. BET Cinema
    35. BM&amp;C News
    36. BMS TV
    37. BN Channel (ChannelFeed)
    38. BN Channel (DensTV)
    39. BRTV
    40. BRTV (720p)
    41. BTV
    42. BTV (Channel Feed)
    43. BTV (V+)
    44. Baan Baan TV 73
    45. Bad Girls Club
    46. Bahrain Sports 1
    47. Bahrain Sports 2
    48. Balapan HD (1080p)
    49. Balapan International (1080p)
    50. Balikpapan TV (720p)
    51. Bandung TV (360p)
    52. Banjar TV
    53. Banjar TV (720p) [Not 24/7]
    54. Berita Satu
    55. Berita Satu (DensTV)
    56. Big A Anime
    57. Binh Thuan TV (720p)
    58. Bir TV (720p)
    59. Black Family Sitcoms
    60. CNBC
    61. CNBC Indonesia (ChannelFeed)
    62. CRTV
    63. CTV Dla Ciebie TV
    64. Canal Rural
    65. Cao Bằng TV (720p)
    66. Caruban TV
    67. Casual Golf
    68. Channel Jowo (DensTV)
    69. Clan Internacional Americas (1080p) [Geo-blocked]
    70. Cooking TV
    71. Crema TV
    72. Crime Up Close
    73. DAAI TV
    74. DAAI TV (Dens)
    75. DENS Show Bizz
    76. DIM TV
    77. DMI TV (2)
    78. DMI TV (576i)
    79. Der Denver-Clan
    80. Dhoho TV
    81. Die Addams Family
    82. Discovery Channel
    83. Distretto di Polizia
    84. Dragon Ball Z
    85. Duta TV
    86. El Capo
    87. Elshinta TV
    88. EmanTv (1080p)
    89. Empeños a lo bestia
    90. FOX Deportes
    91. Familien fra Bryggen
    92. Fashion TV
    93. Ficom Channel
    94. France 24
    95. Frusna Vägar
    96. GSTV (2)
    97. GTV
    98. Garuda TV (Flashcon)
    99. Ghost Whisperer
    100. Gigolos
    101. Global News Edmonton
    102. Hmong Star TV (720p) [Not 24/7]
    103. Home for the Holidays
    104. Hyder TV (720p)
    105. I Am Channel (2)
    106. I Am Channel (576p)
    107. I Puffi
    108. I soliti idioti
    109. Indonesia Movie Channel (Vision+)
    110. Indonesiana TV (ChannelFeed)
    111. Indosiar
    112. Indosiar HD
    113. Inter TV (1080p)
    114. Iunior TV (1080p)
    115. JTV Kediri (1080p) [Not 24/7]
    116. JTV Madiun
    117. JTV Malang (480p)
    118. Jakt är Jakt
    119. Jambi TV
    120. Jawa Pos TV Jakarta (720p)
    121. Kenan y Kel
    122. Kilisuci TV
    123. Knowledge+
    124. Kordia TV (1080p)
    125. La 2
    126. La novia de Estambul
    127. Lingkar TV
    128. LingkarTV
    129. Love After Lock Up
    130. Love Nature V+
    131. Love the Planet (1080p)
    132. MAGNA Channel (DensTV)
    133. MAGNA TV (ChannelFeed)
    134. MBG TV (1080p)
    135. MDTV
    136. MDTV (DensTV)
    137. MLB
    138. MNC Entertainment
    139. MNC TV (RCTI+)
    140. MQTV
    141. MaEzer Semay TV (1080p)
    142. Madani TV
    143. Madani TV (720p)
    144. Madu TV
    145. Magna Channel
    146. Magna Channel (1080p)
    147. Married to Medicine
    148. MasterChef México
    149. Medicine Woman
    150. Metro TV
    151. MetroTV (DensTV)
    152. MetroTV (Flashcon)
    153. Midsomer Murders
    154. Moranguinho
    155. Most Haunted
    156. Mr. Bean Animated
    157. Music TV
    158. Mystery & Paranormal-Geo
    159. NET
    160. NHK World Premium
    161. NatureTime
    162. Naturescape
    163. Nick Jr. Club
    164. Nickelodeon en español
    165. Nordisk krim fra Viaplay
    166. Nusantara TV (2)
    167. Nusantara TV (ChannelFeed)
    168. Nusantara TV (DensTV)
    169. OAN Plus
    170. Omid e Iran TV
    171. PKTV (2)
    172. PKTV (480p)
    173. Peer TV Sudtirol (1080p)
    174. Plato del Dia by elGourmet
    175. Pluto TV 90s Hit Comedy
    176. Pluto TV Adult Animation
    177. Pluto TV Anime Movies
    178. Pluto TV Aventure
    179. Pluto TV Brigade Criminelle
    180. Pluto TV Competencias
    181. Pluto TV Comédie
    182. Pluto TV Crime
    183. Pluto TV Documentari
    184. Pluto TV Explore
    185. Pluto TV Family Movie Club
    186. Pluto TV Film Storici
    187. Pluto TV Harlequin
    188. Pluto TV Håndbold Highlights
    189. Pluto TV Investigação
    190. Pluto TV KFOOD
    191. Pluto TV Kultfilmer
    192. Pluto TV Retro Crime Action
    193. Pluto TV Sci-fi Series
    194. Pluto TV Sports
    195. Pluto TV Tecknat
    196. Pluto TV Urbex
    197. Pokémon
    198. Popeye
    199. Qui veut gagner des millions?
    200. RCTI (RCTI+)
    201. RCTV
    202. Radio 51 TV
    203. Rajawali TV
    204. Red Shoe Diaries
    205. Rede Impacto Gospel TV (720p)
    206. Riau TV (1080p) [Not 24/7]
    207. Rodja.tv
    208. Romance 365
    209. Ryan and Friends
    210. SCTV
    211. Salam TV (2)
    212. Salam TV (720p)
    213. Salira TV
    214. Sam and Colby
    215. Sangaji TV (2)
    216. Sangaji TV (720p)
    217. Series made in Spain de Pluto TV
    218. Settimo Cielo
    219. SindoNews
    220. SindoNews (V+)
    221. Sky News Extra 1
    222. Slager TV
    223. Star Trek Movies
    224. Stara TV
    225. Stara TV Bojonegoro (720p)
    226. Stara TV Jakarta (1080p)
    227. Stara TV Parahyangan (720p)
    228. Superyacht TV
    229. Surau TV (720p)
    230. Survivor
    231. Sí quiero ese vestido
    232. TATV
    233. TLC HD
    234. TV Aldeia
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
    263. TVRI Jogja
    264. TVRI Kalbar
    265. TVRI Kalimantan Barat (480p)
    266. TVRI Kalimantan Selatan (720p)
    267. TVRI Kalimantan Tengah (480p)
    268. TVRI Kalimantan Timur (720p)
    269. TVRI Kalsel
    270. TVRI Kalteng
    271. TVRI Kaltim
    272. TVRI Lampung
    273. TVRI Lampung (720p)
    274. TVRI Maluku (480p)
    275. TVRI NTB
    276. TVRI NTT
    277. TVRI Nasional
    278. TVRI North Sulawesi (1080p)
    279. TVRI North Sumatra (1080p)
    280. TVRI Nusa Tenggara Barat (720p)
    281. TVRI Nusa Tenggara Timur (480p)
    282. TVRI Papua
    283. TVRI Papua (480p)
    284. TVRI Papua barat
    285. TVRI Riau
    286. TVRI Riau (720p) [Not 24/7]
    287. TVRI Sulawesi Barat (720p)
    288. TVRI Sulawesi Selatan (480p)
    289. TVRI Sulawesi Tengah (720p)
    290. TVRI Sulawesi Tenggara (480p)
    291. TVRI Sulbar
    292. TVRI Sulsel
    293. TVRI Sulteng
    294. TVRI Sultra
    295. TVRI Sulut
    296. TVRI Sumatera Barat (720p)
    297. TVRI Sumatera Selatan (480p)
    298. TVRI Sumbar
    299. TVRI Sumsel
    300. TVRI Sumut
    301. TVRI West Papua (1080p)
    302. TVRI Yogyakarta (720p)
    303. Tastemade Casa
    304. Tempero de Fim de Ano
    305. The Amazing Race
    306. The Bob Ross Channel
    307. The Indonesia Channel (1080p)
    308. The Indonesia Channel (2)
    309. The L Word
    310. TikTok Radio en Español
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
    321. WSB Atlanta
    322. Warner TV
    323. Warner TV Asia (720p)
    324. Wrestling Legends TV
    325. X-Factor: Das Unfassbare
    326. YOY International
    327. Z Nation
    328. chien flic
    329. dTVi
    330. iLol Funny
    331. iNews HD
    332. ¡Llama a la Comadrona!
    333. Хузур ТВ (1080p) [Not 24/7]

  📁 Grup: [Radio] (3 Channel)
  ----------------------------------------
    1. Rodja fm
    2. The rockin life
    3. The rockin life (indirect)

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
