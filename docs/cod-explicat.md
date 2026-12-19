# Codul explicat, fișier cu fișier

Ghidul urmează fișierele din [prima versiune 3D, commitul `5ad3d04`](https://github.com/galanache/double-slit-experiment-python/tree/5ad3d04565e5454cc3d7035fadeff5ba2cf57deb).

Numerele corespund fișierelor din acel commit. Fiecare linie de cod este acoperită. Intervalele scurte reunesc linii care formează aceeași instrucțiune sau includ documentația ei. Liniile goale separă logic blocurile, iar parantezele de pe linii proprii închid expresia precedentă.

Citind în ordine, urmărești pornirea, formulele, simularea, desenul și controalele. Ultimele două fișiere testează componentele separat și apoi prin integrarea lor în interfață.

## main.py

[Deschide fișierul](../main.py)

| Linie | Explicație |
| --- | --- |
| 1 | Descrie fișierul ca punctul de intrare al aplicației. |
| 3 | Importă Tkinter cu numele scurt `tk`. |
| 5 | Importă clasa care construiește conținutul ferestrei. |
| 8–9 | Definește funcția de pornire și îi documentează rolul. |
| 10 | Creează fereastra principală și interpretorul Tk asociat. |
| 11 | Montează controalele și cele două zone de desen în fereastră. |
| 12 | Pornește bucla care primește clickuri, mișcări și evenimente de la temporizator. |
| 15 | Testează dacă fișierul a fost lansat ca script. La import, fereastra nu se deschide. |
| 16 | Apelează funcția de pornire. |

## optics.py

[Deschide fișierul](../optics.py)

| Linie | Explicație |
| --- | --- |
| 1 | Anunță că modulul calculează intensitatea la distanță, pentru fante rectangulare identice. |
| 3 | Importă `Enum` ca să limităm configurațiile la trei opțiuni cu nume. |
| 4 | Importă cosinusul, sinusul, constanta π și funcția pentru ipotenuză. |
| 7–8 | Definește și documentează tipul care identifică modul optic. |
| 10 | Definește două fante cu unde coerente. Textul este afișat în selector. |
| 11 | Definește experimentul cu o singură fantă deschisă. |
| 12 | Definește două fante pentru care informația despre traseu elimină termenul de interferență. |
| 15–16 | Definește funcția `sinc` și documentează valoarea particulară la zero. |
| 17 | Calculează sin(u)/u pentru u nenul. La zero întoarce limita 1 și evită împărțirea la zero. |
| 20 | Începe definiția funcției care evaluează un punct de pe detector. |
| 21 | Primește poziția transversală față de centrul detectorului. |
| 22 | Primește lungimea de undă a luminii. |
| 23 | Primește lățimea unei fante. |
| 24 | Primește distanța dintre centrele fantelor. |
| 25 | Primește distanța de la placă la ecran. |
| 26 | Primește configurația: coerentă, fantă unică sau trasee distingibile. |
| 27–28 | Specifică un rezultat numeric și precizează că toate lungimile de intrare sunt în metri. |
| 29 | Calculează sin θ ca raport între cateta transversală și ipotenuza triunghiului detectorului. |
| 30 | Calculează `sinc²(π a sin θ / λ)`, anvelopa produsă de lățimea finită a fantei. |
| 31 | Verifică dacă numai o fantă este deschisă. |
| 32 | Întoarce intensitatea anvelopei pe scara de referință comună. O singură amplitudine la centru are un sfert din intensitatea celor două amplitudini egale adunate coerent. |
| 33 | Verifică dacă modul presupune trasee distingibile. |
| 34 | Adună cele două intensități individuale, câte un sfert din anvelopă fiecare. |
| 35 | Calculează jumătate din diferența de fază. Diferența de drum este d sin θ, iar o lungime de undă corespunde la 2π radiani. |
| 36 | Înmulțește anvelopa cu `cos²` al semi-diferenței de fază. Valorile oscilează între maxime și minime de interferență. |

## geometry.py

[Deschide fișierul](../geometry.py)

| Linie | Explicație |
| --- | --- |
| 1 | Descrie camera ortografică. Dimensiunea desenată nu depinde de adâncime. |
| 3 | Importă decoratorul care generează constructorul și egalitatea pentru o clasă de date. |
| 4 | Importă funcțiile pentru conversia în radiani și pentru rotații. |
| 6 | Dă numele `Point3D` unui tuplu cu trei coordonate numerice. |
| 7 | Stabilește rotația orizontală inițială la 38°. |
| 8 | Stabilește înclinarea inițială la 22°. |
| 11 | Face clasa imutabilă. Rotația produce un obiect nou. |
| 12–13 | Definește camera și precizează unitatea celor două unghiuri. |
| 15 | Inițializează unghiul orizontal din constanta implicită. |
| 16 | Inițializează înclinarea din constanta implicită. |
| 18–19 | Definește rotația controlată de deplasarea orizontală și verticală a mouse-ului. |
| 20 | Convertește deplasarea orizontală în grade și păstrează unghiul între 15° și 70°. |
| 21 | Face conversia pentru înclinare și o păstrează între −8° și 48°. |
| 22 | Construiește camera nouă cu unghiurile calculate. |
| 24–25 | Definește proiecția care primește un punct 3D și întoarce două coordonate pe planul imaginii. |
| 26 | Separă coordonata longitudinală x, transversală y și verticală z. |
| 27 | Convertește unghiul orizontal în radiani. |
| 28 | Convertește înclinarea în radiani. |
| 29 | Aplică prima linie a rotației în planul xy pentru coordonata orizontală proiectată. |
| 30 | Aplică a doua linie a aceleiași rotații pentru a obține adâncimea intermediară. |
| 31 | Proiectează z și adâncimea intermediară pe axa verticală, în funcție de înclinare. |
| 32 | Întoarce perechea pe care Tkinter o va transforma în pixeli. |

## simulation.py

[Deschide fișierul](../simulation.py)

| Linie | Explicație |
| --- | --- |
| 1 | Rezumă responsabilitățile modulului: validare și eșantionare a detecțiilor. |
| 3 | Importă căutarea binară care găsește intervalul dintr-o listă de praguri cumulate. |
| 4 | Importă coada cu dimensiune limitată care elimină automat elementele cele mai vechi. |
| 5 | Importă clasa de date pentru setări. |
| 6 | Importă funcția care produce sumele parțiale succesive. |
| 7 | Importă generatorul pseudoaleator standard, care poate primi o sămânță în teste. |
| 9 | Importă modurile experimentale și formula pură de intensitate. |
| 11 | Alege 801 intervale. Numărul impar plasează un centru de interval exact la mijlocul ecranului. |
| 12 | Limitează punctele istorice vizibile la 1.800, astfel încât redarea să rămână ușoară. |
| 14 | Documentează câmpurile fiecărei înregistrări de validare. |
| 15 | Deschide tabelul folosit în validare și la generarea interfeței. |
| 16 | Asociază lungimea de undă cu eticheta în nm și limitele admise. |
| 17 | Asociază lățimea fantei cu eticheta în µm și limitele admise. |
| 18 | Asociază distanța dintre centre cu eticheta în µm și limitele admise. |
| 19 | Stabilește intervalul distanței până la detector în metri. |
| 20 | Stabilește intervalul pentru jumătatea lățimii detectorului în milimetri. |
| 24 | Îngheață configurația după construcție, ca să nu se schimbe sub un profil deja calculat. |
| 25–26 | Definește setările fizice în unitățile afișate în aplicație. |
| 28 | Alege 532 nm drept valoare inițială a lungimii de undă. |
| 29 | Alege 55 µm ca lățime inițială. |
| 30 | Alege 220 µm ca distanță între centre. |
| 31 | Alege 1,2 m între placă și detector. |
| 32 | Alege un detector vizibil de la −14 la +14 mm. |
| 33 | Pornește cu ambele fante coerente. |
| 35–36 | Definește validarea care rulează automat după constructorul generat de `dataclass`. |
| 37 | Parcurge definiția fiecărui câmp numeric. |
| 38 | Citește valoarea prin numele atributului și verifică domeniul inclusiv. Comparația respinge și `NaN` sau infinitul. |
| 39 | Aruncă o eroare care numește câmpul și valorile admise. |
| 40 | Verifică relația dintre lățimea unei fante și distanța dintre centre. |
| 41 | Respinge fantele care s-ar atinge sau suprapune. |
| 42 | Verifică dacă modul este o valoare din enumerare. |
| 43 | Oferă un mesaj clar pentru un mod necunoscut. |
| 45 | Face metoda utilizabilă pe clasă, înainte de existența unei configurații. |
| 46–47 | Definește constructorul alternativ care primește textele din formular. |
| 48 | Pregătește dicționarul de valori numerice. |
| 49 | Parcurge cheile și etichetele. `_` semnalează că limitele vor fi verificate de constructor. |
| 50–51 | Încearcă să elimine spațiile, să accepte virgula zecimală și să transforme textul în număr. |
| 52–53 | Înlocuiește eroarea brută de conversie cu un mesaj referitor la câmpul introdus. |
| 54 | Construiește setările din argumentele numite. Constructorul verifică toate valorile. |
| 57–58 | Definește serviciul care deține profilul teoretic și detecțiile. |
| 60–61 | Primește setările și opțional un generator aleator reutilizabil sau determinist. |
| 62 | Păstrează configurația care a produs profilul. |
| 63 | Păstrează generatorul furnizat sau creează unul nou. |
| 64 | Inițializează coada punctelor. Fiecare pereche conține două coordonate normalizate. |
| 65 | Pornește de la zero detecții, inclusiv în contorul total. |
| 66–67 | Începe construirea profilului, apelând funcția de intensitate pentru fiecare interval. |
| 68 | Calculează centrul intervalului în [−1, 1], îl multiplică cu semilățimea și convertește milimetrii în metri. |
| 69 | Transformă nanometrii în metri. |
| 70 | Transformă lățimea fantei din micrometri în metri. |
| 71 | Transformă distanța dintre fante din micrometri în metri. |
| 72 | Transmite lungimea exprimată deja în metri. |
| 73 | Transmite modul optic ales. |
| 75 | Repetă calculul pentru toate intervalele detectorului. |
| 77 | Construiește praguri din sume cumulative. Un interval luminos ocupă o porțiune mai mare din suma totală. |
| 79–80 | Definește generarea și înregistrarea unei detecții cu două coordonate. |
| 81 | Alege uniform o valoare între zero și suma intensităților. |
| 82 | Găsește prin căutare binară primul prag mai mare decât valoarea aleasă. În caz de rotunjire, rezultatul rămâne un indice valid. |
| 83 | Alege o poziție continuă în intervalul găsit și o mapează în [−1, 1]. |
| 84 | Alege independent înălțimea uniformă, folosind ipoteza fantelor verticale lungi. |
| 85 | Adună coordonatele într-un singur tuplu. |
| 86 | Înregistrează punctul în coada de detecții recente. |
| 87 | Incrementează numărul total, inclusiv după ce coada a ajuns la capacitate. |
| 88 | Întoarce punctul pentru ca interfața să îl deseneze imediat. |
| 90–91 | Definește operația de curățare a detectorului. |
| 92 | Elimină punctele memorate. |
| 93 | Resetează contorul, păstrând profilul și configurația. |

## scene.py

[Deschide fișierul](../scene.py)

| Linie | Explicație |
| --- | --- |
| 1 | Prezintă cele două zone de desen din interfață, scena și graficul. |
| 3 | Importă Tkinter pentru clasa `Canvas`. |
| 4 | Importă coada folosită pentru identificatorii punctelor. |
| 6 | Aduce camera și tipul de punct din stratul matematic. |
| 7 | Importă modurile pentru a decide câte fante se văd. |
| 8 | Importă modelul și limita comună a detecțiilor vizibile. |
| 10 | Definește culoarea de fundal în format RGB hexazecimal. |
| 11 | Definește culoarea grilelor. |
| 12 | Definește culoarea textului secundar. |
| 13 | Definește accentul pentru lumină, curbă și detecții. |
| 14 | Localizează sursa pe axa longitudinală. |
| 15 | Localizează placa cu fante pe aceeași axă. |
| 16 | Stabilește semilățimea schematică a detectorului. |
| 17 | Stabilește semiînălțimea schematică. |
| 18 | Folosește 300 de benzi pentru a desena predicția continuă pe detector. |
| 21–22 | Definește un Canvas specializat care afișează banca optică și punctele. |
| 24–25 | Definește constructorul scenei care se poate roti. |
| 26 | Inițializează clasa Tk cu fundalul, înălțimea preferată și margine zero. |
| 27 | Creează camera implicită. |
| 28 | Inițializează poziția salvată a mouse-ului. |
| 29 | Așteaptă un model furnizat de aplicație. |
| 30 | Lasă predicția ascunsă inițial. |
| 31 | Pregătește coada de identificatori ai obiectelor Tk pentru puncte. |
| 32 | Redesenează scena când Canvas-ul își schimbă dimensiunea. |
| 33 | Asociază apăsarea butonului stâng cu începutul tragerii. |
| 34 | Asociază mișcarea cu butonul apăsat cu rotația. |
| 36–38 | Primește evenimentul de apăsare și salvează coordonatele mouse-ului. |
| 40–41 | Definește tratarea unei deplasări ulterioare. |
| 42 | Extrage ultima poziție memorată a mouse-ului. |
| 43 | Calculează deplasarea relativă și creează camera rotită. |
| 44 | Salvează noua poziție pentru următorul eveniment. |
| 45 | Redesenează geometria și punctele cu noua cameră. |
| 47–48 | Definește revenirea la unghiul inițial. |
| 49 | Înlocuiește camera cu una construită din valorile implicite. |
| 50 | Actualizează imaginea fără a schimba modelul. |
| 52–53 | Definește metoda prin care aplicația setează modelul și opțiunea de predicție. |
| 54 | Memorează modelul activ. |
| 55 | Memorează starea bifei pentru benzile de intensitate. |
| 56 | Desenează configurația primită. |
| 58–59 | Definește transformarea unui punct 3D în pixeli Tkinter. |
| 60 | Citește spațiul curent disponibil. |
| 61 | Alege aceeași scară pe ambele axe, limitată de dimensiunea mai restrictivă. |
| 62 | Transformă punctul din lumea 3D în planul camerei. |
| 63 | Mută originea aproape de centrul Canvas-ului. Scade componenta verticală, deoarece pixelii Tk cresc în jos. |
| 65–66 | Definește un segment 3D, cu opțiuni grafice primite ca argumente numite. |
| 67 | Proiectează capetele, desface coordonatele și trece stilul la Tk. |
| 69–70 | Definește o suprafață dreptunghiulară în planul cu x constant. |
| 71 | Enumeră cele patru colțuri în ordinea conturului. |
| 72 | Proiectează fiecare colț și aplatizează perechile într-o listă de pixeli. |
| 73 | Trasează poligonul final și întoarce identificatorul Tk. |
| 75–77 | Proiectează punctul de ancorare și scrie eticheta aparatului acolo. |
| 79–80 | Definește desenarea plăcii din dreptunghiuri care lasă goluri. |
| 81 | Transformă semidistanța fizică dintre fante în unități schematice. |
| 82 | Transformă semilățimea fantei în aceleași unități. |
| 83 | Plasează centrul fantei din stânga. |
| 84–85 | Adaugă centrul fantei din dreapta atunci când experimentul folosește două deschideri. |
| 86 | Pregătește culorile de umplere și de margine pentru toate panourile. |
| 87 | Desenează bara solidă de deasupra fantelor. |
| 88 | Desenează bara solidă de sub fante. |
| 89 | Începe porțiunea mediană de la marginea stângă a plăcii. |
| 90 | Parcurge centrele deschiderilor de la stânga la dreapta. |
| 91 | Desenează materialul dintre marginea curentă și începutul deschiderii. |
| 92 | Sare peste lățimea fantei până la marginea ei dreaptă. |
| 93 | Umple materialul rămas până la marginea dreaptă a plăcii. |
| 95–96 | Definește ecranul cu fundal și predicție opțională. |
| 97 | Obține poziția longitudinală a detectorului. |
| 98 | Desenează fundalul întunecat al detectorului. |
| 99 | Verifică opțiunea de a afișa profilul teoretic pe suprafață. |
| 100 | Parcurge benzile transversale în care va fi împărțit ecranul. |
| 101 | Calculează poziția centrului fiecărei benzi pe intervalul [0, 1]. |
| 102 | Citește cea mai apropiată valoare discretă de intensitate. |
| 103 | Construiește o culoare RGB hexazecimală devenind mai luminoasă pe măsură ce intensitatea crește. |
| 104 | Calculează marginea stângă a benzii în coordonate 3D. |
| 105 | Calculează marginea dreaptă a aceleiași benzi. |
| 106 | Desenează banda. Conturul de aceeași culoare acoperă cusăturile dintre poligoane la randare. |
| 107–110 | Trasează conturul detectorului. Umplerea goală păstrează culorile deja desenate. |
| 112–113 | Definește conversia distanței fizice într-o coordonată schematică. |
| 114 | Mută detectorul în funcție de distanța setată, cu o deplasare și o scară fixe. |
| 116–117 | Definește adăugarea unui punct pe detector. |
| 118 | Desparte perechea normalizată în poziția transversală și înălțime. |
| 119 | Scalează perechea la dimensiunile detectorului și proiectează punctul 3D rezultat. |
| 120 | Verifică dacă sunt deja desenate toate punctele permise. |
| 121 | Șterge cel mai vechi obiect din scenă și îi scoate identificatorul din coadă. |
| 122 | Desenează un punct mic centrat în pixelul proiectat. |
| 123 | Păstrează identificatorul pentru ștergerea ulterioară. |
| 125–126 | Definește redesenarea completă, folosită la rotație, redimensionare și schimbare de setări. |
| 127 | Elimină toate obiectele din Canvas. |
| 128 | Renunță la identificatorii elementelor șterse. |
| 129–130 | Se oprește dacă scena încă nu are un model. |
| 131–132 | Trasează liniile longitudinale ale grilei de la baza scenei. |
| 133–134 | Trasează liniile transversale ale aceleiași grile. |
| 135 | Desenează traseul optic indicativ de la sursă până la planul cu fante. |
| 136 | Desenează corpul sursei ca un segment gros cu extremități rotunjite. |
| 137 | Trasează placa în fața sursei. |
| 138 | Trasează detectorul după placă în ordinea de desen. |
| 139–140 | Reproiectează toate detecțiile recent memorate în model. |
| 141 | Poziționează eticheta sursei deasupra corpului. |
| 142 | Poziționează eticheta plăcii deasupra fantelor. |
| 143 | Poziționează eticheta detectorului deasupra suprafeței de detecție. |
| 146–147 | Definește Canvas-ul pentru intensitatea teoretică. |
| 149–150 | Definește constructorul graficului redimensionabil. |
| 151 | Alege fundalul și înălțimea preferată a graficului. |
| 152 | Inițializează graficul fără model. |
| 153 | Cere redesenarea când se schimbă dimensiunea Canvas-ului. |
| 155–156 | Definește operația de schimbare a profilului afișat. |
| 157 | Memorează modelul nou. |
| 158 | Redesenează graficul cu datele primite. |
| 160–161 | Definește construirea axelor și traseului. |
| 162 | Șterge desenul anterior. |
| 163–164 | Amână desenul când modelul lipsește sau zona tocmai se inițializează. |
| 165 | Lasă margini la stânga și la dreapta pentru axă și numere. |
| 166 | Lasă margini verticale pentru etichetele de jos. |
| 167 | Fixează cele trei niveluri ale scării de intensitate. |
| 168 | Convertește intensitatea în coordonată y, orientată în sus. |
| 169 | Desenează linia orizontală pentru nivelul ales. |
| 170 | Scrie valoarea nivelului, aliniată spre dreapta. |
| 171 | Citește semilățimea în milimetri. |
| 172 | Alege cinci repere transversale normalizate. |
| 173 | Transformă reperul în coordonată x pe grafic. |
| 174 | Trasează linia verticală și mica extensie pentru gradație. |
| 175 | Arată poziția reală în milimetri. |
| 176 | Scrie numele și unitatea axei orizontale. |
| 177 | Pregătește lista coordonatelor curbei. |
| 178 | Parcurge intensitățile și indicii lor din profil. |
| 179 | Așază fiecare valoare în centrul intervalului corespunzător. |
| 180 | Adaugă perechea de pixeli, inversând orientarea axei verticale. |
| 181 | Unește punctele cu o linie de culoare accent. |

## app.py

[Deschide fișierul](../app.py)

| Linie | Explicație |
| --- | --- |
| 1 | Descrie acest fișier ca stratul de controale și animație. |
| 3 | Importă Tkinter pentru fereastră și variabilele observabile. |
| 4 | Importă setul de controale ttk, care permite aplicarea unei teme. |
| 6 | Importă enumerarea modurilor de experiment. |
| 7 | Importă cele două Canvas-uri specializate. |
| 8 | Importă definițiile câmpurilor, configurația, modelul și limita punctelor. |
| 10 | Stabilește intervalul de 40 ms dintre cadre, adică 25 de cadre pe secundă în condiții ideale. |
| 11 | Oferă patru viteze nominale, toate multipli de 25 ca să dea un număr întreg de puncte pe cadru. |
| 12 | Păstrează modurile în ordinea selectorului. |
| 13 | Alege fundalul ferestrei. |
| 14 | Alege fundalul panoului lateral. |
| 15 | Alege culoarea textului principal. |
| 16 | Alege accentul pentru acțiunea principală și mesajele de succes. |
| 17 | Alege culoarea instrucțiunilor mai puțin proeminente. |
| 18 | Alege culoarea mesajelor de eroare. |
| 21–22 | Definește containerul principal, care leagă controalele și temporizatorul de model. |
| 24–25 | Definește constructorul care primește fereastra Tk existentă. |
| 26 | Configurează tema înainte de construirea widgeturilor. |
| 27 | Inițializează cadrul principal cu margini interioare. |
| 28 | Setează titlul ferestrei. |
| 29 | Cere dimensiunea inițială. |
| 30 | Limitează micșorarea pentru a păstra controalele utilizabile. |
| 31 | Leagă închiderea ferestrei de metoda care oprește și temporizatorul. |
| 32 | Păstrează fereastra pentru închiderea ulterioară. |
| 33 | Întinde cadrul principal pe întreaga fereastră. |
| 34 | Atribuie coloanei cu desene spațiul orizontal suplimentar. |
| 35 | Atribuie rândului de conținut spațiul vertical suplimentar. |
| 36 | Pornește de la setările implicite cu un model nou. |
| 37 | Folosește `None` pentru a reprezenta absența unui cadru programat. |
| 38 | Pregătește dicționarul de câmpuri de text. |
| 39 | Păstrează starea bifei de predicție într-o variabilă Tk. |
| 40 | Creează variabila observată de eticheta de stare. |
| 41 | Creează variabila observată de eticheta de detecții. |
| 43 | Creează titlul mare. |
| 44 | Așază titlul pe primul rând, deasupra ambelor coloane. |
| 45 | Creează panoul cu setări și îi adaugă spațiu interior. |
| 46 | Așază panoul în stânga și îl întinde pe verticală. |
| 47 | Populează panoul cu setări, butoane și stare. |
| 48 | Creează cadrul care va găzdui desenele. |
| 49 | Întinde acel cadru pe toată celula din dreapta. |
| 50 | Adaugă banca optică și graficul. |
| 51 | Afișează starea inițială în ambele vederi. |
| 53–54 | Definește aplicarea paletei pe widgeturi. |
| 55 | Atribuie fundalul ferestrei Tk. |
| 56 | Creează obiectul prin care sunt configurate stilurile ttk. |
| 57 | Selectează tema `clam`, care aplică această paletă pe platformele Tk. |
| 58 | Configurează fundalul cadrelor obișnuite. |
| 59 | Configurează fundalul cadrelor panoului lateral. |
| 60 | Configurează fundalul și textul etichetelor obișnuite. |
| 61 | Adaptează etichetele din panou la fundalul acestuia. |
| 62 | Setează stilul mesajelor de stare în culoarea accentului. |
| 63 | Setează stilul mesajelor de validare eșuată. |
| 64 | Alege dimensiunea și grosimea fontului pentru titlul mare. |
| 65 | Alege fontul titlurilor pentru scenă și grafic. |
| 66 | Aplică o culoare secundară pentru indicații. |
| 67 | Configurează spațiul interior și culorile butoanelor obișnuite. |
| 68 | Schimbă fundalul butonului în starea activă. |
| 69 | Evidențiază butonul de pornire cu fundalul mentă. |
| 70 | Îi atribuie o nuanță distinctă pentru starea activă. |
| 71 | Asortează caseta de bifat la panou. |
| 72 | Păstrează fundalul panoului când caseta este activă. |
| 73 | Alege un fundal deschis și text închis pentru câmpurile editabile. |
| 74 | Aplică același text închis selectorului. |
| 75 | Deschide fundalul listei de selecție în starea fără editare directă. |
| 77–78 | Definește construirea controalelor laterale. |
| 79 | Permite coloanei panoului să ocupe lățimea disponibilă. |
| 80 | Pornește contorul rândurilor de la zero. |
| 81 | Scrie titlul panoului, aliniat la stânga. |
| 82 | Avansează la primul câmp. |
| 83 | Citește cheia și eticheta fiecărui parametru. |
| 84 | Adaugă eticheta deasupra intrării. |
| 85 | Creează controlul pentru text. |
| 86 | Inserează în câmp valoarea deja validată în model. |
| 87 | Așază câmpul sub etichetă și îl întinde pe lățime. |
| 88 | Permite aplicarea setărilor cu Enter. |
| 89 | Memorează controlul după cheia câmpului. |
| 90 | Rezervă două rânduri pentru parametrul următor. |
| 91 | Adaugă eticheta de configurare a fantelor. |
| 92 | Umple selectorul cu numele modurilor și împiedică textul arbitrar. |
| 93 | Alege prima opțiune, două fante coerente. |
| 94 | Poziționează selectorul sub etichetă. |
| 95 | Leagă butonul de validarea și aplicarea parametrilor. |
| 96 | Creează eticheta care urmărește mesajul de stare și limitează lățimea textului. |
| 97 | Așază mesajul sub butonul de aplicare. |
| 98 | Mută cursorul la secțiunea de detecții. |
| 99 | Creează eticheta pentru viteza simulării. |
| 100 | O aliniază la stânga panoului. |
| 101 | Creează selectorul de viteze disponibile. |
| 102 | Alege a doua viteză, 100 detecții pe secundă. |
| 103 | Poziționează selectorul de viteză. |
| 104 | Creează butonul de pornire și pauză. |
| 105 | Întinde butonul pe lățimea panoului. |
| 106 | Creează cadrul în care butoanele secundare stau unul lângă altul. |
| 107 | Întinde cadrul în celula sa. |
| 108 | Împarte spațiul disponibil între cele două coloane. |
| 109 | Adaugă butonul pentru exact o detecție. |
| 110 | Adaugă butonul de curățare a detectorului. |
| 111–113 | Creează și așază bifa de predicție. Variabila stochează starea, iar comanda actualizează desenele. |
| 115–116 | Definește alcătuirea panoului de rezultate. |
| 117 | Permite desenelor să se lărgească odată cu fereastra. |
| 118 | Rezervă scenei cea mai mare parte a spațiului vertical suplimentar. |
| 119 | Rezervă o parte din spațiul vertical suplimentar graficului. |
| 120 | Creează cadrul titlului scenei. |
| 121 | Întinde titlul și comanda de repoziționare pe primul rând. |
| 122 | Scrie numele scenei în partea stângă. |
| 123 | Așază la dreapta butonul de resetare a camerei. |
| 124 | Construiește Canvas-ul scenei 3D. |
| 125 | Îl întinde pe toată zona alocată. |
| 126 | Afișează sub scenă instrucțiunea de rotație. |
| 127 | Afișează aliniat la dreapta contorul actual. |
| 128 | Afișează numele graficului și faptul că reprezintă modelul teoretic. |
| 129 | Construiește Canvas-ul profilului. |
| 130 | Întinde graficul pe spațiul alocat. |
| 132–134 | Tratează acțiunea Reset view prin metoda camerei din scenă. |
| 136–137 | Definește actualizarea coordonată a desenelor și a contorului. |
| 138 | Trimite modelul și starea bifei către scena 3D. |
| 139 | Trimite același model către grafic. |
| 140 | Sincronizează textul contorului. |
| 142–143 | Definește formatarea statisticii de detecții. |
| 144 | Citește numărul total din model. |
| 145 | Alege singularul pentru o singură detecție. |
| 146 | Adaugă informația despre limita de desen doar dacă detectorul a depășit-o. |
| 147 | Actualizează eticheta cu numărul formatat. |
| 149–150 | Definește aplicarea setărilor. Parametrul opțional acceptă și evenimentul trimis de tasta Enter. |
| 151–153 | Citește textele, preia modul selectat și cere serviciului să construiască o configurație validă. |
| 154 | Interceptează eroarea de validare pentru a o afișa în fereastră. |
| 155 | Aplică stilul vizual de eroare. |
| 156 | Afișează descrierea exactă a problemei. |
| 157 | Întrerupe aplicarea înainte de orice modificare a modelului activ. |
| 158 | Restabilește stilul de succes după o validare reușită. |
| 159 | Confirmă aplicarea setărilor. |
| 160 | Compară configurația validă cu cea deja activă. |
| 161 | Oprește temporizatorul dacă experimentul trebuie înlocuit. |
| 162 | Creează profilul nou și păstrează generatorul aleator existent. |
| 163 | Actualizează desenele și contorul pentru configurația nouă. |
| 165–166 | Definește operația care detectează un singur foton simulat. |
| 167 | Cere modelului un punct și îl desenează fără a reconstrui scena. |
| 168 | Actualizează numărul de detecții. |
| 170–171 | Definește curățarea vizuală și numerică a detectorului. |
| 172 | Resetează istoricul din model. |
| 173 | Actualizează desenele pentru a elimina punctele vechi. |
| 175–176 | Definește comutarea temporizatorului între pornire și pauză. |
| 177 | Verifică dacă nu există deja un cadru programat. |
| 178 | Schimbă textul butonului în acțiunea disponibilă, pauză. |
| 179 | Programează primul cadru și salvează identificatorul pentru anulare. |
| 180–181 | Dacă simularea rula deja, apelează operația de pauză. |
| 183–184 | Definește pauza, care păstrează detecțiile existente. |
| 185–186 | Anulează următorul cadru dacă există unul programat. |
| 187 | Marchează absența unei programări după anulare. |
| 188 | Afișează din nou textul Start. |
| 190–191 | Definește ce se întâmplă o dată la fiecare cadru de animație. |
| 192 | Transformă viteza selectată în număr de puncte pentru 40 ms. |
| 193 | Eșantionează și desenează câte un punct la fiecare iterație. |
| 194 | Actualizează contorul după întregul grup de puncte. |
| 195 | Programează cadrul următor fără a bloca interfața. |
| 197–198 | Definește închiderea coordonată a aplicației. |
| 199 | Oprește temporizatorul, inclusiv dacă se pregătea încă un cadru. |
| 200 | Distruge fereastra și widgeturile pe care le conține. |

## tests/test_model.py

[Deschide fișierul](../tests/test_model.py)

| Linie | Explicație |
| --- | --- |
| 1 | Identifică testele unitare care pot rula fără deschiderea unei ferestre. |
| 3 | Importă cadrul de testare din biblioteca standard. |
| 4 | Importă funcția care creează o configurație nouă cu un câmp modificat. |
| 5 | Aduce funcțiile și constanta pentru calculul independent al minimelor. |
| 6 | Importă generatorul aleator pentru verificări statistice repetabile. |
| 8 | Importă camera verificată de testele de proiecție. |
| 9 | Importă formulele și modurile optice. |
| 10 | Importă tabloul de parametri, limitele și serviciul testat. |
| 13 | Grupează testele formulelor de difracție și interferență. |
| 14 | Definește testul pentru punctele de referință ale funcției sinc. |
| 15 | Verifică valoarea exactă 1 la zero. |
| 16 | Verifică faptul că sinc(π) este practic zero. Toleranța este necesară pentru calculele cu virgulă mobilă. |
| 18 | Definește verificarea normalizării și simetriei. |
| 19 | Asociază fiecărui mod maximul central așteptat. |
| 20 | Creează un subtest care identifică modul în cazul unui eșec. |
| 21 | Pregătește lungimile în metri și configurația. |
| 22 | Verifică intensitatea exact în centrul detectorului. |
| 23 | Verifică egalitatea intensității la 2 mm spre stânga și spre dreapta. |
| 25 | Definește comparația celor două moduri cu ambele fante deschise. |
| 26 | Stabilește geometria și lungimea de undă a testului. |
| 27 | Rezolvă independent condiția d sin θ = λ/2, apoi calculează poziția pe detector. |
| 28 | Pregătește argumentele comune ale celor două apeluri. |
| 29 | Confirmă că poziția este un minim coerent. |
| 30 | Confirmă că poziția primește lumină în modul distingibil. |
| 32 | Definește un test pentru primul minim al anvelopei unei fante. |
| 33 | Stabilește lungimea de undă și lățimea fantei în metri. |
| 34 | Transformă condiția a sin θ = λ într-o poziție pe ecran. |
| 35 | Verifică intensitatea aproape zero la poziția calculată. |
| 38 | Grupează testele de conversie și validare. |
| 39 | Definește datele recreate înaintea fiecărui test din clasă. |
| 40 | Construiește setările standard. |
| 41 | Imită formularul, scriind valorile din setări sub formă de text. |
| 43 | Definește cazul unui număr valid introdus cu virgulă și spații. |
| 44 | Înlocuiește distanța implicită cu textul de test. |
| 45 | Construiește configurația în modul cu o singură fantă. |
| 46 | Verifică conversia în valoarea numerică așteptată. |
| 47 | Verifică păstrarea modului ales. |
| 49 | Definește testul intrărilor care nu pot fi convertite. |
| 50 | Include șirul gol, un cuvânt și un separator zecimal invalid. |
| 51 | Creează un subtest pentru fiecare valoare problematică. |
| 52 | Introduce valoarea în câmpul de lungime de undă. |
| 53–54 | Confirmă că operația ridică `ValueError` cu un mesaj de conversie inteligibil. |
| 56 | Definește verificarea limitelor inclusiv pentru valori speciale. |
| 57 | Parcurge toate câmpurile numerice și intervalele lor. |
| 58 | Încearcă o valoare sub limită, una peste limită, `NaN` și infinit. |
| 59 | Identifică exact combinația câmp–valoare din subtest. |
| 60–61 | Construiește o configurație cu acea valoare și verifică mesajul de domeniu. |
| 63 | Definește verificarea relației dintre fante și a configurației selectate. |
| 64–65 | Confirmă respingerea unei lățimi egale cu distanța dintre centre. |
| 66–67 | Confirmă respingerea unui mod care nu aparține enumerării. |
| 70 | Grupează testele pentru profil și generarea de detecții. |
| 71 | Definește testul de structură și simetrie a profilului. |
| 72 | Construiește un model cu setările standard. |
| 73 | Verifică numărul de intervale folosit. |
| 74 | Verifică valoarea normalizată a intervalului central. |
| 75 | Pune în pereche fiecare valoare cu imaginea ei în oglindă. |
| 76 | Confirmă că modelul nu produce valori negative. |
| 77 | Verifică simetria cu toleranță de 12 zecimale. |
| 79 | Definește verificarea distribuției, coordonatelor și istoricului punctelor. |
| 80 | Alege sămânța 17 pentru rezultate identice la rulări repetate. |
| 81 | Inițializează contoarele celor două regiuni de comparat. |
| 82 | Calculează primul minim și îl normalizează la semilățimea de 14 mm. |
| 83 | Generează suficiente detecții pentru a distinge cele două regiuni. |
| 84 | Recuperează coordonatele fiecărui punct generat. |
| 85 | Verifică faptul că punctul este în suprafața normalizată a detectorului. |
| 86 | Numără punctele dintr-o bandă îngustă centrată pe maxim. |
| 87 | Numără punctele dintr-o bandă de aceeași lățime în jurul minimului. |
| 88 | Verifică faptul că maximul primește cel puțin de 12 ori mai multe evenimente. |
| 89 | Verifică numărul total de evenimente. |
| 90 | Verifică faptul că istoricul vizibil este limitat. |
| 91 | Cere ștergerea detecțiilor. |
| 92 | Confirmă resetarea contorului. |
| 93 | Confirmă golirea istoricului. |
| 96 | Grupează testele camerei 3D. |
| 97 | Definește comparația între două proiecții cu rezultate cunoscute. |
| 98 | Verifică faptul că în lipsa rotației proiecția păstrează coordonatele x și z. |
| 99 | Proiectează un punct cunoscut după două rotații de 90°. |
| 100 | Verifică rezultatul orizontal −4. |
| 101 | Verifică rezultatul vertical −2. |
| 103 | Definește verificarea limitelor de rotație. |
| 104 | Verifică plafonul azimutului și limita inferioară a înclinării. |
| 105 | Verifică limita inferioară a azimutului și plafonul înclinării. |

## tests/test_app.py

[Deschide fișierul](../tests/test_app.py)

| Linie | Explicație |
| --- | --- |
| 1 | Identifică testele de integrare care exercită widgeturile Tk și pornirea scriptului. |
| 3 | Importă funcția cu care se testează importul lui `main`. |
| 4 | Importă utilitarul de rulare a unui modul ca script. |
| 5 | Importă Tkinter pentru ferestre și variabilele evenimentelor. |
| 6 | Importă cadrul de testare. |
| 7 | Importă un container simplu pentru coordonatele simulate ale mouse-ului. |
| 8 | Importă înlocuirea temporară a obiectelor, folosită doar la testul intrării în program. |
| 10 | Importă aplicația. |
| 11 | Importă camera implicită pentru comparație după resetare. |
| 12 | Importă modurile pentru verificarea selectorului. |
| 13 | Importă scena optică izolată pentru testarea stării inițiale. |
| 14 | Importă capacitatea de detecții vizibile. |
| 17 | Definește grupul de teste pentru pornire. |
| 18 | Definește un test pentru import și executare ca script. |
| 19 | Înlocuiește temporar fereastra și clasa aplicației ca să observe apelurile. |
| 20 | Importă modulul ca bibliotecă. |
| 21 | Confirmă că simplul import nu deschide fereastra. |
| 22 | Execută modulul ca și cum fișierul ar fi fost rulat din PyCharm. |
| 23 | Confirmă că fereastra este transmisă constructorului aplicației. |
| 24 | Confirmă că se intră o singură dată în bucla Tk. |
| 27 | Definește grupul de teste cu widgeturi reale. |
| 28 | Definește pregătirea repetată pentru fiecare test de interfață. |
| 29 | Deschide o fereastră Tk reală. |
| 30 | Construiește aplicația reală în fereastră. |
| 31 | Înregistrează închiderea chiar și dacă o aserțiune eșuează. |
| 32 | Procesează evenimentele inițiale, inclusiv calculul dimensiunilor widgeturilor. |
| 34 | Definește un utilitar de editare a unui câmp în teste. |
| 35 | Găsește câmpul după cheia parametrului. |
| 36 | Șterge valoarea editabilă de la prima până la ultima poziție. |
| 37 | Inserează de la început noul text. |
| 39 | Definește scenariul de validare și înlocuire a configurației. |
| 40 | Memorează identitatea modelului inițial. |
| 41 | Adaugă o detecție pentru a putea observa o resetare accidentală. |
| 42 | Introduce text invalid la lungimea de undă. |
| 43 | Apasă logic comanda de aplicare. |
| 44 | Verifică păstrarea aceluiași model. |
| 45 | Verifică mesajul afișat utilizatorului. |
| 46 | Verifică păstrarea detecției inițiale. |
| 47 | Reintroduce lungimea de undă de la început. |
| 48 | Aplică o configurație neschimbată. |
| 49 | Verifică identitatea modelului după reaplicare. |
| 50 | Schimbă selectorul la o singură fantă. |
| 51 | Introduce distanța cu virgulă zecimală. |
| 52 | Aplică valorile noi. |
| 53 | Verifică mesajul de succes. |
| 54 | Verifică valoarea fizică aplicată. |
| 55 | Verifică modul rezultat. |
| 56 | Verifică resetarea detecțiilor la configurarea unui experiment nou. |
| 57 | Confirmă că graficul și scena folosesc același model. |
| 59 | Definește scenariul temporizatorului, pauzei și curățării. |
| 60 | Alege 25 detecții pe secundă, adică una pe cadru. |
| 61 | Invocă butonul Tk de pornire. |
| 62 | Creează variabila pe care va aștepta testul. |
| 63 | O setează la prima actualizare a contorului. |
| 64 | Programează o limită de așteptare care previne blocarea testului. |
| 65 | Procesează evenimentele până la primul cadru sau expirarea limitei. |
| 66 | Anulează limita dacă încă este programată. |
| 67 | Înlătură ascultătorul temporar al contorului. |
| 68 | Invocă același buton, acum în rol de pauză. |
| 69 | Confirmă anularea următorului cadru. |
| 70 | Confirmă afișarea unei detecții, la singular. |
| 71 | Cere golirea detectorului. |
| 72 | Verifică numărul total după golire. |
| 73 | Verifică eliminarea identificatorilor punctelor desenate. |
| 75 | Definește scenariul de interacțiune cu scena și de retenție a punctelor. |
| 76 | Salvează local aplicația pentru referințe mai clare în test. |
| 77 | Salvează local scena testată. |
| 78 | Verifică apariția elementelor grafice din profil. |
| 79 | Măsoară câte obiecte are scena fără predicție. |
| 80 | Activează opțiunea de afișare a predicției. |
| 81 | Actualizează vederea cu opțiunea schimbată. |
| 82 | Verifică apariția benzilor de intensitate, peste elementele fixe ale scenei. |
| 83 | Imită apăsarea mouse-ului la primul punct. |
| 84 | Imită deplasarea ulterioară a mouse-ului. |
| 85 | Confirmă că unghiul nou diferă de unghiul implicit. |
| 86 | Invocă resetarea camerei. |
| 87 | Confirmă revenirea la camera implicită. |
| 88–89 | Generează o detecție în plus față de capacitatea de afișare. |
| 90 | Confirmă că cel mai vechi punct nu mai este desenat. |
| 91 | Confirmă că mesajul contorului explică limita istoricului. |
| 92 | Forțează redesenarea completă a scenei. |
| 93 | Verifică păstrarea numărului de puncte recente după redesenare. |
| 95 | Definește verificarea unui Canvas care încă nu are date. |
| 96 | Construiește scena fără să-i atașeze un model. |
| 97 | Cere redesenarea în starea inițială. |
| 98 | Verifică faptul că suprafața rămâne goală. |

## requirements-dev.txt

[Deschide fișierul](../requirements-dev.txt)

| Linie | Explicație |
| --- | --- |
| 1 | Fixează versiunea Coverage.py folosită pentru măsurarea reprodusă în raport. Simulatorul nu o folosește la pornire. |
