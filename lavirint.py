# Poređenje BFS, DFS i A* na lavirintima (0 = prolaz, 1 = zid).
from collections import deque
from heapq import heappush, heappop
from time import perf_counter_ns
from statistics import median
from random import Random
from pathlib import Path
import csv

PRAVCI = ((0, 1), (1, 0), (0, -1), (-1, 0))

def susjedi(m, cvor):
    r, c = cvor
    for dr, dc in PRAVCI:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(m) and 0 <= nc < len(m[0]) and m[nr][nc] == 0:
            yield nr, nc

def putanja(prethodnik, cilj):
    rezultat = []
    while cilj is not None:
        rezultat.append(cilj)
        cilj = prethodnik[cilj]
    return rezultat[::-1]

def bfs(m, pocetak, cilj):
    red = deque([pocetak])
    prethodnik = {pocetak: None}
    obradjeni = []
    while red:
        trenutni = red.popleft()
        obradjeni.append(trenutni)
        if trenutni == cilj:
            return putanja(prethodnik, cilj), obradjeni
        for s in susjedi(m, trenutni):
            if s not in prethodnik:
                prethodnik[s] = trenutni
                red.append(s)
    return [], obradjeni

def dfs(m, pocetak, cilj):
    stek = [pocetak]
    prethodnik = {pocetak: None}
    obradjeni = []
    while stek:
        trenutni = stek.pop()
        obradjeni.append(trenutni)
        if trenutni == cilj:
            return putanja(prethodnik, cilj), obradjeni
        for s in reversed(list(susjedi(m, trenutni))):
            if s not in prethodnik:
                prethodnik[s] = trenutni
                stek.append(s)
    return [], obradjeni

def heuristika(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(m, pocetak, cilj):
    # Zapis: (f, redosljed dodavanja, g, cvor).
    # Redosljed dodavanja razrjesava jednake prioritete.
    red = [(heuristika(pocetak, cilj), 0, 0, pocetak)]
    prethodnik = {pocetak: None}
    cijena = {pocetak: 0}
    obradjeni = []
    brojac = 0
    while red:
        _, _, g, trenutni = heappop(red)
        if g != cijena[trenutni]:
            continue
        obradjeni.append(trenutni)
        if trenutni == cilj:
            return putanja(prethodnik, cilj), obradjeni
        for s in susjedi(m, trenutni):
            nova = g + 1
            if nova < cijena.get(s, float('inf')):
                cijena[s] = nova
                prethodnik[s] = trenutni
                brojac += 1
                heappush(red, (nova + heuristika(s, cilj), brojac, nova, s))
    return [], obradjeni

def napravi_lavirint(n, sjeme, blokiran=False):
    """Nasumicni zidovi (~25%); garantovana putanja za rjesive testove."""
    rng = Random(sjeme)
    m = [[int(rng.random() < 0.25) for _ in range(n)] for _ in range(n)]
    r = c = 0
    m[r][c] = 0
    while (r, c) != (n-1, n-1):
        if r == n-1 or (c < n-1 and rng.random() < 0.5):
            c += 1
        else:
            r += 1
        m[r][c] = 0
    # T3: dvije pregrade sa suprotnim prolazima zahtijevaju obilazak.
    if n == 20 and not blokiran:
        m[n//3] = [1]*(n-1) + [0]
        m[2*n//3] = [0] + [1]*(n-1)
        # Obezbijedi povezanost prolaza bez uklanjanja pregrada.
        for r in range(n//3): m[r][-1] = 0
        for c in range(n): m[0][c] = 0; m[n//3+1][c] = 0; m[-1][c] = 0
        for r in range(n//3+1, n): m[r][0] = 0
    if blokiran:
        m[n//2] = [1]*n
    return m

def provjeri(m, p, pocetak, cilj):
    if not p:
        return
    assert p[0] == pocetak and p[-1] == cilj
    assert all(m[r][c] == 0 for r,c in p)
    assert all(heuristika(a,b)==1 for a,b in zip(p,p[1:]))

def prikazi(m, rezultati, ime, izlaz):
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap
    from matplotlib.patches import Patch
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.8))
    boje = ListedColormap(['white', '#303840', '#b9d9f4', '#f5bd54', '#219653', '#c73434'])
    for ax, (naziv, (p, obradjeni)) in zip(axes, rezultati.items()):
        slika = [red[:] for red in m]
        for r,c in obradjeni: slika[r][c] = 2
        for r,c in p: slika[r][c] = 3
        slika[0][0] = 4
        slika[-1][-1] = 5
        ax.imshow(slika, cmap=boje, vmin=0, vmax=5, interpolation='nearest')
        ax.set_title(f'{naziv} | obrađeno: {len(obradjeni)}')
        ax.set_xticks([]); ax.set_yticks([])
    fig.legend(handles=[Patch(color=boje(i), label=t) for i,t in [(1,'Zid'),(2,'Obrađeno'),(3,'Putanja'),(4,'Početak'),(5,'Cilj')]], loc='lower center', ncol=5, frameon=False)
    fig.tight_layout(rect=(0, .12, 1, 1))
    fig.savefig(izlaz / f'{ime}.png', dpi=220, bbox_inches='tight')
    plt.close(fig)

def main():
    izlaz = Path(__file__).resolve().parent / 'rezultati'
    izlaz.mkdir(exist_ok=True)
    testovi = [('T1',5,11,False),('T2',10,22,False),('T3',20,33,False),('T4',50,44,False),('T5',10,55,True)]
    redovi = []
    for ime,n,sjeme,blokiran in testovi:
        m = napravi_lavirint(n,sjeme,blokiran)
        pocetak, cilj = (0,0), (n-1,n-1)
        rezultati = {}
        for naziv, algoritam in [('BFS',bfs),('DFS',dfs),('A*',a_star)]:
            p, obradjeni = algoritam(m,pocetak,cilj)
            provjeri(m,p,pocetak,cilj)
            assert bool(p) != blokiran
            assert len(obradjeni) == len(set(obradjeni))
            vremena = []
            for _ in range(101):
                t = perf_counter_ns()
                algoritam(m,pocetak,cilj)
                vremena.append((perf_counter_ns()-t)/1e6)
            redovi.append([ime,n,naziv,len(p)-1 if p else '',len(obradjeni),round(median(vremena),6),bool(p)])
            rezultati[naziv] = p,obradjeni
        assert len(rezultati['BFS'][0]) == len(rezultati['A*'][0])
        if ime in ('T2','T3','T4','T5'):
            prikazi(m,rezultati,ime,izlaz)
    with (izlaz/'mjerenja.csv').open('w',newline='',encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(['test','dimenzija','algoritam','koraci','obradjeni_cvorovi','medijana_ms','uspjeh']); w.writerows(redovi)
    for red in redovi: print(*red,sep=' | ')

if __name__ == '__main__':
    main()
