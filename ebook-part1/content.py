# Ebook Part 1 — Aturan dasar (sumber: buku hlm. 12–31, lihat sumber/buku-hlm-12-31/)
# Teks ditulis ulang dengan kata-kata sendiri (fakta aturan tidak berhak cipta, kalimat buku berhak cipta).
# Struktur: setiap teks = T(ja, en, id).
# Bab: title, points (wajib hafal), figs [(svg_id, caption)], notes (blok ringkasan), quiz [(soal, benar?, alasan)]


def T(ja, en, id):
    return {'ja': ja, 'en': en, 'id': id}


UI = {
    'book': T('原付免許 合格テキスト Part 1 交通ルールの基本', 'Moped License Exam Guide — Part 1: Traffic Rule Basics', 'Panduan Ujian SIM Gentsuki — Part 1: Dasar Aturan Lalu Lintas'),
    'sub': T('一発合格のための要点・図解・○×練習', 'Key points, illustrations and true/false practice to pass on the first try', 'Poin penting, ilustrasi, dan latihan ○/× agar lulus sekali coba'),
    'toc': T('目次', 'Contents', 'Daftar Isi'),
    'chapter': T('第{n}章', 'Chapter {n}', 'Bab {n}'),
    'points': T('ここだけ覚える！', 'Must memorize', 'Wajib hafal'),
    'summary': T('図解でまとめ', 'Illustrated summary', 'Ringkasan bergambar'),
    'quiz': T('○×練習問題', 'True/false practice', 'Latihan soal ○/×'),
    'quiz_hint': T('正しければ○、誤りなら×で答えましょう。', 'Answer ○ if correct, × if wrong.', 'Jawab ○ jika benar, × jika salah.'),
    'answers': T('解答と解説', 'Answers & explanations', 'Jawaban & pembahasan'),
    'note': T('注意', 'Note', 'Catatan'),
    'credit': T('本書の文章・イラストはオリジナルです。法令は改正されることがあるため、受験前に警察庁・各都道府県警察の最新情報を確認してください。',
                'All text and illustrations in this book are original. Laws change, so check the latest information from the National Police Agency or your prefectural police before the exam.',
                'Semua teks dan ilustrasi di buku ini orisinal. Aturan bisa berubah, jadi cek info terbaru dari 警察庁 atau kepolisian prefektur Anda sebelum ujian.'),
}

