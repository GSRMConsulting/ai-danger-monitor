#!/usr/bin/env python3
"""Refresh news links from Google News RSS. Headlines are unverified reports."""
import datetime,email.utils,json,pathlib,urllib.parse,urllib.request,xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parents[1]
queries=['AI deepfake scam fraud','AI assisted cyberattack misuse','AI generated disinformation incident']
items=[];seen=set()
for query in queries:
    url='https://news.google.com/rss/search?'+urllib.parse.urlencode({'q':query+' when:7d','hl':'en-GB','gl':'GB','ceid':'GB:en'})
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'AI-Danger-Monitor/1.0 (+public research links)'})
        with urllib.request.urlopen(req,timeout=25) as response: xml=response.read(2_000_000)
        doc=ET.fromstring(xml)
        for entry in doc.findall('./channel/item'):
            title=(entry.findtext('title') or '').strip(); link=(entry.findtext('link') or '').strip()
            if not title or not link or link in seen: continue
            seen.add(link)
            source=entry.find('source'); publisher=source.text if source is not None else ''
            raw=entry.findtext('pubDate') or ''
            try: published=email.utils.parsedate_to_datetime(raw).astimezone(datetime.timezone.utc).isoformat()
            except (ValueError,TypeError): published=''
            items.append({'title':title[:250],'url':link,'publisher':(publisher or '')[:100],'published':published})
    except Exception as e: print('Feed failed:',query,type(e).__name__,str(e)[:150])
items.sort(key=lambda x:x['published'],reverse=True)
output=ROOT/'data/latest.json'
# Keep the previous successful feed if every upstream feed fails.
if items:
    output.write_text(json.dumps({'updated_utc':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),'items':items[:24]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Updated',len(items[:24]),'reports')
else: print('No new items: existing data preserved')
