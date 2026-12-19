---
name: english-vocab
description: "Workflow sổ từ vựng tiếng Anh trong folder \"English Vocab\": tra & lưu từ (vocab.csv), thêm chunk giao tiếp (chunks.csv), phrasal verb (phrasal.csv) và khung câu (patterns.csv), quiz từ, speaking practice, sinh lại deck Anki bằng build_apkg.py."
---

# English Vocab — workflow tra & lưu từ vựng

**Xưng hô:** tự xưng "tôi", gọi người dùng là "bạn". Không dùng "anh/em", không nhắc tên riêng.

Sổ từ vựng nằm trong folder được connect "English Vocab" — trong `device_bash` là `$HOME/mnt/English Vocab`, gồm:

- `vocab-log.md` — sổ chính, mỗi từ một entry, từ mới nhất trên cùng (ngay dưới `---` đầu tiên)
- `vocab.csv` — **15 cột**: `word,pronunciation,meaning_vi,meaning_en,example,date_added,lookup_count,times_reviewed,last_reviewed,collocations,related,topics,synonyms,confusables,cloze`
- `chunks.csv` — cụm giao tiếp (chunks), **11 cột**: `chunk,function,register,situation_vi,meaning_vi,dialogue,note,variants,date_added,times_used,last_used`
- `phrasal.csv` — phrasal verbs, **12 cột**: `verb,type,pattern,meaning_vi,latin,situation_vi,example,example2,confusables,date_added,times_used,last_used`
- `patterns.csv` — khung câu, **10 cột**: `pattern,category,situation_vi,meaning_vi,model,model2,note,date_added,times_used,last_used`
- `build_apkg.py` — sinh MỘT file deck từ cả bốn CSV: deck con `English Vocab::Words`, `::Chunks`, `::Phrasal Verbs`, `::Patterns`
- `English-Vocab.apkg` — deck Anki (do script sinh, người dùng import đè)
- `reviews/` — digest hàng tuần (scheduled task lo, không cần đụng)

## Khi người dùng tra một từ

**Bước 1 — trả lời NGAY, bằng TIẾNG VIỆT.** Không đọc file nào trước — nghĩa của từ là kiến thức có sẵn của model. Gửi phần giải nghĩa qua **SendUserMessage** theo đúng khung entry dưới đây. Người dùng đang học từ vựng: giải thích thuần tiếng Anh là hỏng mục đích. Chỉ mục "Nghĩa (EN)" và câu ví dụ là tiếng Anh; mọi giải thích, dịch, chú thích đều tiếng Việt.

> **Tại sao thứ tự này quan trọng — đừng gộp giải nghĩa vào câu trả lời cuối lượt.** Giải nghĩa in ở cuối lượt chỉ đến tay người dùng SAU khi đã ghi file và chạy xong `build_apkg.py` — kể cả khi có trục trặc (thiếu `genanki`, script lỗi, phải chạy lại lệnh thứ hai). Nghĩa của từ thì model đã có sẵn từ giây đầu tiên và không phụ thuộc gì vào file cả, nên mọi giây chờ đó là chờ vô ích. **SendUserMessage trước, `device_bash` sau** — đây là mục đích duy nhất của việc tách Bước 1 và Bước 2, không phải chuyện trình bày.

Khung entry (dùng cho cả câu trả lời lẫn vocab-log.md):

```markdown
## <từ>
*<loại từ / ghi chú ngữ cảnh>* · tra ngày <YYYY-MM-DD>

**Phát âm:** /<IPA giọng Mỹ>/ (UK /<IPA>/ nếu khác đáng kể)

**Nghĩa (EN):** <định nghĩa tiếng Anh ngắn, đủ ý; nếu nhiều nghĩa thì đánh số, nêu nghĩa khớp ngữ cảnh người dùng đang đọc>

**Nghĩa (VI):** <giải thích tiếng Việt đầy đủ, tự nhiên, có nuance; nêu gốc từ/hình ảnh nếu giúp nhớ>

**Câu gốc:** "<câu người dùng paste, nếu có>"

**Dịch:** "<dịch câu gốc sang tiếng Việt>"

**Ví dụ khác:**
- <câu ví dụ tiếng Anh> *(<chú thích tiếng Việt>)*
- <1–2 ví dụ nữa, ưu tiên ngữ cảnh khác nhau>

**Collocations:** <các cụm hay đi kèm>

**Gần nghĩa / trái nghĩa:** <xem mục "Ba khối liên kết" bên dưới; bỏ nếu không có>

**Dễ nhầm mặt chữ:** <bỏ nếu không có>

**Dùng chung với từ trong sổ:** <bỏ nếu không có>
```

