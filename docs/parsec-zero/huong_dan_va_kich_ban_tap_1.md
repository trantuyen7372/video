# Hướng Dẫn Kỹ Thuật & Kịch Bản Hoàn Chỉnh — Tập 1: Rogue Planets

> [!NOTE]
> Tài liệu này là bản **hướng dẫn thực hành từ A–Z** dành riêng cho cấu hình **Mac 24GB + DaVinci Resolve + Meta Muse Image + Google Flow Pro (Veo) + ElevenLabs + NASA/ESO/Gaia Sky**. Bạn có thể làm theo đúng thứ tự từng phần mà chưa cần vội dựng video ngay.

---

# PHẦN A: HƯỚNG DẪN THIẾT LẬP CÔNG CỤ TRÊN MAC 24GB

## 1. Thiết lập dự án 4K chuẩn trên DaVinci Resolve
Sau khi cài **DaVinci Resolve** (bản miễn phí tại blackmagicdesign.com):
1. Tạo Project mới → đặt tên `EP01_Rogue_Planets`.
2. Bấm biểu tượng **Bánh răng (Project Settings)** ở góc dưới bên phải → tab **Master Settings**:
   * **Timeline resolution:** `3840 x 2160 Ultra HD`
   * **Timeline frame rate:** `24` (chuẩn điện ảnh, giúp cảnh vũ trụ trông "phim" hơn 30/60fps và giảm tải render).
   * **Playback frame rate:** `24`
3. Tab **Optimized Media and Render Cache**:
   * **Proxy media format:** `ProRes 422 Proxy` (chip Apple Silicon xử lý ProRes bằng phần cứng cực nhanh).
4. **Mẹo kéo dài clip Google Flow (Veo) không tốn thêm credit:**
   * Kéo clip 6–8 giây từ Google Flow vào Timeline.
   * Chuột phải vào clip → **Change Clip Speed** → chỉnh **Speed %** xuống `60%` (kéo dài thành ~11–13 giây).
   * Mở bảng **Inspector** (góc trên bên phải) → cuộn xuống mục **Retime and Scaling**:
     * **Retime Process:** chọn `Optical Flow`
     * **Motion Estimation:** chọn `Enhanced Better` (hoặc `Speed Warp` nếu dùng bản Studio).
5. **Xử lý giọng đọc ElevenLabs cho dày và "điện ảnh" (Tab Fairlight):**
   * Chuyển sang tab **Fairlight** (biểu tượng nốt nhạc ở dưới cùng) → bấm vào dòng giọng đọc (Track A1).
   * Bật **EQ**: cắt nhẹ tần số dưới `80Hz` (giảm tiếng ù), tăng nhẹ `+2dB` ở dải `120–180Hz` (giọng trầm ấm hơn) và `+1.5dB` ở `8kHz` (giọng rõ nét).
   * Bật **Dynamics → Compressor**: Threshold `-18dB`, Ratio `3:1` để âm lượng đều nhau suốt 13 phút.
   * Đặt nhạc nền (Track A2) ở mức `-22dB đến -26dB` khi có giọng nói, và đẩy lên `-14dB` ở các đoạn `[PAUSE]`.
6. **Cấu hình Xuất file (Tab Deliver) chuẩn YouTube 4K (tránh bị YouTube nén mờ):**
   * Chọn **Custom Export**:
     * **Format:** `MP4` hoặc `QuickTime`
     * **Codec:** `H.265` (tận dụng Hardware Encoder trên Mac, nét hơn H.264 ở cùng dung lượng).
     * **Resolution:** `3840 x 2160` | **Frame Rate:** `24`
     * **Quality:** Restrict to `45000` – `60000` Kb/s.
     * **Audio:** AAC, `320 Kb/s`, `48000 Hz`.

---

