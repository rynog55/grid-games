"""Metal Grid: answers are songs, not characters; albums are small, so allow single-answer squares (capped per grid)."""
t = open('metal-grid.html').read()
for a, b in [('That character isn’t in the list.', 'That song isn’t on the list.'), ('characters who would have worked.', 'songs that would have worked.'),
             ("const MIN = MODE === 'medium' ? 2 : 1;", "const MIN = 1;"),
             ("if (ok && solvable(rows, cols) && thin <= 2) return", "if (ok && solvable(rows, cols) && thin <= (MODE === 'medium' ? 4 : 5)) return")]:
    assert a in t, a; t = t.replace(a, b)
open('metal-grid.html', 'w').write(t); print('tweaked')