CHAPTERS = [
# ---------------------------------------------------------------- 1
dict(
 title=T('運転者の責任と交通ルールを守ること', "The rider's responsibility and obeying traffic rules", 'Tanggung jawab pengendara dan kepatuhan pada aturan lalu lintas'),
 tag=T('交通ルール｜運転者の心得', 'Traffic rules | Rider mindset', 'Aturan lalu lintas | Sikap pengendara'),
 points=[
  T('道路交通法の目的は、①道路の危険を防ぐ、②交通の安全と円滑を図る、③交通が原因の障害（交通公害）を防ぐ、の3つ。',
    'The Road Traffic Act has three goals: (1) prevent danger on roads, (2) keep traffic safe and smooth, (3) prevent harm caused by traffic (traffic pollution).',
    'Tujuan UU Lalu Lintas Jalan ada 3: (1) mencegah bahaya di jalan, (2) menjaga lalu lintas aman dan lancar, (3) mencegah gangguan akibat lalu lintas (polusi lalu lintas / 交通公害).'),
  T('運転者には、ルールを守り、他人に危険や迷惑を与えないという社会的責任がある。',
    'Every rider has a social duty to obey the rules and not to endanger or bother others.',
    'Setiap pengendara punya tanggung jawab sosial untuk mematuhi aturan dan tidak membahayakan atau mengganggu orang lain.'),
  T('疲れ・病気・心配ごとがあるときは運転をやめるか、体調を整えてから運転する。',
    'If you are tired, sick or worried, do not ride — or recover first.',
    'Saat lelah, sakit, atau banyak pikiran: jangan berkendara, atau pulihkan kondisi dulu.'),
  T('これから運転する人に酒をすすめたり、出したりしてはいけない。',
    'Never offer or serve alcohol to someone who is about to drive.',
    'Dilarang menawarkan atau menyuguhkan alkohol kepada orang yang akan berkendara.'),
  T('ルールを守り、譲り合いと思いやりの気持ちで、お互いが気持ちよく通行できるようにする。',
    'Follow the rules and ride with a spirit of yielding and consideration so everyone can travel comfortably.',
    'Patuhi aturan dan berkendara dengan sikap saling mengalah dan peduli, supaya semua orang bisa lewat dengan nyaman.'),
  T('免許証に書かれた条件（眼鏡など）は必ず守る。',
    'Always follow the conditions written on your license (e.g. glasses required).',
    'Selalu patuhi syarat yang tertulis di SIM (misalnya wajib kacamata).'),
  T('走行中は携帯電話を使わない。',
    'Do not use a mobile phone while riding.',
    'Jangan memakai HP saat berkendara.'),
 ],
 figs=[('c01-rules', T('①ルールを守り譲り合う ②走行中に携帯電話を使わない ③少しでも酒を飲んだら運転しない ④眠くなる薬を飲んだら運転しない ⑤周りの人に迷惑をかけない ⑥運転免許証を携帯する',
                       '(1) Obey rules and yield (2) No phone while riding (3) Never ride after even a little alcohol (4) Do not ride after taking drowsy medicine (5) Do not disturb people around you (6) Carry your license',
                       '(1) Patuhi aturan dan saling mengalah (2) Jangan pakai HP saat berkendara (3) Minum alkohol sedikit pun → jangan berkendara (4) Minum obat yang bikin ngantuk → jangan berkendara (5) Jangan mengganggu orang sekitar (6) Selalu bawa SIM'))],
 notes=[
  (T('違反・事故を起こしたときの3つの責任', 'Three kinds of responsibility after a violation or accident', '3 jenis tanggung jawab jika melanggar atau kecelakaan'), [
    T('刑事上の責任：懲役・禁錮・罰金など', 'Criminal: imprisonment, fines, etc.', 'Pidana: penjara, kurungan, denda, dll.'),
    T('行政上の責任：免許の取消し・停止など', 'Administrative: license revocation or suspension, etc.', 'Administratif: SIM dicabut atau dibekukan, dll.'),
    T('民事上の責任：損害賠償', 'Civil: paying compensation for damages', 'Perdata: membayar ganti rugi'),
  ]),
 ],
 quiz=[
  (T('交通ルールに反しなければ、自分の都合を最優先に運転してよい。', 'As long as you break no rule, you may ride putting your own convenience first.', 'Selama tidak melanggar aturan, boleh berkendara dengan mengutamakan kepentingan sendiri.'), False,
   T('自分本位の運転は他人の迷惑になるのでいけない。', 'Selfish riding bothers others, so it is not allowed.', 'Berkendara egois mengganggu orang lain, jadi tidak boleh.')),
  (T('薬は体調を良くするものなので、どんな薬を飲んでも運転してよい。', 'Medicine makes you healthier, so you may ride after taking any medicine.', 'Obat membuat badan lebih sehat, jadi obat apa pun boleh diminum sebelum berkendara.'), False,
   T('眠気が出る薬（かぜ薬など）を飲んだときは運転しない。', 'Do not ride after medicine that causes drowsiness (e.g. cold medicine).', 'Jangan berkendara setelah minum obat yang bikin ngantuk (misalnya obat flu).')),
  (T('酒を少し飲んでも、酔った感じがなければ原付を運転してよい。', 'After a little alcohol, you may ride a moped if you do not feel drunk.', 'Setelah minum sedikit alkohol, boleh naik 原付 asal tidak merasa mabuk.'), False,
   T('酔った自覚がなくても、酒を飲んだら運転してはいけない。', 'Even if you do not feel drunk, you must not ride after drinking.', 'Walau tidak merasa mabuk, setelah minum alkohol tetap dilarang berkendara.')),
  (T('運転前に携帯電話の電源を切るなどして、着信音が鳴らないようにしておく。', 'Before riding, switch your phone off (or similar) so it will not ring.', 'Sebelum berkendara, matikan HP (atau sejenisnya) supaya tidak berdering.'), True,
   T('走行中に携帯電話を手に持つだけでも違反になる。', 'Just holding a phone while riding is already a violation.', 'Sekadar memegang HP saat berkendara pun sudah pelanggaran.')),
 ]),

# ---------------------------------------------------------------- 2
dict(
 title=T('交通用語の意味', 'Meaning of traffic terms', 'Arti istilah lalu lintas'),
 tag=T('交通ルール｜交通用語', 'Traffic rules | Terms', 'Aturan lalu lintas | Istilah'),
 points=[
  T('「車」とは、自動車・原動機付自転車・軽車両の3つをまとめた言葉。', '"Vehicle" (車) is the umbrella term for motor vehicles, mopeds and light vehicles.', '"車" (kendaraan) = gabungan 自動車 (mobil/motor), 原動機付自転車 (原付), dan 軽車両 (kendaraan ringan).'),
  T('「自動車」とは、エンジン等の原動機を使い、レールや架線を使わずに走る車。ただし原付と軽車両は含まない。', 'A "motor vehicle" (自動車) runs on an engine without rails or overhead wires — but mopeds and light vehicles are NOT included.', '"自動車" = kendaraan bermesin yang tidak memakai rel atau kabel listrik di atas. 原付 dan 軽車両 TIDAK termasuk.'),
  T('ミニカーは普通自動車の仲間。', 'A mini-car belongs to the ordinary motor vehicle (普通自動車) category.', 'ミニカー (mobil mini) termasuk 普通自動車.'),
  T('車両通行帯とは、白線などで区切られた車の通る部分で、「車線」「レーン」とも呼ぶ。', 'A traffic lane (車両通行帯) is the part for vehicles divided by white lines; also called 車線 or "lane".', '車両通行帯 = bagian jalan untuk kendaraan yang dibagi garis putih; disebut juga 車線 atau "lane".'),
  T('軌道敷とは、路面電車が走るための部分。', 'The tram track area (軌道敷) is the part of the road where streetcars run.', '軌道敷 = bagian jalan tempat trem (路面電車) berjalan.'),
  T('路側帯とは、歩道のない道路で、歩行者の通行や車道を守るために白線で区切った道路の端の帯状の部分。', 'A roadside strip (路側帯) is a band at the edge of a road without a sidewalk, separated by a white line, for pedestrians and to protect the roadway.', '路側帯 = jalur di tepi jalan yang tidak punya trotoar, dipisah garis putih, untuk pejalan kaki dan menjaga fungsi badan jalan.'),
  T('路肩とは、道路の端から0.5メートルまでの部分。', 'The road shoulder (路肩) is the part within 0.5 m of the road edge.', '路肩 (bahu jalan) = bagian sampai 0,5 m dari tepi jalan.'),
 ],
 figs=[('tree', None),
       ('c02-roadside', T('路側帯の3種類：①路側帯（実線1本）②駐停車禁止路側帯（実線＋破線）③歩行者用路側帯（実線2本）', 'Three kinds of roadside strip: (1) roadside strip — one solid line (2) no-stopping/parking strip — solid + dashed line (3) pedestrian-only strip — two solid lines', '3 jenis 路側帯: (1) 路側帯 — 1 garis utuh (2) 駐停車禁止路側帯 — garis utuh + putus-putus (3) 歩行者用路側帯 — 2 garis utuh')),
       ('c02-shoulder', T('路肩＝道路の端から0.5m', 'Road shoulder = 0.5 m from the road edge', '路肩 = 0,5 m dari tepi jalan'))],
 notes=[
  (T('「車など」の分け方', 'How "vehicles etc." are classified', 'Pembagian "車など"'), [
    T('車など＝車＋路面電車', 'Vehicles etc. (車など) = vehicles (車) + streetcars', '車など = 車 + 路面電車 (trem)'),
    T('路面電車：道路上のレールを走る電車', 'Streetcar: a tram running on rails laid on the road', '路面電車: kereta yang berjalan di rel yang dipasang di jalan'),
    T('自動車：原動機を使いレールや架線によらない車。原付・軽車両・身体障害者用の車いす・歩行補助車などは除く。', 'Motor vehicle: engine-powered, not using rails/wires; excludes mopeds, light vehicles, wheelchairs for the disabled and walking aids.', '自動車: bermesin, tidak memakai rel/kabel; tidak termasuk 原付, 軽車両, kursi roda penyandang disabilitas, dan alat bantu jalan.'),
    T('原動機付自転車：排気量50cc以下の二輪車、または20cc以下の三輪以上の車など。', 'Moped: two-wheelers of 50 cc or less, or three-or-more-wheelers of 20 cc or less, etc.', '原付: roda dua ≤50 cc, atau roda tiga/lebih ≤20 cc, dll.'),
    T('軽車両：自転車・荷車・リヤカー・そり・牛馬など', 'Light vehicles: bicycles, carts, rear-cars (pull carts), sleds, horses/oxen, etc.', '軽車両: sepeda, gerobak, リヤカー (gerobak tarik), kereta luncur, kuda/sapi, dll.'),
    T('ミニカー：50cc以下（定格出力0.60kW以下）の原動機をもつ普通自動車', 'Mini-car: an ordinary motor vehicle with an engine of 50 cc or less (rated output 0.60 kW or less)', 'ミニカー: 普通自動車 dengan mesin ≤50 cc (output ≤0,60 kW)'),
  ]),
  (T('その他の交通用語', 'Other traffic terms', 'Istilah lain'), [
    T('歩行者：道路を歩く人のほか、車いすやうば車（ベビーカー）で通行する人、エンジンを止めて二輪車を押して歩く人も含む（側車付きやけん引中は除く）。', 'Pedestrian: people walking, plus people using wheelchairs or baby strollers, and people pushing a two-wheeler with the engine off (not with a sidecar or while towing).', 'Pejalan kaki: orang yang berjalan, pengguna kursi roda atau kereta bayi, dan orang yang mendorong motor roda dua dengan mesin mati (kecuali ada sespan atau sedang menarik sesuatu).'),
    T('優先道路：「優先道路」の標識がある道路や、交差点の中まで中央線・車両通行帯が続いている道路。', 'Priority road: a road with a "priority road" sign, or whose center line/lanes continue through the intersection.', '優先道路: jalan dengan rambu "優先道路", atau jalan yang garis tengah/lajurnya tetap tergambar sampai di dalam persimpangan.'),
    T('こう配の急な坂：おおむね10％以上の坂。', 'Steep slope: a slope of roughly 10% or more.', 'こう配の急な坂 (tanjakan/turunan curam): kemiringan kira-kira 10% atau lebih.'),
  ]),
 ],
 extra_note=T('【最新情報】2025年4月から、総排気量125cc以下・最高出力4.0kW以下に制御された二輪車（新基準原付）も原付免許で運転できるようになった。受験地の最新情報を確認しよう。',
              'Update: since April 2025, two-wheelers of 125 cc or less whose maximum output is limited to 4.0 kW or less ("new-standard mopeds") can also be ridden with a moped license. Check the latest information for your test center.',
              'Update: sejak April 2025, motor roda dua ≤125 cc yang output maksimumnya dibatasi ≤4,0 kW ("原付 standar baru") juga boleh dikendarai dengan SIM 原付. Cek info terbaru di lokasi ujian Anda.'),
 quiz=[
  (T('「車」とは自動車と原付のことで、軽車両は含まれない。', '"Vehicle" (車) means motor vehicles and mopeds; light vehicles are not included.', '"車" artinya 自動車 dan 原付 saja; 軽車両 tidak termasuk.'), False,
   T('自転車などの軽車両も「車」に含まれる。', 'Light vehicles such as bicycles are also included in "vehicle".', 'Kendaraan ringan seperti sepeda juga termasuk "車".')),
  (T('二輪車や原付のエンジンを止めて押して歩いている人は、歩行者として扱われる。', 'A person pushing a motorcycle or moped with the engine off is treated as a pedestrian.', 'Orang yang mendorong motor/原付 dengan mesin mati dianggap pejalan kaki.'), True,
   T('ただし、側車付きやけん引しているものは歩行者にならない。', 'Not if it has a sidecar or is towing something.', 'Kecuali motor bersespan atau sedang menarik sesuatu.')),
  (T('軽車両に含まれるのは、自転車と荷車だけである。', 'Only bicycles and carts count as light vehicles.', 'Yang termasuk 軽車両 hanya sepeda dan gerobak.'), False,
   T('リヤカー、そり、牛馬なども軽車両。', 'Rear-cars, sleds and horses/oxen are light vehicles too.', 'リヤカー, kereta luncur, kuda/sapi juga 軽車両.')),
  (T('路面電車は「車」に含まれる。', 'Streetcars are included in "vehicle" (車).', 'Trem (路面電車) termasuk "車".'), False,
   T('路面電車は「車など」に含まれるが、「車」には含まれない。', 'Streetcars are in "vehicles etc." (車など) but not in "vehicle" (車).', 'Trem termasuk "車など", tapi tidak termasuk "車".')),
 ]),

# ---------------------------------------------------------------- 3
dict(
 title=T('運転免許の種類と運転できる車', 'License types and what you may drive', 'Jenis SIM dan kendaraan yang boleh dikendarai'),
 tag=T('交通ルール｜運転免許', 'Traffic rules | Licenses', 'Aturan lalu lintas | SIM'),
 points=[
  T('運転免許は、第一種免許・第二種免許・仮免許の3つに分かれる。', 'Licenses are divided into three: Class 1, Class 2 and provisional (learner) licenses.', 'SIM dibagi 3: 第一種 (kelas 1), 第二種 (kelas 2), dan 仮免許 (SIM sementara).'),
  T('第二種免許は、タクシーなどで旅客を運ぶときや、代行運転で普通自動車を運転するときに必要。', 'A Class 2 license is needed to carry paying passengers (e.g. taxis) or to drive a customer\'s car as a designated driver service.', '第二種 diperlukan untuk mengangkut penumpang berbayar (taksi, dll.) atau jasa sopir pengganti (代行運転) mobil biasa.'),
  T('タクシーを回送するだけなら、第一種普通免許で運転できる。', 'Just moving an empty taxi (not in service) can be done with a Class 1 ordinary license.', 'Sekadar memindahkan taksi kosong (回送) boleh dengan SIM 第一種普通.'),
  T('第一種免許は、けん引免許を含めて全部で10種類ある。', 'There are 10 types of Class 1 license, including the towing license.', 'SIM 第一種 ada 10 jenis, termasuk SIM けん引 (menarik kendaraan).'),
  T('普通免許があれば、普通自動車のほか小型特殊自動車と原付も運転できる。', 'An ordinary license also lets you drive small special vehicles and mopeds.', 'Pemilik SIM 普通 juga boleh mengendarai 小型特殊 dan 原付.'),
  T('免許を持っていても免許証を携帯していなければ違反だが、無免許運転にはならない。', 'Riding without carrying your license card is a violation, but it is not unlicensed driving.', 'Tidak membawa kartu SIM = pelanggaran, tapi BUKAN 無免許 (mengemudi tanpa SIM).'),
  T('乗車定員11人以上の車を運転するには、中型免許か大型免許が必要。', 'To drive a vehicle seating 11 or more, you need a medium or large license.', 'Kendaraan dengan kapasitas ≥11 orang wajib SIM 中型 atau 大型.'),
 ],
 figs=[('license', None)],
 notes=[
  (T('免許の区分', 'License categories', 'Kategori SIM'), [
    T('第一種免許：自動車や原付を運転するための免許', 'Class 1: to drive motor vehicles and mopeds', '第一種: untuk mengendarai mobil/motor dan 原付'),
    T('第二種免許：タクシーやバスなどで旅客を運ぶための免許', 'Class 2: to carry passengers in taxis, buses, etc.', '第二種: untuk mengangkut penumpang dengan taksi, bus, dll.'),
    T('仮免許：練習や試験のために大型・中型・準中型・普通自動車を運転するための免許', 'Provisional: to drive large, medium, semi-medium or ordinary vehicles for practice or tests', '仮免許: untuk latihan/ujian mengendarai mobil 大型, 中型, 準中型, 普通'),
    T('けん引免許：大型・中型・準中型・普通・大型特殊自動車で、車両総重量750kgを超える車をけん引するときに必要', 'Towing: needed when a large/medium/semi-medium/ordinary/large special vehicle tows a vehicle over 750 kg gross weight', 'けん引: perlu jika 大型/中型/準中型/普通/大型特殊 menarik kendaraan dengan berat total >750 kg'),
  ]),
 ],
 quiz=[
  (T('運転免許は、第一種免許・第二種免許・原付免許の3つに分かれている。', 'Licenses are divided into Class 1, Class 2 and moped licenses.', 'SIM dibagi 3: 第一種, 第二種, dan SIM 原付.'), False,
   T('3つの区分は第一種・第二種・仮免許。', 'The three categories are Class 1, Class 2 and provisional.', '3 kategorinya: 第一種, 第二種, 仮免許.')),
  (T('原付免許があれば、小型特殊自動車も運転できる。', 'With a moped license you may also drive small special vehicles.', 'Dengan SIM 原付 boleh juga mengendarai 小型特殊.'), False,
   T('原付免許で運転できるのは原付だけ。', 'A moped license covers mopeds only.', 'SIM 原付 hanya untuk 原付.')),
  (T('普通二輪免許があれば、50cc以下のミニカーを運転できる。', 'With an ordinary motorcycle license you may drive a mini-car of 50 cc or less.', 'Dengan SIM 普通二輪 boleh mengendarai ミニカー ≤50 cc.'), False,
   T('ミニカーは普通自動車なので普通免許が必要。', 'A mini-car is an ordinary motor vehicle, so an ordinary license is required.', 'ミニカー termasuk 普通自動車, jadi perlu SIM 普通.')),
  (T('普通二輪免許があれば、普通自動二輪車・小型特殊自動車・原付を運転できる。', 'With an ordinary motorcycle license you may ride ordinary motorcycles, small special vehicles and mopeds.', 'Dengan SIM 普通二輪 boleh mengendarai 普通自動二輪, 小型特殊, dan 原付.'), True,
   T('表のとおり。', 'See the table.', 'Lihat tabel.')),
 ]),

# ---------------------------------------------------------------- 4
dict(
 title=T('原付の点検', 'Inspecting your moped', 'Pemeriksaan 原付'),
 tag=T('交通ルール｜原付の点検', 'Traffic rules | Moped inspection', 'Aturan lalu lintas | Pemeriksaan 原付'),
 points=[
  T('点検は、車の周りを回ったり、またがったり、エンジンをかけたりして行う。', 'Inspect by walking around the moped, sitting on it and starting the engine.', 'Periksa dengan mengelilingi kendaraan, menaikinya, dan menyalakan mesin.'),
  T('チェーンは中央を指で押して、ゆるみ（あそび）が適当か調べる。', 'Push the middle of the chain with a finger to check that the slack is right.', 'Tekan bagian tengah rantai dengan jari untuk cek kelonggarannya pas.'),
  T('ハンドルは、重くないか、ガタがないか、ワイヤーが引っかかっていないかを見る。', 'Check that the handlebar is not heavy, has no play, and the cables do not catch.', 'Stang: tidak berat, tidak goyang, kabel tidak tersangkut.'),
  T('バックミラーは、停止した状態で実際にまたがり、後方がよく見えるように合わせる。', 'Adjust mirrors while stopped and actually sitting on the moped so you can see behind well.', 'Atur spion saat berhenti sambil duduk di motor, sampai belakang terlihat jelas.'),
  T('マフラーは、しっかり取り付けられているか、壊れていないかを見る。', 'Check the muffler is firmly attached and not damaged.', 'Knalpot: terpasang kuat dan tidak rusak.'),
  T('エンジンオイルが足りないと、焼きつきを起こしてエンジンが壊れる。', 'Too little engine oil causes seizure and breaks the engine.', 'Oli mesin kurang → mesin macet (焼きつき) dan rusak.'),
  T('方向指示器などのライトは、実際につけて、球切れがないか、正しく点滅するかを調べる。', 'Actually switch on turn signals and other lights to check for blown bulbs and correct blinking.', 'Lampu sein dan lampu lain: nyalakan langsung, cek tidak putus dan berkedip dengan benar.'),
 ],
 figs=[('c04-parts', T('①ブレーキレバー ②ハンドル ③バックミラー ④ライト類 ⑤バッテリー ⑥エンジン ⑦マフラー ⑧チェーン ⑨ブレーキペダル ⑩タイヤ ⑪車輪',
                        '(1) Brake lever (2) Handlebar (3) Mirror (4) Lights (5) Battery (6) Engine (7) Muffler (8) Chain (9) Brake pedal (10) Tire (11) Wheel',
                        '(1) Tuas rem (2) Stang (3) Spion (4) Lampu-lampu (5) Aki (6) Mesin (7) Knalpot (8) Rantai (9) Pedal rem (10) Ban (11) Roda')),
       ('c04-chain', T('チェーンのゆるみは20〜30mmが目安', 'Chain slack should be about 20–30 mm', 'Kelonggaran rantai sekitar 20–30 mm'))],
 notes=[
  (T('点検のチェックリスト', 'Inspection checklist', 'Daftar cek pemeriksaan'), [
    T('ブレーキレバー・ペダルのあそびと効き具合は適当か', 'Brake lever/pedal: correct play and braking response?', 'Tuas/pedal rem: jarak main dan daya pengereman pas?'),
    T('エンジンは確実にかかるか', 'Does the engine start reliably?', 'Mesin menyala dengan baik?'),
    T('油圧式ブレーキはリザーバータンクの液量が適当か', 'Hydraulic brakes: is the reservoir fluid level correct?', 'Rem hidrolik: jumlah minyak rem di tabung reservoir pas?'),
    T('バッテリー液・エンジンオイルの量は規定の範囲内か', 'Battery fluid and engine oil within the specified range?', 'Air aki dan oli mesin dalam batas yang ditentukan?'),
    T('タイヤに亀裂や異物がないか、溝の深さや空気圧は適当か', 'Tires: no cracks or foreign objects; tread depth and air pressure OK?', 'Ban: tidak retak, tidak ada benda tertancap; kedalaman alur dan tekanan angin pas?'),
    T('方向指示器・前照灯・尾灯などは確実に点灯するか', 'Do turn signals, headlight and tail light work?', 'Lampu sein, lampu depan, lampu belakang menyala?'),
    T('チェーン駆動の場合、チェーンのあそびは適当か', 'Chain drive: is the chain slack correct?', 'Penggerak rantai: kelonggaran rantai pas?'),
    T('車輪にガタやゆがみがないか', 'Wheels: no play or warping?', 'Roda: tidak goyang atau bengkok?'),
    T('ハンドルは重くないか、ワイヤーは引っかかっていないか、ガタはないか', 'Handlebar: not heavy, cables not catching, no play?', 'Stang: tidak berat, kabel tidak tersangkut, tidak goyang?'),
    T('バックミラーはよく調整されているか', 'Mirrors properly adjusted?', 'Spion sudah diatur dengan baik?'),
    T('マフラーは確実に取り付けられ、壊れていないか', 'Muffler firmly attached and undamaged?', 'Knalpot terpasang kuat dan tidak rusak?'),
  ]),
 ],
 quiz=[
  (T('ブレーキペダルを踏んだときスポンジのように柔らかく感じたら、ブレーキ液の不足や配管への空気の混入が考えられる。', 'If the brake pedal feels soft like a sponge, the brake fluid may be low or air may be in the brake line.', 'Jika pedal rem terasa empuk seperti spons, kemungkinan minyak rem kurang atau ada udara masuk ke saluran rem.'), True,
   T('そのような原因が考えられるので、すぐに修理する。', 'Those are the likely causes, so have it repaired immediately.', 'Itu penyebab yang mungkin, jadi segera perbaiki.')),
  (T('二輪車のチェーンは、あそびがないようにピンと張って調整する。', 'Adjust a motorcycle chain tight so it has no slack at all.', 'Rantai motor diatur kencang sampai tidak ada kelonggaran.'), False,
   T('チェーンは20〜30mm程度のあそびが必要。', 'A chain needs about 20–30 mm of slack.', 'Rantai perlu kelonggaran sekitar 20–30 mm.')),
  (T('方向指示器が点滅しなかったが、手で合図すればよいのでそのまま運転した。', 'The turn signal did not blink, but you can use hand signals, so you rode as usual.', 'Lampu sein tidak berkedip, tapi bisa pakai isyarat tangan, jadi tetap berkendara.'), False,
   T('不良を見つけたら修理してから運転する。', 'Once you find a fault, repair it before riding.', 'Jika ada kerusakan, perbaiki dulu sebelum berkendara.')),
  (T('前照灯が切れていたが、昼間なのでそのまま運転した。', 'The headlight was out, but it was daytime so you rode as usual.', 'Lampu depan mati, tapi karena siang hari tetap berkendara.'), False,
   T('昼間でも修理してから運転する。原付は昼間も点灯したほうが目立って安全。', 'Repair it first even in daytime. Mopeds are safer with the light on in daytime too, because they are easier to see.', 'Siang pun harus diperbaiki dulu. 原付 lebih aman menyalakan lampu di siang hari karena lebih mudah terlihat.')),
 ]),

# ---------------------------------------------------------------- 5
dict(
 title=T('正しい乗車姿勢', 'Correct riding posture', 'Posisi berkendara yang benar'),
 tag=T('運転の準備①', 'Getting ready to ride (1)', 'Persiapan berkendara (1)'),
 points=[
  T('原付は、またがったとき両足のつま先が地面に届くものを選ぶ。', 'Choose a moped where both tiptoes reach the ground when you sit astride.', 'Pilih 原付 yang saat diduduki, ujung kedua kaki bisa menyentuh tanah.'),
  T('上体を前かがみにすると視線が近くなり危険。', 'Leaning your upper body forward brings your eyes too close — dangerous.', 'Badan membungkuk ke depan → pandangan jadi dekat → berbahaya.'),
  T('ステップに土踏まずを乗せ、足の裏が地面と水平になるようにする。', 'Put the arches of your feet on the footrests, soles level with the ground.', 'Taruh lengkung telapak kaki di footstep, telapak sejajar dengan tanah.'),
  T('手首を下げ、ハンドルを前に押すような気持ちでグリップを軽く握る。', 'Keep wrists low and hold the grips lightly, as if pushing the handlebar forward.', 'Turunkan pergelangan tangan, genggam handle ringan seolah mendorong stang ke depan.'),
  T('ステップに足を乗せたら、つま先を外に開かず、進む方向に平行にする。', 'On the footrests, do not splay your toes outward; keep them parallel to the direction of travel.', 'Di footstep, ujung kaki jangan membuka ke luar; arahkan sejajar arah jalan.'),
  T('背すじを伸ばし、視線は先のほうへ向ける。', 'Straighten your back and look far ahead.', 'Punggung tegak, pandangan jauh ke depan.'),
  T('正しい姿勢は疲れを減らし、安全運転につながる。', 'Correct posture reduces fatigue and leads to safe riding.', 'Posisi yang benar mengurangi lelah dan mendukung berkendara aman.'),
 ],
 figs=[('c05-posture', T('①視線は先のほうへ ②肩の力を抜き、ひじを軽く曲げる ③手首を下げてグリップを軽く握る ④ひざでシートの前を挟む ⑤操作しやすい位置に座る ⑥土踏まずをステップに乗せ、つま先は前へ',
                         '(1) Look far ahead (2) Relax shoulders, bend elbows slightly (3) Wrists low, grips held lightly (4) Knees hug the front of the seat (5) Sit where controls are easy to use (6) Arches on footrests, toes forward',
                         '(1) Pandangan jauh ke depan (2) Bahu rileks, siku sedikit ditekuk (3) Pergelangan turun, genggam ringan (4) Lutut menjepit bagian depan jok (5) Duduk di posisi yang mudah mengoperasikan (6) Lengkung kaki di footstep, ujung kaki ke depan')),
       ('c05-tiptoe', T('両足のつま先が届く車種を選ぶ', 'Choose a model where both tiptoes reach the ground', 'Pilih motor yang kedua ujung kaki bisa menapak')),
       ('c05-hunch', T('前かがみ（×）と正しい姿勢（○）', 'Hunched (×) vs correct posture (○)', 'Membungkuk (×) vs posisi benar (○)'))],
 notes=[
  (T('スポーツタイプに乗るときのポイント', 'Points for sport-type mopeds', 'Poin untuk 原付 tipe sport'), [
    T('ひざでタンクを挟み、前に向ける。', 'Grip the tank with your knees and point them forward.', 'Jepit tangki dengan lutut, arahkan lutut ke depan.'),
    T('右足は土踏まずをステップに乗せ、つま先をブレーキペダルの上に置く。', 'Right foot: arch on the footrest, toes over the brake pedal.', 'Kaki kanan: lengkung di footstep, ujung kaki di atas pedal rem.'),
    T('左足は土踏まずをステップに乗せ、つま先をチェンジペダルの上に置く。', 'Left foot: arch on the footrest, toes over the gear-change pedal.', 'Kaki kiri: lengkung di footstep, ujung kaki di atas pedal persneling.'),
  ]),
  (T('ブレーキのかけ方', 'How to brake', 'Cara mengerem'), [
    T('車体をまっすぐに保ち、ハンドルを切らずに、エンジンブレーキを使いながら前後輪のブレーキを同時にかける。', 'Keep the bike upright and the handlebar straight; use engine braking and apply front and rear brakes at the same time.', 'Badan motor tegak, stang lurus, pakai engine brake sambil mengerem roda depan dan belakang bersamaan.'),
    T('ハンドルを切りながらブレーキをかけると転びやすい。', 'Braking while turning the handlebar makes you fall easily.', 'Mengerem sambil membelokkan stang → mudah jatuh.'),
    T('エンジンブレーキは低いギアほど強く効く。', 'Engine braking is stronger in lower gears.', 'Engine brake makin kuat di gigi rendah.'),
    T('急ブレーキは車輪がロックして横滑りの原因になる。ブレーキは数回に分けてかけると、ブレーキ灯が点滅して後続車への合図になり、追突防止にもなる。', 'Sudden braking locks the wheels and causes skids. Braking in several steps makes the brake light flash, signalling following vehicles and preventing rear-end collisions.', 'Rem mendadak membuat roda terkunci dan tergelincir. Mengerem beberapa kali membuat lampu rem berkedip, jadi isyarat bagi kendaraan di belakang dan mencegah ditabrak dari belakang.'),
  ]),
 ],
 quiz=[
  (T('体力に自信があっても、いきなり大きい二輪車に乗るのは危険なので、体格に合ったものを選ぶ。', 'Even if you are confident in your strength, jumping straight onto a big motorcycle is dangerous, so choose one that fits your build.', 'Walau yakin dengan tenaga sendiri, langsung naik motor besar itu berbahaya; pilih yang sesuai postur.'), True,
   T('体格に合った車種を選ぶ。', 'Choose a model that fits your build.', 'Pilih model yang sesuai postur tubuh.')),
  (T('二輪車に乗るときは、ひざでタンクを挟まずに開いたほうが安定する。', 'On a motorcycle, keeping your knees open instead of gripping the tank is more stable.', 'Saat naik motor, lutut dibuka (tidak menjepit tangki) lebih stabil.'), False,
   T('ひざでタンクを挟むとバランスがとりやすい。', 'Gripping the tank with your knees makes balancing easier.', 'Menjepit tangki dengan lutut membuat keseimbangan lebih mudah.')),
  (T('原付は、ハンドルを強く握り、ひじを伸ばして突っ張った状態で運転する。', 'Ride a moped gripping the handlebar hard with elbows locked straight.', 'Naik 原付 dengan menggenggam stang kuat dan siku lurus kaku.'), False,
   T('グリップは軽く握り、ひじは軽く曲げる。', 'Hold the grips lightly and bend elbows slightly.', 'Genggam ringan dan siku sedikit ditekuk.')),
  (T('風の抵抗を受けないように、少し前かがみの姿勢で運転するのがよい。', 'It is best to ride slightly hunched forward to reduce wind resistance.', 'Sebaiknya sedikit membungkuk ke depan supaya tidak melawan angin.'), False,
   T('前かがみは視線が近くなり危険。上体を起こして運転する。', 'Hunching brings your eyes too close; ride with your upper body upright.', 'Membungkuk membuat pandangan dekat dan berbahaya. Tegakkan badan.')),
 ]),

# ---------------------------------------------------------------- 6
dict(
 title=T('乗るときの服装', 'What to wear when riding', 'Pakaian saat berkendara'),
 tag=T('運転の準備②', 'Getting ready to ride (2)', 'Persiapan berkendara (2)'),
 points=[
  T('夏でも、肌が出ない服装で乗る。', 'Even in summer, wear clothes that cover your skin.', 'Musim panas pun, pakai baju yang menutup kulit.'),
  T('周りから見て目立つ服装を選ぶ。', 'Choose clothes that are easy for others to see.', 'Pilih pakaian yang mencolok/mudah dilihat orang lain.'),
  T('運転操作のじゃまにならない、動きやすい服装にする。', 'Wear clothes that let you move freely and do not interfere with controls.', 'Pakai pakaian yang leluasa dan tidak mengganggu pengoperasian.'),
  T('げたやハイヒールで運転してはいけない。', 'Do not ride in geta (wooden clogs) or high heels.', 'Dilarang berkendara memakai geta (sandal kayu) atau sepatu hak tinggi.'),
  T('PS(C)マークかJISマークの付いた乗車用ヘルメットをかぶる。', 'Wear a riding helmet with the PS(C) or JIS mark.', 'Pakai helm motor bertanda PS(C) atau JIS.'),
  T('ヘルメットは前に下げすぎ（まぶか）たり、後ろに下げすぎ（あみだ）たりせず、あごひもを確実に締める。', 'Do not tilt the helmet too far forward (mabuka) or back (amida); fasten the chin strap securely.', 'Helm jangan terlalu turun ke depan (まぶか) atau ke belakang (あみだ); kencangkan tali dagu.'),
  T('ヘルメットは頭のサイズに合ったものを選ぶ。', 'Choose a helmet that fits your head size.', 'Pilih helm yang sesuai ukuran kepala.'),
 ],
 figs=[('c06-gear', T('①乗車用ヘルメット ②目立つ色の服 ③プロテクター ④グローブ ⑤長そで・長ズボン ⑥乗車用ブーツか運動靴（げた・ハイヒールは×）',
                      '(1) Riding helmet (2) Bright, visible clothing (3) Protectors (4) Gloves (5) Long sleeves and long pants (6) Riding boots or sneakers (no geta / high heels)',
                      '(1) Helm motor (2) Pakaian warna mencolok (3) Pelindung (protector) (4) Sarung tangan (5) Lengan dan celana panjang (6) Sepatu bot motor atau sepatu olahraga (geta/hak tinggi ×)')),
       ('c06-helmet', T('①正しいかぶり方 ②まぶか（×）③あみだ（×）④工事用安全帽（×）', '(1) Correct (2) Tilted forward (×) (3) Tilted back (×) (4) Construction hard hat (×)', '(1) Benar (2) Terlalu ke depan (×) (3) Terlalu ke belakang (×) (4) Helm proyek (×)'))],
 notes=[
  (T('ヘルメットの選び方とかぶり方', 'Choosing and wearing a helmet', 'Memilih dan memakai helm'), [
    T('PS(C)マークかJISマークの付いた安全なものを使う。', 'Use a safe helmet with the PS(C) or JIS mark.', 'Gunakan helm aman bertanda PS(C) atau JIS.'),
    T('頭のサイズに合い、目立つ色のものを選ぶ。', 'Choose one that fits your head and has a visible color.', 'Pilih yang pas di kepala dan berwarna mencolok.'),
    T('まぶか・あみだにならないようにかぶり、あごひもは必ず締める。', 'Wear it level (not tilted forward or back) and always fasten the chin strap.', 'Pakai lurus (tidak miring ke depan/belakang) dan selalu kencangkan tali dagu.'),
    T('工事用安全帽はヘルメットの代わりにならない。', 'A construction hard hat is not a substitute.', 'Helm proyek tidak bisa menggantikan helm motor.'),
  ]),
 ],
 quiz=[
  (T('原付に乗るときのヘルメットは、工事用安全帽でもよい。', 'A construction hard hat is fine as a helmet for riding a moped.', 'Helm proyek boleh dipakai sebagai helm saat naik 原付.'), False,
   T('工事用安全帽は乗車用ヘルメットではないので使えない。', 'A hard hat is not a riding helmet, so it cannot be used.', 'Helm proyek bukan helm motor, jadi tidak boleh.')),
  (T('グローブには、転んだときのけがを小さくし、汗で手がすべるのを防ぐ役割がある。', 'Gloves reduce injury in a fall and stop your hands slipping from sweat.', 'Sarung tangan mengurangi cedera saat jatuh dan mencegah tangan licin karena keringat.'), True,
   T('そのため運転時にはグローブをつける。', 'That is why you wear gloves when riding.', 'Karena itu pakai sarung tangan saat berkendara.')),
  (T('夏は暑いので、半そでや半ズボンなど涼しい服装で乗るのがよい。', 'Summer is hot, so it is best to ride in short sleeves and shorts.', 'Musim panas itu gerah, jadi sebaiknya naik motor dengan lengan pendek dan celana pendek.'), False,
   T('転倒に備えて、肌の出ない服装にする。', 'Cover your skin in case you fall.', 'Tutup kulit untuk berjaga-jaga jika jatuh.')),
  (T('上着のボタンやファスナーを留めないと、風にあおられて危険である。', 'If you leave your jacket buttons or zip open, it flaps in the wind — dangerous.', 'Kancing atau resleting jaket yang tidak ditutup akan berkibar tertiup angin dan berbahaya.'), True,
   T('ボタンやファスナーは確実に留める。', 'Fasten buttons and zips securely.', 'Tutup kancing dan resleting dengan benar.')),
 ]),

# ---------------------------------------------------------------- 7
dict(
 title=T('信号の種類と意味', 'Traffic signals and their meanings', 'Jenis lampu lalu lintas dan artinya'),
 tag=T('信号①', 'Signals (1)', 'Lampu lalu lintas (1)'),
 points=[
  T('青色の灯火：車や路面電車は直進・左折・右折ができる。ただし、二段階右折をする原付は右折できない。', 'Green light: vehicles and streetcars may go straight, turn left or right. But mopeds that must make a two-stage right turn may not turn right.', 'Lampu hijau: kendaraan dan trem boleh lurus, belok kiri, belok kanan. Tapi 原付 yang wajib belok kanan 2 tahap (二段階右折) tidak boleh langsung belok kanan.'),
  T('黄色の灯火：車は原則として停止位置から先へ進んではいけない。', 'Yellow light: in principle, vehicles must not go past the stop position.', 'Lampu kuning: pada prinsipnya kendaraan tidak boleh melewati posisi berhenti.'),
  T('赤色の灯火：車は停止位置を越えて進んではいけない。', 'Red light: vehicles must not go past the stop position.', 'Lampu merah: kendaraan tidak boleh melewati posisi berhenti.'),
  T('赤色の灯火と同時に青色の矢印が出ているとき、自動車は矢印の方向へ進める。', 'When a green arrow shows together with red, motor vehicles may go in the arrow direction.', 'Saat lampu merah menyala bersama panah hijau, 自動車 boleh jalan ke arah panah.'),
  T('黄色の矢印信号は路面電車だけのもの。車や歩行者は進めない。', 'A yellow arrow is for streetcars only. Vehicles and pedestrians may not go.', 'Panah kuning hanya untuk trem. Kendaraan dan pejalan kaki tidak boleh jalan.'),
  T('黄色の灯火の点滅：車はほかの交通に注意して進める。', 'Flashing yellow: vehicles may proceed while watching other traffic.', 'Kuning berkedip: kendaraan boleh jalan sambil memperhatikan lalu lintas lain.'),
  T('赤色の灯火の点滅：車は停止位置で一時停止し、安全を確かめてから進む。', 'Flashing red: vehicles must make a full stop at the stop position, check safety, then proceed.', 'Merah berkedip: kendaraan wajib berhenti sejenak (一時停止) di posisi berhenti, pastikan aman, lalu jalan.'),
 ],
 figs=[('c07-green', T('青色の灯火', 'Green light', 'Lampu hijau')), ('c07-yellow', T('黄色の灯火', 'Yellow light', 'Lampu kuning')),
       ('c07-red', T('赤色の灯火', 'Red light', 'Lampu merah')), ('c07-green-arrow', T('青色の矢印', 'Green arrow', 'Panah hijau')),
       ('c07-yellow-arrow', T('黄色の矢印（路面電車のみ）', 'Yellow arrow (streetcars only)', 'Panah kuning (hanya trem)')),
       ('c07-flash-yellow', T('黄色の点滅', 'Flashing yellow', 'Kuning berkedip')), ('c07-flash-red', T('赤色の点滅', 'Flashing red', 'Merah berkedip'))],
 notes=[
  (T('覚えておきたい「ただし」', 'Exceptions to remember', 'Pengecualian yang harus diingat'), [
    T('青色の灯火：軽車両と二段階右折の原付は右折できない。', 'Green: light vehicles and two-stage-turn mopeds may not turn right.', 'Hijau: 軽車両 dan 原付 二段階 tidak boleh belok kanan.'),
    T('黄色の灯火：停止位置に近づいていて安全に止まれない場合は、そのまま進める。', 'Yellow: if you are too close to the stop position to stop safely, you may continue.', 'Kuning: jika sudah terlalu dekat posisi berhenti dan tidak bisa berhenti dengan aman, boleh terus jalan.'),
    T('赤色の灯火：すでに右左折している車は、そのまま進める。', 'Red: vehicles already turning left or right may continue.', 'Merah: kendaraan yang sudah sedang belok kiri/kanan boleh meneruskan.'),
    T('青色の矢印：右向きの矢印では転回もできる（転回禁止の場所を除く）。ただし二段階右折の原付と軽車両は進めない。', 'Green arrow: a right arrow also allows U-turns (except where prohibited). But two-stage-turn mopeds and light vehicles may not go.', 'Panah hijau: panah kanan juga boleh putar balik (kecuali dilarang). Tapi 原付 二段階 dan 軽車両 tidak boleh jalan.'),
  ]),
 ],
 quiz=[
  (T('青色の灯火は「進め」という命令ではなく、安全なら「進んでもよい」という意味である。', 'A green light is not an order to "go"; it means "you may go" if it is safe.', 'Lampu hijau bukan perintah "jalan!", tapi berarti "boleh jalan" jika aman.'), True,
   T('前方が渋滞しているときなどは、青でも進んではいけない。', 'If traffic ahead is jammed, for example, you must not go even on green.', 'Misalnya jika depan macet, walau hijau tidak boleh maju.')),
  (T('原付の右折方法が二段階の交差点で青色の右向き矢印が出たとき、原付は右折できる。', 'At an intersection where mopeds must use a two-stage right turn, a moped may turn right on a green right arrow.', 'Di persimpangan dengan aturan belok kanan 2 tahap untuk 原付, 原付 boleh belok kanan saat panah hijau kanan menyala.'), False,
   T('自動車は右折できるが、二段階右折の原付は右折できない。', 'Motor vehicles may turn right, but two-stage-turn mopeds may not.', '自動車 boleh, tapi 原付 二段階 tidak boleh belok kanan.')),
  (T('左向きの黄色の矢印信号に対面した原付は、矢印の方向へ進んでよい。', 'A moped facing a yellow left arrow may go in the arrow direction.', '原付 yang menghadap panah kuning ke kiri boleh jalan ke arah panah.'), False,
   T('黄色の矢印は路面電車用の信号。', 'A yellow arrow is a signal for streetcars.', 'Panah kuning khusus trem.')),
  (T('黄色の灯火が点滅しているとき、車は必ず徐行しなければならない。', 'When a yellow light flashes, vehicles must always slow to a crawl (徐行).', 'Saat kuning berkedip, kendaraan wajib selalu 徐行 (jalan sangat pelan).'), False,
   T('ほかの交通に注意して進めばよく、徐行の義務はない。', 'You just proceed carefully watching other traffic; there is no duty to crawl.', 'Cukup jalan sambil memperhatikan lalu lintas lain; tidak wajib 徐行.')),
 ]),

# ---------------------------------------------------------------- 8
dict(
 title=T('警察官などの手信号の意味', 'Hand signals by police officers', 'Arti isyarat tangan polisi'),
 tag=T('信号②', 'Signals (2)', 'Lampu lalu lintas (2)'),
 points=[
  T('腕を横に水平に上げているとき：身体の正面に平行する交通は青信号と同じ。', 'Arms raised horizontally: traffic moving parallel to the officer\'s body front = green.', 'Lengan direntangkan horizontal: lalu lintas yang sejajar dengan badan depan polisi = hijau.'),
  T('腕を垂直に上げているとき：身体の正面に平行する交通は黄信号と同じ。', 'Arm raised vertically: parallel traffic = yellow.', 'Lengan diangkat vertikal: lalu lintas sejajar = kuning.'),
  T('腕を水平に上げていても垂直に上げていても、身体の正面に対面する交通（正面・背面）は赤信号と同じ。', 'Arms horizontal or vertical: traffic facing the officer\'s front or back = red.', 'Lengan horizontal atau vertikal: lalu lintas yang berhadapan dengan depan/belakang polisi = merah.'),
  T('灯火を横に振っているとき：身体の正面に平行する交通は青信号と同じ。', 'Light swung sideways: parallel traffic = green.', 'Lampu diayun ke samping: lalu lintas sejajar = hijau.'),
  T('灯火を頭上に上げているとき：身体の正面に平行する交通は黄信号と同じ。', 'Light raised overhead: parallel traffic = yellow.', 'Lampu diangkat di atas kepala: lalu lintas sejajar = kuning.'),
  T('灯火を横に振っていても頭上に上げていても、対面する交通は赤信号と同じ。', 'Light swung or raised: facing traffic = red.', 'Lampu diayun atau diangkat: lalu lintas yang berhadapan = merah.'),
  T('警察官の手信号が信号機と違うときは、警察官の手信号に従う。', 'If an officer\'s signal differs from the traffic light, follow the officer.', 'Jika isyarat polisi berbeda dengan lampu lalu lintas, ikuti polisi.'),
 ],
 figs=[('c08-arms-h', T('腕を横に水平：平行＝青、対面＝赤', 'Arms horizontal: parallel = green, facing = red', 'Lengan horizontal: sejajar = hijau, berhadapan = merah')),
       ('c08-arms-v', T('腕を垂直：平行＝黄、対面＝赤', 'Arm vertical: parallel = yellow, facing = red', 'Lengan vertikal: sejajar = kuning, berhadapan = merah')),
       ('c08-light-swing', T('灯火を横に振る：平行＝青、対面＝赤', 'Light swung: parallel = green, facing = red', 'Lampu diayun: sejajar = hijau, berhadapan = merah')),
       ('c08-light-up', T('灯火を頭上に：平行＝黄、対面＝赤', 'Light overhead: parallel = yellow, facing = red', 'Lampu di atas kepala: sejajar = kuning, berhadapan = merah')),
       ('c08-leftturn', T('「左折可」の標示板があれば、信号が赤や黄でも周りに注意して左折できる', 'With a "left turn permitted" board, you may turn left carefully even on red or yellow', 'Jika ada papan "左折可", boleh belok kiri dengan hati-hati walau lampu merah/kuning'))],
 notes=[
  (T('覚え方のコツ', 'Memory trick', 'Trik menghafal'), [
    T('警察官の「正面・背面」に向かう車は、いつでも赤。', 'Vehicles facing the officer\'s front or back: always red.', 'Kendaraan yang menghadap depan/belakang polisi: selalu merah.'),
    T('「横」（水平・横に振る）＝青、「上」（垂直・頭上）＝黄。', '"Sideways" (horizontal, swinging) = green; "up" (vertical, overhead) = yellow.', '"Samping" (horizontal, diayun) = hijau; "atas" (vertikal, di atas kepala) = kuning.'),
    T('「警察官」には交通巡視員も含まれる。', '"Police officer" here also includes traffic wardens (交通巡視員).', '"Polisi" di sini termasuk petugas patroli lalu lintas (交通巡視員).'),
  ]),
 ],
 quiz=[
  (T('交差点で警察官が腕を垂直に上げているとき、警察官の正面または背面に対面する交通は、黄色の灯火と同じ意味である。', 'When an officer at an intersection raises an arm vertically, traffic facing the officer\'s front or back = yellow.', 'Saat polisi di persimpangan mengangkat lengan vertikal, lalu lintas yang menghadap depan/belakang polisi = kuning.'), False,
   T('対面する交通は赤色の灯火と同じ。', 'Facing traffic = red.', 'Lalu lintas yang berhadapan = merah.')),
  (T('前方の信号が赤や黄でも、「左折可」の標示板があれば、周りの交通に注意しながら左折できる。', 'Even if the signal ahead is red or yellow, with a "left turn permitted" board you may turn left watching other traffic.', 'Walau lampu depan merah/kuning, jika ada papan "左折可", boleh belok kiri sambil memperhatikan lalu lintas sekitar.'), True,
   T('歩行者など周りの交通に注意して左折する。', 'Turn left while watching pedestrians and other traffic.', 'Belok kiri sambil waspada terhadap pejalan kaki dan lalu lintas lain.')),
  (T('警察官の手信号と信号機の信号が違うときは、信号機の信号が優先する。', 'If an officer\'s hand signal differs from the traffic light, the traffic light takes priority.', 'Jika isyarat polisi berbeda dengan lampu lalu lintas, lampu lalu lintas yang diutamakan.'), False,
   T('警察官などの手信号が優先する。', 'The officer\'s signal takes priority.', 'Isyarat polisi yang diutamakan.')),
  (T('交差点以外で横断歩道も自転車横断帯も踏切もない場所で警察官が「止まれ」の指示をしたとき、停止位置は警察官の1メートル手前である。', 'Outside an intersection, where there is no crosswalk, bicycle crossing or railroad crossing, if an officer signals "stop", the stop position is 1 m before the officer.', 'Di luar persimpangan, tanpa zebra cross, jalur sepeda, atau perlintasan kereta, jika polisi memberi isyarat "berhenti", posisi berhenti = 1 meter sebelum polisi.'), True,
   T('警察官の1メートル手前で止まる。', 'Stop 1 m before the officer.', 'Berhenti 1 m sebelum polisi.')),
 ]),

# ---------------------------------------------------------------- 9
dict(
 title=T('標識・標示の種類', 'Types of signs and road markings', 'Jenis rambu dan marka jalan'),
 tag=T('標識・標示①', 'Signs & markings (1)', 'Rambu & marka (1)'),
 points=[
  T('標識とは、交通規制などを示す標示板のこと。本標識と補助標識がある。', 'Signs (標識) are boards showing traffic regulations etc. There are main signs and supplementary signs.', '標識 (rambu) = papan yang menunjukkan aturan lalu lintas. Ada 本標識 (rambu utama) dan 補助標識 (rambu tambahan).'),
  T('本標識は、規制標識・指示標識・警戒標識・案内標識の4種類。', 'Main signs come in 4 types: regulatory, instruction, warning and guide.', '本標識 ada 4: 規制 (larangan/kewajiban), 指示 (petunjuk), 警戒 (peringatan), 案内 (informasi arah).'),
  T('規制標識：特定の通行方法を禁止したり、特定の方法で通行するよう指定したりする。', 'Regulatory signs prohibit certain ways of travel or require a specific way.', '規制標識: melarang cara lewat tertentu atau mewajibkan cara lewat tertentu.'),
  T('指示標識：特定の通行方法ができることや、道路交通法で決められた場所などを示す。', 'Instruction signs show that a certain way of travel is allowed, or places defined by law.', '指示標識: menunjukkan cara lewat yang diperbolehkan atau tempat yang ditetapkan undang-undang.'),
  T('警戒標識：道路上の危険や注意すべき状況を、前もって知らせる。', 'Warning signs tell road users in advance about dangers or situations needing care.', '警戒標識: memberi tahu lebih awal tentang bahaya atau kondisi yang perlu diwaspadai.'),
  T('案内標識：地点の名前・方面・距離などを示して、通行を便利にする。', 'Guide signs show place names, directions and distances to make travel convenient.', '案内標識: menunjukkan nama tempat, arah, dan jarak agar perjalanan mudah.'),
  T('標示とは、ペイントや道路びょうなどで路面に示した線・記号・文字。規制標示と指示標示の2種類。', 'Road markings (標示) are lines, symbols and letters on the road surface made with paint or road studs. Two types: regulatory and instruction.', '標示 (marka) = garis, simbol, dan huruf di permukaan jalan (cat atau paku jalan). Ada 2: 規制標示 dan 指示標示.'),
 ],
 figs=[('signs9', None)],
 notes=[],
 quiz=[
  (T('標識や標示は、交通の安全と円滑のために、通行方法や注意することなどを知らせるものである。', 'Signs and markings tell people how to travel and what to watch out for, for safe and smooth traffic.', 'Rambu dan marka memberi tahu cara lewat dan hal yang perlu diwaspadai demi lalu lintas aman dan lancar.'), True,
   T('問題文のとおり。', 'Correct as stated.', 'Benar seperti pernyataan.')),
  (T('規制標識とは、特定の通行方法ができることや、道路交通法で決められた場所などを示すものである。', 'Regulatory signs show that a certain way of travel is allowed, or places defined by law.', '規制標識 menunjukkan cara lewat yang diperbolehkan atau tempat yang ditetapkan undang-undang.'), False,
   T('これは指示標識の説明。', 'That describes instruction signs.', 'Itu penjelasan 指示標識.')),
  (T('補助標識は本標識に取り付けられ、規制の理由や、規制が適用される時間・曜日などを示す。', 'Supplementary signs are attached to main signs and show the reason for a rule or the hours/days it applies.', '補助標識 dipasang di bawah rambu utama dan menunjukkan alasan aturan atau jam/hari berlakunya.'), True,
   T('本標識の意味を補足するもの。', 'They supplement the meaning of the main sign.', 'Fungsinya melengkapi arti rambu utama.')),
  (T('標示には、規制標示と指示標示の2種類がある。', 'There are two types of road marking: regulatory and instruction.', 'Marka ada 2 jenis: 規制標示 dan 指示標示.'), True,
   T('問題文のとおり。', 'Correct as stated.', 'Benar seperti pernyataan.')),
 ]),

# ---------------------------------------------------------------- 10
dict(
 title=T('まちがえやすい標識・標示', 'Signs and markings that are easy to confuse', 'Rambu dan marka yang sering tertukar'),
 tag=T('標識・標示②', 'Signs & markings (2)', 'Rambu & marka (2)'),
 points=[
  T('「追越しのための右側部分はみ出し通行禁止」の標識：車は追い越しのために道路の右側にはみ出してはいけない。', '"No crossing to the right side for overtaking" sign: vehicles must not move into the right side of the road to overtake.', 'Rambu "追越しのための右側部分はみ出し通行禁止": dilarang keluar ke sisi kanan jalan untuk menyalip.'),
  T('黄色の「転回禁止」の標示：車は転回（Uターン）してはいけない。', 'Yellow "No U-turn" marking: vehicles must not make a U-turn.', 'Marka kuning "転回禁止": dilarang putar balik (U-turn).'),
 ],
 figs=[('pairs', None)],
 notes=[],
 extra_note=T('標識・標示はすべて出題される可能性がある。目安として、標識では規制標識と指示標識、標示では規制標示がよく出る。',
              'Any sign or marking can appear on the test. Regulatory and instruction signs, and regulatory markings, come up most often.',
              'Semua rambu dan marka bisa keluar di ujian. Yang paling sering: rambu 規制 dan 指示, serta marka 規制.'),
 quiz_figs=['s-shariyo-tomare', 's-chuteisha-kinshi-820', 's-anzen-chitai', 'm-tenkai-owari'],
 quiz=[
  (T('図1の標識がある道路は、自動車と原付は通行できないが、自転車は通行できる。', 'On a road with sign 1, motor vehicles and mopeds may not pass, but bicycles may.', 'Di jalan dengan rambu gambar 1, 自動車 dan 原付 tidak boleh lewat, tapi sepeda boleh.'), False,
   T('「車両通行止め」。自転車などの軽車両も車両に含まれるので通行できない。', '"No vehicles". Light vehicles such as bicycles are vehicles too, so they may not pass.', '"車両通行止め". Sepeda (軽車両) juga termasuk kendaraan, jadi tidak boleh lewat.')),
  (T('図2の標識は、午前8時から午後8時までの間、車が駐停車できないことを示している。', 'Sign 2 means vehicles may not stop or park from 8 a.m. to 8 p.m.', 'Rambu gambar 2 berarti kendaraan dilarang berhenti dan parkir dari jam 8 pagi sampai 8 malam.'), True,
   T('「駐停車禁止」。8-20は午前8時〜午後8時。', '"No stopping or parking". 8-20 = 8 a.m.–8 p.m.', '"駐停車禁止". 8-20 = jam 08.00–20.00.')),
  (T('図3の標識は「安全地帯」を表している。', 'Sign 3 means "safety zone".', 'Rambu gambar 3 berarti "安全地帯" (zona aman).'), True,
   T('問題文のとおり。', 'Correct as stated.', 'Benar seperti pernyataan.')),
  (T('図4の標示は「転回禁止区間の終わり」を表している。', 'Marking 4 means "end of no-U-turn zone".', 'Marka gambar 4 berarti "akhir zona dilarang putar balik".'), True,
   T('問題文のとおり。', 'Correct as stated.', 'Benar seperti pernyataan.')),
 ]),
]

