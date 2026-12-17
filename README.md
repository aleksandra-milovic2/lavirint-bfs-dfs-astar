# Rješavanje problema lavirinta: BFS, DFS i A*

Python implementacija za akademski projekat. Izrađena uz pomoć ChatGPT-a; pregledati i razumjeti prije predaje.

## Pokretanje
Python 3; instalirati `matplotlib` (`pip install matplotlib`), pa pokrenuti `python lavirint.py`.
U Colabu: učitati lavirint.py, zatim pokrenuti `!python lavirint.py`.

## Metodologija
0 = prohodno, 1 = zid; početak (0,0), cilj (n-1,n-1). Četiri pravca (desno, dolje, lijevo, gore), jedinična cijena. A* koristi Manhattan heuristiku i FIFO razrješavanje jednakih prioriteta. DFS obrnutim dodavanjem daje prednost navedenom redosljedu susjeda. Broj obrađenih čvorova uključuje početak i cilj ako je pronađen. Dužina putanje = broj prelaza, ne broj polja. Mjerenje vremena: medijana 101 poziva, bez crtanja ili generisanja lavirinta, uključuje rekonstrukciju putanje i evidenciju obrade. Testovi koriste fiksna sjemena 11,22,33,44,55. T1,T2,T4 imaju namjerno obezbijeđenu monotonu putanju; T3 ima dvije pregrade sa suprotnim prolazima; T5 ima neprohodnu pregradu. Nije reprezentativan slučajni uzorak svih lavirinata. Memorija nije mjerena. Vrijeme zavisi od računara.

Rezultati priloženi iz jednog izvršavanja na Linuxu, Python 3.13.5, Matplotlib 3.10.8. Ponovno pokretanje prepisuje rezultate i vremena.

GitHub: korisnik treba sam da objavi datoteke u svom repozitorijumu i navede stvarni link u radu.