## 2. Nguồn tải Footage 4K miễn phí bản quyền (Không lo gậy bản quyền)
* **NASA SVS (Scientific Visualization Studio):** Truy cập `svs.gsfc.nasa.gov` → gõ từ khóa tìm kiếm cho Tập 1:
  * `Milky Way flythrough`
  * `gravitational microlensing`
  * `Nancy Grace Roman Space Telescope`
  * `Europa subsurface ocean`
* **ESO (European Southern Observatory):** Truy cập `eso.org/public/videos/` → tìm:
  * `protoplanetary disk`
  * `Orion Nebula zoom`
  * `free-floating planet`
* **Gaia Sky (cài trên Mac):** Mở app → tắt lưới tọa độ/nhãn sao → đặt 2 điểm camera (Keyframe) bay chậm xuyên qua Dải Ngân Hà → chọn **Record Frames (4K)**.
* *Lưu ý ghi nguồn:* Chỉ cần thêm 2 dòng nhỏ cuối phần mô tả YouTube: `Visuals courtesy of NASA/JPL-Caltech, NASA's Scientific Visualization Studio, and ESO.`

---

## 3. Cấu hình ElevenLabs & Upscayl
* **ElevenLabs:** Chọn giọng nam tiếng Anh (Anh-Mỹ hoặc Anh-Anh) chất giọng trầm, kiểu kể chuyện tài liệu (ví dụ nhóm giọng *Narration / Documentary*).
  * **Stability:** `45% – 55%` (vừa đủ cảm xúc, không bị đều đều như robot).
  * **Similarity:** `75%` | **Style Exaggeration:** `15% – 20%`.
  * **Mẹo:** Đừng dán cả bài 1.900 từ vào tạo 1 lần. Chia theo từng hồi (**Hook, Act 1, Act 2, Act 3, Act 4, Outro**) để kiểm soát nhịp điệu và dễ sửa nếu có câu nào AI nhấn âm chưa hay.
* **Upscayl (trên Mac):** Mọi ảnh xuất từ **Meta Muse Image** trước khi đưa vào DaVinci Resolve để zoom/pan, hãy chạy qua Upscayl (model `Ultrasharp` hoặc `Remacri`, phóng 2x hoặc 4x) để đảm bảo độ phân giải >= 4K.

---

# PHẦN B: KỊCH BẢN TIẾNG ANH ĐẦY ĐỦ (BẢN TỐI ƯU V2) — TẬP 1

* **Tiêu đề chính:** `The Terrifying Reality of Rogue Planets (Worlds Without a Sun)`
* **Độ dài chuẩn:** `~1.750 từ` → **`12 – 14 phút`** (tốc độ đọc documentary ~135 từ/phút + các khoảng lặng `[PAUSE]`).
* **Điểm nâng cấp V2:** Cập nhật chuẩn dữ kiện cuối năm 2026 (kính Nancy Grace Roman **đã phóng tháng 8/2026**; bổ sung tranh luận khoa học về JuMBOs), siết chặt **15 giây đầu (Hook)**, thêm câu chuyển giữ chân (**Open Loops**) giữa các hồi, bổ sung **Act 4** về nguy cơ hành tinh lang thang bay qua Hệ Mặt Trời, và đổi câu kết thành câu hỏi mở kích thích bình luận.

---

## [00:00 – 00:50] HOOK — Mở đầu đánh thẳng vào trí tò mò

> Right now, somewhere between the stars, a world the size of Earth is hurtling through pitch-black space—with no sun to light its sky. `[PAUSE 1.5s]`
>
> Imagine stepping onto its surface at noon. There is no sunrise. No warmth. Just an endless river of cold stars, shining down on an atmosphere frozen solid at minus 240 degrees Celsius. `[PAUSE 1.5s]`
>
> It sounds like a dark science-fiction nightmare. Yet astronomers now estimate that our Milky Way galaxy alone could be hiding **trillions** of these worlds—potentially outnumbering all the stars in the night sky combined. `[PAUSE 1.5s]`
>
> They are called **rogue planets**. Orphan worlds, violently torn from their home stars and cast out into the void… condemned to drift in eternal night.
>
> `[PAUSE 1s]`
>
> For decades, scientists assumed a planet without a sun was just a dead, frozen rock. We were wrong. Because not only could one of these dark wanderers pass close enough to shake our own Solar System—beneath their frozen shells, something extraordinary might still be alive.