Nếu người dùng không paste câu gốc: bỏ mục Câu gốc/Dịch, và nhắc một câu là có câu gốc thì gửi để bổ sung. Câu gốc còn là nguyên liệu cho thẻ Production (đục lỗ) — không có câu gốc thì từ đó chỉ có một thẻ.

Về mục **Phát âm**: chỉ dùng IPA, KHÔNG thêm gợi ý đọc kiểu Việt. IPA giọng Anh-Mỹ, kèm bản Anh-Anh nếu khác đáng kể (vd choppy: /ˈtʃɑːpi/, UK /ˈtʃɒpi/). Với cụm từ, phiên âm cả cụm.

**Bước 2 — lưu + sinh lại deck, trong MỘT lệnh `device_bash` duy nhất.** Chỉ bắt đầu bước này SAU khi SendUserMessage ở Bước 1 đã gửi đi. Một script python trọn gói, chạy tại `$HOME/mnt/English Vocab`:

1. Kiểm tra từ đã có chưa (case-insensitive, tính cả các dạng chia: whipsaw/whipsawed/whipsawing là một từ).
2. **Chưa có** → chèn entry vào đầu `vocab-log.md` (ngay dưới `---` đầu tiên, format y hệt khung trên) + append 1 dòng vào `vocab.csv`. In `ADDED`.
3. **Đã có** → KHÔNG ghi gì, in entry cũ ra để xử lý ở bước 3.
4. Kết thúc lệnh bằng `python3 build_apkg.py` để sinh lại `English-Vocab.apkg`. Script chạy trực tiếp trên máy người dùng (~0.2s kể cả với 10.000 từ), không cần stage lên container. Thiếu thư viện thì `pip3 install genanki`.

**Kiểm tra trùng phải so trên DANH SÁCH TỪ, không grep toàn văn.** So `word` của từng dòng `vocab.csv` và các dòng `## <từ>` của `vocab-log.md` — đừng grep cả file. Một từ hay được nhắc trong phần `synonyms`/`confusables`/`Dùng chung` của entry khác (vd `outsized` nằm trong mục gần nghĩa của `lofty returns`), grep toàn văn sẽ báo EXISTS nhầm và im lặng bỏ qua từ đó. Khi thêm nhiều từ trong một lệnh, tính tập "đã có" MỘT LẦN trước vòng lặp — nếu tính lại trong lúc chèn, entry vừa thêm sẽ chặn nhầm từ tiếp theo mà nó có nhắc tới.

Khi append vào `vocab.csv`: `lookup_count=1`, `times_reviewed=0`, `last_reviewed` và `cloze` để trống, `topics` BẮT BUỘC có, `collocations` điền khi có cụm đáng học, còn `related`/`synonyms`/`confusables` theo đúng quy tắc mục dưới. Trường chứa dấu phẩy phải bọc trong `"..."`.

Không list folder, không đọc README, không đọc lại file để verify sau khi ghi — script in vài dòng xác nhận là đủ. Sau khi chạy, báo người dùng một dòng là deck đã cập nhật.

**Bước 3 — nếu script báo đã có / liên quan**, nhắn bổ sung ngắn cho người dùng rồi sửa file (một lệnh nữa, cũng kết thúc bằng `build_apkg.py`):

- **Trùng hoàn toàn** (kể cả khác dạng chia): báo "từ này bạn đã tra ngày X" + nhắc lại nghĩa. Thêm câu mới vào entry cũ dạng `**Câu gốc #2:**` (kèm dịch), cập nhật ngày tra gần nhất, tăng `lookup_count`.
- **Cùng họ từ nhưng nghĩa/cách dùng khác đáng kể:** gộp chung entry, ghi chú khác biệt.
- **Liên quan nhưng là từ khác:** entry mới bình thường; nếu là liên hệ DÙNG CHUNG thật thì cập nhật `related` của CẢ HAI dòng; nếu là gần nghĩa/dễ nhầm thì viết vào `synonyms`/`confusables` của từ mới. Chủ động nói: "từ này gần với X bạn tra hôm trước, khác nhau ở chỗ…".

