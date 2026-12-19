---
name: book-flashcards
description: "Tạo/ mở rộng deck Anki theo chương từ PDF sách kỹ thuật: cards.csv + build_content_apkg.py (GUID cố định), 1 thẻ = 1 ý, plain English trả lời thẳng (mặc định), sơ đồ SVG inline khi hình thắng chữ (cấu trúc, trực giác hình học, ví dụ tính tay), công thức LaTeX/MathJax \\( \\) \\[ \\], xử lý từng chương như một session riêng, lint + preview trước khi build. Tự chứa: build script, template generator, lint, preview và thẻ mẫu nằm trong skill."
---

# Book flashcards — deck Anki theo chương từ sách

Xưng "tôi", gọi "bạn". Thẻ viết bằng **ngôn ngữ của sách** (sách tiếng Anh → thẻ tiếng Anh) trừ khi Sơn nói khác.

**Mục đích của deck là học nội dung sách, không phải bài đọc hiểu tiếng Anh.** Mỗi thẻ là một key insight được chưng cất từ sách, viết bằng **plain English** (xem "Giọng viết" dưới đây) — đây là mặc định, không cần Sơn yêu cầu.

## Skill này tự chứa — không cần folder sách khác

```
book-flashcards/
  SKILL.md
  assets/build_content_apkg.py      # build script dùng chung mọi deck; chỉ đổi 4 hằng số đầu file
  assets/chNN_cards_template.py     # khung generator một chương (helper qa/concept/contrast/cloze, append an toàn)
  assets/svgkit.py                  # helper SVG (svg_open/box/arrow/text + bảng màu); copy cạnh generators, `from svgkit import *`
  scripts/lint_cards.py             # lint công thức/cloze/HTML/SVG/độ dài/atomicity + bảng mật độ theo chương
  scripts/preview_diagrams.py       # preview-diagrams.html (light+dark, CSS của deck, MathJax) + PNG qua Playwright
  references/svg-examples.md        # 5 thẻ SVG mẫu (nguồn đầy đủ) + vì sao hình đó tốt + 1 ca hỏng
  references/formula-examples.md    # ~10 thẻ công thức mẫu theo pattern
  references/lessons.md             # nhật ký lỗi đã gặp qua các deck (ITBB, DMLS, DLRS)
```

Đọc `references/` khi đến bước tương ứng, không đọc trước.

**Cập nhật skill chỉ khi có bài học thật sự mới** — mặc định là *không* cập nhật. Cuối session tự hỏi: có gì mà session sau, nếu không được báo, sẽ mắc lại hoặc làm kém hơn không? (một lỗi mới chưa có trong `lessons.md`, một quy ước/mẫu hình mới đáng dùng lại, một quy tắc Sơn vừa đặt). Có → ghi ngắn vào `references/lessons.md` (hoặc `svg-examples.md`/`formula-examples.md`), rồi mới đóng gói (`zip -r book-flashcards.zip book-flashcards/`) và gửi Sơn upload đè. Không → không đụng vào skill, không đóng gói, không nhắc đến. Không được coi "chạy xong thêm N chương", số liệu mật độ, hay lỗi đã có trong `lessons.md` là bài học. Không ghi kinh nghiệm chung vào README của một cuốn sách — session sau không mở được folder đó.

## Bố cục thư mục deck (cạnh file PDF, trong folder sách được connect)

```
<Book>/flashcards/
  cards.csv                  # nguồn sự thật
  build_content_apkg.py      # copy từ assets/, đổi BOOK_NAME / BOOK_SLUG / OUT / CHAPTER_TITLES
  <Book>.apkg                # sinh bởi script, Sơn import đè
  README.md                  # tiến độ thẻ/trang theo chương + offset trang PDF (đặc thù cuốn sách)
  preview-diagrams.html      # sinh bởi scripts/preview_diagrams.py
  generators/chNN_cards.py   # script append từng chương, chỉ để tham khảo
```

Nếu folder sách chưa được connect: `device_request_folder_access`. Tuyệt đối không đổi `MODEL_ID_BASIC/CLOZE`, danh sách trường, template hay CSS trong build script — note type `Book Content (Basic/Cloze)` dùng chung mọi deck sách; lệch là Anki tạo note type thứ hai và không cập nhật tại chỗ.

## cards.csv

Cột: `card_id,chapter,type,front,back,source,extra_tags,date_added`