---

## [00:50 – 03:20] ACT 1 — HOW A PLANET LOSES ITS SUN

> To understand how a world ends up completely alone in the dark, we have to look back at how solar systems are born. `[PAUSE 1s]`
>
> In textbooks, planetary systems look peaceful—neat, orderly rings of planets circling a calm central star. `[PAUSE 1s]`
>
> The reality of a young solar system is closer to a demolition derby.
>
> When a new star ignites, it is surrounded by a turbulent disk of gas, ice, and dust. Over millions of years, that debris clumps together into dozens—sometimes hundreds—of newborn worlds. `[PAUSE 1s]`
>
> But these young planets don't stay where they were born. Giant worlds, as massive as Jupiter or Saturn, begin to migrate—spiraling inward toward their star, then swinging back out. As they move, their immense gravity disrupts the orbits of everything around them. `[PAUSE 1.5s]`
>
> When two giant planets pass just a little too close, a violent gravitational tug-of-war erupts. One planet steals orbital energy from the other, acting like a cosmic slingshot. `[PAUSE 1s]`
>
> In a fraction of a cosmic blink, the losing world is accelerated to tens of thousands of kilometers per hour—fast enough to break free from its star's gravitational grip forever.
>
> `[PAUSE 1.5s]`
>
> Its sun shrinks into a bright point of light… then fades into just another distant dot among billions. The planet is now a wanderer, sailing through interstellar space with nothing to anchor it.
>
> `[PAUSE 1s]`
>
> And this isn't just something that happens in distant corners of the galaxy. Computer models of our own Solar System's violent youth suggest that four billion years ago, Jupiter and Saturn may have had a third giant sibling—a **fifth gas giant**—that was violently kicked out into the dark. Somewhere out there in the Milky Way, a lost member of our own planetary family is still drifting alone.
>
> `[PAUSE 1s]`
>
> Which raises an obvious question: if these orphan worlds are everywhere, why has it taken us so long to actually see them?

---

## [03:20 – 06:20] ACT 2 — HUNTING GHOSTS IN THE DARK (THE JWST CONTROVERSY)

> Finding a rogue planet is one of the hardest challenges in modern astronomy—because they are almost completely invisible. `[PAUSE 1s]`
>
> Ordinary exoplanets are hard enough to detect, and we usually only spot them when they cross in front of a bright host star, causing a tiny dip in starlight. A rogue planet has no star. Trying to find one through a telescope is like trying to spot a single lump of black coal floating in a dark room from miles away. `[PAUSE 1.5s]`
>
> So astronomers had to get creative. Instead of looking for the planet itself, they began watching background stars—waiting for a phenomenon Einstein predicted over a century ago: **gravitational microlensing**.
>
> `[PAUSE 1s]`
>
> When a dark, unseen rogue planet happens to drift directly between Earth and a distant star, the planet's gravity bends the star's light around it, acting like a temporary magnifying glass. For a few hours—or a few days—that distant star suddenly brightens, then fades back to normal. The planet passes on, never to be seen again. `[PAUSE 1.5s]`
>
> Based on how often these brief flashes occur, astronomers realized the galaxy wasn't just home to a few stray worlds. It was swarming with them.
>
> `[PAUSE 1s]`
>
> And then, in 2023, the **James Webb Space Telescope** pointed its infrared mirrors deep into the glowing heart of the Orion Nebula—a dense stellar nursery 1,300 light-years away. Because newborn rogue planets are still warm from their formation, Webb's infrared eyes could catch them glowing faintly in the dark. `[PAUSE 1.5s]`
>
> What it spotted sparked one of the fiercest debates in recent astronomy.
>
> Researchers announced they had found not just hundreds of free-floating Jupiter-sized worlds—but over forty **pairs**, orbiting each other in the dark without any star at all. They named them **JuMBOs**—Jupiter-Mass Binary Objects.
>
> `[PAUSE 1.5s]`
>
> That single claim threatened to rewrite planet-formation theory, because a violent gravitational ejection should tear any wide pair apart. Since then, follow-up studies have fiercely challenged the findings, arguing that many of those candidates may actually be distant, reddened background stars in disguise. Yet radio detections from systems like **JuMBO 24** have kept the mystery wide open. Whether they are true binary planets or cosmic illusions, one thing is clear: the dark between the stars is far more crowded than we ever imagined.

