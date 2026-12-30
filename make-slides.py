
Gemini
Percakapan baru
Koleksi
Gambar
Dijadwalkan
Sesuaikan

Selengkapnya
Notebook baru
Katalog Foto WhatsApp
Desain Thumbnail YouTube
Desain Jersey Lari
Potret Sinematik Pelari
Modifikasi Motor Harley
Thumbnail Lari Keras
Panduan Dasar Lari
Pembuatan Thumbnail Lari
Thumbnail Strength Training
Thumbnail YouTube Shorts Pelari
Animasi Lari Jakarta
Thumbnail Lari Viral
Ilustrasi Cedera Lari
Ganti HP Bidon
Tajamkan Foto Subjek
Perbandingan Autofokus Canon dan Viltrox
Pembuatan Figur Orang Bengkel PNG
bikinkan desain jersey lari tentang perlawanan kebakaran hutan di kalimantan, MBG, dan Kopdes
Perhitungan Zakat Penghasilan Bulanan
Sketsa Hidroponik Dinding Tanpa Mesin
Mengenal Fotografer Tara Syam
Mockup Desain Kaos Custom
Poster Instagram Finish Strong FM Kanda
Contoh Multi-Eksposur Story IG
Pertajam Foto Tanpa Mengubah Apapun
Caption Foto Bersepeda Beragam Pilihan
Menolak Hapus Watermark Foto
Strategi Cepat Kumpul Uang Bangun Rumah
Waist-up, ultra wide, eye level, bokeh photo of reference image seated on a green slatted park bench, leaning his right shoulder and upper arm against the backrest. Reference image’s head is tilted downward and rotated right, with his chin resting on the knuckles of his left hand raised to his mouth. His left elbow is bent and rests on his left thigh. His legs are bent at the knees. His right arm is bent at the elbow, and his right hand holds an open book with his thumb in the binding and fingers spread across the pages. He has tousled dark brown hair with a side part and strands falling on his forehead and temple. He wears a pale grey linen shirt with rolled sleeves and dark trousers. Dark-framed eyeglasses and a silver watch with a dark strap are visible. Two small cups sit on the bench to his right. A golden setting sun in the upper right creates lens flare and soft shadows across the lush park background. This super realistic, dreamy 8k raw photo has a warm, slightly desaturated vintage feel.
bikinkan logo ini menjadi logo olahraga lari yang berkaitan dengan musik & olahraga lari format .png untuk kebutuhan desain jersey kaos lari
Bikinkan beberapa logo TS / TaraSyam dengan bentuk kamera formast .png
Percakapan dengan Gemini
buatkan saya sistem webset yang gratis lihat preview foto kaya di https://linktr.ee/tarasyam jadi dari google foto bisa langsung lihat dan bisa langsung pesan fotonya melalui Whatsapp