# ---- tabel & grid khusus ----
# Pohon klasifikasi kendaraan (bab 2)
TREE = [
 (T('車など', 'Vehicles etc.', '車など'), [
   (T('車', 'Vehicles (車)', '車 (kendaraan)'), [
     (T('自動車', 'Motor vehicles', '自動車'), T('大型・中型・準中型・普通自動車、大型特殊・小型特殊自動車、大型自動二輪・普通自動二輪車', 'Large, medium, semi-medium and ordinary cars; large and small special vehicles; large and ordinary motorcycles', 'Mobil 大型, 中型, 準中型, 普通; 大型特殊, 小型特殊; motor 大型二輪, 普通二輪')),
     (T('原動機付自転車', 'Mopeds', '原動機付自転車 (原付)'), T('二輪のもの・三輪のもの', 'Two-wheeled and three-wheeled', 'Roda dua dan roda tiga')),
     (T('軽車両', 'Light vehicles', '軽車両'), T('自転車・荷車など', 'Bicycles, carts, etc.', 'Sepeda, gerobak, dll.')),
   ]),
   (T('路面電車', 'Streetcars', '路面電車 (trem)'), None),
 ]),
]

# Tabel SIM (bab 3): kolom kendaraan, baris SIM
LIC_COLS = [T('大型', 'Large', '大型'), T('中型', 'Medium', '中型'), T('準中型', 'Semi-med.', '準中型'), T('普通', 'Ordinary', '普通'),
            T('大型特殊', 'Large special', '大型特殊'), T('大型二輪', 'Large m/c', '大型二輪'), T('普通二輪', 'Ordinary m/c', '普通二輪'),
            T('小型特殊', 'Small special', '小型特殊'), T('原付', 'Moped', '原付')]
