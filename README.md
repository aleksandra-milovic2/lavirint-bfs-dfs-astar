# Rješavanje problema lavirinta: BFS, DFS i A*

Istraživački rad iz predmeta Strukture podataka i algoritmi.

Univerzitet Donja Gorica – Fakultet primijenjene nauke  
Student: Aleksandra Milović, 25/027  
Godina: 2026.

## Opis projekta

Projekat obuhvata implementaciju i poređenje tri algoritma pretrage:

- BFS (Breadth-First Search)
- DFS (Depth-First Search)
- A* algoritam

Algoritmi su implementirani u programskom jeziku Python i testirani na pet lavirinata različitih dimenzija, uključujući lavirint bez rješenja.

## Pokretanje programa

Za izvršavanje programa korišćeni su Python 3.14 i Visual Studio Code.

Instalacija potrebne biblioteke:

```bash
python -m pip install matplotlib
```

Pokretanje programa:

```bash
python lavirint.py
```

## Metodologija

Algoritmi se porede na osnovu četiri kriterijuma:

- Dužina pronađene putanje
- Broj obrađenih čvorova
- Vrijeme izvršavanja
- Uspješnost pronalaženja rješenja

Mjerenje vremena izvršavanja ponavlja se 101 put, a kao konačna vrijednost koristi se medijana.

## Rezultati

Program generiše CSV datoteku sa rezultatima testiranja i grafičke prikaze pretrage lavirinata.

## Upotreba vještačke inteligencije

AI alat ChatGPT korišćen je za pomoć pri implementaciji algoritama, organizaciji programskog koda i vizuelizaciji rezultata. Program je pokrenut i testiran u razvojnom okruženju Visual Studio Code.
