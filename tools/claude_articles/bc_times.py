# Start times for the Based Camp quotations (Daniel's ask, 2026-12-24): a quote's link opens the episode's page with its
# player set to the second the quote is spoken (?timestamp=) and the transcript scrolled to the words (#:~:text=).
# bc_times.json = {link without a time: second}. The times come from our own copies of the audio. Links left out of it
# keep no time: quotes that are written text and never spoken, and episodes with audio only (no video), whose player
# ignores ?timestamp=. `python3 tools/claude_articles/bc_times.py` puts the times into the pages already built.
import glob, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
TIMES = json.load(open(HERE + '/bc_times.json', encoding='utf-8'))
def timed(url):
    """The link with its start time, or unchanged if it has none."""
    return url.replace('#:~:text=', f'?timestamp={TIMES[url]}#:~:text=', 1) if url in TIMES else url

if __name__ == '__main__':
    n = 0
    for p in sorted(glob.glob(HERE + '/../../docs/claude/basedcamp/**/index.html', recursive=True)):
        s = open(p, encoding='utf-8').read()
        t = re.sub(r'(?<=href=")https://basedcamppodcast\.substack\.com/p/[\w-]+(?:\?timestamp=\d+)?(#:~:text=[^"]*)(?=")',
                   lambda m: timed(re.sub(r'\?timestamp=\d+', '', m[0])), s)
        n += t.count('?timestamp=')
        if t != s: open(p, 'w', encoding='utf-8').write(t)
    print(n, 'Based Camp links with a start time')
