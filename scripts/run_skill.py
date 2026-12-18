#!/usr/bin/env python3
"""Python runner and input validator for vn-thu-tuc-pccc-an-ninh-trat-tu."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
