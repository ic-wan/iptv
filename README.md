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

  📁 Grup: [Documentary] (2 Channel)
  ----------------------------------------
    1. Animal Planet
    2. Knowledge+

  📁 Grup: [Entertainment] (4 Channel)
  ----------------------------------------
    1. BBC LIFESTYLE
    2. Cooking TV
    3. Fashion TV
    4. Just for laughs gags (720p)

  📁 Grup: [Geo-Lock] (20 Channel)
  ----------------------------------------
    1. Channel Jowo [Geo-blocked]
    2. Clan Internacional Americas (1080p) [Geo-blocked]
    3. Dens Knowledge [Geo-blocked]
    4. Dens Life & Style [Geo-blocked]
    5. Dens Play [Geo-blocked]
    6. Dens ShowBiz [Geo-blocked]
    7. Jak TV [Geo-blocked]
    8. Kompas TV [Geo-blocked]
    9. MDTV  [Geo-blocked] [light 360p]
    10. MDTV (720p) [Geo-blocked]
    11. MGI TV (720p) [Geo-blocked]
    12. My Cinema Asia (1080p) [Geo-blocked]
    13. My Cinema [Geo-blocked]
    14. My Family Channel (1080p) [Geo-blocked]
    15. My Family [Geo-blocked]
    16. My Kidz (1080p) [Geo-blocked]
    17. TVE Internacional America (576p) [Geo-blocked]
    18. TVRI (480p) [Geo-blocked]
    19. U Channel (576p) [Not 24/7] [Geo-blocked]
    20. tvOne [Geo-blocked]

  📁 Grup: [International] (59 Channel)
  ----------------------------------------
    1. 24 Horas (720p)
    2. 9 Crime
    3. A Para (1080p)
    4. ABC Australia
    5. ALJAZEERA
    6. ATV (Turkiye) (1080p)
    7. Aathavan TV (720p)
    8. Abadan
    9. Ajman TV (1080p)
    10. Al Qamar TV (1080p)
    11. Al Wafa Tarim
    12. Anadolu Net TV (1080p)
    13. Angel TV Indonesia (720p)
    14. Ashiil TV
    15. Atomic Academy TV (480p)
    16. Atomic TV (360p)
    17. Azan TV
    18. Baan Baan TV 73
    19. Balapan HD (1080p)
    20. Balapan International (1080p)
    21. Binh Thuan TV (720p)
    22. CRTV
    23. CTV Dla Ciebie TV
    24. DENS Play Channel
    25. DENS Show Bizz
    26. DIM TV
    27. DIRECTV
    28. Dhoho TV
    29. Gaming TV
    30. Hmong Star TV (720p) [Not 24/7]
    31. Hyder TV (720p)
    32. Inter TV (1080p)
    33. Iunior TV (1080p)
    34. Kordia TV (1080p)
    35. La 2
    36. Love Nature V+
    37. Love the Planet (1080p)
    38. MAGNA TV (ChannelFeed)
    39. MaEzer Semay TV (1080p)
    40. Myanmar International TV
    41. Mystery & Paranormal-Geo
    42. Nhk world japan
    43. Nusantara TV (DensTV)
    44. Omid e Iran TV
    45. Peer TV Sudtirol (1080p)
    46. RCTV
    47. Rede Impacto Gospel TV (720p)
    48. Slager TV
    49. Superyacht TV
    50. TLC HD
    51. TV Rio Preto
    52. TV5 Monde
    53. TVE Star (576p)
    54. TVE Star HD (1080p)
    55. Teledeporte
    56. Timor TV
    57. Tropical Moon Urban TV [Not 24/7]
    58. UG.tv
    59. Хузур ТВ (1080p) [Not 24/7]

  📁 Grup: [Kids] (5 Channel)
  ----------------------------------------
    1. 3abn kids network
    2. Baby shark tv (720p)
    3. Kidsflix (1080p) [not 24/7]
    4. Moonbug kids (1080p)
    5. Pbs kids

  📁 Grup: [Lokal] (81 Channel)
  ----------------------------------------
    1. (ID) TVRI NASIONAL
    2. ANTV
    3. ANTV (720p)
    4. ANTV (Vision+) [light 240p]
    5. Berita Satu
    6. Berita Satu (DensTV)
    7. BeritaSatu
    8. BeritaSatu (1080p)
    9. BeritaSatu (DensTV)
    10. CNBC Indonesia
    11. CNBC Indonesia (720p)
    12. CNBC Indonesia (ChannelFeed)
    13. CNN INDONESIA
    14. CNN INDONESIA HD
    15. CNN Indonesia
    16. CNN Indonesia (ChannelFeed)
    17. DAAI TV
    18. DAAI TV (DAAI TV)
    19. DAAI TV (Dens)
    20. GTV
    21. GTV  [referer RCTI+] [light 360p]
    22. GTV HD (1080p)
    23. GTV HD (720p)
    24. GTV HD (720p) [referer RCTI+]
    25. Garuda TV (Flashcon)
    26. INDOSIAR HD http://id1.indostreamingtv.com/live/indosiar/index.m3u8
    27. Indosiar
    28. Indosiar HD
    29. Indosiar HD (1080p)
    30. KOMPAS TV
    31. KOMPASTV
    32. Kompas TV
    33. Kompas TV (YouTube Proxy - Kadang Macet)
    34. Kompas TV [light 360p]
    35. Kompas tv
    36. KompasTV
    37. MAGNA Channel (DensTV)
    38. METRO TV HD http://edge.metrotvnews.com:1935/live-edge/smil:metro.smil/chunklist_w2006790992_b1492000_sleng.m3u8
    39. METROTV
    40. MNCTV
    41. Magna Channel
    42. Magna Channel  [Not 24/7] [light 240p]
    43. Magna Channel (1080p)
    44. Mentari TV
    45. Metro TV
    46. Metro TV [light 240p]
    47. MetroTV (DensTV)
    48. MetroTV (Flashcon)
    49. Moji
    50. NET
    51. Nusantara TV
    52. Nusantara TV (ChannelFeed)
    53. RCTI  [referer RCTI+] [light 360p]
    54. RCTI HD (1080p)
    55. RTV
    56. SCTV
    57. SCTV HD http://id1.indostreamingtv.com/live/sctv/index.m3u8
    58. SCTV [light 480p]
    59. TRANS 7 🇮🇩
    60. TRANS TV 🇮🇩
    61. TV Mu (720p) [Not 24/7]
    62. TVOne
    63. TVOne (DensTV)
    64. TVRI
    65. TVRI (1080i)
    66. TVRI (1080p)
    67. TVRI Nasional (Backup)
    68. TVRI Nasional [light 240p]
    69. Trans TV HD (720p)
    70. Trans TV [light geo Indonesia]
    71. Trans7 (Transcorp)
    72. Trans7 HD
    73. Trans7 HD (720p)
    74. Trans7 [light geo Indonesia]
    75. TransTV (Transcorp)
    76. TransTV HD
    77. Tv one
    78. iNews
    79. iNews (Vision+)
    80. iNews HD
    81. iNews [light 240p]

  📁 Grup: [Lokal (auto)] (314 Channel)
  ----------------------------------------
    1. !nsert
    2. (ID) TVRI ACEH
    3. (ID) TVRI BALI
    4. (ID) TVRI BANGKA BELITUNG
    5. (ID) TVRI BENGKULU
    6. (ID) TVRI DKI JAKARTA
    7. (ID) TVRI GORONTALO
    8. (ID) TVRI JAMBI
    9. (ID) TVRI JAWA BARAT
    10. (ID) TVRI JAWA TENGAH
    11. (ID) TVRI JAWA TIMUR
    12. (ID) TVRI KALIMANTAN BARAT
    13. (ID) TVRI KALIMANTAN SELATAN
    14. (ID) TVRI KALIMANTAN TENGAH
    15. (ID) TVRI KALIMANTAN TIMUR
    16. (ID) TVRI LAMPUNG
    17. (ID) TVRI MALUKU
    18. (ID) TVRI NUSA TENGGARA BARAT
    19. (ID) TVRI NUSA TENGGARA TIMUR
    20. (ID) TVRI OLAHRAGA
    21. (ID) TVRI PAPUA
    22. (ID) TVRI RIAU
    23. (ID) TVRI SULAWESI BARAT
    24. (ID) TVRI SULAWESI SELATAN
    25. (ID) TVRI SULAWESI TENGAH
    26. (ID) TVRI SULAWESI TENGGARA
    27. (ID) TVRI SULAWESI UTARA
    28. (ID) TVRI SUMATERA BARAT
    29. (ID) TVRI SUMATERA SELATAN
    30. (ID) TVRI SUMATERA UTARA
    31. AFBTV Kupang (1080p) [Not 24/7]
    32. AKTV (1080p) [Not 24/7]
    33. ANTV - LOCAL
    34. ANTV http://id2.indostreamingtv.com/live/antv/index.m3u8
    35. AXN (Vision+)
    36. Ahsan TV
    37. Al Jazeera English
    38. Al Jazeera English (Vision+)
    39. Al-Bahjah TV (1080p)
    40. Animax (Vision+)
    41. Arirang (Vision+)
    42. Ashiil TV (480p)
    43. Astro Blitar TV (720p)
    44. BACKUP ANTV
    45. BACKUP CNBC Indonesia
    46. BACKUP INDOSIAR 2
    47. BACKUP INDOSIAR 3
    48. BACKUP JTV 2
    49. BACKUP JTV 3
    50. BACKUP SCTV 2
    51. BACKUP SCTV 3
    52. BACKUP SLOW Zee Bioskop
    53. BBC Earth (2)
    54. BBC World News
    55. BERITA SATU - LOCAL
    56. BN Channel (576i)
    57. BN Channel (ChannelFeed)
    58. BN Channel (DensTV)
    59. BRTV (720p)
    60. BTV
    61. BTV (Backup)
    62. BTV (Channel Feed)
    63. BTV (V+)
    64. BTV [light 480p]
    65. Bali TV
    66. Bali TV (Vision+)
    67. Balikpapan TV (720p)
    68. Bandung tv (360p)
    69. Banjar TV (720p) [Not 24/7]
    70. Banten TV (720p) [Not 24/7]
    71. Banyumas tv (720p) [not 24/7]
    72. Batam TV
    73. Batam TV (480p) [Not 24/7]
    74. Batu TV [Not 24/7]
    75. Biznet Adventure (1080p)
    76. Biznet Kids (1080p)
    77. Biznet Lifestyle (1080p)
    78. Bloomberg
    79. Bloomberg TV+
    80. Buddy Star (Vision+)
    81. Bungo TV (480p) [Not 24/7]
    82. CCM (Vision+)
    83. CGTN DOCUMENTARY (2)
    84. Caruban tv (1080p)
    85. Cbeebies (Vision+)
    86. Celebes TV [Not 24/7]
    87. CelebritiesTV (Vision+)
    88. Celestial Movies (Vision+)
    89. Channel Jowo
    90. Channel News Asia (Vision+)
    91. Cineedge (Vision+)
    92. Crime Investigation (Vision+)
    93. DAAI TV - LOCAL
    94. DAAI TV http://210.210.155.35/qwr9ew/s/s13/01.m3u8
    95. DMI TV (576i)
    96. DW English
    97. Dens Food Channel
    98. Dens Food Channel [Not 24/7]
    99. Dens Life Style
    100. Dens Play
    101. Dens ShowBiz
    102. Dhamma TV (720p) [Not 24/7]
    103. Dreamworks HD (Vision+)
    104. Duta tv (360p) [not 24/7]
    105. Efarina TV
    106. Entertainment (Vision+)
    107. Euronews (Vision+)
    108. FOX News (Vision+)
    109. Fajar TV (240p) [Not 24/7]
    110. Ficom Channel
    111. Food Travel (Vision+)
    112. France 24 (2)
    113. France 24 English
    114. Galaxy (Vision+)
    115. Galaxy Premium (720p)
    116. Galaxy Premium (Vision+)
    117. Global Trekker (Vision+)
    118. HBO Cinemax
    119. Hanacaraka TV (Vision+)
    120. Hip Hip Horee!
    121. History HD (Vision+)
    122. Hits Now (Vision+)
    123. HitsMovies (Vision+)
    124. Horee!
    125. ID: ANTV
    126. ID: CNBC Indonesia
    127. ID: Indosiar
    128. IDX (Vision+)
    129. IDX Channel
    130. INDOSIAR - LOCAL
    131. INDOSIAR http://id1.indostreamingtv.com/live/indosiar/index.m3u
    132. INEWS+ https://live.rctiplus.id/rctiplus/inews_720p.m3u8
    133. Indonesia Movie Channel (Vision+)
    134. Indonesiana tv
    135. Izzah tv (480p)
    136. JAKTV - LOCAL
    137. JOWO
    138. JPM TV
    139. JTV
    140. JTV Kediri (1080p) [Not 24/7]
    141. JTV Madiun (720p)
    142. JakTV
    143. Jambi TV
    144. Jambi TV (576p) [Not 24/7]
    145. Jawa Pos TV Jakarta (720p)
    146. JawaPos TV
    147. Jek TV (720p) [Not 24/7]
    148. Jogja Istimewa TV (720p)
    149. Jogja TV (720p) [Not 24/7]
    150. Jowo
    151. KBS WORLD
    152. KIX (Vision+)
    153. Kawanua TV (720p)
    154. Kids TV
    155. Kilisuci TV
    156. LIFE (Vision+)
    157. Lifetime (Vision+)
    158. Lingkar TV
    159. Love Nature (Vision+)
    160. MAXSports
    161. MDTV
    162. MDTV (DensTV)
    163. MDTV / NET.
    164. METRO TV - LOCAL
    165. MGSTV (360p) [Not 24/7]
    166. MNC TV (RCTI+)
    167. MQTV
    168. Madani TV (720p)
    169. Madu tv (576p)
    170. Matrix TV Yogyakarta (720p)
    171. Moji TV (2)
    172. Moji tv
    173. Mqtv (720p) [not 24/7]
    174. Music Information Channel (720p)
    175. Musik TV
    176. Muslim TV
    177. My Cinema (1080p)
    178. My Kidz
    179. My Kidz (720p)
    180. NET TV HD http://id2.indostreamingtv.com/live/nettv/index.m3u8
    181. NHK World Premium (Vision+)
    182. Nabawi TV (720p)
    183. Nickelodeon (Vision+)
    184. ORIGINALS (Vision+)
    185. Outdoor Channel (Vision+)
    186. PKTV (480p)
    187. Pontv (720p)
    188. Puja TV Aceh (1080p) [Not 24/7]
    189. R tv
    190. RCTV (Indonesia) (720p) [Not 24/7]
    191. RODJA TV
    192. RTV http://210.210.155.35/qwr9ew/s/s12/index1.m3u8
    193. Radar Lampung TV (480p)
    194. Radar Tasikmalaya TV (720p) [Not 24/7]
    195. Rajawali TV
    196. Rajawali TV (1080p)
    197. Rajawali TV (576i)
    198. Riau TV
    199. Riau TV (1080p) [Not 24/7]
    200. Rinjani TV
    201. Rock Action (Vision+)
    202. Rock Entertainment (Vision+)
    203. Rodja TV
    204. Rodja.tv
    205. SCTV - LOCAL
    206. SMTV (720p)
    207. SMTV (720p) [Not 24/7]
    208. STUDIO UNIVERSAL (Vision+)
    209. SUPERRIX (Vision+)
    210. SURAU TV
    211. Salam TV (720p)
    212. Salira TV (720p)
    213. Salira tv (720p)
    214. Sangaji TV (720p)
    215. Sangaji TV (720p) [Not 24/7]
    216. Semarang TV (720p)
    217. Sin Po TV
    218. SindoNews
    219. SindoNews (Vision+)
    220. Stara TV Bandung
    221. Stara TV Bojonegoro (720p)
    222. Stara TV Jakarta (1080p)
    223. Stara TV Parahyangan (720p)
    224. Stara tv (720p)
    225. Stara tv bandung (1080p)
    226. Stara tv cianjur (720p)
    227. Stara tv malang (1080p)
    228. Suara Surabaya Visual Radio (720p)
    229. Sultra TV (720p) [Not 24/7]
    230. Surau TV
    231. Surau TV (720p)
    232. TRANS 7 http://video.detik.com/trans7/smil:trans7.smil/chunklist_w1925750281_b384000_sleng.m3u8
    233. TRANS TV + http://id2.indostreamingtv.com/live/tv33/index.m3u8
    234. TRANS TV - LOCAL
    235. TRANS TV http://video.detik.com/transtv/smil:transtv.smil/chunklist_w1982763047_b384000_sleng.m3u8
    236. TRANS7 - LOCAL
    237. TV ONE - LOCAL
    238. TV ONE http://id1.indostreamingtv.com/live/tv444/index.m3u8
    239. TVKU
    240. TVR Parlemen (720p) [Not 24/7]
    241. TVRI + http://ott.tvri.co.id/Content/HLS/Live/Channel(TVRINasional)/Stream(02)/index.m3u8
    242. TVRI - LOCAL
    243. TVRI Aceh (720p)
    244. TVRI Bali (480p)
    245. TVRI Bali [light 240p]
    246. TVRI Bangka Belitung (480p)
    247. TVRI Bengkulu (480p)
    248. TVRI Gorontalo (480p)
    249. TVRI Jakarta (576i) [Not 24/7]
    250. TVRI Jakarta (576i) [Not 24/7] [light 240p]
    251. TVRI Jambi (720p) [Not 24/7]
    252. TVRI Jawa Barat [light 240p]
    253. TVRI Jawa Tengah (720p)
    254. TVRI Jawa Tengah [light 240p]
    255. TVRI Jawa Timur (720p)
    256. TVRI Jawa Timur [light 240p]
    257. TVRI Kalimantan Barat (480p)
    258. TVRI Kalimantan Selatan (720p)
    259. TVRI Kalimantan Tengah (480p)
    260. TVRI Kalimantan Timur (720p)
    261. TVRI Lampung (720p)
    262. TVRI Maluku (480p)
    263. TVRI North Sulawesi (1080p)
    264. TVRI North Sumatra (1080p)
    265. TVRI Nusa Tenggara Barat (720p)
    266. TVRI Nusa Tenggara Timur (480p)
    267. TVRI Papua (480p)
    268. TVRI Riau
    269. TVRI Riau (720p) [Not 24/7]
    270. TVRI Sport
    271. TVRI Sport (1080p)
    272. TVRI Sport HD
    273. TVRI Sport [light 240p]
    274. TVRI Sulawesi Barat (720p)
    275. TVRI Sulawesi Selatan (480p)
    276. TVRI Sulawesi Tengah (720p)
    277. TVRI Sulawesi Tenggara (480p)
    278. TVRI Sumatera Barat (720p)
    279. TVRI Sumatera Selatan (480p)
    280. TVRI West Papua (1080p)
    281. TVRI World
    282. TVRI World (Backup)
    283. TVRI World (Direct Variant)
    284. TVRI Yogyakarta (720p)
    285. Tatv (720p) [not 24/7]
    286. The Indonesia Channel (1080p)
    287. The Indonesia Channel (2)
    288. Tv tabalong (720p) [not 24/7]
    289. Tv9 nusantara (720p)
    290. TvN movies HD (Vision+)
    291. Tvri jawa barat (480p)
    292. Tvri world
    293. U Channel
    294. UGTV (720p)
    295. USM TV (1080p)
    296. VTV HD (1080p)
    297. Vision Prime (Vision+)
    298. Zee Bioskop
    299. ZooMoo (Vision+)
    300. beIN Sports 1
    301. beIN Sports 2
    302. beIN Sports 3
    303. beIN Sports Xtra (Alt 2)
    304. group-title="Lokal (auto)"INDOSIAR http://210.210.155.35/session/9ec7c73c-099b-11ea-aff4-b82a72d63267/qwr9ew/s/s04/01.m3u8
    305. group-title="Lokal (auto)"JAKTV https://cdn-livetv1.metube.id/hls/jaktv_480/536549.ts
    306. group-title="Lokal (auto)"JTV https://cdn-livetv1.metube.id/hls/jtv_240/index.m3u8
    307. group-title="Lokal (auto)"METROTV http://edge.metrotvnews.com:1935/live-edge/smil:metro.smil/chunklist_w391596422_b1492000_sleng.m3u8
    308. group-title="Lokal (auto)"MNCTV http://id6.indostreamingtv.com/live/mnctv/index.m3u8
    309. group-title="Lokal (auto)"RCTI http://id6.indostreamingtv.com/live/rcti/index.m3u8
    310. group-title="Lokal (auto)"RTV http://210.210.155.35/session/0c55f20a-0998-11ea-875c-b82a72d63267/qwr9ew/s/s12/01.m3u8
    311. group-title="Lokal (auto)"SCTV https://cdn-livetv1.metube.id/hls/sctv_480/index.m3u8
    312. group-title="Lokal (auto)"TRANS7 http://id2.indostreamingtv.com/live/trans7/index.m3u8
    313. group-title="Lokal (auto)"TVONE https://cdn-livetv1.metube.id/hls/tvone_240/index.m3u8
    314. group-title="Lokal (auto)"TVRI https://cdn-livetv1.metube.id/hls/tvri_480/index.m3u8

  📁 Grup: [Movies] (2 Channel)
  ----------------------------------------
    1. Warner TV
    2. Warner TV Asia (720p)

  📁 Grup: [Music] (3 Channel)
  ----------------------------------------
    1. MTV Ridiculousness
    2. MTV Ridiculousness LatAm (720p)
    3. Music TV

  📁 Grup: [News] (3 Channel)
  ----------------------------------------
    1. CNBC
    2. France 24
    3. Jakarta GlobeNews Channel

  📁 Grup: [Radio] (5 Channel)
  ----------------------------------------
    1. Prambors fm
    2. Radio 51 TV
    3. Rodja fm
    4. The rockin life
    5. The rockin life (indirect)

  📁 Grup: [Sports] (4 Channel)
  ----------------------------------------
    1. A Spor SD (1080p)
    2. Jordan Sport
    3. SportOutdoor.tv
    4. Xtrem Sports

  📁 Grup: [Travels] (4 Channel)
  ----------------------------------------
    1. Dronetv (1080p)
    2. Intravel (1080p)
    3. Travel escapes (1080p)
    4. Travel tv (576p)

=============================================
```
<!-- END_PROGRAM_LIST -->
