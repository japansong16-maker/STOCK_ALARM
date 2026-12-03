# episodes/*.mp3 목록으로 feed.xml(팟캐스트 RSS)을 다시 만듭니다.
import os, glob, datetime, email.utils
BASE = "https://japansong16-maker.github.io/STOCK_ALARM/"
items = []
for f in sorted(glob.glob("episodes/*.mp3"), reverse=True):
    d = os.path.basename(f)[:-4]
    try: dt = datetime.datetime.strptime(d, "%Y-%m-%d").replace(hour=7, minute=30, tzinfo=datetime.timezone(datetime.timedelta(hours=9)))
    except ValueError: continue
    items.append(f"""  <item>
    <title>{dt.month}월 {dt.day}일 증시 브리핑</title>
    <guid isPermaLink="false">stock-alarm-{d}</guid>
    <pubDate>{email.utils.format_datetime(dt)}</pubDate>
    <enclosure url="{BASE}episodes/{d}.mp3" length="{os.path.getsize(f)}" type="audio/mpeg"/>
    <description>투자 권유가 아닌 정보 전달용입니다.</description>
  </item>""")
xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd">
<channel>
  <title>아침 증시 브리핑</title>
  <link>{BASE}</link>
  <language>ko</language>
  <description>매일 아침 증시·경제 브리핑 (투자 권유가 아닌 정보 전달용입니다)</description>
  <itunes:explicit>false</itunes:explicit>
{chr(10).join(items)}
</channel>
</rss>
"""
open("feed.xml", "w", encoding="utf-8").write(xml)
