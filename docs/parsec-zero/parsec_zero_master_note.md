# PARSEC ZERO — Master Blueprint & Kịch Bản Sản Xuất V3.1

**Cập nhật:** 07/12/2026 (giờ Việt Nam). **Trạng thái:** đã rà lại prompt ảnh/chuyển động và tính liên tục; chưa tạo thử A1–A6/C1–C3 trên Muse/Flow, chưa tạo giọng hoặc đo hiệu suất khán giả.

> **Mục tiêu:** Hoàn thành một phim thử trước, đánh giá khả năng hiểu cú kết và chi phí thực tế, sau đó sản xuất thêm hai tập. Chỉ mở rộng tới 15 Shorts trong khoảng 1–1,5 tháng khi quy trình và ngân sách cho phép. Mỗi tập dự kiến 35–45 giây, dùng 6 ảnh nguồn và 3 cảnh chuyển động AI.
>
> **Công cụ đã có:** Google AI Pro + Meta Muse/ChatGPT tạo ảnh + Claude kiểm tra kịch bản + máy tính hiện có. Ưu tiên tận dụng các gói đang dùng; không yêu cầu Ultra, ElevenLabs hoặc phần mềm dựng trả phí.

---

## 1. Nhận diện thương hiệu và lời hứa nội dung

| Thành phần | Thiết lập |
| :--- | :--- |
| Tên kênh | **PARSEC ZERO** |
| Handle theo hồ sơ dự án | `@ParsecZero`; không kiểm tra lại trạng thái handle trong lần cập nhật này |
| Slogan | *Beyond the Known.* |
| Ngách | Phim ngắn viễn tưởng bí ẩn vũ trụ; không trình bày như bản tin hoặc phim tài liệu khoa học |
| Điểm nhận diện nội dung | Mỗi khám phá lớn chạm tới một điều riêng tư: ký ức, danh tính, lời hứa hoặc lựa chọn của người khám phá |
| Câu hỏi dẫn dắt | **Vì sao nơi này biết tôi?** Đây là nguyên tắc chọn chuyện; không bắt buộc mọi tập dùng cùng một cú kết |
| Hình ảnh | Cinematic dark sci-fi, tương phản cam bụi / cyan, mặt nhân vật và manh mối phải đủ sáng trên điện thoại |
| Định dạng | Dọc 9:16, bản xuất 1080 × 1920, timeline 24fps |
| Ngôn ngữ | Tiếng Anh; hướng tới khán giả quốc tế, kiểm chứng quốc gia người xem bằng Analytics |

### Mô tả kênh đề xuất

```text
Beyond the known. Into the impossible.

PARSEC ZERO tells original science-fiction mysteries about distant worlds, impossible discoveries, and the people they change.

AI-assisted cinematic short films. Fiction, not scientific discoveries or real mission footage.

Every journey begins at Zero.
```

---

## 2. Google AI Pro: ngân sách và giới hạn sản xuất

### 2.1. Cơ sở tính chi phí

Theo trang Google Flow được kiểm tra ngày 07/12/2026:

- Google AI Pro có **1.000 Flow credits bổ sung mỗi tháng**; trang cũng liệt kê **50 credits hằng ngày**. Không dùng credits hằng ngày làm điều kiện bắt buộc để hoàn thành kế hoạch; kiểm tra số dư, ngày làm mới và mô hình trong tài khoản trước khi tạo.
- **Veo 3.1 Lite:** 10 credits cho một lượt tạo video 4, 6 hoặc 8 giây đối với gói không phải Ultra; độ phân giải gốc 720p.
- Tài liệu Google ghi Veo 3.1 Fast / Quality và Omni Flash 1.1 ngừng hoạt động từ 05/12/2026. Bản V3.1 không còn phân cảnh theo Fast / Quality.
- Một yêu cầu có thể tạo nhiều kết quả; đặt **1 output** nếu có tùy chọn. Kiểm tra chi phí hiện ngay trên giao diện; hạn mức và tính năng có thể thay đổi.
- Bảng dưới chỉ tính tạo chuyển động bằng Flow, chưa bao gồm hạn mức ảnh, giọng hoặc lượt sử dụng trong công cụ khác.