---

## [06:20 – 08:50] ACT 3 — STANDING ON A WORLD WITHOUT A SUN

> Let's leave the telescopes behind for a moment… and imagine actually visiting one of these worlds. `[PAUSE 1.5s]`
>
> Suppose we land on a rocky, Earth-sized rogue planet cast out of its solar system billions of years ago.
>
> As you step onto the surface, the first thing that hits you is the absolute, suffocating stillness. `[PAUSE 1s]`
>
> On Earth, the Sun drives everything—the wind, the rain, the ocean currents, the cycle of day and night. Without a star, that entire engine shuts down.
>
> Within a few thousand years of being ejected, the planet's oceans freeze solid. As temperatures plunge below minus 200 degrees Celsius, the sky itself begins to fall. Carbon dioxide freezes into dry-ice snow. Eventually, even nitrogen and oxygen condense out of the air, blanketing the landscape in glittering, alien glaciers. `[PAUSE 1.5s]`
>
> Look up, and there is no blue sky—only a razor-sharp vault of stars, brighter and clearer than any night on Earth, because there is almost no atmosphere left to blur them.
>
> `[PAUSE 1s]`
>
> There is no morning. No evening. No seasons. A million years could pass, and the view overhead would barely change.
>
> Yet even in this frozen silence, the sky might not be completely dead. If the planet still spins with a molten core generating a magnetic field, passing through dense clouds of interstellar gas or cosmic rays from distant supernovae could ignite ghostly green and violet **auroras**—shimmering silently across the frozen horizon, the only light show for trillions of kilometers.

---

## [08:50 – 10:20] ACT 4 — COULD A ROGUE PLANET HIT EARTH? (Đoạn giữ chân giữa video)

> With trillions of these dark worlds drifting unseen across the Milky Way, a terrifying thought naturally comes to mind: **could one ever wander into our Solar System?** `[PAUSE 1.5s]`
>
> The reassuring news is that space is unimaginably vast. Even with trillions of rogue planets, the odds of one directly colliding with Earth are effectively zero.
>
> `[PAUSE 1s]`
>
> The real danger isn't a direct hit—it's **gravity**.
>
> Even if a Jupiter-sized rogue planet merely passed through the outer edges of our Solar System, its gravitational pull could stir up the **Oort Cloud**—sending millions of frozen comets hurtling inward toward Earth. And if it drifted closer to the inner planets, it wouldn't need to touch us at all. A subtle tug on Earth's orbit could stretch our path around the Sun, plunging our planet into an endless ice age—or flinging us out into the dark to become a rogue planet ourselves. `[PAUSE 1.5s]`
>
> Fortunately, astronomers see no dark intruder heading our way. But that brings us to the most astonishing twist of all: if Earth *were* ever flung into interstellar space, would all life really die?

---

## [10:20 – 12:40] ACT 5 — THE IMPOSSIBLE OASIS BENEATH THE ICE

