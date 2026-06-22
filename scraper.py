from bs4 import BeautifulSoup
import requests
import csv

url = "https://www.boomplay.com/playlists/880218?from=home"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

songs_list = []

def get_page(url):
    session = requests.Session()
    session.headers.update(headers)
    response = session.get(url)
    if response.status_code == 200:
        return response.text
    else:
        print(f"Failed to retrieve page: {url}. Status code: {response.status_code}")

def get_safe_text(element):
    return element.text.strip() if element else 'N/A'

def save_to_csv(songs_list, filename="boomplay_top_100_songs.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["song_name", "artist_name", "duration"])
        writer.writeheader()
        writer.writerows(songs_list)
    print(f"Saved {len(songs_list)} songs to {filename}.")

def scrape_boomplay():
    page_content = get_page(url)

    if page_content:
        soup = BeautifulSoup(page_content, 'html.parser')
        songs = soup.find_all('li', class_='clearfix play_one')
        print(f"Scraped page with {len(songs)} songs.")

        for i in songs:
            song_info = i.find_all("a")
            scraped_data = {
                'song_name' : get_safe_text(song_info[0]),
                'artist_name' : get_safe_text(song_info[1]),
                'duration': get_safe_text(i.find('time'))
            }
            songs_list.append(scraped_data)
        save_to_csv(songs_list)

scrape_boomplay()