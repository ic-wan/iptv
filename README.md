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
    2. 24 Канал (1080p)
    3. 9 Crime
    4. A Para (1080p)
    5. ABC Australia
    6. ALJAZEERA
    7. ATV (Turkiye) (1080p)
    8. Aathavan TV (720p)
    9. Abadan
    10. Ajman TV (1080p)
    11. Al Qamar TV (1080p)
    12. Al Wafa Tarim
    13. Anadolu Net TV (1080p)
    14. Angel TV Indonesia (720p)
    15. Ashiil TV
    16. Atomic Academy TV (480p)
    17. Atomic TV (360p)
    18. Azan TV
    19. Baan Baan TV 73
    20. Balapan HD (1080p)
    21. Binh Thuan TV (720p)
    22. CRTV
    23. CTV Dla Ciebie TV
    24. Cao Bằng TV (720p)
    25. DENS Play Channel
    26. DENS Show Bizz
    27. DIM TV
    28. DIRECTV
    29. Dhoho TV
    30. EmanTv (1080p)
    31. Gaming TV
    32. Hmong Star TV (720p) [Not 24/7]
    33. Hyder TV (720p)
    34. Inter TV (1080p)
    35. Iunior TV (1080p)
    36. Kordia TV (1080p)
    37. La 2
    38. Love Nature V+
    39. Love the Planet (1080p)
    40. MAGNA TV (ChannelFeed)
    41. MaEzer Semay TV (1080p)
    42. Mystery & Paranormal-Geo
    43. Nhk world japan
    44. Nusantara TV (DensTV)
    45. Omid e Iran TV
    46. Peer TV Sudtirol (1080p)
    47. RCTV
    48. Rede Impacto Gospel TV (720p)
    49. Slager TV
    50. Superyacht TV
    51. TLC HD
    52. TV Rio Preto
    53. TV5 Monde
    54. TVE Star (576p)
    55. TVE Star HD (1080p)
    56. Teledeporte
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

  📁 Grup: [Lokal] (75 Channel)
  ----------------------------------------
    1. (ID) TVRI NASIONAL
    2. ANTV
    3. ANTV (720p)
    4. BERITA SATU HD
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
    21. GTV HD
    22. GTV HD (1080p)
    23. GTV HD (720p)
    24. Garuda TV
    25. Garuda TV (1080p)
    26. Garuda TV (Flashcon)
    27. INDOSIAR HD http://id1.indostreamingtv.com/live/indosiar/index.m3u8
    28. Indosiar
    29. Indosiar HD
    30. Indosiar HD (1080p)
    31. KOMPAS TV
    32. KOMPASTV
    33. Kompas TV
    34. Kompas TV (YouTube Proxy - Kadang Macet)
    35. Kompas tv
    36. KompasTV
    37. MAGNA Channel (DensTV)
    38. METRO TV HD http://edge.metrotvnews.com:1935/live-edge/smil:metro.smil/chunklist_w2006790992_b1492000_sleng.m3u8
    39. METROTV
    40. MNCTV
    41. Magna Channel
    42. Magna Channel (1080p)
    43. Mentari TV
    44. Metro TV
    45. MetroTV (DensTV)
    46. MetroTV (Flashcon)
    47. Moji
    48. NET
    49. Nusantara TV
    50. Nusantara TV (ChannelFeed)
    51. RCTI
    52. RCTI HD
    53. RCTI HD (1080p)
    54. RCTI HD (720p)
    55. RTV
    56. SCTV
    57. SCTV HD http://id1.indostreamingtv.com/live/sctv/index.m3u8
    58. TRANS 7 🇮🇩
    59. TRANS TV 🇮🇩
    60. TV Mu (720p) [Not 24/7]
    61. TVOne
    62. TVOne (DensTV)
    63. TVRI
    64. TVRI (1080i)
    65. TVRI (1080p)
    66. TVRI Nasional (Backup)
    67. Trans TV HD (720p)
    68. Trans7 (Transcorp)
    69. Trans7 HD
    70. Trans7 HD (720p)
    71. TransTV (Transcorp)
    72. TransTV HD
    73. Tv one
    74. iNews
    75. iNews HD

  📁 Grup: [Lokal (auto)] (343 Channel)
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
    39. Al-Iman TV (720p)
    40. Animax (Vision+)
    41. Arirang (Vision+)
    42. Ashiil TV (480p)
    43. Astha TV (1080p)
    44. Astro Blitar TV (720p)
    45. Atambua TV (720p)
    46. BACKUP ANTV
    47. BACKUP CNBC Indonesia
    48. BACKUP INDOSIAR 2
    49. BACKUP INDOSIAR 3
    50. BACKUP JTV 2
    51. BACKUP JTV 3
    52. BACKUP SCTV 2
    53. BACKUP SCTV 3
    54. BACKUP SLOW Zee Bioskop
    55. BBC Earth (2)
    56. BBC World News
    57. BERITA SATU - LOCAL
    58. BERITA SATU http://edge.linknetott.swiftserve.com/live/BsNew/amlst:beritasatunewsbs/playlist.m3u8
    59. BN Channel
    60. BN Channel (576i)
    61. BN Channel (720p)
    62. BN Channel (ChannelFeed)
    63. BN Channel (DensTV)
    64. BRTV (720p)
    65. BTV
    66. BTV (Backup)
    67. BTV (Channel Feed)
    68. BTV (V+)
    69. Balapan International (1080p)
    70. Bali TV
    71. Bali TV (Vision+)
    72. Balikpapan TV (720p)
    73. Bandung tv (360p)
    74. Banjar TV (720p) [Not 24/7]
    75. Banten TV (720p) [Not 24/7]
    76. Banyumas tv (720p) [not 24/7]
    77. Batam TV
    78. Batam TV (480p) [Not 24/7]
    79. Batu TV [Not 24/7]
    80. Binh Thuan TV (720p)
    81. Biznet Adventure (1080p)
    82. Biznet Kids (1080p)
    83. Biznet Lifestyle (1080p)
    84. Bloomberg
    85. Bloomberg TV+
    86. Buddy Star (Vision+)
    87. Bungo TV (480p) [Not 24/7]
    88. CCM (Vision+)
    89. CGTN DOCUMENTARY (2)
    90. Caruban tv (1080p)
    91. Cbeebies (Vision+)
    92. Celebes TV [Not 24/7]
    93. CelebritiesTV (Vision+)
    94. Celestial Movies (Vision+)
    95. Channel Jowo
    96. Channel News Asia (Vision+)
    97. Cineedge (Vision+)
    98. Crime Investigation (Vision+)
    99. DAAI TV - LOCAL
    100. DAAI TV http://210.210.155.35/qwr9ew/s/s13/01.m3u8
    101. DMI TV (576i)
    102. DW English
    103. Davika TV (480p)
    104. Dens Food Channel
    105. Dens Food Channel [Not 24/7]
    106. Dens Life Style
    107. Dens Play
    108. Dens ShowBiz
    109. Dhamma TV (720p) [Not 24/7]
    110. Dreamworks HD (Vision+)
    111. Duta tv (360p) [not 24/7]
    112. Efarina TV
    113. Entertainment (Vision+)
    114. Euronews (Vision+)
    115. FOX News (Vision+)
    116. Fajar TV (240p) [Not 24/7]
    117. Fajar TV (720p) [Not 24/7]
    118. Ficom Channel
    119. Food Travel (Vision+)
    120. France 24 (2)
    121. France 24 English
    122. Galaxy (Vision+)
    123. Galaxy Premium (720p)
    124. Galaxy Premium (Vision+)
    125. Global Trekker (Vision+)
    126. HBO Cinemax
    127. Hanacaraka TV (Vision+)
    128. Hip Hip Horee!
    129. History HD (Vision+)
    130. Hits Now (Vision+)
    131. HitsMovies (Vision+)
    132. Horee!
    133. Huma Betang TV (720p) [Not 24/7]
    134. I Am Channel (576p)
    135. ID: ANTV
    136. ID: CNBC Indonesia
    137. ID: Indosiar
    138. IDX (Vision+)
    139. IDX Channel
    140. INDOSIAR - LOCAL
    141. INDOSIAR http://id1.indostreamingtv.com/live/indosiar/index.m3u
    142. INEWS+ https://live.rctiplus.id/rctiplus/inews_720p.m3u8
    143. Indonesia Movie Channel (Vision+)
    144. Indonesiana tv
    145. JAKTV (Vision +)
    146. JAKTV - LOCAL
    147. JOWO
    148. JPM TV
    149. JTV
    150. JTV (720p)
    151. JTV Kediri (1080p) [Not 24/7]
    152. JTV Madiun (720p)
    153. JTV Madura (480p) [Not 24/7]
    154. JTV Malang (480p)
    155. JakTV
    156. Jakarta GlobeNews Channel
    157. Jambi TV
    158. Jambi TV (576p) [Not 24/7]
    159. Jawa Pos TV Jakarta (720p)
    160. JawaPos TV
    161. Jek TV (720p) [Not 24/7]
    162. Jogja Istimewa TV (720p)
    163. Jogja TV (720p) [Not 24/7]
    164. Jowo
    165. KBS WORLD
    166. KIX (Vision+)
    167. KTV (720p)
    168. Kawanua TV (720p)
    169. Kids TV
    170. Kilisuci TV
    171. LIFE (Vision+)
    172. Lifetime (Vision+)
    173. Lingkar TV
    174. Love Nature (Vision+)
    175. MAXSports
    176. MBG TV (1080p)
    177. MDTV
    178. MDTV (1080p)
    179. MDTV (DensTV)
    180. MDTV / NET.
    181. METRO TV - LOCAL
    182. MGSTV (360p) [Not 24/7]
    183. MNC TV (RCTI+)
    184. MQTV
    185. Madani TV (720p)
    186. Madu tv (576p)
    187. Matrix TV Yogyakarta (720p)
    188. Moji TV (2)
    189. Moji tv
    190. Mqtv (720p) [not 24/7]
    191. Music Information Channel (720p)
    192. Musik TV
    193. Muslim TV
    194. My Cinema (1080p)
    195. My Kidz
    196. My Kidz (720p)
    197. Myanmar International TV
    198. NET TV HD http://id2.indostreamingtv.com/live/nettv/index.m3u8
    199. NHK World Premium (Vision+)
    200. Naajiya TV (720p)
    201. Nabawi TV (720p)
    202. Nickelodeon (Vision+)
    203. ORIGINALS (Vision+)
    204. Online TV Nusantara (720p) [Not 24/7]
    205. Outdoor Channel (Vision+)
    206. PKTV (480p)
    207. Padang TV (720p) [Not 24/7]
    208. Pontv (720p)
    209. Puja TV Aceh (1080p) [Not 24/7]
    210. R tv
    211. RBTV Jogja (1080p) [Not 24/7]
    212. RCTV (Indonesia) (720p) [Not 24/7]
    213. RODJA TV
    214. RRI Net (1080p)
    215. RTV http://210.210.155.35/qwr9ew/s/s12/index1.m3u8
    216. Radar Lampung TV (480p)
    217. Radar tasikmalaya tv (720p) [not 24/7]
    218. Rajawali TV
    219. Rajawali TV (1080p)
    220. Rajawali TV (576i)
    221. Riau TV
    222. Riau TV (1080p) [Not 24/7]
    223. Rinjani TV
    224. Rock Entertainment (Vision+)
    225. Rodja TV
    226. Rodja.tv
    227. SCTV - LOCAL
    228. SMTV (720p)
    229. SMTV (720p) [Not 24/7]
    230. STUDIO UNIVERSAL (Vision+)
    231. STV (720p) [Not 24/7]
    232. SUPERRIX (Vision+)
    233. SURAU TV
    234. Salam TV (720p)
    235. Salira TV (720p)
    236. Salira tv (720p)
    237. Sampit TV (720p) [Not 24/7]
    238. Sangaji TV (720p)
    239. Sangaji TV (720p) [Not 24/7]
    240. Selaparang TV (720p) [Not 24/7]
    241. Semarang TV (720p)
    242. Simpang5 TV (360p) [Not 24/7]
    243. Sin Po TV
    244. SindoNews
    245. SindoNews (V+)
    246. SindoNews (Vision+)
    247. Sriwijaya TV (720p) [Not 24/7]
    248. Stara TV Bandung
    249. Stara TV Bojonegoro (720p)
    250. Stara TV Jakarta (1080p)
    251. Stara TV Parahyangan (720p)
    252. Stara tv (720p)
    253. Stara tv bandung (1080p)
    254. Stara tv cianjur (720p)
    255. Stara tv malang (1080p)
    256. Suara Surabaya Visual Radio (720p)
    257. Sultra TV (720p) [Not 24/7]
    258. Surau TV
    259. Surau TV (720p)
    260. TRANS 7 http://video.detik.com/trans7/smil:trans7.smil/chunklist_w1925750281_b384000_sleng.m3u8
    261. TRANS TV + http://id2.indostreamingtv.com/live/tv33/index.m3u8
    262. TRANS TV - LOCAL
    263. TRANS TV http://video.detik.com/transtv/smil:transtv.smil/chunklist_w1982763047_b384000_sleng.m3u8
    264. TRANS7 - LOCAL
    265. TV ONE - LOCAL
    266. TV ONE http://id1.indostreamingtv.com/live/tv444/index.m3u8
    267. TVKU
    268. TVKU (720p)
    269. TVR Parlemen (720p) [Not 24/7]
    270. TVRI + http://ott.tvri.co.id/Content/HLS/Live/Channel(TVRINasional)/Stream(02)/index.m3u8
    271. TVRI - LOCAL
    272. TVRI Aceh (720p)
    273. TVRI Bali (480p)
    274. TVRI Bangka Belitung (480p)
    275. TVRI Bengkulu (480p)
    276. TVRI Gorontalo (480p)
    277. TVRI Jakarta (576i) [Not 24/7]
    278. TVRI Jambi (720p) [Not 24/7]
    279. TVRI Jawa Tengah (720p)
    280. TVRI Jawa Timur (720p)
    281. TVRI Kalimantan Barat (480p)
    282. TVRI Kalimantan Selatan (720p)
    283. TVRI Kalimantan Tengah (480p)
    284. TVRI Kalimantan Timur (720p)
    285. TVRI Lampung (720p)
    286. TVRI Maluku (480p)
    287. TVRI North Sulawesi (1080p)
    288. TVRI North Sumatra (1080p)
    289. TVRI Nusa Tenggara Barat (720p)
    290. TVRI Nusa Tenggara Timur (480p)
    291. TVRI Papua (480p)
    292. TVRI Riau
    293. TVRI Riau (720p) [Not 24/7]
    294. TVRI Sport
    295. TVRI Sport (1080p)
    296. TVRI Sport HD
    297. TVRI Sulawesi Barat (720p)
    298. TVRI Sulawesi Selatan (480p)
    299. TVRI Sulawesi Tengah (720p)
    300. TVRI Sulawesi Tenggara (480p)
    301. TVRI Sumatera Barat (720p)
    302. TVRI Sumatera Selatan (480p)
    303. TVRI West Papua (1080p)
    304. TVRI World
    305. TVRI World (Backup)
    306. TVRI World (Direct Variant)
    307. TVRI Yogyakarta (720p)
    308. Tatv (720p) [not 24/7]
    309. Tegar TV Lampung (480p)
    310. The Indonesia Channel (1080p)
    311. The Indonesia Channel (2)
    312. Timor TV
    313. Tv tabalong (720p) [not 24/7]
    314. Tv9 nusantara (720p)
    315. TvN movies HD (Vision+)
    316. Tvri jawa barat (480p)
    317. Tvri world
    318. U Channel
    319. UGTV (720p)
    320. USM TV (1080p)
    321. VTV (720p)
    322. VTV HD (1080p)
    323. Vision Prime (Vision+)
    324. YOY International (576p)
    325. Zee Bioskop
    326. ZooMoo (Vision+)
    327. beIN Sports 1
    328. beIN Sports 2
    329. beIN Sports 3
    330. beIN Sports Xtra (Alt 2)
    331. dTVi
    332. group-title="Lokal (auto)"INDOSIAR http://210.210.155.35/session/9ec7c73c-099b-11ea-aff4-b82a72d63267/qwr9ew/s/s04/01.m3u8
    333. group-title="Lokal (auto)"JAKTV https://cdn-livetv1.metube.id/hls/jaktv_480/536549.ts
    334. group-title="Lokal (auto)"JTV https://cdn-livetv1.metube.id/hls/jtv_240/index.m3u8
    335. group-title="Lokal (auto)"METROTV http://edge.metrotvnews.com:1935/live-edge/smil:metro.smil/chunklist_w391596422_b1492000_sleng.m3u8
    336. group-title="Lokal (auto)"MNCTV http://id6.indostreamingtv.com/live/mnctv/index.m3u8
    337. group-title="Lokal (auto)"RCTI http://id6.indostreamingtv.com/live/rcti/index.m3u8
    338. group-title="Lokal (auto)"RTV http://210.210.155.35/session/0c55f20a-0998-11ea-875c-b82a72d63267/qwr9ew/s/s12/01.m3u8
    339. group-title="Lokal (auto)"SCTV https://cdn-livetv1.metube.id/hls/sctv_480/index.m3u8
    340. group-title="Lokal (auto)"TRANS7 http://id2.indostreamingtv.com/live/trans7/index.m3u8
    341. group-title="Lokal (auto)"TVONE https://cdn-livetv1.metube.id/hls/tvone_240/index.m3u8
    342. group-title="Lokal (auto)"TVRI https://cdn-livetv1.metube.id/hls/tvri_480/index.m3u8
    343. iNews (Vision+)

  📁 Grup: [Movies] (2 Channel)
  ----------------------------------------
    1. Warner TV
    2. Warner TV Asia (720p)

  📁 Grup: [Music] (3 Channel)
  ----------------------------------------
    1. MTV Ridiculousness
    2. MTV Ridiculousness LatAm (720p)
    3. Music TV

  📁 Grup: [News] (2 Channel)
  ----------------------------------------
    1. CNBC
    2. France 24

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

  📁 Grup: [Youtube] (2 Channel)
  ----------------------------------------
    1. Tvone2 live
    2. metroTv live

=============================================
```
<!-- END_PROGRAM_LIST -->
