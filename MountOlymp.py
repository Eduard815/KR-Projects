'''
Am utilizat ca euristica distanta euclidiana, calculand pentru fiecare nod parcurs distanta de la acesta pana la cel mai apropiat nod scop.
Deoarece distanta euclidiana dintre doua puncte reprezinta cea mai mica distanta dintre doua puncte. Pentru distantele reale dintre puncte 
am folosit marimi reale (costuri 1, 2, 3 corespunzatoare fiecarei lungime de muchie). Asadar, costul real al unei rute nu va fi supraestimat
niciodata. Astfel, solutia gasita va fi mereu optima.
Pentru orice doua noduri adiacente n1 si n2 este garantat ca h(n1) <= cost(n1->n2) + h(n2) deoarece distantele reale sunt reprezentate prin 
valori reale date de costul muchiilor, respectandu-se astfel regula de consistenta.

'''

from math import dist

class NodParcurgere:
    def __init__(self, nod, parinte, g, f):
        self.nod = nod
        self.parinte = parinte
        self.g = g
        self.f = f
        
    
    def test_scop(self, problema):
        return self.nod.info in problema.scop

    def aparitie_in_drum(self, nod_info):
        nod = self
        while nod is not None:
            if nod.nod.info == nod_info:
                return True
            nod = nod.parinte
        return False
    
    def expandeaza_nodcurent(self, problema):
        lista_succesori = []
        for (vecin, cost) in problema.muchii[self.nod.info]:
            if self.parinte and self.parinte.nod.info == vecin:
                continue
            g_vecin = self.g + cost
            h_vecin = problema.calculare_h(vecin)
            f_vecin = g_vecin + h_vecin
            nod_vecin = Nod(vecin, h_vecin)
            lista_succesori.append(NodParcurgere(nod_vecin, self, g_vecin, f_vecin))
        return lista_succesori

    

class Nod:
    def __init__(self, info, h):
        self.info = info
        self.h = h

