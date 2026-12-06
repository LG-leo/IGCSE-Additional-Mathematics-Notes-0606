"""为每章的中/英两个版本互相声明 hreflang，避免两版内容被当成竞争页面。

站点结构固定为 ``cn/chNN/`` 与 ``en/chNN/``（NN 为两位章号），
因此只需按当前页 URL 推导另一语言的地址。
"""
from __future__ import annotations

import re

_PAGE = re.compile(r"^(cn|en)/ch(\d{2})/$")


def on_post_page(output: str, page, config) -> str:
    try:
        match = _PAGE.match((page.url or "").lstrip("/"))
        if not match or "</head>" not in output:
            return output
        number = match.group(2)
        base = (config.get("site_url") or "").rstrip("/")
        links = (
            f'<link rel="alternate" hreflang="zh-Hans" href="{base}/cn/ch{number}/">\n'
            f'<link rel="alternate" hreflang="en" href="{base}/en/ch{number}/">\n'
            f'<link rel="alternate" hreflang="x-default" href="{base}/en/ch{number}/">\n'
        )
        return output.replace("</head>", links + "</head>", 1)
    except Exception:          # 任何意外都不要让构建失败
        return output
