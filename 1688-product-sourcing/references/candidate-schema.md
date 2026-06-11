# Candidate JSON Schema

Use this shape for `scripts/score_candidates.py` and `scripts/build_outputs.py`.

```json
{
  "products": [
    {
      "product_index": 1,
      "image": "crops/product_01.jpg",
      "query": "汽车除冰铲 刮水板",
      "candidates": [
        {
          "title": "D字刮水板汽车用美容贴膜除冰铲...",
          "url": "https://detail.1688.com/offer/893806395482.html",
          "price_min": 0.59,
          "price_max": 0.59,
          "freight": 0,
          "sales": "4.3万+件",
          "return_rate": "52%",
          "shop": "义乌超选供应链有限公司",
          "tags": ["退货包运费", "3天达"],
          "match_notes": "Same D-shaped blue/orange scraper style."
        }
      ]
    }
  ]
}
```

`scripts/score_candidates.py` adds `score` and `score_reason` to each candidate and picks a `selected` item for each product.
