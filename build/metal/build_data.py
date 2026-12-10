"""songs.txt -> data.json for Metal Grid (same shape as the other grids). Rows = albums; credit left blank so search never reveals the album."""
import json, collections
ALBUMS = ['kill', 'ride', 'master', 'justice', 'black', 'load', 'reload', 'anger', 'death', 'hardwired', 'seasons']
YEAR = dict(zip(ALBUMS, [1983, 1984, 1986, 1988, 1991, 1996, 1997, 2003, 2008, 2016, 2023]))
TITLE = {'kill': "Kill 'Em All", 'ride': 'Ride the Lightning', 'master': 'Master of Puppets', 'justice': '...And Justice for All', 'black': 'Metallica',
         'load': 'Load', 'reload': 'Reload', 'anger': 'St. Anger', 'death': 'Death Magnetic', 'hardwired': 'Hardwired... to Self-Destruct', 'seasons': '72 Seasons'}
W = {'H': 'hetfield', 'U': 'ulrich', 'K': 'hammett', 'M': 'mustaine', 'B': 'burton', 'N': 'newsted', 'T': 'trujillo', 'R': 'rock'}
rows = [l.strip().split('|') for l in open('songs.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
last = collections.Counter(); 
for r in rows: last[r[0]] = max(last[r[0]], int(r[1]))
out = []
for alb, no, title, length, writers, tags in rows:
    m, s = length.split(':'); secs = int(m) * 60 + int(s)
    ws = writers.split(); tags = tags.split()
    cols = ['w_' + W[w] for w in ws if w not in 'HU']
    if ws == ['H', 'U']: cols.append('hu_only')
    if 'K' not in ws: cols.append('no_kirk')
    if any(w in 'MBN' for w in ws): cols.append('former')
    if secs >= 420: cols.append('long7')
    if secs < 300: cols.append('under5')
    if secs >= 540: cols.append('long9')
    if no == '1': cols.append('opener')
    if int(no) == last[alb]: cols.append('closer')
    if no == '4': cols.append('track4')
    if title.lower().strip('.').replace('...', '') == TITLE[alb].lower().strip('.').replace('...', ''): cols.append('titletrack')
    if len(title.replace('(', '').replace(')', '').split()) == 1: cols.append('oneword')
    if any(ch.isdigit() for ch in title) or any(w in title.lower().split() for w in ('one', 'two', 'four', 'ii', 'iii')): cols.append('number')
    if title.startswith('The '): cols.append('the')
    cols += [{'single': 'single', 'inst': 'inst', 'grammy': 'grammy'}[t] for t in tags]
    out.append([title, '', alb, ' '.join(cols), YEAR[alb]])
names = [o[0].lower() for o in out]; assert len(names) == len(set(names)), 'duplicate titles'
print(len(out), 'songs')
print(collections.Counter(c for o in out for c in o[3].split()))
json.dump({'songs': out, 'artists': []}, open('data.json', 'w'), ensure_ascii=False, separators=(',', ':'))
