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

  📁 Grup: [Geo-Lock] (19 Channel)
  ----------------------------------------
    1. Channel Jowo [Geo-blocked]
    2. Clan Internacional Americas (1080p) [Geo-blocked]
    3. Dens Knowledge [Geo-blocked]
    4. Dens Life & Style [Geo-blocked]
    5. Dens Play [Geo-blocked]
    6. Dens ShowBiz [Geo-blocked]
    7. Jak TV [Geo-blocked]
    8. Kompas TV [Geo-blocked]
    9. MDTV (720p) [Geo-blocked]
    10. MGI TV (720p) [Geo-blocked]
    11. My Cinema Asia (1080p) [Geo-blocked]
    12. My Cinema [Geo-blocked]
    13. My Family Channel (1080p) [Geo-blocked]
    14. My Family [Geo-blocked]
    15. My Kidz (1080p) [Geo-blocked]
    16. TVE Internacional America (576p) [Geo-blocked]
    17. TVRI (480p) [Geo-blocked]
    18. U Channel (576p) [Not 24/7] [Geo-blocked]
    19. tvOne [Geo-blocked]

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

  📁 Grup: [Lokal] (66 Channel)
  ----------------------------------------
    1. (ID) TVRI NASIONAL
    2. ANTV
    3. ANTV (720p)
    4. Berita Satu
    5. Berita Satu (DensTV)
    6. BeritaSatu
    7. BeritaSatu (1080p)
    8. BeritaSatu (DensTV)
    9. CNBC Indonesia
    10. CNBC Indonesia (720p)
    11. CNBC Indonesia (ChannelFeed)
    12. CNN INDONESIA
    13. CNN INDONESIA HD
    14. CNN Indonesia
    15. CNN Indonesia (ChannelFeed)
    16. DAAI TV
    17. DAAI TV (DAAI TV)
    18. DAAI TV (Dens)
    19. GTV
    20. GTV HD (1080p)
    21. GTV HD (720p)
    22. Garuda TV (Flashcon)
    23. INDOSIAR HD http://id1.indostreamingtv.com/live/indosiar/index.m3u8
    24. Indosiar HD
    25. Indosiar HD (1080p)
    26. KOMPAS TV
    27. KOMPASTV
    28. Kompas TV
    29. Kompas TV (YouTube Proxy - Kadang Macet)
    30. Kompas tv
    31. KompasTV
    32. MAGNA Channel (DensTV)
    33. METRO TV HD http://edge.metrotvnews.com:1935/live-edge/smil:metro.smil/chunklist_w2006790992_b1492000_sleng.m3u8
    34. METROTV
    35. MNCTV
    36. Magna Channel
    37. Magna Channel (1080p)
    38. Mentari TV
    39. Metro TV
    40. MetroTV (DensTV)
    41. MetroTV (Flashcon)
    42. Moji
    43. NET
    44. Nusantara TV
    45. Nusantara TV (ChannelFeed)
    46. RCTI HD (1080p)
    47. RTV
    48. SCTV
    49. SCTV HD http://id1.indostreamingtv.com/live/sctv/index.m3u8
    50. TV Mu (720p) [Not 24/7]
    51. TVOne
    52. TVOne (DensTV)
    53. TVRI
    54. TVRI (1080i)
    55. TVRI (1080p)
    56. TVRI Nasional (Backup)
    57. Trans TV HD (720p)
    58. Trans7 (Transcorp)
    59. Trans7 HD
    60. Trans7 HD (720p)
    61. TransTV (Transcorp)
    62. TransTV HD
    63. Tv one
    64. iNews
    65. iNews (Vision+)
    66. iNews HD

  📁 Grup: [Lokal (auto)] (302 Channel)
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
    32. ANTV - LOCAL
    33. ANTV http://id2.indostreamingtv.com/live/antv/index.m3u8
    34. AXN (Vision+)
    35. Ahsan TV
    36. Al Jazeera English
    37. Al Jazeera English (Vision+)
    38. Al-Bahjah TV (1080p)
    39. Animax (Vision+)
    40. Arirang (Vision+)
    41. Ashiil TV (480p)
    42. BACKUP ANTV
    43. BACKUP INDOSIAR 2
    44. BACKUP INDOSIAR 3
    45. BACKUP JTV 2
    46. BACKUP JTV 3
    47. BACKUP SCTV 2
    48. BACKUP SCTV 3
    49. BACKUP SLOW Zee Bioskop
    50. BBC Earth (2)
    51. BBC World News
    52. BERITA SATU - LOCAL
    53. BN Channel (576i)
    54. BN Channel (720p)
    55. BN Channel (ChannelFeed)
    56. BN Channel (DensTV)
    57. BRTV (720p)
    58. BTV
    59. BTV (Backup)
    60. BTV (Channel Feed)
    61. BTV (V+)
    62. Bali TV
    63. Bali TV (Vision+)
    64. Balikpapan TV (720p)
    65. Bandung tv (360p)
    66. Banjar TV (720p) [Not 24/7]
    67. Banten TV (720p) [Not 24/7]
    68. Banyumas tv (720p) [not 24/7]
    69. Batam TV
    70. Batam TV (480p) [Not 24/7]
    71. Batu TV [Not 24/7]
    72. Biznet Adventure (1080p)
    73. Biznet Kids (1080p)
    74. Biznet Lifestyle (1080p)
    75. Bloomberg
    76. Bloomberg TV+
    77. Buddy Star (Vision+)
    78. Bungo TV (480p) [Not 24/7]
    79. CCM (Vision+)
    80. CGTN DOCUMENTARY (2)
    81. Caruban tv (1080p)
    82. Cbeebies (Vision+)
    83. Celebes TV [Not 24/7]
    84. CelebritiesTV (Vision+)
    85. Celestial Movies (Vision+)
    86. Channel Jowo
    87. Channel News Asia (Vision+)
    88. Cineedge (Vision+)
    89. Crime Investigation (Vision+)
    90. DAAI TV - LOCAL
    91. DAAI TV http://210.210.155.35/qwr9ew/s/s13/01.m3u8
    92. DMI TV (576i)
    93. DW English
    94. Dens Food Channel
    95. Dens Food Channel [Not 24/7]
    96. Dens Life Style
    97. Dens Play
    98. Dens ShowBiz
    99. Dhamma TV (720p) [Not 24/7]
    100. Dreamworks HD (Vision+)
    101. Duta tv (360p) [not 24/7]
    102. Efarina TV
    103. Entertainment (Vision+)
    104. Euronews (Vision+)
    105. FOX News (Vision+)
    106. Fajar TV (240p) [Not 24/7]
    107. Ficom Channel
    108. Food Travel (Vision+)
    109. France 24 (2)
    110. France 24 English
    111. Galaxy (Vision+)
    112. Galaxy Premium (720p)
    113. Galaxy Premium (Vision+)
    114. Global Trekker (Vision+)
    115. HBO Cinemax
    116. Hanacaraka TV (Vision+)
    117. History HD (Vision+)
    118. Hits Now (Vision+)
    119. HitsMovies (Vision+)
    120. I Am Channel (576p)
    121. IDX (Vision+)
    122. IDX Channel
    123. INDOSIAR - LOCAL
    124. INDOSIAR http://id1.indostreamingtv.com/live/indosiar/index.m3u
    125. INEWS+ https://live.rctiplus.id/rctiplus/inews_720p.m3u8
    126. Indonesia Movie Channel (Vision+)
    127. Indonesiana tv
    128. JAKTV (Vision +)
    129. JAKTV - LOCAL
    130. JOWO
    131. JPM TV
    132. JTV
    133. JTV Kediri (1080p) [Not 24/7]
    134. JTV Malang (480p)
    135. JakTV
    136. Jambi TV
    137. Jambi TV (576p) [Not 24/7]
    138. Jawa Pos TV Jakarta (720p)
    139. JawaPos TV
    140. Jek TV (720p) [Not 24/7]
    141. Jogja Istimewa TV (720p)
    142. Jogja TV (720p) [Not 24/7]
    143. Jowo
    144. KBS WORLD
    145. KIX (Vision+)
    146. Kawanua TV (720p)
    147. Kids TV
    148. Kilisuci TV
    149. LIFE (Vision+)
    150. Lifetime (Vision+)
    151. Lingkar TV
    152. Love Nature (Vision+)
    153. MAXSports
    154. MDTV
    155. MDTV (DensTV)
    156. MDTV / NET.
    157. METRO TV - LOCAL
    158. MGSTV (360p) [Not 24/7]
    159. MNC TV (RCTI+)
    160. MQTV
    161. Madani TV (720p)
    162. Madu tv (576p)
    163. Matrix TV Yogyakarta (720p)
    164. Moji TV (2)
    165. Moji tv
    166. Mqtv (720p) [not 24/7]
    167. Music Information Channel (720p)
    168. Musik TV
    169. Muslim TV
    170. My Cinema (1080p)
    171. My Kidz
    172. My Kidz (720p)
    173. NET TV HD http://id2.indostreamingtv.com/live/nettv/index.m3u8
    174. NHK World Premium (Vision+)
    175. Nabawi TV (720p)
    176. Nickelodeon (Vision+)
    177. ORIGINALS (Vision+)
    178. Outdoor Channel (Vision+)
    179. PKTV (480p)
    180. Pontv (720p)
    181. Puja TV Aceh (1080p) [Not 24/7]
    182. R tv
    183. RCTV (Indonesia) (720p) [Not 24/7]
    184. RODJA TV
    185. RTV http://210.210.155.35/qwr9ew/s/s12/index1.m3u8
    186. Radar Lampung TV (480p)
    187. Rajawali TV
    188. Rajawali TV (1080p)
    189. Rajawali TV (576i)
    190. Riau TV
    191. Riau TV (1080p) [Not 24/7]
    192. Rinjani TV
    193. Rock Entertainment (Vision+)
    194. Rodja TV
    195. Rodja.tv
    196. SCTV - LOCAL
    197. SMTV (720p)
    198. SMTV (720p) [Not 24/7]
    199. STUDIO UNIVERSAL (Vision+)
    200. SUPERRIX (Vision+)
    201. SURAU TV
    202. Salam TV (720p)
    203. Salira TV (720p)
    204. Salira tv (720p)
    205. Sangaji TV (720p)
    206. Sangaji TV (720p) [Not 24/7]
    207. Selaparang TV (720p) [Not 24/7]
    208. Semarang TV (720p)
    209. Sin Po TV
    210. SindoNews
    211. SindoNews (V+)
    212. SindoNews (Vision+)
    213. Sriwijaya TV (720p) [Not 24/7]
    214. Stara TV Bandung
    215. Stara TV Bojonegoro (720p)
    216. Stara TV Jakarta (1080p)
    217. Stara TV Parahyangan (720p)
    218. Stara tv (720p)
    219. Stara tv bandung (1080p)
    220. Stara tv cianjur (720p)
    221. Stara tv malang (1080p)
    222. Suara Surabaya Visual Radio (720p)
    223. Surau TV
    224. Surau TV (720p)
    225. TRANS 7 http://video.detik.com/trans7/smil:trans7.smil/chunklist_w1925750281_b384000_sleng.m3u8
    226. TRANS TV + http://id2.indostreamingtv.com/live/tv33/index.m3u8
    227. TRANS TV - LOCAL
    228. TRANS TV http://video.detik.com/transtv/smil:transtv.smil/chunklist_w1982763047_b384000_sleng.m3u8
    229. TRANS7 - LOCAL
    230. TV ONE - LOCAL
    231. TV ONE http://id1.indostreamingtv.com/live/tv444/index.m3u8
    232. TVKU
    233. TVR Parlemen (720p) [Not 24/7]
    234. TVRI + http://ott.tvri.co.id/Content/HLS/Live/Channel(TVRINasional)/Stream(02)/index.m3u8
    235. TVRI - LOCAL
    236. TVRI Aceh (720p)
    237. TVRI Bali (480p)
    238. TVRI Bangka Belitung (480p)
    239. TVRI Bengkulu (480p)
    240. TVRI Gorontalo (480p)
    241. TVRI Jakarta (576i) [Not 24/7]
    242. TVRI Jambi (720p) [Not 24/7]
    243. TVRI Jawa Tengah (720p)
    244. TVRI Jawa Timur (720p)
    245. TVRI Kalimantan Barat (480p)
    246. TVRI Kalimantan Selatan (720p)
    247. TVRI Kalimantan Tengah (480p)
    248. TVRI Kalimantan Timur (720p)
    249. TVRI Lampung (720p)
    250. TVRI Maluku (480p)
    251. TVRI North Sulawesi (1080p)
    252. TVRI North Sumatra (1080p)
    253. TVRI Nusa Tenggara Barat (720p)
    254. TVRI Nusa Tenggara Timur (480p)
    255. TVRI Papua (480p)
    256. TVRI Riau
    257. TVRI Riau (720p) [Not 24/7]
    258. TVRI Sport
    259. TVRI Sport (1080p)
    260. TVRI Sport HD
    261. TVRI Sulawesi Barat (720p)
    262. TVRI Sulawesi Selatan (480p)
    263. TVRI Sulawesi Tengah (720p)
    264. TVRI Sulawesi Tenggara (480p)
    265. TVRI Sumatera Barat (720p)
    266. TVRI Sumatera Selatan (480p)
    267. TVRI West Papua (1080p)
    268. TVRI World
    269. TVRI World (Backup)
    270. TVRI World (Direct Variant)
    271. TVRI Yogyakarta (720p)
    272. Tatv (720p) [not 24/7]
    273. The Indonesia Channel (1080p)
    274. The Indonesia Channel (2)
    275. Tv tabalong (720p) [not 24/7]
    276. Tv9 nusantara (720p)
    277. TvN movies HD (Vision+)
    278. Tvri jawa barat (480p)
    279. Tvri world
    280. U Channel
    281. UGTV (720p)
    282. USM TV (1080p)
    283. VTV (720p)
    284. VTV HD (1080p)
    285. Vision Prime (Vision+)
    286. Zee Bioskop
    287. ZooMoo (Vision+)
    288. beIN Sports 1
    289. beIN Sports 2
    290. beIN Sports 3
    291. beIN Sports Xtra (Alt 2)
    292. group-title="Lokal (auto)"INDOSIAR http://210.210.155.35/session/9ec7c73c-099b-11ea-aff4-b82a72d63267/qwr9ew/s/s04/01.m3u8
    293. group-title="Lokal (auto)"JAKTV https://cdn-livetv1.metube.id/hls/jaktv_480/536549.ts
    294. group-title="Lokal (auto)"JTV https://cdn-livetv1.metube.id/hls/jtv_240/index.m3u8
    295. group-title="Lokal (auto)"METROTV http://edge.metrotvnews.com:1935/live-edge/smil:metro.smil/chunklist_w391596422_b1492000_sleng.m3u8
    296. group-title="Lokal (auto)"MNCTV http://id6.indostreamingtv.com/live/mnctv/index.m3u8
    297. group-title="Lokal (auto)"RCTI http://id6.indostreamingtv.com/live/rcti/index.m3u8
    298. group-title="Lokal (auto)"RTV http://210.210.155.35/session/0c55f20a-0998-11ea-875c-b82a72d63267/qwr9ew/s/s12/01.m3u8
    299. group-title="Lokal (auto)"SCTV https://cdn-livetv1.metube.id/hls/sctv_480/index.m3u8
    300. group-title="Lokal (auto)"TRANS7 http://id2.indostreamingtv.com/live/trans7/index.m3u8
    301. group-title="Lokal (auto)"TVONE https://cdn-livetv1.metube.id/hls/tvone_240/index.m3u8
    302. group-title="Lokal (auto)"TVRI https://cdn-livetv1.metube.id/hls/tvri_480/index.m3u8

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
