"""Validate Korean Markdown before publication. No model calls or rewrites."""
import argparse
from pathlib import Path
import re
import sys
import yaml

ROOT = Path("_posts/ko")
# Existing archive keeps its URLs. Recheck every post since rollout, even on
# manual deploys or after a failed deploy followed by an unrelated push.
ROLLOUT = "2026-12-16"
FILLER = ("닫힘 형태", "리이트카드", "식스콘 팩토리얼", "인내 밴드",
          "배당 0의 세금", "하나의 무릎", "손절 포기", "두 자리에 앉은 주")


def check(src):
    parts = re.split(r"^---[ \t]*\r?$", src.lstrip("\ufeff"), maxsplit=2, flags=re.M)
    if len(parts) != 3 or parts[0].strip():
        return ["YAML 머리말을 확인하세요."], []
    meta, body = yaml.safe_load(parts[1]), parts[2]
    if not isinstance(meta, dict):
        return ["잘못된 머리말"], []
    if str(meta.get("published", True)).lower() == "false":
        return [], []
    errors, notes = [], []
    fields = {}
    for key, size in (("title", 55), ("excerpt", 140), ("seo_title", 75),
                      ("seo_description", 160)):
        if key.startswith("seo_") and key not in meta:
            continue
        value = fields[key] = " ".join(str(meta.get(key) or "").split())
        if not value or len(value) > size:
            errors.append(f"{key} {len(value)}자 — 1~{size}자로 수정")
    title, lead = fields["title"], fields["excerpt"]
    if title == lead:
        errors.append("요약에 제목을 반복하지 말고 근거를 추가하세요.")
    if len(re.findall(r"\d+(?:[.]\d+)?\s*(?:%|pp\b|달러|점\b)", title)) >= 3:
        errors.append("제목의 세부 수치는 비교표로 옮기세요.")
    # Exclude code, comments, references, captions and tables from prose rules.
    prose = re.split(r"^##\s+(?:참고 자료|출처|References)\s*$", body, flags=re.M)[0]
    prose = re.sub(r"(?ms)^ *(```+|~~~+).*?^ *\1[ \t]*$|<!--.*?-->", "", prose)
    seen = set()
    for para in re.split(r"\n\s*\n", prose.strip()):
        para = " ".join(para.split())
        if para.startswith(("!", "|", "<", "#", "*", ">", "- ", "{%")):
            continue
        if len(para) > 350:
            notes.append("긴 문단을 나누세요 — " + para[:32])
        if len(para) >= 55 and para in seen:
            errors.append("반복 문단 삭제 — " + para[:32])
        seen.add(para)
    combined = "\n".join([*fields.values(), *seen])
    for phrase in FILLER:
        if phrase in combined:
            notes.append("뜻을 풀어 쓰세요 — " + phrase)
    if re.search("새 실측이 없|실측은 보고하지|실측 데이터가 아닙니다", prose):
        if not re.search("가정|계산|예측|추정|시뮬레이션|모의", lead):
            errors.append("요약에 수치가 추정치임을 밝혀 주세요.")
    if len(re.findall(r"(?m)^!\[", prose)) > 4:
        notes.append("요약 슬라이드와 중복 그림을 확인하세요.")
    return errors, notes


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("paths", nargs="*", type=Path)
    cli.add_argument("--rollout", action="store_true")
    args = cli.parse_args()
    paths = set(args.paths)
    if args.rollout:
        paths.update(p for p in ROOT.rglob("*") if p.suffix in {".md", ".markdown"}
                     and p.name[:10] >= ROLLOUT)
    if not args.paths and not args.rollout:
        cli.error("Specify post paths or --rollout")
    count = 0
    for path in sorted(paths):
        try:
            errors, notes = check(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, yaml.YAMLError) as exc:
            errors, notes = [str(exc)], []
        for level, messages in (("error", errors), ("warning", notes)):
            for msg in messages:
                print(f"::{level} file={path}::{msg.splitlines()[0]}")
        count += len(errors)
    print(f"ko editorial: {len(paths)} files, {count} errors")
    return int(bool(count))


if __name__ == "__main__":
    sys.exit(main())