> Looking at a frozen wasteland like this, it's easy to assume that rogue planets are cosmic graveyards. `[PAUSE 1.5s]`
>
> But astrobiologists have discovered a surprising loophole.
>
> A planet doesn't actually need a sun to stay warm. It just needs a good blanket—and a furnace underneath. `[PAUSE 1s]`
>
> Deep inside a rocky planet, radioactive elements like uranium, thorium, and potassium slowly decay over billions of years, releasing a steady stream of geothermal heat. On Earth, that heat escapes into space. But on a rogue planet, something ironic happens.
>
> `[PAUSE 1s]`
>
> As the surface freezes, it forms an ice shell several kilometers thick. Ice is a remarkably effective insulator. That massive frozen crust traps the planet's internal heat below—allowing a vast, global **liquid ocean** to survive in the pitch-black depths beneath the ice.
>
> `[PAUSE 1.5s]`
>
> Even better: if the rogue planet holds onto a dense atmosphere rich in hydrogen—which doesn't freeze easily even in extreme cold—the greenhouse effect could be strong enough to keep liquid water right on the surface, with no ice shell required at all.
>
> `[PAUSE 1s]`
>
> Down on the dark seafloor, volcanic **hydrothermal vents** would pour superheated, mineral-rich water into the freezing ocean. Here on Earth, deep-sea hydrothermal vents support entire ecosystems of microbes, tube worms, and blind shrimp—creatures that never see a single photon of sunlight, powered entirely by chemical energy from the planet itself.
>
> `[PAUSE 1.5s]`
>
> Now think about the timeline. A star like our Sun will eventually swell into a red giant and scorch the Earth in a few billion years. A rogue planet has no star to destroy it. No lethal solar flares. No blazing supernova next door.
>
> Insulated beneath its icy armor, a subsurface ocean on a rogue planet could remain warm and habitable for **tens of billions of years**—far longer than Earth itself will ever survive.

---

## [12:40 – 13:45] OUTRO — A NEW PERSPECTIVE ON THE COSMOS

> Right now, we are finally entering the era when these hidden worlds will step out of the shadows. `[PAUSE 1s]`
>
> With NASA's **Nancy Grace Roman Space Telescope** having launched into space in August 2026, astronomers are preparing to survey hundreds of millions of stars toward the center of the Milky Way—hunting for rogue worlds down to the mass of Mars. Over its mission, Roman is expected to uncover hundreds, possibly thousands of orphan planets, giving humanity its first true census of the dark.
>
> `[PAUSE 1.5s]`
>
> For generations, we searched for life by looking for warm, sunlit islands like Earth, huddling close to comforting stars.
>
> `[PAUSE 1.5s]`
>
> But perhaps we had it backwards. Perhaps sunlit worlds are the rare, fragile exception—and the most common, longest-lasting habitats in the universe are drifting silently through the dark right now… carrying warm oceans, and maybe even alien ecosystems, that have never once seen a sunrise.
>
> `[PAUSE 1.5s]`
>
> What do you think—if intelligent life ever evolved beneath the ice of a rogue planet, would they even believe a universe existed beyond their frozen ceiling? Let me know in the comments. And in our next journey, we're traveling to the far future to witness what happens when the very last star in the cosmos finally goes out.

---

# PHẦN C: BẢNG SHOT LIST & PROMPT THỰC CHIẾN (TỐI ƯU CREDIT)

> [!TIP]
> **Quy tắc làm việc:** Tạo ảnh trên **Meta Muse Image** trước (tỷ lệ `16:9`) → Chọn tấm đẹp nhất → Đưa tấm đó vào **Google Flow (Image-to-Video)** kèm Flow Prompt tương ứng. Tổng cộng bên dưới dùng **4 clip Quality + 13 clip Fast/Lite** (~380–420 credits), vẫn dư hơn 1 nửa gói Pro cho Tập 2!