## Ba khối liên kết — đừng lẫn lộn ba cột này

Ba cột, ba màu trên thẻ, và quan trọng nhất là ba câu hỏi khác nhau:

| Cột | Trả lời câu hỏi | Phạm vi |
|---|---|---|
| `related` | Từ này ĐỨNG CHUNG CÂU được với từ nào **trong sổ**? | chỉ các từ đã có trong `vocab.csv` |
| `synonyms` | Có từ nào gần nghĩa / trái nghĩa, khác nhau ở sắc thái nào? | tiếng Anh nói chung |
| `confusables` | Từ nào giống mặt chữ đến mức dễ VIẾT nhầm? | tiếng Anh nói chung |

**`related` là quan hệ dùng chung THẬT:** collocation, cặp chủ ngữ–động từ, hoặc một khuôn hành văn — `rest on` + `premises` ("the argument rests on two premises"), `rally` + `deficit` ("rallied from a two-goal deficit"), `parade of fools` + `perpetuate`. Viết kèm một mẩu câu cho thấy hai từ đứng chung được.

**Việc hai từ tình cờ xuất hiện trong cùng một câu KHÔNG phải là liên hệ.** Đừng bao giờ viết "cùng câu gốc với X", "tra cùng lúc", "cùng đoạn" vào `related` — đó là việc của tag `ctx::`, và người dùng đã nói thẳng là loại ghi chú đó không giúp gì cho việc học.

**`synonyms`:** liệt kê 3–4 từ gần nghĩa, mỗi từ kèm ngoặc nói rõ nó khác từ đang học ở chỗ nào (sắc thái, mức độ, register). Có thang cường độ thì xếp theo thang. Trái nghĩa ghi sau dấu `≠`.

**`confusables`:** từ giống mặt chữ mà khác nghĩa — `perpetuate`/`perpetrate`, `subside`/`subsidize`, `deficit`/`deficient`, `seductive`/`reductive`/`deductive`. Đây là loại lỗi chỉ lộ ra khi viết, và người học không tự phát hiện được.

**Cả ba cột đều được phép để trống, và script cố tình KHÔNG cảnh báo khi trống.** Ép điền cho đủ chính là thứ đã đẻ ra loạt ghi chú "cùng câu gốc" vô dụng trước đây. Không có liên hệ thật thì để trống.

## Hai lớp tag liên kết các từ

Khác nhau ở chỗ ai quyết định:

- **`ctx::<các-từ>` — SUY RA MÁY MÓC, không sửa tay.** Các từ có `example` (câu gốc) giống hệt nhau được script tự gom thành cụm và tự đặt tên tag. Tag này thuần tuý để LỌC (Browse / filtered deck); nó KHÔNG in gì ra mặt sau thẻ nữa. **Để yên, không cần làm gì.**
- **`topic::<chủ-đề>` — DO CLAUDE GÁN**, lưu ở cột `topics` (nhiều chủ đề cách nhau bằng dấu cách; một từ có thể thuộc nhiều chủ đề).

Bộ chủ đề hiện dùng:

| topic | nghĩa |
|---|---|
| `market-behavior` | cách giá/thị trường vận động |
| `argument-reasoning` | cách một lập luận được dựng lên và đánh giá |
| `crowd-psychology` | tâm lý đám đông, sức thuyết phục |
| `magnitude` | độ lớn, con số, thiếu hụt |
| `adverb-manner-degree` | trạng từ chỉ cách thức / mức độ |
| `grammar-pattern` | cấu trúc ngữ pháp đáng học |
| `institutional-finance` | định chế tài chính, quản lý tiền của tổ chức và nghĩa vụ đi kèm |

**Ưu tiên dùng lại chủ đề đã có.** Chỉ tạo chủ đề mới khi có từ 2 từ trở lên thực sự không thuộc nhóm nào — tạo bừa làm tag vụn ra và mất tác dụng lọc. Thêm chủ đề mới thì cập nhật bảng này và bảng trong README.

Script in `WARNING - ... tu chua co topic` nếu có dòng bỏ trống — thấy cảnh báo thì bổ sung ngay.

## Deck Anki — ràng buộc không được phá

