#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "511",
  "slug": "vn-thu-tuc-pccc-an-ninh-trat-tu",
  "title": "Lập Hồ sơ Thủ tục Hành chính Thẩm duyệt Nghiệm thu PCCC và Đủ điều kiện An ninh Trật tự",
  "description": "Hướng dẫn lập hồ sơ quản lý PCCC tại cơ sở, thẩm duyệt/nghiệm thu PCCC và xin Giấy chứng nhận đủ điều kiện về an ninh trật tự cho ngành nghề kinh doanh có điều kiện.",
  "category": "Văn bản Hành chính NĐ 30/2020, Hợp đồng & Thủ tục Hành chính",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Loại hình cơ sở",
      "detail": "Nhà xưởng, kho hàng, văn phòng, cơ sở lưu trú hoặc ngành nghề ANTT."
    },
    {
      "field": "Quy mô diện tích & Khối tích",
      "detail": "Diện tích sàn (m2), số tầng và khối tích công trình (m3)."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân loại đối tượng quản lý PCCC và ANTT",
      "actions": [
        "Xác định cơ sở thuộc diện phải lập hồ sơ quản lý PCCC hay phải thẩm duyệt, nghiệm thu thiết kế PCCC.",
        "Kiểm tra mã ngành kinh doanh có thuộc danh mục phải xin Giấy chứng nhận ANTT hay không."
      ]
    },
    {
      "stepTitle": "Chuẩn bị hồ sơ và nộp qua Cổng dịch vụ công Bộ Công an",
      "actions": [
        "Lập phương án chữa cháy cơ sở, quyết định thành lập đội PCCC cơ sở và sổ theo dõi huấn luyện.",
        "Nộp hồ sơ trực tuyến kèm bản vẽ/tài liệu theo đúng quy định."
      ]
    }
  ],
  "rules": [
    "Không đưa công trình thuộc diện phải nghiệm thu PCCC vào hoạt động khi chưa có văn bản chấp thuận kết quả nghiệm thu.",
    "Định kỳ kiểm tra phương tiện PCCC và diễn tập phương án chữa cháy theo quy định."
  ],
  "pitfalls": [
    "Thuê kho xưởng chưa được nghiệm thu PCCC dẫn đến bị đình chỉ hoạt động.",
    "Thiếu lý lịch tư pháp/khai báo người chịu trách nhiệm về ANTT."
  ],
  "checklist": [
    "Bộ hồ sơ PCCC cơ sở hoặc hồ sơ xin cấp GCN đủ điều kiện ANTT",
    "Bảng kiểm an toàn lối thoát nạn và thiết bị PCCC định kỳ"
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
