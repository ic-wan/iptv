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

  📁 Grup: [International] (58 Channel)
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
    18. Balapan HD (1080p)
    19. Balapan International (1080p)
    20. Binh Thuan TV (720p)
    21. CRTV
    22. CTV Dla Ciebie TV
    23. DENS Play Channel
    24. DENS Show Bizz
    25. DIM TV
    26. DIRECTV
    27. Dhoho TV
    28. Gaming TV
    29. Hmong Star TV (720p) [Not 24/7]
    30. Hyder TV (720p)
    31. Inter TV (1080p)
    32. Iunior TV (1080p)
    33. Kordia TV (1080p)
    34. La 2
    35. Love Nature V+
    36. Love the Planet (1080p)
    37. MAGNA TV (ChannelFeed)
    38. MaEzer Semay TV (1080p)
    39. Myanmar International TV
    40. Mystery & Paranormal-Geo
    41. Nhk world japan
    42. Nusantara TV (DensTV)
    43. Omid e Iran TV
    44. Peer TV Sudtirol (1080p)
    45. RCTV
    46. Rede Impacto Gospel TV (720p)
    47. Slager TV
    48. Superyacht TV
    49. TLC HD
    50. TV Rio Preto
    51. TV5 Monde
    52. TVE Star (576p)
    53. TVE Star HD (1080p)
    54. Teledeporte
    55. Timor TV
    56. Tropical Moon Urban TV [Not 24/7]
    57. UG.tv
    58. Хузур ТВ (1080p) [Not 24/7]

  📁 Grup: [Kids] (5 Channel)
  ----------------------------------------
    1. 3abn kids network
    2. Baby shark tv (720p)
    3. Kidsflix (1080p) [not 24/7]
    4. Moonbug kids (1080p)
    5. Pbs kids

  📁 Grup: [Lokal] (82 Channel)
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
    51. NET [light]
    52. Nusantara TV
    53. Nusantara TV (ChannelFeed)
    54. RCTI  [referer RCTI+] [light 360p]
    55. RCTI HD (1080p)
    56. RTV
    57. SCTV
    58. SCTV HD http://id1.indostreamingtv.com/live/sctv/index.m3u8
    59. SCTV [light 480p]
    60. TRANS 7 🇮🇩
    61. TRANS TV 🇮🇩
    62. TV Mu (720p) [Not 24/7]
    63. TVOne
    64. TVOne (DensTV)
    65. TVRI
    66. TVRI (1080i)
    67. TVRI (1080p)
    68. TVRI Nasional (Backup)
    69. TVRI Nasional [light 240p]
    70. Trans TV HD (720p)
    71. Trans TV [light geo Indonesia]
    72. Trans7 (Transcorp)
    73. Trans7 HD
    74. Trans7 HD (720p)
    75. Trans7 [light geo Indonesia]
    76. TransTV (Transcorp)
    77. TransTV HD
    78. Tv one
    79. iNews
    80. iNews (Vision+)
    81. iNews HD
    82. iNews [light 240p]

  📁 Grup: [Lokal (auto)] (326 Channel)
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
    43. Atambua TV (720p)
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
    57. BN Channel (720p)
    58. BN Channel (ChannelFeed)
    59. BN Channel (DensTV)
    60. BRTV (720p)
    61. BTV
    62. BTV (Backup)
    63. BTV (Channel Feed)
    64. BTV (V+)
    65. BTV [light 480p]
    66. Bali TV
    67. Bali TV (Vision+)
    68. Balikpapan TV (720p)
    69. Bandung tv (360p)
    70. Banjar TV (720p) [Not 24/7]
    71. Banten TV (720p) [Not 24/7]
    72. Banyumas tv (720p) [not 24/7]
    73. Batam TV
    74. Batam TV (480p) [Not 24/7]
    75. Batu TV [Not 24/7]
    76. Biznet Adventure (1080p)
    77. Biznet Kids (1080p)
    78. Biznet Lifestyle (1080p)
    79. Bloomberg
    80. Bloomberg TV+
    81. Buddy Star (Vision+)
    82. Bungo TV (480p) [Not 24/7]
    83. CCM (Vision+)
    84. CGTN DOCUMENTARY (2)
    85. Caruban tv (1080p)
    86. Cbeebies (Vision+)
    87. Celebes TV [Not 24/7]
    88. CelebritiesTV (Vision+)
    89. Celestial Movies (Vision+)
    90. Channel Jowo
    91. Channel News Asia (Vision+)
    92. Cineedge (Vision+)
    93. Crime Investigation (Vision+)
    94. DAAI TV - LOCAL
    95. DAAI TV http://210.210.155.35/qwr9ew/s/s13/01.m3u8
    96. DMI TV (576i)
    97. DW English
    98. Dens Food Channel
    99. Dens Food Channel [Not 24/7]
    100. Dens Life Style
    101. Dens Play
    102. Dens ShowBiz
    103. Dhamma TV (720p) [Not 24/7]
    104. Dreamworks HD (Vision+)
    105. Duta tv (360p) [not 24/7]
    106. Efarina TV
    107. Entertainment (Vision+)
    108. Euronews (Vision+)
    109. FOX News (Vision+)
    110. Fajar TV (240p) [Not 24/7]
    111. Fajar TV (720p) [Not 24/7]
    112. Ficom Channel
    113. Food Travel (Vision+)
    114. France 24 (2)
    115. France 24 English
    116. Galaxy (Vision+)
    117. Galaxy Premium (720p)
    118. Galaxy Premium (Vision+)
    119. Global Trekker (Vision+)
    120. HBO Cinemax
    121. Hanacaraka TV (Vision+)
    122. Hip Hip Horee!
    123. History HD (Vision+)
    124. Hits Now (Vision+)
    125. HitsMovies (Vision+)
    126. Horee!
    127. I Am Channel (576p)
    128. ID: ANTV
    129. ID: CNBC Indonesia
    130. ID: Indosiar
    131. IDX (Vision+)
    132. IDX Channel
    133. INDOSIAR - LOCAL
    134. INDOSIAR http://id1.indostreamingtv.com/live/indosiar/index.m3u
    135. INEWS+ https://live.rctiplus.id/rctiplus/inews_720p.m3u8
    136. Indonesia Movie Channel (Vision+)
    137. Indonesiana tv
    138. Izzah tv (480p)
    139. JAKTV - LOCAL
    140. JOWO
    141. JPM TV
    142. JTV
    143. JTV (720p)
    144. JTV Kediri (1080p) [Not 24/7]
    145. JTV Madiun (720p)
    146. JTV Madura (480p) [Not 24/7]
    147. JTV Malang (480p)
    148. JakTV
    149. Jambi TV
    150. Jambi TV (576p) [Not 24/7]
    151. Jawa Pos TV Jakarta (720p)
    152. JawaPos TV
    153. Jek TV (720p) [Not 24/7]
    154. Jogja Istimewa TV (720p)
    155. Jogja TV (720p) [Not 24/7]
    156. Jowo
    157. KBS WORLD
    158. KIX (Vision+)
    159. KTV (720p)
    160. Kawanua TV (720p)
    161. Kids TV
    162. Kilisuci TV
    163. LIFE (Vision+)
    164. Lifetime (Vision+)
    165. Lingkar TV
    166. Love Nature (Vision+)
    167. MAXSports
    168. MDTV
    169. MDTV (DensTV)
    170. MDTV / NET.
    171. METRO TV - LOCAL
    172. MGSTV (360p) [Not 24/7]
    173. MNC TV (RCTI+)
    174. MQTV
    175. Madani TV (720p)
    176. Madu tv (576p)
    177. Matrix TV Yogyakarta (720p)
    178. Moji TV (2)
    179. Moji tv
    180. Mqtv (720p) [not 24/7]
    181. Music Information Channel (720p)
    182. Musik TV
    183. Muslim TV
    184. My Cinema (1080p)
    185. My Kidz
    186. My Kidz (720p)
    187. NET TV HD http://id2.indostreamingtv.com/live/nettv/index.m3u8
    188. NHK World Premium (Vision+)
    189. Nabawi TV (720p)
    190. Nickelodeon (Vision+)
    191. ORIGINALS (Vision+)
    192. Outdoor Channel (Vision+)
    193. PKTV (480p)
    194. Padang TV (720p) [Not 24/7]
    195. Pontv (720p)
    196. Puja TV Aceh (1080p) [Not 24/7]
    197. R tv
    198. RCTV (Indonesia) (720p) [Not 24/7]
    199. RODJA TV
    200. RTV http://210.210.155.35/qwr9ew/s/s12/index1.m3u8
    201. Radar Lampung TV (480p)
    202. Radar Tasikmalaya TV (720p) [Not 24/7]
    203. Rajawali TV
    204. Rajawali TV (1080p)
    205. Rajawali TV (576i)
    206. Riau TV
    207. Riau TV (1080p) [Not 24/7]
    208. Rinjani TV
    209. Rock Action (Vision+)
    210. Rock Entertainment (Vision+)
    211. Rodja TV
    212. Rodja.tv
    213. SCTV - LOCAL
    214. SMTV (720p)
    215. SMTV (720p) [Not 24/7]
    216. STUDIO UNIVERSAL (Vision+)
    217. STV (720p) [Not 24/7]
    218. SUPERRIX (Vision+)
    219. SURAU TV
    220. Salam TV (720p)
    221. Salira TV (720p)
    222. Salira tv (720p)
    223. Sangaji TV (720p)
    224. Sangaji TV (720p) [Not 24/7]
    225. Semarang TV (720p)
    226. Simpang5 TV (360p) [Not 24/7]
    227. Sin Po TV
    228. SindoNews
    229. SindoNews (V+)
    230. SindoNews (Vision+)
    231. Sriwijaya TV (720p) [Not 24/7]
    232. Stara TV Bandung
    233. Stara TV Bojonegoro (720p)
    234. Stara TV Jakarta (1080p)
    235. Stara TV Parahyangan (720p)
    236. Stara tv (720p)
    237. Stara tv bandung (1080p)
    238. Stara tv cianjur (720p)
    239. Stara tv malang (1080p)
    240. Suara Surabaya Visual Radio (720p)
    241. Sultra TV (720p) [Not 24/7]
    242. Surau TV
    243. Surau TV (720p)
    244. TRANS 7 http://video.detik.com/trans7/smil:trans7.smil/chunklist_w1925750281_b384000_sleng.m3u8
    245. TRANS TV + http://id2.indostreamingtv.com/live/tv33/index.m3u8
    246. TRANS TV - LOCAL
    247. TRANS TV http://video.detik.com/transtv/smil:transtv.smil/chunklist_w1982763047_b384000_sleng.m3u8
    248. TRANS7 - LOCAL
    249. TV ONE - LOCAL
    250. TV ONE http://id1.indostreamingtv.com/live/tv444/index.m3u8
    251. TVKU
    252. TVR Parlemen (720p) [Not 24/7]
    253. TVRI + http://ott.tvri.co.id/Content/HLS/Live/Channel(TVRINasional)/Stream(02)/index.m3u8
    254. TVRI - LOCAL
    255. TVRI Aceh (720p)
    256. TVRI Bali (480p)
    257. TVRI Bali [light 240p]
    258. TVRI Bangka Belitung (480p)
    259. TVRI Bengkulu (480p)
    260. TVRI Gorontalo (480p)
    261. TVRI Jakarta (576i) [Not 24/7]
    262. TVRI Jakarta (576i) [Not 24/7] [light 240p]
    263. TVRI Jambi (720p) [Not 24/7]
    264. TVRI Jawa Barat [light 240p]
    265. TVRI Jawa Tengah (720p)
    266. TVRI Jawa Tengah [light 240p]
    267. TVRI Jawa Timur (720p)
    268. TVRI Jawa Timur [light 240p]
    269. TVRI Kalimantan Barat (480p)
    270. TVRI Kalimantan Selatan (720p)
    271. TVRI Kalimantan Tengah (480p)
    272. TVRI Kalimantan Timur (720p)
    273. TVRI Lampung (720p)
    274. TVRI Maluku (480p)
    275. TVRI North Sulawesi (1080p)
    276. TVRI North Sumatra (1080p)
    277. TVRI Nusa Tenggara Barat (720p)
    278. TVRI Nusa Tenggara Timur (480p)
    279. TVRI Papua (480p)
    280. TVRI Riau
    281. TVRI Riau (720p) [Not 24/7]
    282. TVRI Sport
    283. TVRI Sport (1080p)
    284. TVRI Sport HD
    285. TVRI Sport [light 240p]
    286. TVRI Sulawesi Barat (720p)
    287. TVRI Sulawesi Selatan (480p)
    288. TVRI Sulawesi Tengah (720p)
    289. TVRI Sulawesi Tenggara (480p)
    290. TVRI Sumatera Barat (720p)
    291. TVRI Sumatera Selatan (480p)
    292. TVRI West Papua (1080p)
    293. TVRI World
    294. TVRI World (Backup)
    295. TVRI World (Direct Variant)
    296. TVRI Yogyakarta (720p)
    297. Tatv (720p) [not 24/7]
    298. The Indonesia Channel (1080p)
    299. The Indonesia Channel (2)
    300. Tv tabalong (720p) [not 24/7]
    301. Tv9 nusantara (720p)
    302. TvN movies HD (Vision+)
    303. Tvri jawa barat (480p)
    304. Tvri world
    305. U Channel
    306. UGTV (720p)
    307. USM TV (1080p)
    308. VTV HD (1080p)
    309. Vision Prime (Vision+)
    310. Zee Bioskop
    311. ZooMoo (Vision+)
    312. beIN Sports 1
    313. beIN Sports 2
    314. beIN Sports 3
    315. beIN Sports Xtra (Alt 2)
    316. group-title="Lokal (auto)"INDOSIAR http://210.210.155.35/session/9ec7c73c-099b-11ea-aff4-b82a72d63267/qwr9ew/s/s04/01.m3u8
    317. group-title="Lokal (auto)"JAKTV https://cdn-livetv1.metube.id/hls/jaktv_480/536549.ts
    318. group-title="Lokal (auto)"JTV https://cdn-livetv1.metube.id/hls/jtv_240/index.m3u8
    319. group-title="Lokal (auto)"METROTV http://edge.metrotvnews.com:1935/live-edge/smil:metro.smil/chunklist_w391596422_b1492000_sleng.m3u8
    320. group-title="Lokal (auto)"MNCTV http://id6.indostreamingtv.com/live/mnctv/index.m3u8
    321. group-title="Lokal (auto)"RCTI http://id6.indostreamingtv.com/live/rcti/index.m3u8
    322. group-title="Lokal (auto)"RTV http://210.210.155.35/session/0c55f20a-0998-11ea-875c-b82a72d63267/qwr9ew/s/s12/01.m3u8
    323. group-title="Lokal (auto)"SCTV https://cdn-livetv1.metube.id/hls/sctv_480/index.m3u8
    324. group-title="Lokal (auto)"TRANS7 http://id2.indostreamingtv.com/live/trans7/index.m3u8
    325. group-title="Lokal (auto)"TVONE https://cdn-livetv1.metube.id/hls/tvone_240/index.m3u8
    326. group-title="Lokal (auto)"TVRI https://cdn-livetv1.metube.id/hls/tvri_480/index.m3u8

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
