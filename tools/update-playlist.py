"""Refresh the reference playlist on the page.
Reads the public Spotify playlist, saves the covers to assets/covers/ and rewrites the list between the
<!-- playlist:start --> and <!-- playlist:end --> marks (and the name, covers and length between the playlist-head marks) in index.html.   Run: python3 tools/update-playlist.py   (needs ffmpeg)"""
import concurrent.futures as cf, html, http.client, json, pathlib, re, subprocess, time, urllib.error, urllib.request

PLAYLIST = "42m5AgApxET9zYfkYjIeJS"
ROOT = pathlib.Path(__file__).resolve().parent.parent
COVERS = ROOT / "assets/covers"
LOGO = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0C5.4 0 0 5.4 0 12s5.4 12 12 12 12-5.4 12-12S18.66 0 12 0zm5.521 17.34c-.24.359-.66.48-1.021.24-2.82-1.74-6.36-2.101-10.561-1.141-.418.122-.779-.179-.899-.539-.12-.421.18-.78.54-.9 4.56-1.021 8.52-.6 11.64 1.32.42.18.479.659.301 1.02zm1.44-3.3c-.301.42-.841.6-1.262.3-3.239-1.98-8.159-2.58-11.939-1.38-.479.12-1.02-.12-1.14-.6-.12-.48.12-1.021.6-1.141C9.6 9.9 15 10.561 18.72 12.84c.361.181.54.78.241 1.2zm.12-3.36C15.24 8.4 8.82 8.16 5.16 9.301c-.6.179-1.2-.181-1.38-.721-.18-.601.18-1.2.72-1.381 4.26-1.26 11.28-1.02 15.721 1.621.539.3.719 1.02.419 1.56-.299.421-1.02.599-1.559.3z"/></svg>'

def get(url):
    for n in range(4):   # Spotify sometimes drops a connection halfway
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
                return r.read()
        except (urllib.error.URLError, http.client.HTTPException, TimeoutError):
            if n == 3: raise
            time.sleep(1 + n)

page = get(f"https://open.spotify.com/embed/playlist/{PLAYLIST}").decode()
data = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page, re.S)[1])
tracks = data["props"]["pageProps"]["state"]["data"]["entity"]["trackList"]

def one(t):
    tid = t["uri"].split(":")[-1]
    if not re.fullmatch(r"[A-Za-z0-9]{22}", tid): raise ValueError(f"odd track id {tid!r}")
    out = COVERS / f"{tid}.jpg"
    if not out.exists():
        thumb = json.loads(get(f"https://open.spotify.com/oembed?url=https://open.spotify.com/track/{tid}"))["thumbnail_url"]
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "pipe:0", "-vf", "scale=300:300", "-q:v", "3", str(out)], input=get(thumb), check=True)
    title, artist = html.escape(t["title"], quote=True), html.escape(t["subtitle"].replace("\u00a0", " "), quote=True)
    secs = round(t["duration"] / 1000)
    return tid, secs, (f'            <li class="song" data-uri="spotify:track:{tid}"><button class="song__go" type="button" aria-label="Play {title} by {artist}"></button>'
                 f'<span class="song__i" aria-hidden="true"><span>@@N@@</span><svg class="go" viewBox="0 0 24 24"><path d="M6 3.500v17l15-8.500z"/></svg><svg class="pause" viewBox="0 0 24 24"><path d="M5 4h5v16H5zM14 4h5v16h-5z"/></svg><span class="eq"><i></i><i></i><i></i></span></span>'
                 f'<img src="assets/covers/{tid}.jpg" width="44" height="44" alt="" loading="lazy" decoding="async">'
                 f'<span class="song__t"><b>{title}</b><small>{"<em>E</em>" if t["isExplicit"] else ""}{artist}</small></span><span class="song__d">{secs // 60}:{secs % 60:02d}</span>'
                 f'<a class="song__x" href="https://open.spotify.com/track/{tid}" target="_blank" rel="noopener" aria-label="Open {title} in Spotify">{LOGO}</a></li>')

COVERS.mkdir(parents=True, exist_ok=True)
with cf.ThreadPoolExecutor(6) as ex: rows = list(ex.map(one, tracks))
rows = [(a, s, h.replace("@@N@@", str(n + 1))) for n, (a, s, h) in enumerate(rows)]
if not rows: raise SystemExit("Spotify returned no tracks, page left unchanged")
index = ROOT / "index.html"; src = index.read_text()
new, n = re.subn(r"(<!-- playlist:start -->\n).*?([ \t]*<!-- playlist:end -->)", lambda m: m[1] + "\n".join(r for _, _, r in rows) + "\n" + m[2], src, flags=re.S)
if n != 1: raise SystemExit("playlist marks not found in index.html")
mins = round(sum(s for _, s, _ in rows) / 60)
long = f"{mins // 60} hr {mins % 60} min" if mins >= 60 else f"{mins} min"
head = ('          <div class="pl__cover" aria-hidden="true">' + "".join(f'<img src="assets/covers/{i}.jpg" width="300" height="300" alt="" loading="lazy">' for i, _, _ in rows[:4]) + '</div>\n'
        '          <h2 class="h2">Overnite references</h2>\n          <p class="body">These songs show the sound we\'re looking for. If yours fits in, send it.</p>\n'
        f'          <p class="pl__meta">{len(rows)} songs, {long}</p>\n')
new, n = re.subn(r"(<!-- playlist-head:start -->\n).*?([ \t]*<!-- playlist-head:end -->)", lambda m: m[1] + head + m[2], new, flags=re.S)
if n != 1: raise SystemExit("playlist-head marks not found in index.html")
index.write_text(new)
for f in COVERS.glob("*.jpg"):
    if f.stem not in {i for i, _, _ in rows}: f.unlink()
print(len(rows), "tracks")