LIC_ROWS = [
 (T('大型免許', 'Large', 'SIM 大型'), '111100011'),
 (T('中型免許', 'Medium', 'SIM 中型'), '011100011'),
 (T('準中型免許', 'Semi-medium', 'SIM 準中型'), '001100011'),
 (T('普通免許', 'Ordinary', 'SIM 普通'), '000100011'),
 (T('大型特殊免許', 'Large special', 'SIM 大型特殊'), '000010011'),
 (T('大型二輪免許', 'Large motorcycle', 'SIM 大型二輪'), '000001111'),
 (T('普通二輪免許', 'Ordinary motorcycle', 'SIM 普通二輪'), '000000111'),
 (T('小型特殊免許', 'Small special', 'SIM 小型特殊'), '000000010'),
 (T('原付免許', 'Moped', 'SIM 原付'), '000000001'),
]
LIC_NOTE = T('けん引免許：大型・中型・準中型・普通・大型特殊自動車で、車両総重量750kgを超える車をけん引するときに必要。', 'Towing license: needed to tow a vehicle over 750 kg gross weight with a large, medium, semi-medium, ordinary or large special vehicle.', 'SIM けん引: perlu untuk menarik kendaraan berat total >750 kg dengan 大型/中型/準中型/普通/大型特殊.')

