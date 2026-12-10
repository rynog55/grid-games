"""Write build_met.py (Metal Grid page builder): a copy of make_wiz_builder.py with Metal Grid content swapped in."""
p = open('make_wiz_builder.py').read()
def sub(a, b):
    global p
    assert a in p, a[:90]; p = p.replace(a, b)
sub("build_wiz.py (Wizard Grid page builder)", "build_met.py (Metal Grid page builder)")
sub("'<title>Wizard Grid</title>'", "'<title>Metal Grid</title>'")
sub("'family=IM+Fell+English:ital@0;1&family=DM+Sans'", "'family=Metal+Mania&family=DM+Sans'")
sub("'like a page of a spellbook'", "'like a tour poster'")
sub("""  --bg: #ecebef;
  --panel: #ffffff;
  --ink: #1b1622;
  --muted: #625a6c;
  --line: #d8d3de;
  --accent: #8c1d2b;
  --accent-2: #8a6416;""", """  color-scheme: dark;
  --bg: #0b0b0c;
  --panel: #161618;
  --ink: #ececec;
  --muted: #9c9ca3;
  --line: #2e2e33;
  --accent: #d8312a;
  --accent-2: #b9bec7;""")
sub('"IM Fell English", Georgia, "Times New Roman", serif;', '"Metal Mania", Impact, "Arial Black", sans-serif;')
sub('--bg: #15121a; --panel: #201b27; --ink: #f2ecf6; --muted: #a89eb3; --line: #3a3244;', '--bg: #0b0b0c; --panel: #161618; --ink: #ececec; --muted: #9c9ca3; --line: #2e2e33;')
sub('--accent: #e0687a; --accent-2: #e2b75a; --accent-ink: #1e0408;', '--accent: #d8312a; --accent-2: #b9bec7; --accent-ink: #ffffff;')
sub('Harry Potter trivia from the seven books</p>', 'Metallica studio albums, 1983 to now.</p>')
sub("<h1>Wizard <span>Grid</span></h1>", "<h1>Metal <span>Grid</span></h1>")
sub("name a <b>character</b> who fits", "name a <b>song</b> that fits")
sub("each character can be used once", "each song can be used once")
sub("Rows and columns can be houses, groups like the Order of the Phoenix or Dumbledore's Army, or traits like Animagus or Quidditch Seeker.",
    "Rows are Metallica's studio albums, and columns are facts about the song, like who has a writing credit, how long it runs, or where it sits on the album.")
i = p.index("<b>Easy</b> uses the four houses"); j = p.index("Your guesses are saved on this device.</p>", i)
p = p[:i] + ("Only songs from the 11 studio albums count, not covers, live albums or bonus tracks. "
             "Writing credits are as printed on each album. \"Former member credit\" means Dave Mustaine, Cliff Burton or Jason Newsted. "
             "\"Single\" includes promo singles. \"Grammy winner\" means the song itself won (The Call of Ktulu won for its live orchestra version). "
             "<b>Easy</b> uses the first five albums, from Kill 'Em All to the Black Album; <b>Hard</b> adds the six albums since, plus more writer and track facts. "
             "This is a fan-made game and isn't affiliated with Metallica. ") + p[j:]
i = p.index("const TYPE_ROWS = { G:"); j = p.index("const CLASH = [['y1','y2'],['pure','half']", i)
k = p.index("['in_R','in_H']];", j) + len("['in_R','in_H']];")
p = p[:i] + """const TYPE_ROWS = { kill: ["Kill 'Em All", '1983'], ride: ['Ride the Lightning', '1984'], master: ['Master of Puppets', '1986'], justice: ['...And Justice for All', '1988'], black: ['Metallica', 'The Black Album, 1991'], load: ['Load', '1996'], reload: ['Reload', '1997'], anger: ['St. Anger', '2003'], death: ['Death Magnetic', '2008'], hardwired: ['Hardwired... to Self-Destruct', '2016'], seasons: ['72 Seasons', '2023'] };
const COLS = {
  single: ['Released as a single', 'Promo singles count'],
  long7: ['7 minutes or longer', 'Album version'],
  long9: ['9 minutes or longer', 'Album version'],
  under5: ['Under 5 minutes', 'Album version'],
  opener: ['Album opener', 'Track 1'],
  closer: ['Album closer', 'Last track'],
  track4: ['Track 4', 'On the album'],
  titletrack: ['Title track', 'Named like the album'],
  oneword: ['One-word title', 'Just one word'],
  number: ['Number in the title', 'Digits or words'],
  the: ['Title starts with “The”', 'The …'],
  inst: ['Instrumental', 'No vocals'],
  grammy: ['Grammy winner', 'The song itself'],
  hu_only: ['Only Hetfield & Ulrich', 'Credited writers'],
  no_kirk: ['No Kirk Hammett credit', 'Writing credit'],
  w_hammett: ['Kirk Hammett credit', 'Writing credit'],
  w_burton: ['Cliff Burton credit', 'Writing credit'],
  w_mustaine: ['Dave Mustaine credit', 'Writing credit'],
  w_newsted: ['Jason Newsted credit', 'Writing credit'],
  w_trujillo: ['Robert Trujillo credit', 'Writing credit'],
  w_rock: ['Bob Rock credit', 'Producer as writer'],
  former: ['Former member credit', 'Mustaine, Burton or Newsted']
};
const CLASH = [['y1','y2'],['long7','under5'],['long9','under5'],['long7','long9'],['opener','closer'],['opener','track4'],['closer','track4'],['hu_only','w_hammett'],['hu_only','no_kirk'],['hu_only','former'],['w_hammett','no_kirk'],['former','w_burton'],['former','w_mustaine'],['former','w_newsted'],['hu_only','w_burton'],['hu_only','w_mustaine'],['hu_only','w_trujillo'],['hu_only','w_rock'],['hu_only','w_newsted']];""" + p[k:]
sub("'died', 'quidditch', 'seeker', 'prefect', 'animagus', 'pure', 'muggleborn', 'in_order', 'in_da', 'in_de', 'in_staff', 'in_ministry', 'in_weasley', 'in_G', 'in_S'",
    "'single', 'long7', 'under5', 'opener', 'closer', 'track4', 'oneword', 'inst', 'w_hammett', 'hu_only', 'former'")
sub("concat(['G', 'S', 'R', 'H', 'order', 'da', 'weasley', 'staff'])", "concat(['kill', 'ride', 'master', 'justice', 'black'])")
sub("rows: ['G', 'S', 'order'], cols: ['died', 'pure', 'in_staff']", "rows: ['kill', 'master', 'black'], cols: ['single', 'long7', 'hu_only']")
sub("open('wizards/data.json')", "open('metal/data.json')")
sub("open('wizard-grid.html', 'w')", "open('metal-grid.html', 'w')")
sub("'wz:", "'mg:")
sub("'Group × fact'", "'Album × song fact'")
sub("open('build_wiz.py', 'w')", "open('build_met.py', 'w')")
open('make_met_builder_out.py', 'w').write(p); print('ok')
# post-build text fixes are applied by tweak_met.py
