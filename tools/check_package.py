#!/usr/bin/env python3
"""ตรวจว่าแพ็กเกจ skill ยังสอดคล้องกันก่อน release

python3 tools/check_package.py

ตรวจ: เลขเวอร์ชันตรงกันทุกที่ · description ไม่ยาวเกิน · ไฟล์ที่ SKILL.md ชี้ไปมีอยู่จริง ·
เลขข้อ `SKILL.md §N` ในไฟล์อ้างอิงยังมีอยู่ · ชุดทดสอบครบ
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DESCRIPTION_MAX = 500  # อักขระ · ส่วนนี้โหลดทุกเซสชัน
errors = []


def fail(msg):
    errors.append(msg)


skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
front = skill.split("---", 2)[1]
meta = dict(
    line.split(": ", 1) for line in front.strip().splitlines() if ": " in line
)

version = meta.get("version", "").strip('"')
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    fail(f"SKILL.md: version ไม่ใช่รูป x.y.z ({version!r})")

if meta.get("name") != "klao":
    fail("SKILL.md: name ต้องเป็น klao")

description = meta.get("description", "")
if description.strip()[:1] in (">", "|"):
    fail("SKILL.md: description ต้องอยู่บรรทัดเดียว ตัวตรวจนี้นับความยาวแบบหลายบรรทัดไม่ได้")
if len(description) > DESCRIPTION_MAX:
    fail(f"SKILL.md: description ยาว {len(description)} อักขระ เกิน {DESCRIPTION_MAX}")

changelog = ROOT / "CHANGELOG.md"
if changelog.exists():
    top = re.search(r"^## (\d+\.\d+\.\d+)", changelog.read_text(encoding="utf-8"), re.M)
    if not top or top.group(1) != version:
        fail(f"CHANGELOG.md: หัวข้อบนสุดต้องเป็น {version}")
else:
    fail("ไม่มี CHANGELOG.md")

plugin = ROOT / ".claude-plugin" / "plugin.json"
if plugin.exists():
    if json.loads(plugin.read_text(encoding="utf-8")).get("version") != version:
        fail(f".claude-plugin/plugin.json: version ต้องเป็น {version}")
    if not (ROOT / ".claude-plugin" / "marketplace.json").exists():
        fail("มี plugin.json แต่ไม่มี marketplace.json")

# ไฟล์ที่ SKILL.md ชี้ไปต้องมีอยู่ (repos.local.md เป็นไฟล์ส่วนตัว ไม่อยู่ใน repo)
refs = set(re.findall(r"`((?:references|tools|data|docs)/[\w./-]+)`", skill))
refs |= set(re.findall(r"\]\(((?:references|tools|data|docs)/[\w./-]+)(?:#[^)]*)?\)", skill))
for ref in sorted(refs):
    if ref.endswith("repos.local.md"):
        continue
    if not (ROOT / ref).exists():
        fail(f"SKILL.md ชี้ไป {ref} ซึ่งไม่มีอยู่")

sections = set(re.findall(r"^## (\d+)\.", skill, re.M))
for path in sorted((ROOT / "references").glob("*.md")):
    text = path.read_text(encoding="utf-8")
    for n in re.findall(r"SKILL\.md`? §(\d+)", text):
        if n not in sections:
            fail(f"{path.name}: อ้าง SKILL.md §{n} ซึ่งไม่มีข้อนี้")

for name in ("fixtures/ui-th.ts", "fixtures/article-th.md", "fixtures/pr-en.md", "answer-key.md"):
    if not (ROOT / "tests" / name).exists():
        fail(f"tests/{name} หาย")

if errors:
    print("\n".join(f"✗ {e}" for e in errors))
    sys.exit(1)
print(f"✓ klao {version} · description {len(description)} อักขระ · ไฟล์อ้างอิงและชุดทดสอบครบ")