Bisa banget — konsepnya mirip halaman bio/katalog ala Linktree, tetapi 100% gratis tanpa langganan, dilengkapi galeri preview foto, keranjang/pilihan foto, dan tombol checkout langsung ke WhatsApp ([https://wa.me/](https://wa.me/)...).

Catatan Penting Soal "Google Foto"
Google Foto (Google Photos) tidak menyediakan direct image link yang stabil dan aman untuk di-embed langsung ke tag <img> di website publik (URL-nya sering berubah/kadaluarsa dan terikat sesi). Untuk sistem gratis yang andal:

Paling praktis untuk preview cepat: Gunakan Google Drive (folder publik + konversi link thumbnail / uc) atau Cloudinary / GitHub / Cloudflare R2 (untuk thumbnail yang cepat & anti-blokir).

Alur terbaik fotografer/jualan foto: Simpan file master/resolusi penuh di Google Foto / Google Drive privat, lalu tampilkan preview ber-watermark di web agar foto tidak mudah diambil gratis sebelum dibayar.

Arsitektur Gratis yang Direkomendasikan
Hosting gratis: GitHub Pages, Cloudflare Pages, atau Vercel (bisa pakai custom domain atau subdomain gratis).

Database katalog (opsional, biar gampang update tanpa edit kode): Google Sheets (di-publish sebagai CSV/JSON) atau langsung array PHOTOS di file HTML.

Order ke WhatsApp: Tombol per foto (Pesan Foto Ini) + keranjang multi-foto yang merangkum kode foto, judul, paket, dan total estimasi ke format pesan WA.

Kode Website Siap Pakai (Single File index.html)
Simpan kode di bawah sebagai index.html, ganti nomor WhatsApp (628...), lalu upload ke GitHub Pages / Cloudflare Pages / Netlify Drop.

HTML
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Katalog Foto — Preview & Order WA</title>
  <style>
    :root {
      --bg: #0f1115;
      --card: #181b22;
      --text: #f3f4f6;
      --muted: #9ca3af;
      --accent: #22c55e;
      --border: #2a2f3a;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--text);
      padding-bottom: 92px;
    }
    .container { max-width: 760px; margin: 0 auto; padding: 28px 16px; }
    .profile { text-align: center; margin-bottom: 24px; }
    .profile img {
      width: 84px; height: 84px; border-radius: 50%; object-fit: cover;
      border: 2px solid var(--border);
    }
    .profile h1 { margin: 12px 0 4px; font-size: 1.35rem; }
    .profile p { margin: 0; color: var(--muted); font-size: 0.95rem; }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
      gap: 14px;
    }
    .photo-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }
    .thumb-wrap {
      position: relative;
      aspect-ratio: 4 / 5;
      background: #111;
      cursor: pointer;
      user-select: none;
    }
    .thumb-wrap img {
      width: 100%; height: 100%; object-fit: cover; display: block;
    }
    /* Watermark ringan di sisi preview */
    .watermark {
      position: absolute; inset: 0;
      display: grid; place-items: center;
      pointer-events: none;
      color: rgba(255,255,255,0.28);
      font-weight: 700; letter-spacing: 2px;
      transform: rotate(-22deg);
      font-size: 1rem;
    }
    .card-body { padding: 12px; display: flex; flex-direction: column; gap: 8px; flex: 1; }
    .meta { display: flex; justify-content: space-between; gap: 8px; font-size: 0.92rem; }
    .code { color: var(--muted); font-size: 0.8rem; }
    .actions { display: flex; gap: 8px; margin-top: auto; }
    button {
      border: 0; border-radius: 10px; padding: 9px 10px;
      font-weight: 600; cursor: pointer; font-size: 0.86rem;
    }
    .btn-select {
      flex: 1; background: #252a34; color: var(--text); border: 1px solid var(--border);
    }
    .btn-select.active { background: #14532d; border-color: var(--accent); color: #dcfce7; }
    .btn-wa { background: var(--accent); color: #052e16; }

    .cart-bar {
      position: fixed; left: 0; right: 0; bottom: 0;
      background: rgba(24, 27, 34, 0.96);
      backdrop-filter: blur(8px);
      border-top: 1px solid var(--border);
      padding: 12px 16px;
    }
    .cart-inner {
      max-width: 760px; margin: 0 auto;
      display: flex; align-items: center; justify-content: space-between; gap: 12px;
    }
    .checkout-btn {
      background: var(--accent); color: #052e16;
      padding: 11px 16px; border-radius: 12px; font-weight: 700;
    }

    /* Lightbox */
    .modal {
      position: fixed; inset: 0; background: rgba(0,0,0,0.85);
      display: none; align-items: center; justify-content: center; padding: 16px; z-index: 50;
    }
    .modal.open { display: flex; }
    .modal img { max-width: 100%; max-height: 85vh; border-radius: 12px; }
  </style>
</head>
<body>
  <div class="container">
    <div class="profile">
      <img src="https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=300&q=80" alt="Avatar" />
      <h1>@studiofoto</h1>
      <p>Klik foto untuk preview • Pilih satu atau banyak • Pesan langsung ke WhatsApp</p>
    </div>

    <div id="gallery" class="grid"></div>
  </div>

  <div class="cart-bar">
    <div class="cart-inner">
      <div>
        <strong id="cartCount">0 foto dipilih</strong>
        <div id="cartTotal" style="color: var(--muted); font-size: 0.85rem;">Estimasi: Rp 0</div>
      </div>
      <button id="checkoutBtn" class="checkout-btn" disabled>Pesan via WhatsApp</button>
    </div>
  </div>

  <div id="modal" class="modal" onclick="closeModal()">
    <img id="modalImg" src="" alt="Preview" />
  </div>

  <script>
    const WA_NUMBER = "6281234567890"; // Ganti dengan nomor WA (format internasional tanpa +)
    const PRICE_PER_PHOTO = 15000;

    // Ganti URL dengan link gambar publik (mis. thumbnail Google Drive / CDN)
    const PHOTOS = [
      { id: "IMG-001", title: "Sunset Dermaga", url: "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=900&q=80", price: 15000 },
      { id: "IMG-002", title: "Kota Senja", url: "https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?w=900&q=80", price: 15000 },
      { id: "IMG-003", title: "Hutan Pinus", url: "https://images.unsplash.com/photo-1448375240586-882707db888b?w=900&q=80", price: 15000 }
    ];

    const selected = new Set();
    const gallery = document.getElementById("gallery");
    const cartCount = document.getElementById("cartCount");
    const cartTotal = document.getElementById("cartTotal");
    const checkoutBtn = document.getElementById("checkoutBtn");

    const formatIDR = (n) => "Rp " + n.toLocaleString("id-ID");

    function buildWaUrl(items) {
      const lines = items.map((p, i) => `${i + 1}. ${p.id} - ${p.title} (${formatIDR(p.price)})`);
      const total = items.reduce((s, p) => s + p.price, 0);
      const text = [
        "Halo, saya ingin memesan foto berikut:",
        ...lines,
        `Total estimasi: ${formatIDR(total)}`
      ].join("\n");
      return `https://wa.me/${WA_NUMBER}?text=${encodeURIComponent(text)}`;
    }

    function updateCart() {
      const items = PHOTOS.filter((p) => selected.has(p.id));
      const total = items.reduce((s, p) => s + p.price, 0);
      cartCount.textContent = `${items.length} foto dipilih`;
      cartTotal.textContent = `Estimasi: ${formatIDR(total)}`;
      checkoutBtn.disabled = items.length === 0;
      checkoutBtn.onclick = () => {
        if (!items.length) return;
        window.open(buildWaUrl(items), "_blank", "noopener");
      };
    }

    function toggleSelect(id, btn) {
      if (selected.has(id)) {
        selected.delete(id);
        btn.classList.remove("active");
        btn.textContent = "Pilih";
      } else {
        selected.add(id);
        btn.classList.add("active");
        btn.textContent = "Dipilih ✓";
      }
      updateCart();
    }

    function openModal(url) {
      document.getElementById("modalImg").src = url;
      document.getElementById("modal").classList.add("open");
    }
    function closeModal() {
      document.getElementById("modal").classList.remove("open");
    }

    PHOTOS.forEach((p) => {
      const card = document.createElement("div");
      card.className = "photo-card";
      card.innerHTML = `
        <div class="thumb-wrap" onclick="openModal('${p.url}')">
          <img src="${p.url}" alt="${p.title}" loading="lazy" />
          <div class="watermark">PREVIEW</div>
        </div>
        <div class="card-body">
          <div class="meta">
            <strong>${p.title}</strong>
            <span>${formatIDR(p.price)}</span>
          </div>
          <div class="code">Kode: ${p.id}</div>
          <div class="actions">
            <button class="btn-select" onclick="toggleSelect('${p.id}', this)">Pilih</button>
            <button class="btn-wa" onclick="window.open(buildWaUrl([PHOTOS.find(x=>x.id==='${p.id}')]), '_blank', 'noopener')">WA</button>
          </div>
        </div>
      `;
      gallery.appendChild(card);
    });
  </script>
</body>
</html>
Cara Menghubungkan ke Google Drive (Alternatif Gratis Terdekat dari Google Foto)
Upload foto ke folder Google Drive dan ubah aksesnya menjadi Siapa saja yang memiliki link.

Ambil FILE_ID dari link berbagi ([https://drive.google.com/file/d/FILE_ID/view](https://drive.google.com/file/d/FILE_ID/view)).

Pakai format thumbnail untuk galeri cepat: [https://drive.google.com/thumbnail?id=FILE_ID&sz=w1000](https://drive.google.com/thumbnail?id=FILE_ID&sz=w1000) (lebih aman untuk preview dibanding mengandalkan uc?export=view yang sering terkena limit unduhan).

Batasan yang Perlu Diperhatikan
Watermark di frontend hanya mencegah klik-kanan/download kasarnya; untuk keamanan tinggi, proses resize + watermark di sisi server/build jauh lebih aman.

Jika album berisi ratusan foto, sebaiknya tarik daftar id, title, file_id, price dari Google Sheets agar tidak perlu mengedit HTML setiap kali ada event baru.

bisa tolong cara bikinnya kaya gimana? karena saya awam masalah ini

Santai saja — kalau masih awam, tidak perlu ngerti coding. Anggap saja prosesnya seperti menyiapkan album di Google Drive → mencatat daftarnya di Google Sheets (atau langsung di file) → mengunggah 1 file ke web gratis.

Langkah 1: Siapkan Foto di Google Drive (bukan Google Foto)
Buka Google Drive, buat folder baru (misalnya Katalog Foto).

Upload foto-foto preview (pakai ukuran sedang saja agar cepat dibuka di HP).

Klik kanan folder/foto → Bagikan → ubah ke Siapa saja yang memiliki link (mode Pelihat).

Salin link tiap foto, lalu ambil bagian ID di tengahnya:

Contoh link: [https://drive.google.com/file/d/1AbCDefGhIJklMnOp/view](https://drive.google.com/file/d/1AbCDefGhIJklMnOp/view)

ID-nya: 1AbCDefGhIJklMnOp

Format link preview yang dipakai di web:
[https://drive.google.com/thumbnail?id=1AbCDefGhIJklMnOp&sz=w1000](https://drive.google.com/thumbnail?id=1AbCDefGhIJklMnOp&sz=w1000)

Langkah 2: Simpan Kode Website di HP/Laptop
Buka Notepad (Windows), TextEdit (Mac), atau aplikasi editor teks di HP.

Tempel kode index.html dari jawaban sebelumnya.

Ganti dua bagian saja:

WA_NUMBER → nomor WhatsApp Anda (contoh 6281234567890, tanpa + dan tanpa spasi).

PHOTOS → ganti url dengan link thumbnail Google Drive dari Langkah 1, plus id (kode foto), title, dan price.

Simpan dengan nama index.html (pastikan bukan index.html.txt).

Langkah 3: Online-kan Secara Gratis (Tanpa Bayar Server)
Pilih salah satu cara tercepat:

Netlify Drop (paling gampang buat pemula):

Buka [app.netlify.com/drop](https://app.netlify.com/drop) di browser.

Drag & drop folder yang berisi index.html ke kotak upload.

Langsung dapat link gratis untuk dibagikan ke bio IG/TikTok.

GitHub Pages (lebih rapi untuk update jangka panjang):

Buat akun GitHub → New repository.

Upload index.html → Commit changes.

Masuk Settings → Pages → aktifkan dari branch main, lalu tunggu link terbit.

Langkah 4: Tes Alur Pembeli
Buka link website di HP.

Klik foto untuk cek lightbox (preview besar).

Tekan Pilih pada 1–3 foto, lalu klik Pesan via WhatsApp.

Pastikan WhatsApp terbuka dengan daftar kode foto dan estimasi harga yang sudah tersusun otomatis.

Tips Tambahan Kalau Nanti Sudah Jalan
Update katalog tanpa buka kode: Pindahkan daftar foto ke Google Sheets lalu ambil datanya sebagai CSV/JSON (atau minta saya buatkan versi yang otomatis baca Google Sheets).

Keamanan file asli: Simpan foto resolusi penuh di folder terpisah/privat; kirim link file asli ke pembeli hanya setelah pembayaran masuk.

cara bikinnya kaya gimana langkah awalnya

Mulai dari nol itu cukup 3 hal kecil yang dikerjakan berurutan — anggap saja sedang menyiapkan wadah foto, 1 lembar kertas menu, lalu menempelkannya ke internet.

1. Siapkan 1 folder di Google Drive (5 menit)
Buka Google Drive lalu klik Baru → Folder baru, beri nama misalnya Preview Foto.

Masukkan 3–5 foto dulu (jangan semua album sekaligus supaya tidak pusing saat tes).

Klik kanan satu foto → Bagikan → ubah aksesnya ke Siapa saja yang memiliki link (Pelihat).

Klik Salin link, lalu ambil ID di tengahnya:

Link: [https://drive.google.com/file/d/](https://drive.google.com/file/d/)1AbCDefGhIJklMnOp/view

Catat ID-nya saja di catatan HP.

2. Buat 1 file index.html (5 menit)
Buka Notepad (Windows) atau TextEdit (Mac).

Salin kode index.html dari jawaban pertama ke dalamnya.

Cari 2 bagian ini saja lalu ganti isinya:

WA_NUMBER → nomor WhatsApp Anda, contoh 6281234567890 (tanpa +, tanpa spasi).

PHOTOS → ganti url menjadi [https://drive.google.com/thumbnail?id=ID_FOTO&sz=w1000](https://drive.google.com/thumbnail?id=ID_FOTO&sz=w1000), lalu sesuaikan id (kode foto), title, dan price.

Klik Save As → beri nama index.html (pastikan formatnya All Files, bukan index.html.txt).

3. Upload ke Netlify Drop (2 menit)
Buat 1 folder baru di komputer/HP (misalnya web-foto) lalu taruh index.html di dalamnya.

Buka Netlify Drop di browser.

Tarik (drag & drop) folder web-foto ke kotak upload.

Tunggu beberapa detik sampai muncul link [https://....netlify.app](https://....netlify.app) — buka link itu di HP untuk mencoba klik foto dan tombol Pesan via WhatsApp.

Urutan Paling Aman Kalau Masih Bingung
Kerjakan 1 foto saja dulu dari Langkah 1–3. Begitu 1 foto berhasil muncul di HP dan tombol WA-nya terkirim, barulah tambahkan foto-foto berikutnya.

Kalau mau, kirimkan saja kode/judul 1 foto pertama dan kisaran harga per foto — saya bisa bantu isikan langsung ke bagian PHOTOS agar Anda tinggal copy-paste.

ID nya yang mana?

ID-nya adalah deretan huruf/angka acak di antara /d/ dan /view pada link Google Drive.

Contoh:

Plaintext
https://drive.google.com/file/d/1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms/view
                              └─────────────────── ID ───────────────────┘
Jadi yang Anda ambil hanya:
1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms

Lalu tempelkan ke format ini:

Plaintext
https://drive.google.com/thumbnail?id=1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms&sz=w1000
Kalau format link-nya beda
Link open?id=...:
[https://drive.google.com/open?id=](https://drive.google.com/open?id=)ABC123XYZ → ID-nya ABC123XYZ.

Link folder (/folders/...):
Biasanya bukan untuk 1 foto, melainkan untuk isi folder. Lebih aman klik satu per satu fotonya agar dapat link /file/d/....

Cara paling gampang mengeceknya
Tempel format [https://drive.google.com/thumbnail?id=ID_ANDA&sz=w1000](https://drive.google.com/thumbnail?id=ID_ANDA&sz=w1000) langsung ke address bar browser.

Kalau fotonya muncul, berarti ID-nya sudah benar.

Kalau muncul error/kosong, cek lagi apakah akses foto sudah diubah ke Siapa saja yang memiliki link (Pelihat).

bikin index.html gimana?

Biar tidak perlu repot copy-paste manual atau khawatir salah simpan ekstensi .txt, paling gampang kita buatkan file index.html siap pakai yang bisa langsung Anda unduh, lalu tinggal Anda ganti nomor WA dan daftar fotonya.

Kita juga bisa pakai google:ds_python_interpreter untuk membuatkan file index.html yang sudah rapi (dengan tema ala katalog foto/portofolio, lightbox preview, pilih foto, dan checkout WhatsApp).

Mari kita buatkan index.html-nya sekarang.

File index.html sudah saya buatkan di bawah — tinggal diunduh lalu disesuaikan nomor WhatsApp dan daftar fotonya.

Ikon HTML
index
 HTML 
Cara Mengeditnya (Hanya 2 Bagian)
Buka file index.html pakai Notepad (Windows) atau TextEdit (Mac).

Cari WA_NUMBER → ganti "6281234567890" dengan nomor WhatsApp Anda (awali 62, tanpa +).

Cari PHOTOS → ganti setiap url menjadi format thumbnail Google Drive:

Plaintext
https://drive.google.com/thumbnail?id=FILE_ID&sz=w1000
lalu ubah id (kode foto), title (judul/event), dan price (harga dalam rupiah).

Simpan (Ctrl+S / Cmd+S), lalu drag & drop foldernya ke Netlify Drop ([app.netlify.com/drop](https://app.netlify.com/drop)) untuk langsung dapat link online gratis.

kalau tanpa WA bisa gak? jadi tampilan preview foto dari google drive ke buka langsung dari link

Bisa banget — bahkan lebih sederhana kalau tanpa WhatsApp. Jadi pengunjung cukup membuka link, melihat preview foto dari Google Drive, lalu bisa klik Buka di Google Drive atau Download langsung (kalau memang mau dibagikan gratis).

Saya buatkan versi index.html tanpa WA yang fokus ke preview foto Google Drive + tombol buka/lihat link langsung.

Bisa banget — tanpa WhatsApp justru lebih simpel: pengunjung membuka link, melihat preview foto dari Google Drive, lalu bisa langsung klik Lihat Drive atau Unduh.

Ikon HTML
index
 HTML 
Cara Pakainya
Buka file index.html di atas dengan Notepad / TextEdit.

Isi FOLDER_URL (opsional) dengan link folder Google Drive Anda.

Isi daftar PHOTOS cukup dengan id (ID file Google Drive) dan title.

Upload ke Netlify Drop ([app.netlify.com/drop](https://app.netlify.com/drop)) — otomatis terbit link gratis tanpa tombol WA.

Catatan Kecil
Tombol Unduh mengarah ke uc?export=download, jadi kalau Anda tidak ingin foto diunduh langsung dari web, cukup hapus baris <a class="btn" ...>Unduh</a> dan sisakan Lihat Drive.

Pastikan akses file/folder di Google Drive sudah Siapa saja yang memiliki link (Pelihat) agar thumbnail-nya muncul di browser pengunjung.







Gemini adalah AI dan dapat membuat kesalahan.

<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Tara Syam (@tarasyam_) — Preview Foto Google Drive</title>
  <style>
    :root {
      --bg: #0e1014;
      --card: #171a21;
      --text: #f3f4f6;
      --muted: #9ca3af;
      --accent: #38bdf8;
      --border: #2a2f3a;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      background: var(--bg);
      color: var(--text);
    }
    .container { max-width: 860px; margin: 0 auto; padding: 32px 16px 48px; }
    .profile { text-align: center; margin-bottom: 24px; }
    .profile h1 { margin: 0 0 6px; font-size: 1.45rem; }
    .profile p { margin: 0 0 14px; color: var(--muted); font-size: 0.95rem; }
    .folder-btn {
      display: inline-block;
      text-decoration: none;
      background: var(--accent);
      color: #06202c;
      font-weight: 700;
      padding: 10px 16px;
      border-radius: 999px;
      font-size: 0.9rem;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
      gap: 14px;
    }
    .photo-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
    }
    .thumb-wrap {
      aspect-ratio: 4 / 5;
      background: #111318;
      cursor: pointer;
    }
    .thumb-wrap img {
      width: 100%; height: 100%; object-fit: cover; display: block;
    }
    .card-body { padding: 12px; display: flex; flex-direction: column; gap: 10px; flex: 1; }
    .title { font-weight: 600; font-size: 0.95rem; }
    .actions { display: flex; gap: 8px; margin-top: auto; }
    .btn {
      flex: 1;
      text-align: center;
      text-decoration: none;
      border-radius: 10px;
      padding: 9px 10px;
      font-weight: 600;
      font-size: 0.85rem;
      border: 1px solid var(--border);
      background: #232834;
      color: var(--text);
      cursor: pointer;
    }
    .btn.primary {
      background: rgba(56, 189, 248, 0.16);
      border-color: var(--accent);
      color: #e0f2fe;
    }

    .modal {
      position: fixed; inset: 0; background: rgba(0,0,0,0.9);
      display: none; align-items: center; justify-content: center; padding: 16px; z-index: 50;
    }
    .modal.open { display: flex; }
    .modal img { max-width: 100%; max-height: 86vh; border-radius: 12px; }
  </style>
</head>
<body>
  <div class="container">
    <div class="profile">
      <h1>@tarasyam_</h1>
      <p>Klik foto untuk preview besar atau buka langsung link Google Drive</p>
      <a id="folderLink" class="folder-btn" href="https://drive.google.com" target="_blank" rel="noopener">
        Buka Semua Album di Google Drive
      </a>
    </div>

    <div id="gallery" class="grid"></div>
  </div>

  <div id="modal" class="modal" onclick="closeModal()">
    <img id="modalImg" src="" alt="Preview Foto" />
  </div>

  <script>
    // https://drive.google.com/drive/folders/1asoNkQ6BKPCCgxv7qF5EfmVtmhe5brxP?usp=sharing
    const FOLDER_URL = "https://drive.google.com";
    document.getElementById("folderLink").href = FOLDER_URL;

    // Cukup isi id (ID file Google Drive) dan title
    const PHOTOS = [
      { id: "FILE_ID_1", title: "Foto 01" },
      { id: "FILE_ID_2", title: "Foto 02" },
      { id: "FILE_ID_3", title: "Foto 03" }
    ];

    const gallery = document.getElementById("gallery");

    function thumbUrl(id) {
      return `https://drive.google.com/thumbnail?id=${encodeURIComponent(id)}&sz=w1200`;
    }
    function viewUrl(id) {
      return `https://drive.google.com/file/d/${encodeURIComponent(id)}/view`;
    }
    function downloadUrl(id) {
      return `https://drive.google.com/uc?export=download&id=${encodeURIComponent(id)}`;
    }

    function openModal(id) {
      document.getElementById("modalImg").src = thumbUrl(id);
      document.getElementById("modal").classList.add("open");
    }
    function closeModal() {
      document.getElementById("modal").classList.remove("open");
    }

    PHOTOS.forEach((p) => {
      const card = document.createElement("div");
      card.className = "photo-card";
      card.innerHTML = `
        <div class="thumb-wrap" onclick="openModal('${p.id}')">
          <img src="${thumbUrl(p.id)}" alt="${p.title}" loading="lazy" />
        </div>
        <div class="card-body">
          <div class="title">${p.title}</div>
          <div class="actions">
            <a class="btn primary" href="${viewUrl(p.id)}" target="_blank" rel="noopener">Lihat Drive</a>
            <a class="btn" href="${downloadUrl(p.id)}" target="_blank" rel="noopener">Unduh</a>
          </div>
        </div>
      `;
      gallery.appendChild(card);
    });
  </script>
</body>
</html>
index.html
Menampilkan index.html.