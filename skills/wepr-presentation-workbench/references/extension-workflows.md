# 专项操作

### 数据复盘

用 scripts/read_excel.py 或 scripts/read_pptx.py 提取输入。对齐分母、币种和周期，追溯异常值；用 scripts/build_pptx.js 组装可信本地页面并复核图表。

### 图片装配

scripts/create_slides.py 按传入顺序装配 PNG，图片版不可逐字编辑；先确认比例并抽查页序。

### 文档导出

对可信 Markdown 使用 scripts/convert.py，明确标题和作者；交付前检查封面、目录、分页和中文字体。
