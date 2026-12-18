# Lập Hồ sơ Thủ tục Hành chính Thẩm duyệt Nghiệm thu PCCC và Đủ điều kiện An ninh Trật tự

> **Nhóm chuyên môn:** Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính | **Kho độc lập:** `vbc-official/vn-thu-tuc-pccc-an-ninh-trat-tu` | **Giấy phép:** MIT

Hướng dẫn lập hồ sơ quản lý PCCC tại cơ sở, thẩm duyệt/nghiệm thu PCCC và xin Giấy chứng nhận đủ điều kiện về an ninh trật tự cho ngành nghề kinh doanh có điều kiện.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập Hồ sơ Thủ tục Hành chính Thẩm duyệt Nghiệm thu PCCC và Đủ điều kiện An ninh Trật tự** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 2 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 2 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 2 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp mở văn phòng lớn, kho bãi, nhà xưởng, khách sạn, karaoke hoặc ngành nghề có điều kiện về ANTT.
- Cần chuẩn bị bộ hồ sơ PCCC nộp cơ quan Cảnh sát PCCC & CNCH qua Cổng dịch vụ công.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `vn-thu-tuc-pccc-an-ninh-trat-tu` để thực hiện: Lập Hồ sơ Thủ tục Hành chính Thẩm duyệt Nghiệm thu PCCC và Đủ điều kiện An ninh Trật tự."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập Hồ sơ Thủ tục Hành chính Thẩm duyệt Nghiệm thu PCCC và Đủ điều kiện An ninh Trật tự."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập Hồ sơ Thủ tục Hành chính Thẩm duyệt Nghiệm thu PCCC và Đủ điều kiện An ninh Trật tự."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Phòng cháy, chữa cháy và cứu nạn, cứu hộ và các Nghị định hướng dẫn hiện hành.
- Nghị định 96/2016/NĐ-CP và Nghị định 56/2023/NĐ-CP về điều kiện an ninh trật tự.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại hình cơ sở** | Nhà xưởng, kho hàng, văn phòng, cơ sở lưu trú hoặc ngành nghề ANTT. |
| **Quy mô diện tích & Khối tích** | Diện tích sàn (m2), số tầng và khối tích công trình (m3). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Loại hình cơ sở": "<Nhà xưởng, kho hàng, văn phòng, cơ sở lưu trú ho>",
  "Quy mô diện tích & Khối tích": "<Diện tích sàn (m2), số tầng và khối tích công tr>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân loại đối tượng quản lý PCCC và ANTT
  - Xác định cơ sở thuộc diện phải lập hồ sơ quản lý PCCC hay phải thẩm duyệt, nghiệm thu thiết kế PCCC.
  - Kiểm tra mã ngành kinh doanh có thuộc danh mục phải xin Giấy chứng nhận ANTT hay không.

### Bước 2: Chuẩn bị hồ sơ và nộp qua Cổng dịch vụ công Bộ Công an
  - Lập phương án chữa cháy cơ sở, quyết định thành lập đội PCCC cơ sở và sổ theo dõi huấn luyện.
  - Nộp hồ sơ trực tuyến kèm bản vẽ/tài liệu theo đúng quy định.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Không đưa công trình thuộc diện phải nghiệm thu PCCC vào hoạt động khi chưa có văn bản chấp thuận kết quả nghiệm thu.
- Định kỳ kiểm tra phương tiện PCCC và diễn tập phương án chữa cháy theo quy định.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Thuê kho xưởng chưa được nghiệm thu PCCC dẫn đến bị đình chỉ hoạt động.
- [!] Thiếu lý lịch tư pháp/khai báo người chịu trách nhiệm về ANTT.

### Checklist đầu ra bắt buộc
- [ ] Bộ hồ sơ PCCC cơ sở hoặc hồ sơ xin cấp GCN đủ điều kiện ANTT
- [ ] Bảng kiểm an toàn lối thoát nạn và thiết bị PCCC định kỳ

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/vn-thu-tuc-pccc-an-ninh-trat-tu.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\vn-thu-tuc-pccc-an-ninh-trat-tu` (Windows) hoặc `~/.gemini/config/plugins/vn-thu-tuc-pccc-an-ninh-trat-tu` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/vn-thu-tuc-pccc-an-ninh-trat-tu/` vào `.agents/skills/vn-thu-tuc-pccc-an-ninh-trat-tu` hoặc `.claude/skills/vn-thu-tuc-pccc-an-ninh-trat-tu`.

### Cấu trúc tệp trong Repository
```text
vn-thu-tuc-pccc-an-ninh-trat-tu/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/vn-thu-tuc-pccc-an-ninh-trat-tu/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