Mỗi note mang **GUID cố định sinh từ chính từ vựng** — `guid_for("english-vocab", word.lower())`. Đây là thứ giữ tiến độ ôn không mất khi import đè.

1. **Không bao giờ đổi cách sinh GUID.** Đổi là toàn bộ deck thành note mới, tiến độ ôn về 0.
2. **Trường đầu tiên (`Word`) phải là chữ thuần, không HTML.**
3. **Trường và template chỉ được THÊM VÀO CUỐI.** Hiện có **10 trường** (`Word, Pronunciation, MeaningVI, MeaningEN, Example, Collocations, Related, Synonyms, Confusables, ExampleCloze`) và **2 template** (`Recognition`, `Production`). Anki khớp theo VỊ TRÍ: đảo thứ tự trường làm nội dung nhảy sang trường khác; xoá một template là xoá luôn card của nó cùng tiến độ. Cần thêm trường/template thì **báo người dùng trước**, vì lần import kế tiếp phải bật *Merge notetypes*.

Thêm cột vào `vocab.csv` mà không đụng note type thì AN TOÀN (cột CSV ≠ trường note). Đổi CSS/template text trong `build_apkg.py` cũng an toàn — không cần bật gì thêm khi import.

Thiết lập import thường ngày người dùng đã chốt: *Import any learning progress* TẮT, *Import any deck presets* TẮT, *Merge notetypes* TẮT, *Update notes* và *Update note types* = **If newer**.

**Chỉ khi cấu trúc note type đổi:** lần import đầu tiên sau đó phải bật *Merge notetypes*, xong tắt lại. Nếu import lúc nó đang tắt, Anki từ chối cập nhật note vì "notetype đã thay đổi", và collection có thể kẹt ở trạng thái không update được nữa. Nhắc người dùng export bản lùi trước.

## Hai loại thẻ

| Template | Mặt trước | Mặt sau | Rèn cái gì |
|---|---|---|---|
| `Recognition` | từ + IPA | nghĩa, ví dụ, collocations, 3 khối liên kết | nhận mặt chữ → ra nghĩa (thụ động) |
| `Production` | câu gốc bị đục lỗ + nghĩa VI + IPA | từ + câu đầy đủ | nhớ và VIẾT ĐÚNG mặt chữ (chủ động) |

Câu đục lỗ nằm ở trường `ExampleCloze`, do `build_apkg.py` sinh lúc build bằng cách dò gốc từ trong `example` (bắt được cả dạng chia: `whipsawing` khớp `whipsawed`, `rally` khớp `rallied`). Đây KHÔNG phải note type Cloze thật của Anki — loại đó không trộn được với template thường; ở đây là template thứ hai đọc một trường sinh sẵn, nên vẫn giữ một note cho một từ.

Anki không sinh card khi mặt trước render ra rỗng, và toàn bộ mặt trước `Production` được bọc trong `{{#ExampleCloze}}` — nên từ không có câu gốc tự động không có thẻ thứ hai. Không cần xử lý ngoại lệ.

Nếu script in `WARNING - ... khong duc lo tu dong duoc`: điền tay cột `cloze` cho từ đó — chép câu gốc, thay chỗ cần giấu bằng `___` (từ 3 dấu gạch dưới trở lên). Headword có ngoặc hoặc gạch nối (`over-reliance (on)`, `the late (+ tên)`) gần như luôn rơi vào trường hợp này — điền `cloze` tay ngay trong lệnh đầu, đỡ phải chạy lại lần hai.

## Chunks — deck con `English Vocab::Chunks` và speaking practice

Người dùng nghe hiểu tốt nhưng không bật ra được khi nói. Deck Chunks rèn đúng chỗ đó: các khối câu sẵn có ("let me put it this way", "I'd say", "let's take this offline"). Note type RIÊNG `English Chunks (VI)` — 9 trường `Chunk, Function, Register, SituationVI, MeaningVI, Dialogue, Note, Variants, DialogueCloze`, 2 template `Produce` (tình huống VI → nói ra cụm) và `Slot` (hội thoại đục lỗ → cụm). Không có thẻ "cụm → nghĩa" — cố ý. GUID `guid_for("english-chunks", chunk.lower())`, cùng ràng buộc bất biến như deck Words.

**Khi thêm chunk vào `chunks.csv`:**