- `card_id` = `<slug>-chNN-NNN`, tăng dần trong chương, **không bao giờ đánh số lại / dùng lại**. GUID = `guid_for(slug, card_id)` → sửa front/back/source giữ tiến độ ôn.
- `type` ∈ `qa` (hỏi→đáp), `concept` (thuật ngữ→định nghĩa, front in đậm thuật ngữ), `contrast` (X vs. Y, tag `easily-confused`), `cloze` (`{{c1::…}}` trong `front`, `back` rỗng).
- HTML nhẹ + entity (`<b>`, `<ul><li>`, `&mdash;`, `&rarr;`, `<table class="tbl">`). `card_id` phải là chữ thuần. `source` = tên mục + trang sách (`Feedback loop length, p.93-94`), không trống, không công thức.
- `extra_tags` cách nhau bằng dấu cách: `definition easily-confused numbers taxonomy history people use-case diagram formula`. Script tự thêm `book::<slug>`, `ch::NN`, `type::…`; deck = `<Book>::ChNN <title>`.

## Quy trình MỘT chương

1. Offset trang: `pdftotext -layout -f 1 -l 12` lấy TOC → `PDF page = book page + offset`. Ghi offset vào README của deck.
2. `pdftotext -f A -l B book.pdf $HOME/<slug>/chNN.txt` bằng `device_bash` trên máy Sơn (không stage PDF). Đọc **trọn chương** (~35 KB mỗi lần gọi) trước khi viết thẻ. Công thức bị pdftotext làm vỡ → đọc lại bằng `-layout` hoặc tái tạo từ lời giải thích của sách, không chép mù.
3. Copy `assets/chNN_cards_template.py` → `generators/chNN_cards.py`, điền SLUG/CH, soạn thẻ. **Sơ đồ và công thức viết ngay trong thẻ lúc soạn**, không để dọn sau. Chạy tại folder `flashcards/` qua heredoc `device_bash`; script từ chối append nếu chương đã có (thẻ bổ sung: `*_extra.py` với `START`).
4. Rà lại một lượt: khái niệm nào đã viết bằng chữ mà một hình nói rõ hơn? (mục Sơ đồ) Bổ sung.
5. `python3 scripts/lint_cards.py cards.csv --chapter NN --pages A-B` → sửa đến khi `lint OK`, mật độ và số sơ đồ không bị cảnh báo (hoặc giải thích được).
6. `python3 scripts/preview_diagrams.py cards.csv --chapter NN --png png/` → **mở từng PNG và nhìn** (light trên, dark dưới). Thực tế: stage `cards.csv` + `build_content_apkg.py` lên container để chạy Playwright; sửa; `device_commit_files` cards.csv kèm `expectedMtimeMs`.
7. `python3 build_content_apkg.py` trên máy Sơn → phải in `OK - no problems found.` (thiếu genanki → `pip3 install genanki`).
8. Cập nhật bảng tiến độ README của deck.

Giọng viết (mặc định, áp dụng cho mọi deck):
- **Plain English.** Câu ngắn, từ thường. Không dùng từ khó/lạ hay cách diễn đạt hoa mỹ khi có từ đơn giản hơn; **thuật ngữ của ngành** thì giữ nguyên và in đậm (`<b>mean reversion</b>`, `<b>carry</b>`) vì đó là thứ cần học.
- **Mặt trước = bối cảnh cụ thể + câu hỏi thẳng.** Người ôn chưa đọc sách và không có ngữ cảnh gì khác ngoài thẻ, nên một câu đầu nêu tình huống/sự kiện đủ để hiểu câu hỏi (`Pairs trading bets one instrument against a closely comparable one. What is wrong with pairs as a bet structure?`), rồi hỏi. Không hỏi trống ("What is the key takeaway?", "Why is that ironic?") và không hỏi kiểu đọc hiểu về sách/tác giả ("What does the book say about…", "What is the author amazed by?") — hỏi về nội dung. Cắt câu dẫn mang tính bình phẩm/teaser ("Pairs trading sounds clean:", "The book says…"), **không cắt bối cảnh** để cho ngắn.
- **Trả lời thẳng vào câu hỏi ở mặt trước**, ngay câu đầu của mặt sau. Không câu dẫn ("Well, the idea here is…"), không nhắc lại câu hỏi, không kể chuyện vòng quanh trước khi vào ý.
- **Ngắn gọn, không lan man.** Mặt sau thường 1–3 câu (~100–250 ký tự ngoài SVG/công thức); chỉ dài hơn khi *tại sao* thật sự cần thêm một câu. Bỏ mọi câu không thêm insight.
- **Không ví dụ minh họa tự chế** (quầy nước chanh, sân chơi, dây thun…). Chỉ dùng ví dụ/ẩn dụ khi đó là của sách (tủ lạnh toàn rau không nấu được gà rán; rừng và bão) — khi đó ghi đúng ý sách.
- Cái cần chưng cất là **insight** (cơ chế, lý do, hệ quả, con số), không phải câu chữ của tác giả: viết lại bằng lời mình, đừng chép nguyên đoạn văn.