# Grid rambu bab 9: (kategori, penjelasan, [(svg, nama)])
SIGNS9 = [
 (T('規制標識', 'Regulatory signs', '規制標識 (rambu larangan/kewajiban)'), T('特定の通行方法を禁止・指定する', 'Prohibit or require certain ways of travel', 'Melarang atau mewajibkan cara lewat tertentu'),
  [('s-shariyo-tomare', T('車両通行止め', 'No vehicles', 'Kendaraan dilarang lewat')), ('s-hokousha-senyo', T('歩行者専用', 'Pedestrians only', 'Khusus pejalan kaki'))]),
 (T('指示標識', 'Instruction signs', '指示標識 (rambu petunjuk)'), T('通行できること・決められた場所を示す', 'Show what is allowed or designated places', 'Menunjukkan yang diperbolehkan atau tempat yang ditetapkan'),
  [('s-yusen-doro', T('優先道路', 'Priority road', 'Jalan prioritas')), ('s-odan-hodo', T('横断歩道', 'Pedestrian crossing', 'Zebra cross'))]),
 (T('警戒標識', 'Warning signs', '警戒標識 (rambu peringatan)'), T('危険や注意すべき状況を前もって知らせる', 'Warn in advance of dangers', 'Memperingatkan bahaya lebih awal'),
  [('s-fumikiri', T('踏切あり', 'Railroad crossing ahead', 'Ada perlintasan kereta')), ('s-koji', T('道路工事中', 'Road works', 'Ada perbaikan jalan'))]),
 (T('案内標識', 'Guide signs', '案内標識 (rambu informasi)'), T('地名・方面・距離などを示す', 'Show place names, directions, distances', 'Menunjukkan nama tempat, arah, jarak'),
  [('s-hoko-kyori', T('方面と距離', 'Direction and distance', 'Arah dan jarak')), ('s-taihijo', T('待避所', 'Passing place', 'Tempat menepi'))]),
 (T('補助標識', 'Supplementary signs', '補助標識 (rambu tambahan)'), T('本標識の下に付き、理由・時間・曜日・車の種類などを補足する', 'Attached under a main sign; add reason, hours, days, vehicle types, etc.', 'Dipasang di bawah rambu utama; menambah info alasan, jam, hari, jenis kendaraan, dll.'),
  [('s-hojo-start', T('始まり', 'Start of zone', 'Awal zona')), ('s-hojo-end', T('終わり', 'End of zone', 'Akhir zona'))]),
 (T('規制標示', 'Regulatory markings', '規制標示 (marka larangan)'), T('特定の通行方法を禁止・指定する', 'Prohibit or require certain ways of travel', 'Melarang atau mewajibkan cara lewat tertentu'),
  [('m-tachiiri', T('立入り禁止部分', 'No-entry area', 'Area dilarang masuk')), ('m-chuteisha-curb', T('駐停車禁止', 'No stopping or parking', 'Dilarang berhenti dan parkir'))]),
 (T('指示標示', 'Instruction markings', '指示標示 (marka petunjuk)'), T('通行できること・決められた場所を示す', 'Show what is allowed or designated places', 'Menunjukkan yang diperbolehkan atau tempat yang ditetapkan'),
  [('m-anzen-chitai', T('安全地帯', 'Safety zone', 'Zona aman')), ('m-zenpo-yusen', T('前方優先道路', 'Priority road ahead', 'Jalan prioritas di depan'))]),
]

