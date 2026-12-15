from pathlib import Path
import re
from html import escape

root = Path(".")
(root / "assets").mkdir(exist_ok=True)
(root / "projeler").mkdir(exist_ok=True)

logo = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 100">
<rect width="300" height="100" rx="18" fill="#080b14"/>
<path d="M18 18H282V82H18Z" fill="none" stroke="#42a5ff" stroke-width="3"/>
<text x="150" y="66" text-anchor="middle" font-family="Arial" font-size="53" font-weight="bold" fill="#42a5ff">X7 CAN</text>
</svg>"""
(root / "assets/x7-logo.svg").write_text(logo, encoding="utf-8")

projects = {
    "x7-vds": ("X7 VDS", "Telegram bot yönetimi ve uzaktan proje kontrol sistemi.", "Bot yönetimi, komutlarla kontrol ve proje süreçlerini kolaylaştırmaya yönelik X7 projesi."),
    "x7-otp": ("X7 OTP", "OTP API ve numara yönetimi üzerine geliştirilen proje.", "API tabanlı servis yönetimi ve kullanıcı paneli üzerine geliştirilen X7 projesi."),
    "x7-sesli-sohbet": ("X7 SESLİ SOHBET", "Android için geliştirilen X7 sesli sohbet uygulaması.", "Oda sistemi ve sesli iletişim özellikleri hedefleyen Android uygulaması."),
    "x7-tt": ("X7 TT", "X7 markası altında geliştirilen Android uygulama projesi.", "X7 kullanıcı deneyimi ve mobil uygulama özellikleri üzerine geliştirilen proje."),
    "x7-bot-sistemleri": ("X7 BOT SİSTEMLERİ", "Telegram botları ve kullanıcı yönetim sistemleri.", "Telegram üzerinde otomasyon ve kullanıcı işlemlerini kolaylaştıran bot projeleri."),
    "x7-web": ("X7 WEB", "X7 dijital projeleri için web ve API çalışmaları.", "X7 projeleri için web sayfaları, tanıtım alanları ve API çalışmaları.")
}

for slug, (name, short, detail) in projects.items():
    page = f"""<!DOCTYPE html>
<html lang="tr"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(short)}">
<title>{escape(name)} | X7 CAN</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#080b14;color:white;font-family:Arial,sans-serif}}
header,main,footer{{max-width:850px;margin:auto;padding:25px}}
header{{border-bottom:1px solid #26364f;color:#42a5ff;font-size:24px;font-weight:bold}}
main{{padding-top:70px;min-height:65vh}}h1{{color:#42a5ff;font-size:clamp(34px,8vw,58px)}}
p{{color:#c5d2e5;line-height:1.9;font-size:17px}}
a{{display:inline-block;margin-top:20px;padding:13px 22px;background:#1685e8;color:white;text-decoration:none;border-radius:8px}}
footer{{color:#718096;border-top:1px solid #26364f}}
</style></head><body>
<header><a href="../index.html" style="background:none;padding:0;margin:0;color:#42a5ff">X7 CAN</a></header>
<main><h1>{escape(name)}</h1><p>{escape(short)}</p><p>{escape(detail)}</p>
<p>Bu proje X7 CAN dijital projeleri kapsamında geliştirilmektedir. Yeni bilgiler ve güncellemeler yayınlandıkça bu sayfa güncellenecektir.</p>
<a href="../index.html#projeler">← Tüm projelere dön</a></main>
<footer>© 2026 X7 CAN</footer></body></html>"""
    (root / "projeler" / f"{slug}.html").write_text(page, encoding="utf-8")

path = root / "index.html"
html = path.read_text(encoding="utf-8")

if 'assets/x7-logo.svg' not in html:
    html = html.replace(
        '<div class="logo">X7 CAN</div>',
        '<div class="logo"><a href="#anasayfa"><img src="assets/x7-logo.svg" alt="X7 CAN Logo" style="width:125px;vertical-align:middle"></a></div>'
    )

    html = html.replace(
        '</style>',
        '.card .detail-link{display:inline-block;margin-top:12px;color:#70bdff;text-decoration:none;border:1px solid #278de8;padding:9px 15px;border-radius:8px}.card .detail-link:hover{background:#172943}'
        '</style>'
    )

    start = html.find('<section id="projeler">')
    end = html.find('</section>', start)
    if start != -1 and end != -1:
        block = html[start:end]
        for slug, (name, short, detail) in projects.items():
            pattern = r'(<div class="card"><h3>' + re.escape(name) + r'</h3><p>.*?</p>)(</div>)'
            block = re.sub(pattern, r'\1<a class="detail-link" href="projeler/' + slug + r'.html">Proje detayları →</a>\2', block, count=1, flags=re.S)
        html = html[:start] + block + html[end:]

    counter = """
<div style="margin-top:18px">
<a href="https://hits.sh/efeleakefeleak-cloud.github.io%2Fx7can-site/" target="_blank" rel="noopener">
<img src="https://hits.sh/efeleakefeleak-cloud.github.io%2Fx7can-site.svg?style=flat-square&label=ziyaret" alt="Ziyaretçi sayacı">
</a>
</div>
"""
    html = html.replace('</footer>', counter + '</footer>')

    path.write_text(html, encoding="utf-8")

print("Logo, proje detay sayfalari ve ziyaretci sayaci eklendi.")
print("Olusturulan proje sayfasi sayisi:", len(projects))
