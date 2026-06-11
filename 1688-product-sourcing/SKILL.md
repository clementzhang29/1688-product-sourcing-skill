---
name: 1688-product-sourcing
description: Source and evaluate 1688 products from product collage images, screenshots, or product photos. Use when Codex needs to split a product board into single-item crops, search 1688 by image with a logged-in browser session, compare multiple suppliers by similarity, sales, repeat-purchase rate, price, freight, return/shipping tags, and generate Excel/PDF sourcing deliverables with product images and bilingual notes.
---

# 1688 Product Sourcing

Use this skill to turn a product collage or a set of product photos into a supplier shortlist on 1688, then produce a polished sourcing workbook and optional PDF.

## Workflow

1. Inspect the source image and identify each product panel.
2. Crop products into individual images with `scripts/crop_product_grid.py`.
3. Use a logged-in 1688 browser session for image search.
   - Prefer 1688 `以图搜款` for exact or near-exact matches.
   - If image search returns irrelevant results, refine with keyword search using product-specific Chinese terms.
   - Do not invent prices, links, or seller metrics; record only visible page data.
4. Collect multiple candidate offers per product.
5. Score candidates with `scripts/score_candidates.py` or the scoring rubric in `references/scoring-rubric.md`.
6. Generate user-facing outputs with `scripts/build_outputs.py`.
7. Verify output files contain all rows, embedded images, links, and no blank/broken deliverables.

## Browser Search Guidance

Read `references/1688-browser-workflow.md` before operating 1688. Critical points:

- 1688 search often requires a logged-in user session.
- Product image upload may require Chrome extension file URL permission.
- 1688 search URLs may use GBK encoding; using the site search box is safer than hand-writing query URLs.
- Keep the user in the loop for login, CAPTCHA, or account-sensitive prompts.

## Candidate Data

For each candidate, capture as many of these fields as are visible:

- `product_index`
- `title`
- `url` or `offer_id`
- `price_min`
- `price_max`
- `freight`
- `sales`
- `return_rate`
- `shop`
- `tags`
- `match_notes`

Use `references/candidate-schema.md` for the JSON shape expected by scripts.

## Output Rules

- Preserve the user's requested template when one is provided.
- Always embed the product crop in the spreadsheet when images are available.
- Include an evaluation note when choosing among multiple suppliers.
- Add PDF only when requested or useful for sharing.
- State uncertainty clearly when image search returns weak matches.

## Scripts

- `scripts/crop_product_grid.py`: crop collage images into product images.
- `scripts/score_candidates.py`: score and rank candidate supplier rows.
- `scripts/build_outputs.py`: create `.xlsx` and `.pdf` deliverables from selected product JSON.
