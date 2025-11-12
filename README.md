# Mount Olympus Problem and Nine Men Morris

## Documentatie – Proiect KR

### 1.	Muntele Olimp
Pentru aceasta problema, am folosit drept functie euristica distanta euclidiana. Astfel, pentru orice nod n in graful dat, valoarea euristicii h(n) este egala cu distanta euclidiana de la nodul respectiv, la cel mai apropiat nod scop.
Euristica este calculata cu formula clasica pentru distantele dintre nodul curent n catre nodurile scop, dintre care se selecteaza distanta minima:
	h(n) = min(sqrt((xn – xscop)^2 + (yn - yscop)^2)) pentru toate nodurile scop
	Distanta euclidiana reprezinta cea mai scurta posibila cale dintre doua puncte, in cadrul algoritmului costurile muchiilor dintre oricare 2 noduri fiind 1, 2 sau 3, este garantat ca h(n) nu va supraestima costul adevarat, deci distanta h(n) estimata este garantat mai mica sau egala cu distant reala de la n la scop, euristica fiind admisibila.
	Regula de consistenta este respectata pentru orice noduri n1, n2 si scop date, distanta euclidiana satisfacand regula triunghiului astfel:
	h(n1) <= cost(n1, n2) + h(n2), unde:
        -	h(n1) = distanta minima de la nodul n1 la nodul scop
        -	cost(n1, n2) =  costul muchiei dintre cele doua noduri n1 si n2
        -	h(n2) = distanta minima de la nodul n2 la scop
Asadar, euristica este admisibila si indeplineste regula de consistenta, cu garantia ca atat A* cat si IDA* vor genera solutii optime.

### 2.	Nine Men’s Morris
Pentru rezolvarea acestei probleme am utilizat o euristica ce evalueaza pozitia unui jucator dupa criteriile urmatoare:
    1.	Numarul de mori formate.
    Acesta reprezinta cel mai important aspect al jocului, deoarece fiecare moara formata permite eliminarea unei piese adversare si deci ponderea 100.
    2.	Numarul de dubluri
    Reprezinta situatia in care 2 piese au fost plasate pe o linie, iar o atreia piesa lipseste din a forma o moara completa. Aceasta are o pondera mai mica decat cel alocat pentru formarea unei mori si mai mare decat cel pentru numarul de piese formate, avand ponderea 40.

### 3.	Numarul de piese plasate
Cu cat un jucator are mai multe piese, cu atat are un potential mai mare de realizare a mutarilor disponibile, avand o pondere de 15 (mai mica decat numarul de dubluri deoarece un numar mare de piese plasate nu dicteaza cu certitudine crearea de dubluri si de mori in absenta unei pozitionari avantajoase).

### 4.	Mobilitatea pieselor
Reprezinta numarul total de mutari posibile pentru jucator, si deci daca o piesa poate fi mutate sau este blocata, avand ponderea 10, fiind un criteriu ce afecteaza joocul in fazele ulterioare ale jocului.