Nguồn: [Google Flow — Manage your credits](https://support.google.com/flow/answer/16526234?hl=en).

### 2.2. Ngân sách mục tiêu nếu tài khoản có Lite ở mức 10 credits/lượt

| Hạng mục | Cách tính | Credits |
| :--- | :--- | ---: |
| Lượt tạo đầu | 3 clip × 1 output × 10 | 30 |
| Dự phòng tạo lại | Tối đa 3 lượt bổ sung × 10 | 30 |
| Mục tiêu mỗi tập | 3 lượt đầu + 3 lượt dự phòng | **60** |
| Ba tập thử | 3 × 60 | **180** |
| Mười lăm tập, có điều kiện | 15 × 60 | **900** |
| Khoảng đệm trong 1.000 credits tháng | 1.000 − 900 | **100** |

**60 credits là mức quản lý chi phí, không phải cam kết tạo đủ cảnh đẹp trong sáu lượt.** Khi một cảnh thất bại hai lần, kiểm tra ảnh gốc và đơn giản hóa hành động trước khi tạo tiếp. Nếu vượt mức, cập nhật sổ chi phí và giảm số tập; không âm thầm lấy ngân sách tập khác.

Nếu Lite hoặc image-to-video dọc không có trong tài khoản, giữ cảnh đó bằng ảnh tĩnh và chuyển động dựng. Chỉ đổi mô hình sau khi tính lại ngân sách theo giá hiển thị. Không áp mức 10 credits của Lite cho mô hình khác.

---

## 3. Kế hoạch kiểm chứng nội dung

1. **Tập thử 01:** dựng hoàn chỉnh, ghi tổng credits thực dùng, số lượt sửa ảnh, thời gian dựng và lỗi giữ mặt. Kiểm tra người xem có hiểu hai khuôn mặt là cùng một người và hiểu câu “Tomorrow” hay không.
2. **Hai tập tiếp theo:** ưu tiên câu chuyện ít địa điểm và ít hành động phức tạp; giữ cùng giọng đọc, phụ đề và chất hình ảnh để so sánh.
3. **Mở rộng tới 15 tập:** chỉ khi quy trình vừa ngân sách và có tín hiệu khán giả muốn xem tiếp. Mỗi lần chỉ thử một thay đổi lớn: hook, kiểu bí ẩn hoặc nhịp kết.
4. **Theo dõi:** tỷ lệ chọn xem thay vì lướt, thời lượng xem trung bình, phần trăm xem trung bình, đoạn rơi người xem, lượt chia sẻ, phản hồi về cú kết và quốc gia khán giả. So sánh video có thời lượng tương đương và ghi mốc quan sát, ví dụ 48 giờ và 7 ngày. Đây không phải thời hạn YouTube phải phân phối xong.
5. Các mức như chọn xem 75% hoặc xem trung bình 100% không phải điều kiện chính thức để viral. Không ép vòng lặp làm hỏng kết thúc chỉ để đạt phần trăm xem cao.
6. **Long-form:** chỉ thử sau khi câu chuyện có đủ diễn biến cho thời lượng dài và có ngân sách riêng. Không kéo dài một Short thành 8–12 phút chỉ bằng cảnh chậm hoặc lặp lại; chưa dự báo RPM/doanh thu.

Nguồn về tín hiệu phân phối: [YouTube — Search & discovery tips for Shorts](https://support.google.com/youtube/answer/11914225?co=YOUTUBE._YTVideoType%3Dshorts&hl=en).

---

## 4. Danh sách 10 ý tưởng — cần phát triển riêng trước khi sản xuất

Đây là hư cấu. Các quy luật về thời gian, hành tinh có ý thức và không gian bên trong hố đen không được giới thiệu như kết luận khoa học. Độ khó dưới đây là đánh giá sản xuất, chưa phải dự báo lượt xem.

| Tập | Tiêu đề làm việc | Câu chuyện / cú kết | Mức độ và thứ tự thử |
| :--- | :--- | :--- | :--- |
| 01 | **I Found a Door on Mars** | Cánh cửa mở vào thành phố trống. Tượng mang khuôn mặt và vết sẹo của phi hành gia. Một giọng nói bảo anh sẽ xây nơi này vào ngày mai. | Trung bình; pilot, phải khóa cặp mặt trước |
| 02 | **The Moon Answered My Drill** | Sau cú khoan cuối, máy thu phát lại giọng phi hành gia — một câu anh chưa nói. Anh thử ngừng khoan; tín hiệu tiếp tục đếm ngược. Kết cần cho thấy thứ trong Mặt Trăng đang chờ lệnh của anh. | Trung bình; phát triển sau pilot, không cần cảnh khoan sâu phức tạp |
| 03 | **Earth, Year 10000** | Người trở về thấy Trái Đất xanh nhưng vắng người. Một bản ghi giải thích việc di tản để hành tinh phục hồi; lời nhắn cuối gọi đúng tên người trở về. | Trung bình; kết hợp cảnh quan và lời ghi âm, không phụ thuộc bia chữ dài |
| 04 | **Something Is Moving Inside Jupiter** | Tàu thăm dò thấy một hình tròn giữa các dải mây. Khi hình đó nhìn theo tàu, người điều khiển nhận ra mình đang bị quan sát. | Khó; để sau vì chuyển động mắt và quy mô dễ lỗi |
| 05 | **The Last Message from Earth** | Phi hành gia nghe một lời chúc quen thuộc mỗi ngày. Khi hệ thống lỗi, anh phát hiện AI chỉ còn một bản ghi cũ và đã giữ nó phát suốt nhiều năm để anh không thấy cô đơn. Anh chọn nghe lại. | Dễ hơn; ứng viên tập thử tiếp theo, ưu tiên cảm xúc và âm thanh |
| 06 | **The Statues Move When the Lights Go Out** | Hai ảnh cùng góc trước và sau khi tắt đèn cho thấy các tượng đã tiến gần. Camera quay về bộ đồ bỏ trống: người khám phá cũng đang biến thành tượng. | Trung bình; quy luật kinh dị hư cấu, bỏ giải thích sai “di chuyển nhanh nên trông đứng yên” |
| 07 | **The Signal Knew My Name** | Tín hiệu gọi tên và yêu cầu tắt máy phát. Khi anh ngắt nó, một máy thu khác vẫn tiếp tục truyền bằng chính giọng anh. | Dễ hơn; ứng viên tập thử tiếp theo, ít địa điểm và nhân vật |
| 08 | **This Earth Remembers a Different Me** | Người khám phá tìm thấy căn nhà và ảnh gia đình của mình, nhưng hồ sơ tại đó ghi anh chưa từng rời Trái Đất. Một người giống anh xuất hiện trong ảnh chụp ngày hôm nay. | Trung bình; dấu hiệu về lịch sử khác được thể hiện cụ thể, không suy ra từ Mặt Trăng vỡ |
| 09 | **A City Beyond the Event Horizon** | Thành phố hư cấu lưu những ký ức bị cuốn vào hố đen. Người khám phá tìm thấy ký ức của mình về một việc chưa xảy ra. | Khó; ưu tiên sau, tránh biến thành video chỉ khoe cảnh |
| 10 | **They Came to Protect Us** | Hạm đội ngoài hành tinh tạo lá chắn thay vì tấn công. Kết cho thấy một góc tối khổng lồ bên ngoài và lý do lá chắn hướng ra xa Trái Đất. | Khó; cần hình học và hướng chuyển động rõ |

Không chỉ đổi tên “loại twist”: kiểm tra mỗi tập có mục tiêu, manh mối và lựa chọn khác nhau. Không bắt buộc mọi tập kết bằng danh tính hoặc thời gian.

---

## 5. Quy trình sản xuất đơn giản

1. **Khóa lời dẫn:** ChatGPT viết, Claude hỗ trợ rà logic; người làm đối chiếu lại. Không có khẳng định nào trở thành đúng chỉ vì hai AI đồng ý.
2. **Khóa ảnh mặt:** tạo A2 gần chính diện trước; dùng chính A2 để tạo A6 tượng bán thân, cùng góc và vị trí sẹo. So sánh hai ảnh cùng góc và cùng kích thước. Nếu không nhận ra ngay, sửa ảnh trước khi dùng Flow.
3. **Tạo đủ 6 ảnh:** Muse hoặc ChatGPT, chọn một công cụ chính cho tập. Dùng ảnh tham chiếu/chỉnh ảnh đang có để giữ bộ đồ, cửa và gương mặt; không tạo độc lập sáu cảnh bằng sáu prompt rời.
4. **Tạo giọng thử:** một giọng tiếng Anh rõ, trầm vừa, tiết chế; không cần thì thầm hay bắt chước người nổi tiếng. Dùng công cụ xuất được file âm thanh với quyền sử dụng phù hợp. Có thể dùng giọng đọc trong Clipchamp nếu chưa có công cụ riêng; ElevenLabs chỉ là tùy chọn nếu đã có.
5. **Làm bản dựng ảnh tĩnh theo giọng:** chưa dùng credits video. Chốt nhịp và kiểm tra cú kết trước.
6. **Tạo tối đa 3 clip:** C1 dùng Start A1; C2 dùng Start A1 và End A4; C3 dùng Start A5. Đặt 8 giây, 9:16 và 1 output nếu giao diện hỗ trợ. Không đưa ảnh vào Ingredients thay cho Frames. Không tạo clip mặt người hoặc mặt tượng. Nếu thiếu chế độ cần thiết hoặc ảnh không khớp, dùng ảnh tĩnh dựng thay vì tự đổi mô hình.
7. **Dựng trong phần mềm quen dùng:** ảnh tĩnh dùng crop/phóng nhẹ; video cắt theo nhịp thực tế. Không bắt buộc cài thêm phần mềm. Antigravity chỉ cần khi muốn tự động hóa mẫu dựng đã ổn định.
8. **Hoàn thiện:** thêm phụ đề, âm thanh, màu và nhãn “SCI-FI FICTION”. Xuất MP4 1080 × 1920. Nếu clip gốc 720p, bản xuất 1080p không có nghĩa chi tiết gốc đã thành 1080p.

---

## 6. Tập 01 — I Found a Door on Mars

### 6.1. Logic và giới hạn của câu chuyện

- Một phi hành gia, một cánh cửa, một thành phố trống, một khuôn mặt trên tượng.
- Phần mở nêu cánh cửa ngay. Dấu bàn tay là manh mối cho thấy nơi này liên quan tới con người.
- Người kể không biết ai xây thành phố hoặc thành phố bao nhiêu tuổi. Không tự gọi bức tượng là “người sáng lập”.
- Hai gương mặt giống nhau được thể hiện bằng hình, không chỉ bằng lời nói. “Tomorrow” là cú đảo thời gian hư cấu và là câu kết có chủ ý; không khẳng định cơ chế khoa học.
- Tên tập dùng **I**, thống nhất với ngôi kể. Không dùng tiêu đề gợi đây là phát hiện thật của NASA.

### 6.2. Lời dẫn tiếng Anh — bản sạch để tạo giọng

```text
My scanner found a door beneath the surface of Mars.

There was no handle. Just a hollow shaped like a human hand.

When I touched it, lights came on beneath the canyon.

Inside stood an empty city. At its center, a statue.

The face looked familiar.

Then my helmet light caught the scar above its left eyebrow.

I had the same scar.

A voice came from the walls.

“You built this place.”

“Tomorrow.”
```

**73 từ** theo cách đếm từ tiếng Anh, không tính dấu câu. Dự kiến 45 giây gồm khoảng nghỉ; đây là thời lượng dựng mục tiêu, chưa phải thời lượng audio đã đo. Đọc khoảng 125–140 từ/phút ở các câu liên tục, dành phần còn lại cho nhịp quan sát và kết. Sau khi có audio, điều chỉnh mốc cảnh; không tăng tốc giọng chỉ để khớp bảng.

Giọng nói từ tường có thể dùng cùng giọng đã xử lý nhẹ hoặc một giọng thứ hai được phép sử dụng. Tách hai câu cuối thành file riêng để kiểm soát khoảng lặng. Không đưa hướng dẫn trong ngoặc vào lời đọc.

### 6.3. Kiểm tra prompt ảnh — sáu ảnh nguồn, bản V3.1

**Mức kiểm chứng:** đã rà câu chữ, thứ tự ảnh tham chiếu, hướng chuyển động và tính liên tục. **Chưa chạy tạo thử trên Muse hoặc Flow, chưa có ảnh A1–A6 thực tế để kiểm tra bằng mắt.** Không có prompt bảo đảm đúng ngay lượt đầu; mục tiêu là giảm các yêu cầu mâu thuẫn và không trả credits video để sửa lỗi có sẵn trong ảnh.

**Cách dùng:** mỗi khối tiếng Anh dưới đây đã đủ nội dung; sao chép nguyên khối, không cần nối thêm một prompt phong cách chung. Gắn đúng các ảnh và đúng thứ tự được ghi trước khối. Tên A1/A2 trong hướng dẫn không tự giúp AI tìm được file: phải đính kèm ảnh thật. Đặt tỷ lệ 9:16 trong giao diện nếu có; dòng chữ trong prompt không thay cho thiết lập xuất.

**Thứ tự tạo:** **A2 → A6 → A1 → A3 → A4 → A5**. Chọn một công cụ ảnh chính cho cả tập. Các bước chỉnh ảnh tiếp tục từ bản đã chấp nhận, không quay về bản lỗi hoặc tự tạo lại cảnh từ đầu.

#### Những chi tiết đã khóa

| Chi tiết | Quy định |
| :--- | :--- |
| Khuôn mặt | Một người; gần chính diện, cả hai lông mày nhìn rõ; miệng đóng, không cần tạo phản ứng mới |
| Vết sẹo | Một đường chéo nhạt nằm **phía trên** lông mày trái của nhân vật; ở **bên phải ảnh đối với người xem** trong chân dung chính diện; không nằm xuyên lông mày |
| Bộ đồ | Trắng ngà, các mảng xám than, cổ mũ tròn; không logo hoặc chữ; lấy A2 làm chuẩn |
| Cửa | Hai tấm cứng trượt ngang vào hốc hai bên; cột cửa đứng yên |
| Bảng nhận bàn tay | Trên **cột cửa cố định bên phải ảnh**, ngoài phạm vi hai cánh chuyển động; không đặt trên đường nối giữa cửa |
| Người trong toàn cảnh | Một người đứng bên phải cạnh cột điều khiển; cửa vẫn là chủ thể chính |
| Tượng | **Tượng bán thân đầu–cổ–vai bằng đá**, trên bệ; A5 và A6 phải cùng loại tượng, không đổi từ tượng toàn thân sang bán thân |
| Chữ và hiệu ứng | Thêm khi dựng; không yêu cầu AI sinh phụ đề, logo, HUD hoặc nhãn |

Các hướng trái/phải này được chọn vì trực tiếp ảnh hưởng cú kết và cơ cấu cửa. Con số kích thước trong prompt là chỉ dẫn bố cục, không phải phép đo được mô hình bảo đảm.

#### A2 — Chân dung khóa mặt · `ep01_a2_astronaut.png`

**Chế độ:** tạo ảnh mới. **Ảnh đính kèm:** không có. Tạo một ảnh đơn, không phải bảng nhiều góc mặt.

```text
Create one vertical 9:16 photorealistic cinematic portrait for an original science-fiction short film. One fictional male astronaut in his early thirties, framed from the upper chest to just above the helmet. His face is nearly frontal, head level, both eyebrows clearly visible. His mouth is closed and his expression is quietly alert. His pupils look slightly upward without tilting his head.

He has short dark hair, blue-grey eyes, a defined natural jaw and one distinct pale diagonal healed scar about two centimetres long immediately ABOVE his anatomical LEFT eyebrow. In this frontal view the scar is on the viewer's RIGHT. The eyebrow itself is intact. The rest of the face has no scars.

An ivory-white pressure suit has simple charcoal-grey shoulder panels and a circular helmet collar. A clear curved visor leaves the face unobstructed. Soft neutral-white helmet light reveals natural skin detail, both eyes and the scar. Restrained cyan edge light, softly blurred charcoal background. The complete helmet fits within the frame; the face is large enough for an eyebrow close-up in editing.

Deliver a single clean film frame with original character design, unmarked suit, empty background, no lettering, no collage and no watermark.
```

**Chấp nhận khi:** mặt gần chính diện, cả hai mày thấy rõ, vết sẹo phía trên mày ở bên phải ảnh. Kính không có thanh, lóa hoặc sương che khuôn mặt. Nếu lệch bên sẹo, chỉnh ở bước ảnh; không lật ngang riêng một cảnh về sau.

#### A6 — Mặt tượng từ A2 · `ep01_a6_statue.png`

**Chế độ:** chỉnh ảnh. **Đính kèm duy nhất A2 đã chấp nhận** làm Image 1. Đây là bước thứ hai, làm trước các cảnh lớn để kiểm tra cú kết.

```text
Image 1 is the EDIT TARGET and the identity reference. Convert this same person's head, neck and upper shoulders into a carved dark-grey stone bust for a science-fiction film. Keep the 9:16 canvas, face position, head angle, face size and facial proportions from Image 1. Preserve the spacing of the eyes, the nose shape, the jaw and the closed mouth.

Replace the helmet and spacesuit around the head and shoulders with a simple dark background and the shoulders of the stone bust. The eyes, eyelids, short hair and ears are carved from the same stone; there are no living eyeballs, skin or fabric. The face is finely carved and readable, with only mild surface wear.

Translate the pale scar ABOVE the eyebrow on the viewer's RIGHT into one shallow diagonal carved groove at exactly the same location and length. Keep the eyebrow intact. Do not introduce cracks or other grooves on the face.

Use a broad soft neutral-white light from the camera direction and a faint cyan edge light. Keep the face geometry and the important groove sharply readable against the dark background. One static stone bust, single film frame, no lettering or watermark.
```

**Chấp nhận khi:** cắt A2/A6 về cùng cỡ thấy ngay cùng khuôn mặt; góc đầu, mắt và sẹo khớp. Tượng hoàn toàn bằng đá, không còn mũ hay mắt người. **Không đưa A6 vào Flow.** Nếu chưa nhận ra cùng người, dừng ở đây để sửa A6 thay vì tạo các cảnh video trước.

#### A1 — Cửa đóng · `ep01_a1_door.png`

**Chế độ:** tạo cảnh mới có tham chiếu. **Đính kèm A2** làm Image 1, chỉ tham chiếu người và bộ đồ; không dùng bố cục chân dung của A2 làm bố cục cảnh.

```text
Image 1 is a CHARACTER AND SUIT REFERENCE, not a composition to reproduce. Create one vertical 9:16 photorealistic science-fiction film frame at the floor of a Martian canyon. Use the same ivory-white and charcoal-grey suit, collar and helmet design on one rear-view astronaut. His face is not visible. He stands still near the lower-right side of the doorway with arms lowered.

The main subject is one eight-metre-tall rectangular dark-metal door built into rust-orange rock, viewed straight on with the camera level. The closed door consists of TWO rigid rectangular panels meeting at one straight vertical central seam. Thick stationary jambs flank the panels. Recessed tracks allow the left panel to slide left and the right panel to slide right into side pockets.

One small upright human-palm-shaped recess is built into the STATIONARY RIGHT JAMB, at the astronaut's chest height. It is clearly separate from both moving panels. Its faint cyan rim is the only illuminated control. All five finger channels belong to one palm shape. The astronaut stands beside it without covering it.

Show the entire door opening and both jambs within the frame, with rock above and ground below. The door dominates the composition; the astronaut provides scale. Soft dusty late-day illumination, restrained orange and cyan, readable metal edges and sparse settled dust. A single clean frame with unmarked suit and architecture, no symbols, no text, no logos or watermark.
```

**Chấp nhận khi:** đúng hai cánh đóng, đường nối giữa thẳng; bảng bàn tay trên cột cố định bên phải ảnh. Người không che bảng hoặc khe cửa. Không cần nhìn rõ dấu tay ở toàn cảnh; A3 sẽ cho thấy chi tiết.

#### A3 — Chi tiết hốc bàn tay, không tạo bàn tay người · `ep01_a3_hand.png`

**Chế độ:** tạo cận cảnh từ tham chiếu. **Đính kèm A1 đã chấp nhận** làm Image 1. A3 thể hiện hốc trước khi chạm; tiếng chạm ở điểm cắt sang C2 kể phần hành động ngoài hình.

```text
Image 1 is the ARCHITECTURE AND MATERIAL REFERENCE. Create a vertical 9:16 straight-on close-up of the single palm-shaped recess on its stationary right door jamb. Preserve the same dark metal, machining details and cyan colour from Image 1. This is a closer camera view, not a redesign of the control.

The recess is empty and upright, shaped to receive a right hand with four long finger channels and one shorter thumb channel. Its raised rim and all five channels are clearly visible. A narrow cyan light traces the rim at low intensity. The control occupies the central half of the image; the fixed metal jamb fills the background.

Photorealistic material texture, soft stable illumination, one focal point. The shot contains only the fixed control and its surrounding metal: no astronaut, no actual hand or glove, no holographic interface, no lettering or watermark.
```

**Chấp nhận khi:** hốc trống có hình bàn tay dễ nhận ra và không xuất hiện tay người. Nếu A1 chỉ thấy bảng điều khiển rất nhỏ, giữ màu/vị trí vật liệu và thiết kế A3 hợp lý; không giả định AI có thể khôi phục chi tiết chưa có trong ảnh gốc.

#### A4 — Cửa đã mở, khung kết thúc · `ep01_a4_opening.png`

**Chế độ:** chỉnh ảnh. **Đính kèm A1 đã chấp nhận** làm Image 1. A4 là **END FRAME** của C2, không còn là ảnh cửa hé dùng làm khung đầu.

```text
Image 1 is the EDIT TARGET. Make an END FRAME of the same shot after the door has opened. Keep the same 9:16 canvas, camera position, lens perspective, canyon, stationary jambs, control panel, ground and astronaut position, scale and pose.

Change only the two rigid door panels: retract the left panel horizontally into the left wall pocket and the right panel horizontally into the right wall pocket. The central doorway is now fully clear. The panels retain their original thickness and material and do not rotate, fold or move upward. The stationary right-jamb palm control stays in its original place.

Through the opening reveal a short empty dark entrance passage with soft cyan-white light deeper inside; the distant city is not yet visible. A soft pool of the same light falls on the existing ground immediately outside. Keep the existing astronaut motionless at the right jamb. Preserve the surrounding exposure and every unchanged edge from Image 1. One film frame, no text or watermark.
```

**Chấp nhận khi:** đặt A1/A4 chồng cùng cỡ thấy cột, đá, sàn và người khớp; chỉ cánh cửa và vùng sáng gần cửa thay đổi. Có thể căn chỉnh nhỏ khi dựng; nếu góc máy hoặc người đã đổi hẳn thì phải sửa ảnh, không nhờ Flow tự hòa giải.

#### A5 — Thành phố và cùng tượng bán thân · `ep01_a5_city.png`

**Chế độ:** tạo cảnh mới có tham chiếu. **Đính kèm theo thứ tự:** Image 1 = A6 (loại tượng); Image 2 = A1 (vật liệu và bảng màu). Hai ảnh là tham chiếu, không phải hai khung đầu–cuối.

```text
Image 1 is the STATUE DESIGN REFERENCE. Image 2 is the ARCHITECTURE MATERIAL AND COLOUR REFERENCE. Create a NEW vertical 9:16 wide photorealistic film frame from inside a vast underground chamber beneath Mars. Do not reproduce either reference composition.

A small group of monumental dark buildings surrounds one empty central plaza. Restrained cyan light strips lead the eye toward ONE stone bust on a plain tall pedestal at the centre of the plaza. The bust has only head, neck and shoulders, matching the material, hair silhouette and nearly frontal head orientation in Image 1. Its face is too distant for the scar or fine features to be visible. It is not a full-body statue.

Use a level camera and stable straight architectural edges. The view has no visible doorway frame and no astronaut: the camera is now inside the chamber. Buildings occupy the middle distance, with the cavern roof visible above them. Rust-dark stone and metal, a few steady cyan lights, soft neutral light on the bust, thin stationary haze. The plaza is empty and the composition is uncluttered. One clean film frame, no people, vehicles, lettering or watermark.
```

**Chấp nhận khi:** đúng một tượng bán thân trên bệ, bảng màu cùng thế giới, có một điểm nhìn chính và không sinh người/xe. Không yêu cầu khuôn mặt chi tiết ở xa rồi dùng AI phóng lớn: chuyển trực tiếp sang A6 cho cảnh cận.

### 6.4. Kiểm tra prompt chuyển động — ba clip Flow, bản V3.1

Google hướng dẫn image-to-video nên dùng ảnh đầu rõ và prompt tập trung vào chuyển động; không cần mô tả lại toàn bộ nhân vật hoặc phong cách. Các prompt dưới chỉ giao một chuyển động chính mỗi clip. Đây là nguyên tắc prompt, không phải bảo đảm kết quả. [Google — Best practices for video generation](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice).

**Thiết lập trên Flow web:** chọn **Video → Frames**, mô hình **Veo 3.1 Lite**, khung **9:16**, **8 giây**, **1 output** nếu có tùy chọn. Không đưa ảnh đầu vào ô Ingredients thay cho Start frame. Theo bảng tính năng Google kiểm tra ngày 07/12/2026, Lite hỗ trợ khung đầu hoặc khung đầu–cuối ở cả hai tỷ lệ; luôn kiểm tra mô hình và giá sau khi chọn chế độ. [Google — Models & supported features](https://support.google.com/flow/answer/16352836).

| Clip | Start frame | End frame | Một chuyển động chính | Credits dự toán/lượt |
| :--- | :--- | :--- | :--- | ---: |
| C1 — `ep01_c1_door.mp4` | **A1** | Để trống | Bụi mỏng sát mặt đất | 10 |
| C2 — `ep01_c2_opening.mp4` | **A1** | **A4** | Hai cánh cửa trượt ngang tới trạng thái đã khóa | 10 |
| C3 — `ep01_c3_city.mp4` | **A5** | Để trống | Zoom rất nhẹ, không bay xuyên thành phố | 10 |

Giá 10 credits là giả định Lite của ngân sách chính. Nếu giao diện báo khác, dừng tính theo bảng cũ và ghi lại giá mới. Ghép giọng, nhạc, phụ đề sau; tắt tiếng gốc của clip khi dựng để không phụ thuộc âm thanh do mô hình tạo.

#### C1 — Cửa đóng, camera đứng yên

**Chỉ gắn A1 vào Start frame.** Không dán prompt ảnh vào Flow.

```text
Locked-off camera. A thin veil of fine dust drifts slowly across the ground near the bottom of the frame. The astronaut, closed door panels, control light and canyon remain still. Stable exposure throughout one continuous shot.
```

**Chấp nhận khi:** cửa không tự mở, người không tự bước đi, bụi không che hết cửa. Chọn bốn giây ổn định. Nếu cảnh chỉ thiếu bụi đẹp, dùng A1 và lớp bụi khi dựng thay vì tạo lại.

#### C2 — Cửa mở, khóa cả khung đầu và cuối

**Start = A1 cửa đóng. End = A4 cửa đã mở.** Không đảo hai ảnh. Chỉ tạo sau khi hai khung đã khớp camera.

```text
Locked-off camera. The left rigid door panel slides horizontally into the left wall pocket while the right panel slides horizontally into the right wall pocket. Their motion is slow, smooth and mechanical, reaching the open position shown in the end frame. The astronaut and fixed jambs stay motionless. Soft interior light appears only through the widening opening. One continuous shot.
```

**Chấp nhận khi:** hai cánh giữ hình, đúng hướng; người/cột không bị kéo theo và khe mở không biến thành một cánh cửa mới. Không thêm yêu cầu camera chạy, nhân vật tiến vào, năng lượng lan, đá rơi hoặc đèn chớp trong cùng clip.

**Nếu tài khoản không hiện End frame:** kiểm tra mô hình trước; không để Flow tự đổi sang mô hình đắt hơn. Ưu tiên dựng hai ảnh A1/A4 với nhịp cắt và tiếng cửa. Cách này không có chuyển động mở liên tục nhưng giữ đúng hình và không tốn thêm credits.

#### C3 — Thành phố, chỉ zoom nhẹ

**Chỉ gắn A5 vào Start frame.** Không dùng A6 làm End frame vì đó là một góc cận khác; nội suy giữa hai ảnh này dễ biến dạng cả thành phố.

```text
From a fixed camera position, make a very gentle optical zoom toward the central pedestal. The buildings, stone bust, lights and haze remain still. Keep the bust distant throughout. Steady exposure, level horizon, one uninterrupted shot.
```

**Chấp nhận khi:** kiến trúc không tan/chuyển hình, tượng vẫn bán thân, camera không bay tới mặt tượng. Chọn sáu giây ổn định; phóng nhẹ A5 trong phần mềm dựng là phương án thay thế không tốn credits nếu clip lỗi.

#### Quyết định dùng cảnh trước khi tạo lại

| Loại lỗi | Xử lý ưu tiên |
| :--- | :--- |
| Lỗi đã thấy trong ảnh: mặt, sẹo, cửa, vị trí cột | Sửa đúng ảnh nguồn trước; không lặp prompt video |
| Hình đúng, chỉ camera/bụi không như ý | Giữ ảnh/clip dùng được; điều chỉnh bằng crop hoặc hiệu ứng dựng |
| Đúng bốn hoặc sáu giây nhưng phần còn lại lỗi | Cắt dùng đoạn tốt nếu khớp nhịp, không tạo lại chỉ để đủ tám giây |
| Cửa méo trong C2 dù A1/A4 đúng | Dừng sau tối đa hai lượt thất bại; dùng bản dựng ảnh thay thế |
| Cặp mặt không giống nhau | Sửa A6 dựa trên A2; không tạo mặt mới cho cảnh phản ứng |

Nếu phải sửa prompt, chỉ sửa nguyên nhân đã quan sát, không thêm một danh sách dài từ cấm. Ảnh tham chiếu tốt và hành động đơn giản quan trọng hơn việc viết prompt dài.

### 6.5. Timeline mục tiêu — 45 giây

| Mốc | Hình / tài nguyên | Lời dẫn | Cách dựng / âm thanh |
| :--- | :--- | :--- | :--- |
| **00–04** | C1 từ A1, chọn 4 giây ổn định | My scanner found a door beneath the surface of Mars. | Cửa có mặt ngay; nhãn nhỏ “SCI-FI FICTION”. Không mở bằng logo hoặc màn hình đen. Gió nhẹ và một tiếng máy quét. |
| **04–08** | A2, phóng nhẹ tối đa vài phần trăm | There was no handle. | Mặt và vết sẹo đủ sáng; giữ khung, không thêm HUD chạy qua mặt. |
| **08–12** | A3, ảnh tĩnh | Just a hollow shaped like a human hand. | Cho thấy hốc bàn tay còn trống. Đúng điểm cắt sang C2 ở giây 12, thêm một tiếng chạm/bíp để ngụ ý nhân vật kích hoạt ngoài hình; không tạo tay người hoặc ngón tay. |
| **12–20** | C2: Start A1 → End A4, tối đa 8 giây | When I touched it, lights came on beneath the canyon. | Tiếng cửa kim loại và ánh sáng hé mở; dành một nhịp im lời để nghe cửa. |
| **20–26** | C3, chọn 6 giây | Inside stood an empty city. At its center, a statue. | Thành phố chỉ giữ 6 giây; các dải sáng dẫn về một tượng bán thân trên bệ. Cắt sang A6, không zoom tạo sinh tới mặt tượng. |
| **26–29** | A6, bắt đầu bằng crop rộng hơn, mặt vẫn đọc được | The face looked familiar. | Khán giả có thể nhận ra trước nhân vật; không giấu toàn bộ mặt trong bóng đen. |
| **29–35** | A6, crop gần mắt và lông mày | Then my helmet light caught the scar above its left eyebrow. | Thêm lớp ánh sáng mềm khi dựng nếu cần. Không tạo lại khuôn mặt để làm động tác rọi đèn. |
| **35–38** | Cắt thẳng sang A2, cùng góc và vị trí mắt với A6 | I had the same scar. | Cắt đối chiếu mặt tượng → mặt người. Một điểm nhấn âm thanh vừa phải; ngừng nền ngắn để rõ lời. |
| **38–40** | A2 giữ hình | A voice came from the walls. | Giọng kể dừng, âm phòng chuyển nhẹ. Không cần khẩu hình. |
| **40–43** | Trở lại A6 | “You built this place.” | Giọng từ tường, vang nhẹ nhưng rõ từng từ. |
| **43–45** | Cắt đen, chữ “TOMORROW.” được thêm trong phần mềm dựng | “Tomorrow.” | Một nhịp kết gọn. Không thêm outro hoặc CTA sau câu này. |

Số cảnh dựng lớn hơn số ảnh nguồn vì tái sử dụng A2/A6 bằng crop và cắt đối chiếu. Thời lượng ba clip được dùng là 4 + 8 + 6 = 18 giây; phần còn lại là ảnh tĩnh chuyển động nhẹ và nhịp kết. Không cần 45 giây video tạo sinh liên tục.

### 6.6. Giọng, phụ đề và âm thanh

- Thu/tạo giọng trước, rồi dựng theo độ dài thật. Hai câu cuối cần ngắt đủ nghe rõ nhưng không kéo dài màn hình đen.
- Phụ đề trắng, nét đủ dày, tối đa hai dòng; chia theo cụm nghĩa. Đặt tránh giao diện Shorts và không che lông mày hoặc bàn tay.
- Không yêu cầu AI sinh chữ trong ảnh. Nhãn phim hư cấu, phụ đề và “TOMORROW.” được thêm khi dựng.
- Lời đọc rõ hơn nhạc nền; kiểm tra bằng loa điện thoại ở âm lượng vừa. Tiếng nhấn không được gây giật mình chỉ vì quá lớn.
- Gió và cửa nghe từ góc độ điện ảnh của nhân vật; không quảng bá bản phối như âm thanh ghi thực tế trên Sao Hỏa. Có thể thêm một nhịp thở qua liên lạc, tránh hơi nước che kính và mất vết sẹo.
- Giữ một điểm nhấn chính lúc đối chiếu mặt, nhường khoảng trống cho câu cuối. Không gán phần trăm đóng góp của âm thanh vào viral.

---

## 7. Tài nguyên và xuất bản

### 7.1. Danh sách tài nguyên cần chuẩn bị

Tên file là quy ước dự kiến; phải kiểm tra thư mục thực tế trước khi đánh dấu hoàn thành.

| Tài nguyên | Dùng ở đâu |
| :--- | :--- |
| 6 ảnh A1–A6 | Theo bảng ảnh nguồn |
| 3 clip C1–C3 | Theo bảng Flow; tối đa 3 lượt dự phòng trong ngân sách mục tiêu |
| `ep01_narration.wav` | Người kể; tách khỏi hai câu từ tường |
| `ep01_wall_voice.wav` | Hai câu cuối, dùng khoảng nghỉ khi dựng |
| `mars_wind.wav` | Đầu phim, nhỏ dưới lời dẫn |
| `scanner_touch.wav` | Quét ở đầu, chạm/kích hoạt ở điểm cắt giây 12 |
| `heavy_door_open.wav` | Giây 12–20 |
| `dark_scifi_drone.wav` | Nhạc nền tiết chế, hạ ở cú kết |
| `reveal_hit.wav` | Điểm nhấn khi cắt đối chiếu mặt |

### 7.2. Quyền sử dụng và minh bạch

- Tạo ảnh/video mới không đồng nghĩa có bảo đảm “sạch bản quyền 100%”. Kiểm tra điều khoản gói công cụ, quyền đối với ảnh tham chiếu và giấy phép giọng/nhạc/SFX.
- Dùng nhân vật gốc; không yêu cầu giống diễn viên hoặc sao chép giọng người thật khi chưa có quyền phù hợp.
- Với thư viện âm thanh, lưu link nguồn, tên tác giả, giấy phép và ghi công nếu giấy phép yêu cầu; không mặc định mọi file trên Pixabay/Freesound đều cùng giấy phép.
- Nếu dùng tư liệu NASA/ESO ở tập khác, kiểm tra điều kiện từng tài nguyên và ghi nguồn theo yêu cầu. Tập 01 không cần đưa logo cơ quan thật vào cảnh hư cấu.
- Bản dựng này dùng phong cách ảnh thật và bối cảnh Sao Hỏa: dự kiến chọn **Yes** ở mục khai báo AI tương ứng trong Studio, đồng thời ghi rõ phim viễn tưởng trong mô tả. Tên trường có thể thay đổi theo giao diện. Không suy rộng thành quy tắc mọi hoạt hình AI đều phải khai báo.

Nguồn: [YouTube — Disclosing use of GenAI content](https://support.google.com/youtube/answer/14328491?hl=en).

### 7.3. Tiêu đề và mô tả tập 01

**Tiêu đề:** `I Found a Door on Mars | Sci-Fi Short`

```text
A fictional astronaut discovers a door beneath the surface of Mars. Inside, an empty city holds something disturbingly familiar.

An original AI-assisted science-fiction short by PARSEC ZERO. This is fiction, not real mission footage or a scientific discovery.

Beyond the Known.

#SciFi #SpaceMystery #AIShortFilm
```

**Bình luận ghim đề xuất:** `Would you trust the voice—or leave the city?`

Không dùng tiêu đề “NASA confirms” hoặc “real footage”. Hashtag và lời mời bình luận không thay thế việc làm rõ câu chuyện.

---

## 8. Kiểm tra trước khi tạo và trước khi đăng

### Trước khi dùng credits

- [ ] Kiểm tra mô hình, chế độ ảnh sang video, tỷ lệ 9:16, thời lượng, số output và giá trong tài khoản Google AI Pro.
- [ ] A2/A6 cùng khuôn mặt và góc gần chính diện; sẹo phía trên lông mày, bên phải ảnh; không lật ngang riêng một ảnh.
- [ ] A1 đóng / A4 mở khớp camera, người và cột; cửa trượt ngang, hốc bàn tay trên cột cố định bên phải.
- [ ] A3 chỉ có hốc bàn tay trống; A5/A6 cùng một tượng bán thân.
- [ ] Đã đính kèm đúng ảnh thật; C2 đặt Start A1 / End A4, C3 không dùng A6 làm End frame.
- [ ] Có bản audio thử và bản dựng ảnh tĩnh; người xem thử hiểu cú kết mà không cần giải thích thêm.
- [ ] Dự toán tối đa 60 credits/tập theo Lite 10 credits/lượt; nếu đổi mô hình phải tính lại.

### Trước khi đăng

- [ ] Hook có cửa ngay và giọng đọc nghe rõ.
- [ ] Timeline cuối không có khoảng trống ngoài ý muốn; nhịp hình khớp audio thực tế.
- [ ] Hai khuôn mặt được đối chiếu đủ rõ trên màn hình điện thoại.
- [ ] Không còn lời suy đoán về “pure metal”, tuổi thành phố hay người sáng lập như thể là thông tin đã biết.
- [ ] Video 9:16, bản xuất 1080 × 1920; xem lại toàn bộ file xuất.
- [ ] Phụ đề đúng chính tả, nhãn hư cấu rõ, không che manh mối.
- [ ] Đã kiểm tra quyền sử dụng tài nguyên và khai báo AI theo bản dựng thực tế.
- [ ] Ghi tổng credits, số lượt tạo lại và thời gian làm để quyết định tập tiếp theo.

---

## 9. Nguồn và phạm vi của V3.1

Thông tin công cụ/chính sách được kiểm tra ngày 07/12/2026; giao diện và điều khoản có thể thay đổi. Các nguồn này hỗ trợ phần kế hoạch vận hành, không xác thực các sự kiện hư cấu trong phim.

1. [Google Flow credits và mô hình](https://support.google.com/flow/answer/16526234?hl=en).
2. [YouTube Shorts: tìm kiếm và phân phối](https://support.google.com/youtube/answer/11914225?co=YOUTUBE._YTVideoType%3Dshorts&hl=en).
3. [YouTube: khai báo nội dung AI](https://support.google.com/youtube/answer/14328491?hl=en).
4. [Microsoft: tạo/import giọng đọc trong Clipchamp](https://support.microsoft.com/en-us/clipchamp/how-to-add-voiceovers-to-videos).
5. [Google Flow: mô hình và các chế độ ảnh đầu–cuối](https://support.google.com/flow/answer/16352836).
6. [Google: nguyên tắc prompt image-to-video](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/video/best-practice).
7. [Meta: Muse Image, chỉnh ảnh và nhiều ảnh tham chiếu](https://ai.meta.com/blog/introducing-muse-image-muse-video-msl).

V3.1 cập nhật bản master này; các tài liệu phụ trong `reports/` có thể vẫn chứa cấu hình hoặc nội dung cũ, đặc biệt kịch bản tài liệu dài Rogue Planets. Không mặc định tài liệu đó là phần tiếp theo đã được kiểm chứng của series phim hư cấu.

### Những thay đổi chính từ V2

- Thống nhất Google **AI Pro**, tách credits tháng và ngày; thay dự toán Fast/Quality bằng ngân sách Lite có điều kiện.
- Từ 8 cảnh tạo chuyển động sang **6 ảnh nguồn, 3 clip**, giữ mặt người/tượng bằng ảnh để giảm sai lệch.
- Lời dẫn 73 từ, tên tập thống nhất ngôi kể, hook cụ thể, thêm nhịp “Tomorrow”.
- Cửa luôn trượt ngang; giảm cảnh thành phố và bỏ bay xuyên kiến trúc.
- Sửa logic tập 06/08, ưu tiên các tập ít cảnh và ít hành động trước.
- Bỏ ngưỡng viral bắt buộc, dự báo RPM và bảo đảm bản quyền tuyệt đối; bổ sung kiểm tra và nguồn.


### Những thay đổi bổ sung của V3.1 — rà prompt trước khi tạo

- Tách sáu prompt ảnh và ba prompt chuyển động thành khối hoàn chỉnh để sao chép, ghi rõ chế độ và thứ tự ảnh đính kèm.
- Khóa mặt gần chính diện; sẹo nằm phía trên mày và được chỉ rõ theo hướng người xem.
- Dời bảng nhận bàn tay sang cột cửa cố định; bỏ tay người ở A3 để giảm lỗi giải phẫu và yêu cầu tương tác.
- A4 trở thành ảnh cửa ĐÃ MỞ; C2 dùng A1 đóng → A4 mở để khóa hai trạng thái và cùng góc máy.
- Thống nhất tượng bán thân ở A5/A6; A5 tham chiếu A6, không tạo riêng tượng toàn thân.
- Rút prompt Flow về một chuyển động chính; không yêu cầu bay xuyên cảnh hoặc nội suy thành phố thành cận mặt.
- Cập nhật timeline âm thanh/hình theo các thay đổi trên. Không đổi lời dẫn 73 từ hoặc mục tiêu 45 giây.
- Chưa dùng credits tạo video; trạng thái là rà prompt, không phải kiểm thử kết quả sinh thực tế.