| Cảnh | Đoạn thoại | Nguồn | Prompt Meta Muse Image (16:9) | Prompt Google Flow (Veo) & Chế độ |
| :--- | :--- | :--- | :--- | :--- |
| **1** | `0:00 - 0:15` | Muse → Flow | `First-person wide shot standing on a desolate frozen alien plain of black ice and jagged rocks, looking up at a pitch-black sky packed with the vivid Milky Way band, zero sun, faint cold blue starlight on the ice, photorealistic, IMAX 8K, 16:9.` | **Quality:** `Slow cinematic camera tilt upward from the icy ground toward the endless star-filled sky, faint drifting frost particles, 24fps.` |
| **2** | `0:15 - 0:30` | **Gaia Sky / NASA SVS** | *(Dùng footage 4K bay xuyên Dải Ngân Hà miễn phí)* | *(Không tốn credit)* |
| **3** | `0:30 - 0:50` | Muse → Flow | `A massive lone dark rogue planet drifting silently in deep black interstellar space, faint icy rings catching distant starlight, ominous scale, realistic space documentary, 8K, 16:9.` | **Quality:** `Slow majestic orbital camera pan around the dark rogue planet floating in pitch-black space, subtle atmospheric clouds drifting.` |
| **4** | `0:50 - 1:35` | **ESO Video** | *(Tải footage 4K miễn phí: Protoplanetary Disk hình thành quanh sao trẻ)* | *(Không tốn credit)* |
| **5** | `1:35 - 2:25` | **Muse (Sơ đồ tĩnh)** | `Clean modern scientific infographic on a pure black space background illustrating gravitational slingshot ejection. A glowing yellow central star, thin cyan orbital rings, a massive gas giant passing close to a rocky planet, with a bright orange dashed arrow flinging the rocky planet out into deep space. Crisp white minimalist labels: "Host Star", "Gravitational Kick", "Ejected Rogue Planet". Documentary aesthetic, 16:9.` | *(Không cần Flow — Upscale 4K bằng Upscayl rồi zoom chậm trong DaVinci)* |
| **6** | `2:25 - 3:20` | Muse → Flow | `View from behind a rocky planet hurtling outward into deep black space, its former yellow sun shrinking into a tiny distant bright star behind it, cinematic lighting, 8K, 16:9.` | **Fast:** `Slow cinematic pull-back camera as the planet drifts further into darkness and the distant star slowly recedes.` |
| **7** | `3:20 - 4:30` | **NASA SVS** | *(Tải footage 4K: Gravitational Microlensing simulation)* | *(Không tốn credit)* |
| **8** | `4:30 - 5:20` | **ESA/NASA JWST** | *(Tải video 4K zoom vào Orion Nebula từ kính James Webb)* | *(Không tốn credit)* |
| **9** | `5:20 - 6:20` | Muse → Flow | `Two dark Jupiter-sized gas giant planets orbiting each other closely inside the glowing purple and teal dust clouds of the Orion Nebula, no sun nearby, soft infrared glow on their stormy bands, 8K, 16:9.` | **Fast:** `Slow camera drift past two binary gas giant planets slowly orbiting each other against distant nebula clouds.` |
| **10** | `6:20 - 7:20` | Muse → Flow | `Desolate frozen alien coastline, colossal frozen ocean waves turned into solid dark blue ice under a star-filled black sky, tiny glowing snow particles of frozen nitrogen falling slowly, photorealistic, 16:9.` | **Fast:** `Slow dolly forward over frozen alien ice formations with delicate white frost crystals drifting slowly downward.` |
| **11** | `7:20 - 8:20` | Muse → Flow | `Dramatic wide landscape of a frozen rogue planet surface, towering jagged glaciers, ethereal bright green and violet auroras rippling across a star-packed pitch-black sky, cinematic IMAX shot, 16:9.` | **Quality:** `Slow sweeping camera movement across frozen glaciers as vivid green and violet auroras softly dance across the dark starry sky.` |
| **12** | `8:20 - 8:50` | **Gaia Sky** | *(Quay cảnh kéo lùi từ hành tinh ra không gian đen thăm thẳm)* | *(Không tốn credit)* |
| **13** | `8:50 - 9:35` | **Muse (Sơ đồ tĩnh)** | `Clean scientific space diagram on deep black background showing a dark rogue planet passing through the outer icy ring of the Oort Cloud, perturbing glowing blue icy comets inward toward a tiny distant Sun and Earth. Crisp white labels: "Rogue Intruder", "Oort Cloud", "Perturbed Comets". Documentary style, 16:9.` | *(Không cần Flow — Upscale 4K bằng Upscayl rồi pan/zoom trong DaVinci)* |
| **14** | `9:35 - 10:20` | Muse → Flow | `A dark massive gas giant rogue planet looming silently in the outer Solar System, hundreds of icy comets streaking past it toward a tiny bright distant Sun in the background, dramatic sci-fi realism, 8K, 16:9.` | **Fast:** `Slow cinematic tracking shot as icy comets streak past the dark rogue planet toward the distant glowing Sun.` |
| **15** | `10:20 - 11:15` | **Muse (Sơ đồ tĩnh)** | `Detailed scientific cutaway cross-section diagram of a rocky rogue planet on a pure black background. Glowing orange radioactive core at center, rocky mantle, deep glowing blue liquid subsurface ocean, and thick white outer ice crust. Thin crisp white callout lines with clean text: "Radioactive Core", "Liquid Subsurface Ocean", "Thick Ice Crust (Insulator)". High-end documentary graphic, 16:9.` | *(Không cần Flow — Upscale 4K bằng Upscayl rồi pan/zoom trong DaVinci)* |
| **16** | `11:15 - 12:05` | Muse → Flow | `Deep underwater scene inside a pitch-black alien ocean beneath thick ice, glowing volcanic hydrothermal vents erupting with warm orange light and rising dark mineral plumes, tiny glowing bioluminescent specks drifting in the dark water, cinematic 8K, 16:9.` | **Quality:** `Slow underwater camera glide toward glowing hydrothermal vents releasing rising plumes of warm smoke and tiny sparkling particles.` |
| **17** | `12:05 - 12:40` | **NASA SVS** | *(Tải footage 4K mô phỏng đại dương ngầm mặt trăng Europa)* | *(Không tốn credit)* |
| **18** | `12:40 - 13:15` | **NASA SVS** | *(Tải footage 4K chính thức của Nancy Grace Roman Space Telescope)* | *(Không tốn credit)* |
| **19** | `13:15 - 13:45` | Muse → Flow | `A lone dark icy planet with a faint glowing blue rim slowly drifting away into the infinite starry void of the Milky Way, peaceful and haunting cinematic mood, 8K, 16:9.` | **Fast:** `Ultra-slow camera pull-back as the dark planet drifts quietly into the vast starry abyss.` |

