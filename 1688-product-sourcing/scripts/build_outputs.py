#!/usr/bin/env python3
"""Build Excel and optional PDF sourcing deliverables from selected product JSON."""

import argparse
import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side


def selected(product):
    return product.get("selected") or (product.get("candidates") or [{}])[0]


def build_xlsx(data, output):
    wb = Workbook()
    ws = wb.active
    ws.title = "Sheet1"
    headers = [
        "序号",
        "商品图片",
        "商品名称",
        "商品链接",
        "商品最低价",
        "商品最高价",
        "运费",
        "销量",
        "回头率",
        "店铺",
        "综合分",
        "优选理由",
    ]
    ws.append(headers)

    header_fill = PatternFill("solid", fgColor="D9EAF7")
    thin = Side(style="thin", color="D9D9D9")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    for cell in ws[1]:
        cell.font = Font(bold=True)
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border

    base = Path(data.get("base_dir", "."))
    for row_index, product in enumerate(data.get("products", []), 2):
        item = selected(product)
        values = [
            product.get("product_index", row_index - 1),
            None,
            item.get("title", ""),
            item.get("url", ""),
            item.get("price_min", ""),
            item.get("price_max", item.get("price_min", "")),
            item.get("freight", ""),
            item.get("sales", ""),
            item.get("return_rate", ""),
            item.get("shop", ""),
            item.get("score", ""),
            item.get("score_reason") or item.get("match_notes", ""),
        ]
        for col, value in enumerate(values, 1):
            ws.cell(row_index, col, value)

        if item.get("url"):
            ws.cell(row_index, 4).hyperlink = item["url"]
            ws.cell(row_index, 4).style = "Hyperlink"

        image_path = product.get("image")
        if image_path:
            path = Path(image_path)
            if not path.is_absolute():
                path = base / path
            if path.exists():
                img = XLImage(str(path))
                img.width = 92
                img.height = 92
                ws.add_image(img, f"B{row_index}")
                ws.row_dimensions[row_index].height = 76

        for col in range(1, len(headers) + 1):
            cell = ws.cell(row_index, col)
            cell.border = border
            cell.alignment = Alignment(vertical="center", wrap_text=True)

    widths = {
        "A": 8,
        "B": 16,
        "C": 44,
        "D": 58,
        "E": 12,
        "F": 12,
        "G": 10,
        "H": 12,
        "I": 10,
        "J": 24,
        "K": 10,
        "L": 48,
    }
    for col, width in widths.items():
        ws.column_dimensions[col].width = width
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:L{max(1, ws.max_row)}"
    ws.sheet_view.showGridLines = False
    wb.save(output)


def main():
    parser = argparse.ArgumentParser(description="Build 1688 sourcing Excel output.")
    parser.add_argument("selected_json", help="Scored/selected product JSON.")
    parser.add_argument("--xlsx", required=True, help="Output .xlsx path.")
    args = parser.parse_args()

    data = json.loads(Path(args.selected_json).read_text(encoding="utf-8"))
    build_xlsx(data, args.xlsx)
    print(args.xlsx)


if __name__ == "__main__":
    main()