class Problema:
    coordonate = {1:(0, 0), 2:(0, 3), 3:(0, 6),
                  4:(1, 1), 5:(1, 3), 6:(1, 5),
                  7:(2, 2), 8:(2, 3), 9:(2, 4),
                  10:(3, 0), 11:(3, 1), 12:(3, 2), 13:(3, 4), 14:(3, 5), 15:(3, 6),
                  16:(4, 2), 17:(4, 3), 18:(4, 4),
                  19:(5, 1), 20:(5, 3), 21:(5, 5),
                  22:(6, 0), 23:(6, 3), 24:(6, 6)}
    muchii = {1:[(2, 3), (10, 3)],
              2:[(1, 3), (3, 3), (5, 1)],
              3:[(2, 3), (15, 3)],
              4:[(5, 2), (11, 2)],
              5:[(2, 1), (4, 2), (6, 2), (8, 1)],
              6:[(5, 2), (14, 2)],
              7:[(8, 1), (12, 1)],
              8:[(5, 1), (7, 1), (9, 1)],
              9:[(8, 1), (13, 1)],
              10:[(1, 3), (11, 1), (22, 3)],
              11:[(4, 2), (10, 1), (12, 1), (19, 2)],
              12:[(7, 1), (11, 1), (16, 1)],
              13:[(9, 1), (14, 1), (18, 1)],
              14:[(6, 2), (13, 1), (15, 1), (21, 2)],
              15:[(3, 3), (14, 1), (24, 3)],
              16:[(12, 1), (17, 1)],
              17:[(16, 1), (18, 1), (20, 1)],
              18:[(13, 1), (17, 1)],
              19:[(11, 2), (20, 2)],
              20:[(17, 1), (19, 2), (21, 2), (23, 1)],
              21:[(14, 2), (20, 2)],
              22:[(10, 3), (23, 3)],
              23:[(20, 1), (22, 3), (24, 3)],
              24:[(15, 3), (23, 3)]}
    
    def __init__(self, start, scop, nr_pasi, algoritm):
        self.start = start
        self.scop = scop
        self.nr_pasi = nr_pasi
        self.algoritm = algoritm

        # Doar pentru IDA*, pentru afisarea de open ca la A*
        self.open_simulat = []
        self.scop_gasit = False


    def calculare_h(self, nod_info):
        return min(dist(self.coordonate[nod_info], self.coordonate[nod_scop]) for nod_scop in self.scop)
    

    def IDA(self):
        nod = Nod(self.start, self.calculare_h(self.start))
        nodStart = NodParcurgere(nod, None, 0, nod.h)

        nr_pas = 1

        Limita = nodStart.f

        nodCurent = nodStart #Pornim cu nodul initial
        while nr_pas <= self.nr_pasi:
            # Vreau atat nodCurent (pentru a-l actualiza cum se cere sa apelez repetitiv functia expandeaza)
            # Cat si Limita reactualizata
            (nodCurent, Limita) = self.expandeaza(nodCurent, Limita, nr_pas)
            if self.scop_gasit:
                return
            nr_pas += 1

        # Daca am terminat toi pasii dar nu am ajuns la un nod scop
        if self.open_simulat:
            self.open_simulat.sort(key = lambda x : (x.f, -x.g))
            print("[" + ", ".join(f"{nod.nod.info} ({int(nod.f)})" for nod in self.open_simulat) + "]")





    def expandeaza(self, nodCurent, Limita, nr_pas):
        N_MAX = float('inf')
        if nodCurent.f > Limita: # returnam nodul curent si masura f a lui, pentru a ne intoarce in IDA, unde reapelam expandeaza pt noul nodCurent
            return (nodCurent, nodCurent.f)
        else:
            if nodCurent.test_scop(self): # nu afisez drumul, ci direct nodul scop ca in cerinta.   Trebuie sa opresc algoritmul aici, contrar pseudocodului
                print(f"Output pentru nr pasi {self.nr_pasi}: {nodCurent.nod.info}")
                exit()
                #return
            
            # daca am ajuns la ultimul pas, facem open_simulat
            if nr_pas == self.nr_pasi:
                LS = nodCurent.expandeaza_nodcurent(self)
                for succesor in LS:
                    if not nodCurent.aparitie_in_drum(succesor.nod.info):
                        self.open_simulat.append(succesor)
                return (nodCurent, N_MAX)

            LS = nodCurent.expandeaza_nodcurent(self)   # Lista de succesori de format succesor, f_succesor
            if LS:
                minim = N_MAX
                for succesor in LS:
                    (s, Lim_succesor) = self.expandeaza(succesor, Limita, nr_pas)
                    if Lim_succesor < minim:
                        minim = Lim_succesor
                        s_minim = s
                return s_minim, minim
            else: return nodCurent, N_MAX




    def A(self):
        nr_pas = 0
        nod_start = Nod(self.start, self.calculare_h(self.start))
        np_start = NodParcurgere(nod_start, None, 0, nod_start.h)

        open = [np_start]
        closed = []
        while open: #and nr_pas < self.nr_pasi
            nod_curent = open.pop(0)

            if nod_curent.test_scop(self):
                print(f"Output pentru nr pasi {self.nr_pasi}: {nod_curent.nod.info}")
                return
                
            '''
            if nod_curent.test_scop(self):
                nr_pas += 1

                drum = []
                nod = nod_curent
                while nod is not None:
                    drum.append(nod)
                    nod = nod.parinte
                print(f"Solutie {nr_pas}: {"->".join(str(n.nod.info) for n in drum[::-1])}")
                continue
            '''
            
            
            succesori = nod_curent.expandeaza_nodcurent(self)
            closed.append(nod_curent)

            nr_pas += 1

            for s in succesori:
                nod_nou = None
                if not nod_curent.aparitie_in_drum(s.nod.info):
                    if s in open:
                        for nod in open:
                            if nod.nod.info == s.nod.info:
                                if nod.f > s.f or (nod.f == s.f and nod.g < s.g):
                                    open.remove(nod)
                                    nod_nou = s
                                break
                    elif s in closed:
                        for nod in closed:
                            if nod.nod.info == s.nod.info:
                                if nod.f > s.f or (nod.f == s.f and nod.g < s.g):
                                    closed.remove(nod)
                                    nod_nou = s
                                break
                    else:
                        nod_nou = s
                    if nod_nou:
                        open.append(nod_nou)
                        open.sort(key=lambda x: (x.f, -x.g))
            
            if nr_pas == self.nr_pasi:
                afisare = ", ".join(f"{nodParcurs.nod.info} ({int(nodParcurs.f)})" for nodParcurs in open)
                print("[" + afisare + "]")
                return
    





    def AorIDA(self):
        if self.algoritm == "A*":
            self.A()
        else:
            self.IDA()




def main():
    pb = Problema(12, [1, 20], 4, "IDA*")
    pb.AorIDA()

main()