# Bab 10: sign utama + pasangan yang sering tertukar
SIGNS10_MAIN = [('s-oikoshi-migi', T('図1 追越しのための右側部分はみ出し通行禁止', 'Fig. 1 No crossing to the right side for overtaking', 'Gambar 1 Dilarang keluar ke kanan untuk menyalip')),
                ('m-tenkai-kinshi', T('図2 転回禁止（黄色の標示）', 'Fig. 2 No U-turn (yellow marking)', 'Gambar 2 Dilarang putar balik (marka kuning)'))]
SINGLE10 = [
 ('s-takasa', T('「高さ制限」。数字は車だけの高さではなく、積み荷を含めた地上からの高さ。3.3mを超える車は通行できない（3.3mちょうどはOK）。', '"Height limit". The number is the height from the ground including cargo, not just the vehicle. Vehicles over 3.3 m may not pass (exactly 3.3 m is OK).', '"高さ制限" (batas tinggi). Angka = tinggi dari tanah termasuk muatan, bukan tinggi kendaraan saja. Lebih dari 3,3 m tidak boleh lewat (pas 3,3 m boleh).')),
 ('s-nirin-igai', T('「二輪の自動車以外の自動車通行止め」。通行できないのは普通自動車だけではない。大型・中型・準中型・大型特殊・小型特殊自動車なども通行禁止。', '"No motor vehicles except motorcycles". Not just ordinary cars — large, medium, semi-medium, large special and small special vehicles are also banned.', '"二輪の自動車以外の自動車通行止め". Bukan hanya mobil 普通; 大型, 中型, 準中型, 大型特殊, 小型特殊 juga dilarang.')),
 ('s-gakko', T('「学校・幼稚園・保育所等あり」の警戒標識。絵柄が似ている「横断歩道」の指示標識（青い五角形）とまちがえやすい。', '"School/kindergarten/nursery ahead" warning sign. Easy to confuse with the "pedestrian crossing" instruction sign (blue, with a pentagon shape) that has a similar picture.', 'Rambu peringatan "学校・幼稚園・保育所等あり". Mudah tertukar dengan rambu petunjuk "横断歩道" (biru, berbentuk segi lima) yang gambarnya mirip.')),
]
PAIRS10 = [
 ('s-tsuko-tomare', 's-shariyo-tomare', T('左は「通行止め」（歩行者・車・路面電車すべて通行できない）、右は「車両通行止め」（車両だけ通行できない）。✕は⊘より強い意味。', 'Left: "Road closed" (no pedestrians, vehicles or streetcars). Right: "No vehicles" (vehicles only). The ✕ is stronger than the slash.', 'Kiri: "通行止め" (pejalan kaki, kendaraan, trem — semua dilarang). Kanan: "車両通行止め" (hanya kendaraan dilarang). ✕ lebih kuat dari garis miring.')),
 ('s-ippo', 's-sasetsu-ka', T('左は「一方通行」（青地に白い矢印）、右は「左折可」の標示板（白地に青い矢印）。矢印は同じでも意味はまったく違う。', 'Left: "One way" (white arrow on blue). Right: "Left turn permitted" board (blue arrow on white). Same arrow, completely different meaning.', 'Kiri: "一方通行" (panah putih di dasar biru). Kanan: papan "左折可" (panah biru di dasar putih). Panahnya sama, tetapi artinya sangat berbeda.')),
 ('s-nidankai', 's-kokomawari', T('左は「原付の右折方法（二段階）」、右は「原付の右折方法（小回り）」。形は似ているが⊘は「禁止」なので、意味は逆になる。', 'Left: "Moped right turn: two-stage". Right: "Moped right turn: small turn". They look alike, but the slash means "prohibited", so the meanings are opposite.', 'Kiri: "原付の右折方法 (二段階)". Kanan: "原付の右折方法 (小回り)". Bentuknya mirip, tapi garis miring = "dilarang", jadi artinya berlawanan.')),
 ('m-chuteisha-curb', 'm-chusha-curb', T('左は「駐停車禁止」（黄色の実線）、右は「駐車禁止」（黄色の破線）。破線より実線のほうが強い意味。', 'Left: "No stopping or parking" (solid yellow). Right: "No parking" (dashed yellow). Solid is stronger than dashed.', 'Kiri: "駐停車禁止" (garis kuning utuh). Kanan: "駐車禁止" (garis kuning putus-putus). Garis utuh lebih kuat dari putus-putus.')),
 ('m-tachiiri', 'm-teishi-kinshi', T('左は「立入り禁止部分」（黄色）、右は「停止禁止部分」（白）。白より黄色のほうが強い意味。', 'Left: "No-entry area" (yellow). Right: "No-stopping area" (white). Yellow is stronger than white.', 'Kiri: "立入り禁止部分" (kuning). Kanan: "停止禁止部分" (putih). Kuning lebih kuat dari putih.')),
]