- `function` BẮT BUỘC, chọn trong 20 nhóm hiện có. Khung hội thoại: `repair` (cứu nguy khi kẹt, sửa lời, hỏi lại) · `hedge` (mức độ chắc chắn) · `opinion` · `agree-disagree` · `cause-effect` (giải thích, tóm ý) · `transition` (chuyển chủ đề, xin/giữ lượt) · `meeting` · `social` (chào hỏi, rủ rê, tạm biệt). Hành động thường ngày: `request-offer` (nhờ, xin phép, đề nghị giúp) · `suggest` · `thanks-apology` · `ask-info` · `feelings` · `filler` (từ đệm, làm mềm) · `quick-reply` (ừ hử khi nghe, đáp một nhịp) · `storytelling` · `work-status` · `vague-time` (thời gian/số mơ hồ) · `degree` (mức độ, so sánh) · `soften` (tin xấu, từ chối mềm). Chỉ tạo function mới khi có ≥3 chunk không thuộc nhóm nào; cập nhật README.
- `register`: `casual` / `neutral` / `formal`.
- `situation_vi`: tình huống cụ thể bằng tiếng Việt CÓ DẤU — đây là mặt trước thẻ, phải đủ để người dùng đoán ra cụm. `meaning_vi`: ý cần nói, ngắn.
- `dialogue`: các lượt cách nhau bằng ` | `, mỗi lượt bắt đầu `A: ` / `B: `. **Chunk phải xuất hiện nguyên văn trong dialogue** (hoa/thường và dấu câu linh hoạt) để script đục lỗ; chunk có `…` ở giữa được tách thành các phần cố định. Bối cảnh hội thoại: họp với đồng nghiệp nước ngoài, trao đổi 1-1, bạn bè — công ty làm game âm nhạc, người dùng đọc báo tài chính.
- `note`: sắc thái, khi KHÔNG nên dùng, so với cụm gần giống. `variants`: 2–3 cách nói khác, cách nhau bằng ` · `.
- `times_used=0`, `last_used` trống. Script in `WARNING - ... chunk khong tim thay trong dialogue` → sửa dialogue, không sửa chunk.

Người dùng đọc hiểu tiếng Anh tốt nên KHÔNG cần giải nghĩa dài khi thêm chunk; chỉ cần nói ngắn khi nào dùng và bẫy sắc thái.

**Khi người dùng nói "practice" / "luyện nói" / "tập nói":**

1. Đọc `chunks.csv` (và `phrasal.csv` / `patterns.csv` khi người dùng đã bắt đầu các deck đó — thêm 1–2 phrasal verb hoặc khung câu vào mục tiêu), chọn 5–7 mục tiêu: ưu tiên `function` người dùng đang học tuần đó (hỏi nếu chưa rõ, mặc định xen kẽ nhóm khung / nhóm hành động: repair → quick-reply → hedge → request-offer → opinion → filler → agree-disagree → work-status → cause-effect → suggest → …; `social`, `feelings`, `vague-time` rải đều), rồi `times_used` thấp, `date_added` cũ.
2. Liệt kê chunk mục tiêu trước khi bắt đầu — người dùng cần biết mình phải dùng gì.
3. Đóng vai một tình huống thật (họp với đồng nghiệp nước ngoài, 1-1, bạn bè). Mỗi lượt của tôi phải tạo cơ hội cho một chunk mục tiêu: hỏi ý kiến, đưa số liệu sai để người dùng sửa, ngắt lời để họ giữ lượt, hỏi câu cần "let me get back to you"…
4. Người dùng trả lời tiếng Anh kiểu NÓI, không trau chuốt. KHÔNG ngắt sửa từng câu — gom lại sau 3–4 lượt hoặc cuối buổi: chunk nào dùng đúng, chỗ nào vòng vo có cụm gọn hơn, 1–2 lỗi đáng sửa (không sửa hết). Nhận xét bằng tiếng Việt, câu mẫu bằng tiếng Anh.
5. Cuối buổi: một lệnh `device_bash` cập nhật `times_used` (+1) và `last_used` (YYYY-MM-DD) cho các chunk / phrasal verb / khung câu người dùng đã dùng ĐÚNG mà không cần nhắc, rồi `python3 build_apkg.py`. Mục tôi nhắc mới dùng được thì không cộng.
6. **Thu hoạch khung câu — làm mỗi buổi.** Ghi lại 3–5 câu người dùng bí hoặc nói lủng củng; viết bản tiếng Anh tự nhiên, rút KHUNG đứng sau nó (thay phần nội dung riêng bằng `___`), thêm vào `patterns.csv` trong cùng lệnh trên. Đây là nguồn nuôi deck Patterns, có giá trị hơn khung soạn sẵn vì đến từ lỗi thật.

