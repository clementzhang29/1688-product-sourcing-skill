# 1688 Browser Workflow

## Login And Permissions

1. Open 1688 in the user's Chrome profile when login state is required.
2. Ask the user to log in manually if needed.
3. If image upload fails because local files are blocked, ask the user to enable Chrome extension file URL access.
4. Never inspect cookies, passwords, or session storage.

## Image Search

1. Navigate to a normal 1688 search page.
2. Find the `以图搜款` upload input.
3. Upload one cropped product image.
4. Click `搜索图片`.
5. Wait for a `youyuan/index.htm?tab=imageSearch` style results page or visible offer cards.
6. Capture the visible text, offer IDs, product links, prices, freight, sales, shop name, and repeat-purchase rate.

## Fallback Search

Use keyword search when:

- Image search returns unrelated products.
- The product is part of a kit and the image search latches onto the wrong object.
- The exact package label is foreign-language or generic.

Use Chinese product terms that match the visible item, for example:

- `汽车除冰铲 刮水板 蓝色 橙色`
- `纳米海绵 洗车 魔术海绵`
- `喷壶挂架 喷瓶收纳架 汽车美容`
- `洗车刷套装 伸缩杆 雪尼尔`
- `汽车细节刷 洗车刷 套装`
- `洗车泥 clay bar 蓝色 套装`

## URL Handling

Normalize links to:

```text
https://detail.1688.com/offer/<offerId>.html
```

If only a mobile detail URL is visible, extract `offerId` from `offerId=<id>`.

## Verification

Before finalizing:

- Open or inspect the output workbook.
- Confirm row count equals product count plus header.
- Confirm images are embedded.
- Confirm links are real 1688 offer links.
- Confirm weak matches are documented.