Nguyên tắc soạn thẻ:
- **1 thẻ = 1 ý.** Liệt kê thuần túy → `cloze`. Bullet chỉ khi các vế thuộc cùng một lập luận/so sánh/ví dụ.
- Số liệu, năm, tên người/công cụ đáng nhớ → thẻ riêng hoặc cloze, tag `numbers`/`people`/`history`.
- Mật độ **2–4 thẻ/trang** (chương dẫn chuyện ~2, chương cơ chế ~3–4; chương nhiều hình/code thấp hơn là bình thường nhưng phải nêu trong báo cáo).
- Back nêu *tại sao*, không chỉ *cái gì* — nhưng vẫn theo Giọng viết ở trên: thẳng, ngắn. (Front tự đứng được: xem "Mặt trước = bối cảnh + câu hỏi" ở trên.)

## Sơ đồ trong thẻ (mặc định làm, không chờ hỏi) — mẫu: `references/svg-examples.md`

**Phép thử duy nhất:** *người ôn nhìn hình có trả lời được câu hỏi nhanh hơn / đúng hơn so với đọc chữ không?* Có → vẽ, bất kể khái niệm thuộc loại gì. Ba họ thường đạt (gợi ý, **không phải danh sách đóng**):

1. **Cấu trúc / luồng** — cái gì nối với cái gì: kiến trúc mạng (tower, residual unit, attention unit), pipeline, so sánh cấu trúc cạnh nhau (Shared-bottom / MoE / MMoE), vòng lặp, timeline, DAG.
2. **Trực giác hình học / định lượng** — trả lời *tại sao*: hình thoi L1 tiếp xúc ở đỉnh còn đường tròn L2 thì không; đường cong (sigmoid, ROC); phân phối dịch chuyển; vector trong không gian embedding. Họ dễ bị bỏ quên nhất, đáng giá nhất.
3. **Ví dụ tính tay với số cụ thể** — trả lời *như thế nào*: 3 cây GBDT, lá đỏ → `[0,0,1,0]` → concat; confusion matrix với số thực; một bước cập nhật. Front nêu instance, hình ở back để người ôn tự tính lại.

Không vẽ cho định nghĩa thuần chữ, số liệu lẻ, trang trí. **Mức sàn** ~1 sơ đồ / 15–20 thẻ; chương nhiều cơ chế cần gấp đôi — không tự giới hạn.

**Vẽ bằng gì:** SVG inline tự do, đặt **đầu mặt sau**, chữ giải thích theo sau. Quy ước (đúc từ DLRS, chi tiết + nguồn đầy đủ trong `svg-examples.md`): `viewBox` W 420–560 × H 120–230, `width="100%"` + `style="max-width:Wpx"`, font 11–12px; `currentColor` cho chữ/trục/đường/viền (tự hợp dark mode); bảng màu cố định — xám `#9e9e9e` trung tính, xanh `#42a5f5`/`#1e88e5` đối tượng chính, đỏ `#e53935` phần đang hỏi, vàng `#ffb300` nhánh phụ/gate, lục `#43a047` đầu ra — tối đa 3 màu nhấn, cùng nghĩa cùng màu xuyên suốt deck; nhãn panel `(a) (b)` in đậm trong SVG; cấu trúc lặp (nhiều cây, nhiều expert) sinh bằng vòng lặp Python. Primitives HTML trong CSS build script (`.flow/.step`, `.row/.node`, `.tbl`, `.mtx`) là tiện ích cho chuỗi bước/bảng đơn giản, không bắt buộc. Vẽ schematic từ ý của sách, ghi "schematic of Figure X-Y" nếu phỏng theo, không sao chép hình gốc.

**Gắn vào đâu:** mặt sau thẻ qa/concept/contrast; với khái niệm trọng tâm thêm thẻ qa tag `diagram` có mặt trước là sơ đồ **không nhãn** (A/B/C). **Không bao giờ gắn vào cloze** — hình lộ đáp án.

