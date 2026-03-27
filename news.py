import feedparser

def get_overseas_soccer_news():
    # BBC Sport 해외축구 RSS 주소
    rss_url = "https://feeds.bbci.co.uk/sport/football/rss.xml"
    
    # 데이터 가져오기
    feed = feedparser.parse(rss_url)
    
    print(f"⚽ [실시간 해외축구 소식] - {feed.feed.title}")
    print("=" * 50)

    # 상위 5개 뉴스만 출력
    for i, entry in enumerate(feed.entries[:5]):
        print(f"{i+1}. {entry.title}")
        print(f"   🔗 링크: {entry.link}")
        # 요약 내용이 있으면 한 줄 출력 (없으면 패스)
        if hasattr(entry, 'summary'):
            # HTML 태그 등을 제외한 순수 텍스트만 80자 제한 출력
            summary = entry.summary.split('<')[0][:80] 
            print(f"   📝 요약: {summary}...")
        print("-" * 50)

if __name__ == "__main__":
    get_overseas_soccer_news()
