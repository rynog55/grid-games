import json, re, sys
from bs4 import BeautifulSoup
W = {'hetfield': 'H', 'ulrich': 'U', 'hammett': 'K', 'mustaine': 'M', 'burton': 'B', 'newsted': 'N', 'trujillo': 'T', 'rock': 'R'}
out = {}
for a in ['ride','master','justice','black','load','reload','anger','death','hardwired','seasons']:
    s = BeautifulSoup(json.load(open(f'{sys.argv[1]}/{a}.json'))['parse']['text'], 'lxml')
    tables = s.find_all('table', class_='tracklist')
    got = []; n = 0
    for t in tables:
        cap = (t.find('caption').get_text(' ', strip=True) if t.find('caption') else '').lower()
        if n and not any(k in cap for k in ('side', 'disc')): break   # stop at bonus / deluxe tables
        for tr in t.find_all('tr'):
            tds = tr.find_all(['th', 'td'])
            if len(tds) < 3 or not tds[0].get_text(strip=True).rstrip('.').isdigit(): continue
            n += 1
            title = re.sub(r'\s*\(instrumental\)', '', tds[1].get_text(' ', strip=True)).strip(' "“”')
            wr = ' '.join(x.get_text(' ', strip=True) for x in tds[2:-1]).lower()
            got.append([n, title, tds[-1].get_text(strip=True), ''.join(v for k, v in W.items() if k in wr)])
    out[a] = got
json.dump(out, open('metal/wiki_tracks.json', 'w'), ensure_ascii=False, indent=0)
for a, g in out.items(): print(a, len(g), [x[1] for x in g][-2:])