**Cấm trong SVG `<text>`:** tag HTML (`<b> <i> <sub> <sup> <span>` là breakout tag — parser đóng luôn `<svg>`, chữ tràn ra thành đáp án; đã xảy ra ở DLRS) và MathJax (không render). Dùng entity/unicode (`&sup2; &ne; &rarr; σ ₁`) hoặc `font-style`/`font-weight` attribute. Nhãn không đè trục; font ≥ 10px.

## Công thức trong thẻ (LaTeX/MathJax) — mẫu: `references/formula-examples.md`

Anki render MathJax sẵn. Chỉ `\( … \)` inline và `\[ … \]` display (một dòng riêng); **không** `$…$`, **không** `[latex]`/`[$]` (cần TeX cài máy, sinh media). Lệnh chuẩn: `\frac \sum \sqrt \hat \bar \mathbf \mathsf{T} \cdot \lVert \rVert \text{} \sigma \log \exp \in`.

- Mọi công thức sách đưa ra → **một thẻ một công thức**, tag `formula`; ký hiệu/biến trong câu chữ viết inline (`\(k\)`, `\(\mathbf w_i\)`), không viết `w_i` bằng chữ thường. Số liệu thuần ("12%") viết chữ, tag `numbers`. Viết theo ký hiệu của sách.
- Kiểu thẻ: *viết công thức* (front hỏi, back = `\[ \]` + định nghĩa từng ký hiệu + tại sao); *đọc công thức* (front cho `\[ \]` không tên, hỏi là gì / từng term làm gì — chỉ cho công thức trọng tâm); `contrast` cho công thức dễ nhầm (cosine vs Pearson); `cloze` một term; công thức + hình bổ trợ nhau (hình cho trực giác, MathJax cho chính xác, công thức đặt ngoài SVG).
- Viết trong generator bằng **raw string** `r"…"` (chuỗi thường phải `\\(`, dễ sai). `<` đứng trước chữ cái trong công thức mở tag HTML → `\lt \le`. Tránh `\begin{aligned}`; mỗi công thức một `\[ \]`. Inline ≤ ~110 ký tự, dài hơn → display hoặc chẻ thẻ. Trong cloze, `}}` của LaTeX đóng cloze sớm → `} }`.
- Preview: `scripts/preview_diagrams.py` tự lấy MathJax (npm local dưới `~/.cache/book-flashcards`, CDN bị chặn trong container). Công thức hiện raw trong PNG = lỗi cú pháp.

## Nhiều chương trong một lần gọi

Lỗi hệ thống dễ mắc nhất là **nén**: chia "ngân sách" cho mỗi chương rồi viết thẻ tóm tắt nhiều bullet. Đã xảy ra: batch 13 chương ra 0.3–1.2 thẻ/trang so với 2.0–4.6 khi làm từng chương.

1. Mỗi chương là một pass trọn vẹn, tuần tự (đọc → soạn kèm sơ đồ + công thức → lint → preview → build) rồi mới sang chương kế. Không đọc gom nhiều chương rồi viết một thể.
2. Lint mật độ và số sơ đồ so với các chương đã có trước khi build; thấp hơn ~nửa trung bình mà không giải thích được → đọc lại chương, bổ sung.
3. Atomicity: qa/concept ≥3 bullet là fact độc lập → chẻ hoặc cloze (lint báo).
4. Quá lớn cho một phiên (~5 chương/phiên) → dừng sau một chương hoàn chỉnh, ghi tiến độ vào README deck, báo Sơn tiếp ở lượt sau.

## Verification trước khi báo cáo

1. `lint_cards.py` → `lint OK`; bảng thẻ/sơ đồ/công thức/cloze theo chương in ra, chương mới lệch hẳn phải được giải thích.
2. Preview PNG light + dark đã **nhìn** cho mọi thẻ có `<svg`/`.diag`/`\(`.
3. Build in `OK - no problems found.`; mở `.apkg` (zip → `collection.anki2`) đếm notes và tên deck.
4. Tiến độ + offset trang + chương còn lại ghi vào README deck. Skill chỉ cập nhật + đóng gói nếu qua được câu hỏi ở mục "Cập nhật skill chỉ khi có bài học thật sự mới"; thường là không.

## Import Anki

Import đè cùng file `.apkg` sau mỗi lần build; note khớp theo GUID nên cập nhật tại chỗ. *Import any learning progress* TẮT, *Update notes* = If newer. Note type `Book Content (Basic)` / `Book Content (Cloze)` dùng chung mọi deck sách — không đổi danh sách trường. MathJax render bằng engine sẵn của Anki.