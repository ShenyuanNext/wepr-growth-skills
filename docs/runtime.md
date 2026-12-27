# 本地执行与验收 / Runtime checks

从仓库根目录执行。使用隔离的 Python 3.12 环境；系统 Python 3.9 无法解析部分标题脚本。仅安装任务所需的组件。

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r skills/wepr-douyin-keyword-research/requirements.txt
uv pip install --python .venv/bin/python markdown beautifulsoup4 python-docx reportlab weasyprint requests python-pptx playwright pyyaml pypandoc-binary
.venv/bin/python scripts/check_skills.py
.venv/bin/python skills/wepr-seo/scripts/validate_skill.py skills/wepr-seo
.venv/bin/python skills/wepr-douyin-keyword-research/scripts/check_scoring.py
.venv/bin/python skills/wepr-douyin-keyword-research/scripts/check_review_regressions.py
```

已有环境跳过创建。macOS 可用 `micromamba create -p "$PWD/.venv/native" -c conda-forge pango` 安装 PDF 原生库。用 `scripts/run-python` 代替系统 python3，在当前进程加载项目环境。Pandoc 不在 PATH 时用 `.venv/bin/python -c 'import pypandoc; print(pypandoc.get_pandoc_path())'` 找到程序，并将其目录加入当前会话 PATH。浏览器采样和外部 API 另行确认授权。结构验收不连接客户服务。

When migrating, compare local changes before replacing a package. Keep private configuration, reports and credentials outside the repository. Prefer wepr-geo-suite for routing; select a platform crawler only after confirming the target account and scope. Do not publish or submit data as part of a smoke test.

Office 扩展使用 pandas、openpyxl、markdown2、python-pptx、WeasyPrint。HTML 转 PPTX 仅处理可信本地页面，需要 Node.js、pptxgenjs、playwright、sharp 和 Chromium。GEO 采样脚本仅对授权的公开网址运行，先确认查询数据可发送给目标服务。运行前检查脚本参数，不将客户资料写入仓库。
