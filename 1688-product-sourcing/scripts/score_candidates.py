#!/usr/bin/env python3
"""Score 1688 candidate offers and select the best supplier per product."""

import argparse
import json
import re
from pathlib import Path


def parse_number(text):
    if text is None:
        return 0.0
    if isinstance(text, (int, float)):
        return float(text)
    raw = str(text)
    match = re.search(r"([0-9]+(?:\.[0-9]+)?)", raw)
    if not match:
        return 0.0
    value = float(match.group(1))
    if "万" in raw:
        value *= 10000
    return value


def score_candidate(candidate):
    score = 0
    reasons = []

    match = int(candidate.get("match_score", 0) or 0)
    if match:
        score += min(match, 40)
        reasons.append(f"match {min(match, 40)}/40")
    elif candidate.get("match_notes"):
        score += 28
        reasons.append("match notes present")

    sales = parse_number(candidate.get("sales"))
    if sales >= 100000:
        score += 15
    elif sales >= 10000:
        score += 12
    elif sales >= 1000:
        score += 8
    elif sales > 0:
        score += 4
    if sales:
        reasons.append(f"sales {candidate.get('sales')}")

    return_rate = parse_number(candidate.get("return_rate"))
    if return_rate >= 60:
        score += 15
    elif return_rate >= 50:
        score += 12
    elif return_rate >= 40:
        score += 9
    elif return_rate > 0:
        score += 5
    if return_rate:
        reasons.append(f"return {candidate.get('return_rate')}")

    price = parse_number(candidate.get("price_min"))
    if price and price <= 1:
        score += 10
    elif price and price <= 5:
        score += 8
    elif price and price <= 20:
        score += 6
    elif price:
        score += 4

    freight = candidate.get("freight")
    freight_value = parse_number(freight)
    tags = " ".join(candidate.get("tags", []))
    if freight == 0 or "包邮" in tags:
        score += 10
    elif freight_value and freight_value <= 5:
        score += 8
    elif freight_value:
        score += 5

    trust_terms = ["退货包运费", "7天无理由", "先采后付", "3天达", "官方物流", "实力", "工厂"]
    trust_hits = [term for term in trust_terms if term in tags or term in str(candidate)]
    score += min(10, len(trust_hits) * 2)
    if trust_hits:
        reasons.append("trust " + ",".join(trust_hits[:4]))

    candidate["score"] = min(score, 100)
    candidate["score_reason"] = "; ".join(reasons)
    return candidate


def main():
    parser = argparse.ArgumentParser(description="Score 1688 product candidates.")
    parser.add_argument("input_json", help="Candidate JSON file.")
    parser.add_argument("--output", required=True, help="Output JSON file.")
    args = parser.parse_args()

    data = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    for product in data.get("products", []):
        scored = [score_candidate(dict(c)) for c in product.get("candidates", [])]
        scored.sort(key=lambda c: c.get("score", 0), reverse=True)
        product["candidates"] = scored
        product["selected"] = scored[0] if scored else None

    Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()