*(Ghi chú: Bạn có thể tạo thêm 4–6 clip Fast phụ từ Meta Muse cho các đoạn chuyển cảnh trong Act 1, Act 3, Act 4 nếu muốn tăng mật độ chuyển động).*

---

# PHẦN D: 3 KỊCH BẢN YOUTUBE SHORTS (CẮT TỪ TẬP 1 ĐỂ KÉO VIEW)

Dùng **CapCut Desktop** cắt trực tiếp từ timeline 4K của Tập 1 (chuyển khung hình sang dọc `9:16`, bật Auto Captions tiếng Anh chữ trắng viền đen rõ nét), gắn **Related Video** trỏ về Tập 1:

1. **Short 1 (Hook gây sốc — 45s):** Cắt đoạn `0:00 – 0:45` (*"Imagine stepping outside at noon and seeing no sun..."*) → Kết bằng chữ: `Full documentary on my channel ↓`.
2. **Short 2 (Phát hiện JWST — 50s):** Cắt đoạn `4:40 – 5:35` về **JuMBOs** (cặp hành tinh lang thang không có Mặt Trời mà kính James Webb vừa phát hiện trong Tinh vân Lạp Hộ).
3. **Short 3 (Cú twist sự sống — 55s):** Cắt đoạn `9:30 – 10:30` về **Đại dương ngầm ấm áp dưới lớp băng dày** trên hành tinh không có Mặt Trời.