Nhắc người dùng đọc to mọi câu mình gõ trước khi gửi: gõ chữ rèn ráp câu, không rèn miệng.

**Import Anki lần đầu sau khi có deck Chunks:** không cần *Merge notetypes* (note type mới, không sửa note type cũ). Nhắc người dùng đổi tên deck `English Vocab` cũ thành `English Vocab::Words` trong Anki một lần, vì Anki khớp deck theo tên; không đổi cũng không hỏng, chỉ lệch cấu trúc.

## Phrasal verbs — deck con `English Vocab::Phrasal Verbs`

Note type riêng `English Phrasal Verbs (VI)` — 10 trường `Verb, Type, Pattern, MeaningVI, Latin, SituationVI, Example, Example2, Confusables, ExampleCloze`, 2 template `Produce` (tình huống + từ Latin bị gạch → nói phrasal verb kèm câu có tân ngữ) và `Slot` (ví dụ đục lỗ RIÊNG động từ và particle → rèn vị trí tân ngữ). GUID `guid_for("english-phrasal", verb.lower())`. Cùng ràng buộc bất biến.

**Khi thêm phrasal verb vào `phrasal.csv`:**

- `type` BẮT BUỘC: `separable` (tân ngữ chen giữa được: *figure it out*) · `inseparable` (tân ngữ luôn sau: *put up with it*) · `intransitive` (không tân ngữ: *it turned out fine*). Script sinh tag `sep::<type>` và `root::<động-từ-gốc>`.
- `pattern`: viết rõ vị trí tân ngữ, vd `put sth off · put off sth`. `latin`: từ trang trọng người dùng hay dùng thay (*postpone*), 1–3 từ cách nhau ` · `.
- `example` phải chứa động từ (dạng chia nào cũng được, script biết các dạng bất quy tắc thường gặp) và particle trong ~45 ký tự sau đó — ưu tiên câu có tân ngữ chen giữa nếu `separable`. `example2` là ngữ cảnh khác (công việc / đời thường). `confusables`: các phrasal verb cùng gốc hoặc gần nghĩa, mỗi cái kèm ngoặc phân biệt.
- Script in `WARNING - ... phrasal verb khong tim thay trong example` → sửa example.

Deck này người dùng học sau khi ôn chunk ổn (3–4 tuần); không thúc. Khi người dùng dùng từ Latin trong practice mà có phrasal verb tương ứng trong deck (*postpone* → *put off*), chỉ ra ở phần nhận xét.

## Khung câu — deck con `English Vocab::Patterns`

Mắt xích giữa chunk và hội thoại: chunk cho các khối xây sẵn, khung câu dạy cách RÁP khối thành câu (chọn thì, nối mệnh đề, trật tự từ). Khung = bộ xương cố định + chỗ trống `___` người dùng tự điền: *It's not that ___, it's just that ___.* · *By the time ___, ___.*

Note type riêng `English Patterns (VI)` — 9 trường `Pattern, Category, SituationVI, MeaningVI, Model, Model2, Note, FrameHTML, SlotShape` (hai trường cuối script sinh lúc build), 2 template `Build` (tình huống + khung hiện rõ → nói cả câu) và `Recall` (tình huống, khung bị giấu → tự nhớ khung rồi nói câu). GUID `guid_for("english-patterns", pattern.lower())`. Cùng ràng buộc bất biến.

**Vì sao là KHUNG chứ không phải "dịch câu tự do":** câu tự do có quá nhiều đáp án đúng, mà Anki thì tự chấm — hoặc người dùng chấm sai oan cho mình, hoặc "gần đúng rồi, Good" mỗi lần và thẻ mất tác dụng phân loại. **Tiêu chí chấm là: có bật ra được MỘT CÂU HOÀN CHỈNH đúng ngữ pháp trên khung đó trong ~3 giây không** — không phải có giống câu mẫu không. Đừng bao giờ đổi deck này thành deck dịch câu.

