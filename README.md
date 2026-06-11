# 1688 Product Sourcing Skill

Turn product collage images into evaluated 1688 supplier shortlists, Excel workbooks, and optional PDF reports.

将商品拼图/截图整理成 1688 同款货源链接表，并按匹配度、销量、回头率、价格、运费、发货/售后标签综合优选供应商，输出 Excel 和 PDF。

## Project Introduction / 项目介绍

This repository contains a Codex skill named `1688-product-sourcing`. It captures a reusable workflow for:

- splitting a product collage into individual product images;
- searching 1688 by image with a logged-in browser session;
- correcting weak image-search results with Chinese keyword search;
- comparing multiple suppliers across practical sourcing dimensions;
- generating deliverables with embedded product images, links, prices, seller metrics, and selection rationale.

本仓库包含一个名为 `1688-product-sourcing` 的 Codex skill，用于沉淀可复用的 1688 选品找货流程：

- 将拼图裁剪成单个商品图；
- 在已登录的 1688 浏览器会话中使用“以图搜款”；
- 当图搜跑偏时，用中文关键词二次校正；
- 按同款匹配度、销量、回头率、价格、运费、退换/发货标签筛选多家商铺；
- 生成带商品图片、链接、价格、商家指标和优选理由的 Excel/PDF 交付文件。

## Repository Layout / 仓库结构

```text
1688-product-sourcing/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── 1688-browser-workflow.md
│   ├── candidate-schema.md
│   └── scoring-rubric.md
└── scripts/
    ├── crop_product_grid.py
    ├── score_candidates.py
    └── build_outputs.py
```

## Install / 安装

Copy the skill folder into your Codex skills directory:

将 skill 文件夹复制到 Codex skills 目录：

```bash
mkdir -p ~/.codex/skills
cp -R 1688-product-sourcing ~/.codex/skills/
```

Then start a new Codex thread and invoke:

然后在新的 Codex 对话中调用：

```text
Use $1688-product-sourcing to source the products in this collage from 1688 and produce Excel/PDF outputs.
```

## Usage / 使用方式

1. Provide a product collage image and, optionally, an Excel template.
2. Log in to 1688 when Codex asks.
3. Allow image upload if your browser extension blocks local files.
4. Let Codex crop products, run image search, collect candidates, score suppliers, and generate deliverables.

1. 提供商品拼图图片，可选提供 Excel 模板。
2. 当 Codex 提示时，自行登录 1688。
3. 如果浏览器扩展阻止上传本地文件，按提示开启文件访问权限。
4. 让 Codex 完成裁图、图搜、候选采集、商家评分和交付文件生成。

## Supplier Evaluation / 商家优选维度

The skill prefers the supplier that performs best across:

该 skill 会综合以下维度选择最优商家：

- product visual/text similarity / 商品视觉和标题匹配度；
- sales volume / 销量；
- repeat-purchase rate / 回头率；
- price / 价格；
- freight and fulfillment / 运费和履约；
- return, shipping, and trust tags / 退货包运费、3天达、先采后付等标签。

## Notes / 注意事项

- 1688 pages are dynamic and may require login or CAPTCHA.
- Do not fabricate prices or metrics. If a value is not visible, leave it blank or note uncertainty.
- Image search can misidentify kits or packaging; keyword correction is part of the workflow.

- 1688 页面是动态页面，可能需要登录或验证码。
- 不要编造价格或商家指标；页面没有显示时应留空或注明不确定。
- 图搜可能会误识别套装或包装，因此需要结合关键词二次校正。

## License / 许可

MIT
