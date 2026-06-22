# Boomplay Playlist Scraper

A Python web scraper that extracts song data from a Boomplay playlist and saves it to a CSV file.
Scrapes the following fields from each track in a given Boomplay playlist:

- **Song name**
- **Artist name**
- **Duration**

Results are saved to `boomplay_top_100_songs.csv` in the project directory.

## Requirements

```bash
pip install -r requirements.txt
```

## Usage

Update the `url` variable in `scraper.py` to point to any Boomplay playlist, then run:

```bash
python3 scraper.py
```

## Output

A CSV file with the following structure:

| song_name | artist_name | duration |
|-----------|-------------|----------|
| Essence   | Wizkid      | 3:46     |
| ...       | ...         | ...      |

## Notes

- Sends browser-like headers to avoid bot detection
- If `0 songs` are scraped, the page is likely JavaScript-rendered and will require [Playwright](https://playwright.dev/python/) instead of BeautifulSoup