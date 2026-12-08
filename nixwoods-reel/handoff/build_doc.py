import os
D=os.path.dirname(os.path.abspath(__file__))
import json,html,re,collections
r=json.load(open(os.path.join(D,'rows.json'))); p=json.load(open(os.path.join(D,'files.json')))
by=collections.defaultdict(list)
for e in p: by[e['id']].append(e)
OVER={'NW-CONTENT-E2-20261013-sound-of-craft-v1-9x16.mp4','NW-CONTENT-E4-20260917-teak-not-aluminium-v2-9x16.mp4'}
E=lambda s:html.escape(s)
def lab(n):
    m=re.search(r'-(story-9x16|9x16|4x5|9x16-v\d)\.(mp4|jpg)$',n); return (m.group(1).replace('story-','Story ') if m else 'file').replace('x',':')
def links(x):
    if x['status']=='DO NOT POST': return 'None: DO NOT POST. Not uploaded for Social.'
    out=[];cov=[]
    for e in by[x['id']]:
        if e['name'].endswith('-cover.jpg'):
            cov.append(f'<a href="{e["cdn"]}">Cover</a>'); continue
        url=e['raw'] if e['name'] in OVER else e['cdn']
        t=f'<a href="{url}">Full res {lab(e["name"])} ({e["wh"].replace(",","×")})</a>'
        if e['name'] in OVER: t+=' (on GitHub: over Shopify\'s 20 MB file limit and the store\'s video quota is full)'
        out.append(t)
    if not cov: cov=['Cover: use the first frame']
    return '<br>'.join(out+cov)
ORDER={'APPROVED':0,'OWNER OK NEEDED':1,'AD ONLY':2,'DO NOT POST':3}
rows=sorted(r,key=lambda x:(ORDER[x['status']],x['id']))
def notes(x):
    n=x['notes']
    if '₹' not in x['what'] and 'On screen' not in n: n='No price on screen. '+n
    if x['status']!='DO NOT POST' and 'Checked' not in n: n+=' Prices checked against the live product pages on 8 Dec 2026.'
    return n
cnt=collections.Counter(x['status'] for x in r)
T='NW-OS-HANDOFF-20261208-viral-reel-to-social-v1'
h=[f'<html><body><h1>{T}</h1>',
'<p><b>From:</b> the viral-reel tab (Claude Code, opencut-classic nixwoods-reel). <b>To:</b> the Social Media tab. <b>Date:</b> 8 Dec 2026. <b>Version:</b> v1, the only current doc for this tab.</p>',
f'<p><b>{len(r)} rows</b>, one per asset this tab has made, past and present: APPROVED {cnt["APPROVED"]} · OWNER OK NEEDED {cnt["OWNER OK NEEDED"]} · AD ONLY {cnt["AD ONLY"]} · DO NOT POST {cnt["DO NOT POST"]}.</p>',
'<p><b>How to use it</b></p><ul>',
'<li>Post only rows marked APPROVED. OWNER OK NEEDED rows wait for the owner\'s yes. AD ONLY rows are for Meta ads on .com and never go out organically. DO NOT POST rows are superseded, out of date or off-brand. They are listed so that nobody posts them by mistake.</li>',
'<li>"Already posted" in the notes: re-post only after 30 days, and never the same file twice to the same grid in a month.</li>',
'<li>Links are permanent full-resolution masters on Shopify Files (cdn.shopify.com): 1080×1920 for reels and Stories, 1080×1350 for 4:5. Two masters over 20 MB link to the same file on GitHub instead.</li>',
'<li>AI rows: turn ON "Made with AI" on Instagram and Facebook. The caption already carries the AI line. No on-screen label.</li>',
'<li>Captions carry no price and at most 5 hashtags. Re-check any price the notes mention on the live page on the day you post.</li>',
'<li>Do not change on-screen text, music or cuts. Use the music in the file, never a trending or reference creator\'s audio.</li></ul>',
'<p>Each finished asset is added to a new version of this doc the same day, and the old one is retitled "(SUPERSEDED, use vN)".</p>',
'<table border="1" cellpadding="4"><tr><th>Asset id</th><th>Type</th><th>Length · ratio</th><th>Product (Shopify handle)</th><th>Real / AI / mixed</th><th>Status</th><th>Full-res file · cover</th><th>Ready caption</th><th>Notes</th></tr>']
for x in rows:
    h.append('<tr>'+''.join(f'<td>{c}</td>' for c in [E(x['id']),E(x['type']),E(f"{x['length']} · {x['ratio']}"),E(x['product']),E(x['realai']),f"<b>{x['status']}</b>",links(x),E(x['caption']).replace('\n','<br>') if x['status']!='DO NOT POST' else '—',E(notes(x))])+'</tr>')
h.append('</table></body></html>')
open(os.path.join(D,'out','doc.html'),'w').write('\n'.join(h))
print(len(rows),len('\n'.join(h)))
