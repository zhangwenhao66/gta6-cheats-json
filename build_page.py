#!/usr/bin/env python3
"""Build index.html (the GitHub Pages table view) from gta6-cheats.json.  Run: python3 build_page.py"""
import json, csv, html, os
CSS="""body{font:16px/1.6 system-ui,-apple-system,Segoe UI,sans-serif;max-width:960px;margin:2rem auto;padding:0 1rem;color:#1b1f24}
table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid #d0d7de;padding:4px 8px;text-align:left}th{background:#f6f8fa}
code,pre{background:#f6f8fa;border-radius:4px}pre{padding:.8rem;overflow:auto}input,select,button{font:inherit;padding:4px 6px}
.box{border:1px solid #d0d7de;border-radius:6px;padding:1rem;margin:1rem 0}footer{margin-top:3rem;font-size:14px;color:#57606a}"""
def page(title,desc,body,repo):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><style>{CSS}</style></head><body>
{body}
<footer>Source and license: <a href="https://github.com/zhangwenhao66/{repo}">github.com/zhangwenhao66/{repo}</a> · More projects: <a href="https://zhangwenhao66.github.io/">zhangwenhao66.github.io</a></footer>
</body></html>"""
out={}
g=json.load(open('gta6-cheats.json'))
sec=""
for c in g['categories']:
    rs="".join(f"<tr><td>{html.escape(x['name'])}</td><td>{html.escape(x['effect'])}</td><td>{html.escape(x['unlock'])}</td><td>{' '.join(x['ps5']) if x['confirmed'] else '<i>unconfirmed</i>'}</td></tr>" for x in g['cheats'] if x['category']==c['name'])
    sec+=f"<h2>{c['name']} ({c['total']})</h2><p>{html.escape(c['note'])}</p><table><tr><th>Cheat</th><th>Effect</th><th>Unlock</th><th>D-pad (PS5 and Xbox)</th></tr>{rs}</table>"
steps="".join(f"<li>{html.escape(s)}</li>" for s in g['entry']['ps5'])
b=f"""<h1>GTA 6 cheat codes: all 61, as a table and JSON</h1>
<p>A readable view of <a href="gta6-cheats.json">gta6-cheats.json</a>: {g['counts']['total']} story-mode cheats, {g['counts']['confirmed']} with D-pad sequences confirmed in-game and {g['counts']['unconfirmed']} marked unconfirmed (no sequence is guessed). Data updated {g['updated']}, compiled from <a href="https://gtacheats6.com/">gtacheats6.com</a> (CC BY 4.0). Unofficial, not affiliated with Rockstar Games.</p>
<h2>How to enter a cheat (PS5)</h2><ol>{steps}</ol><p>On Xbox use LB + RB instead of L1 + R1; the arrows are the same.</p>{sec}
<p>Cheats are console-only and entered through the in-game phone. Sites offering GTA 6 cheat downloads, generators or PC trainers are scams.</p>"""
out['gta6-cheats-json']=page('GTA 6 cheat codes: all 61 in one table (JSON dataset)','All 61 GTA 6 cheats with effects, unlock requirements and the 17 D-pad sequences confirmed on PS5 and Xbox.',b,'gta6-cheats-json')
open('index.html','w').write(out['gta6-cheats-json'])
print('wrote index.html')