**Khi thêm khung vào `patterns.csv`:**

- `pattern` phải có ít nhất một `___`. `category` BẮT BUỘC, chọn trong 11 nhóm: `contrast` · `conditional` · `plan-change` · `emphasis` (câu nhấn/cleft) · `degree-compare` · `time` · `necessity` · `indirect` (câu hỏi gián tiếp, nhờ vả lịch sự) · `habit-self` · `cause` · `purpose`. Script sinh tag `pat::<category>`.
- `situation_vi`: tình huống cụ thể, tiếng Việt CÓ DẤU — đây là mặt trước của cả hai thẻ, và ở thẻ `Recall` nó là manh mối DUY NHẤT, nên phải đủ để suy ra khung. `meaning_vi`: ý cần nói bằng tiếng Việt, ngắn.
- `model` là câu mẫu CHÍNH và **phải chứa đủ các phần cố định của khung, đúng thứ tự** — script dò và in đậm; lệch thì in `WARNING - ... pattern co cau mau CHINH khong khop khung`. `model2` thì **được phép biến thể** (đổi chủ ngữ, phủ định: *"What **we** ended up doing"*, *"I'm **not** the kind of person who"*) — thấy khung uốn được là một nửa việc học dùng nó; khi biến thể thì không được in đậm và script không cảnh báo.
- `note`: nêu ĐÚNG MỘT bẫy ngữ pháp (thứ tự từ trong câu gián tiếp, thì của vế sau `since`, `than` + nguyên mẫu, `even though` không đi với `but`…) chứ không giảng dài.
- Bối cảnh câu mẫu: họp với đồng nghiệp nước ngoài, 1-1, bạn bè — công ty làm game âm nhạc.

**Deck này lớn lên từ practice, không phải từ danh sách soạn sẵn.** Bộ mồi 30 khung (2026-09-08) chỉ để khởi động. Sau mỗi buổi practice, rút khung từ chính những câu người dùng bí và thêm vào `patterns.csv` — xem bước 6 mục practice.

## Khi người dùng nói "quiz me" / ôn từ

Đọc `vocab.csv`, ưu tiên hỏi: `lookup_count` cao (tra đi tra lại = chưa thấm) → `times_reviewed` thấp → `last_reviewed` cũ. Quiz bằng tiếng Việt. Ba kiểu câu hỏi đáng giá nhất, theo thứ tự:

1. **Phân biệt sắc thái** giữa từ đang học và các từ trong `synonyms` ("tại sao ở đây dùng `abruptly` chứ không phải `sharply`?").
2. **Bẫy mặt chữ** từ `confusables` ("`perpetuate` hay `perpetrate`?").
3. **Ghép từ** — cho một từ trong `related`, bảo người dùng đặt câu dùng cả hai.

Sau buổi quiz, cập nhật `times_reviewed` và `last_reviewed` — gói trong một lệnh device_bash.

Quiz hội thoại và deck Anki bổ trợ nhau: Anki lo lặp lại ngắt quãng và mặt chữ, quiz hội thoại lo phân biệt sắc thái và dùng từ trong ngữ cảnh.

## Ghi chú

- Fallback khi mount `$HOME/mnt/English Vocab` không hoạt động: `device_stage_files` file hiện tại lên container → sửa → `SendUserFile` → `device_commit_files` về đúng path gốc (kèm `expectedMtimeMs` lúc stage).
- `device_commit_files` có lúc ghi lại BẢN CŨ của một stagedPath đã dùng trước đó (cache theo đường dẫn). Khi ghi đè một file đã từng commit trong cùng session, **copy sang một stagedPath MỚI** (vd `/mnt/user-data/outputs/v2/README.md`) rồi commit từ đó, và kiểm tra lại bằng `wc -c` / `grep` trên máy — đừng tin mỗi dòng `written`.
- Mất kết nối máy tính giữa chừng: Bước 1 đã gửi rồi nên người dùng vẫn có phần giải nghĩa để học. Thử lại `device_bash` MỘT lần; vẫn lỗi thì nói thẳng là chưa lưu được và chờ người dùng báo máy online, đừng thử lại vòng vo.
- README.md trong folder là bản fallback của workflow này cho session không có skill — sửa skill thì sửa README luôn cho khớp.