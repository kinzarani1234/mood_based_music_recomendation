from youtubesearchpython import VideosSearch

def get_songs(mood, language="English", limit=5):
    query = f"{mood} {language} songs"
    videos = VideosSearch(query, limit=limit).result()
    results = []
    for v in videos['result']:
        results.append({
            "title": v['title'],
            "link": v['link']
        })
    return results
