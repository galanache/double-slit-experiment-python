# Double Slit Experiment

Simulator desktop 3D în Python și Tkinter. Fiecare detecție este un punct pe ecran. După multe detecții, punctele se acumulează conform profilului de lumină prezis de modelul ondulatoriu.

![Două fante și detecții acumulate pe ecran](docs/screenshots/01-interference.png)

## Rulare în PyCharm

1. Deschide directorul proiectului cu **File → Open**.
2. În **Settings → Project → Python Interpreter**, selectează Python 3.11 sau o versiune ulterioară cu Tkinter. În mediul de dezvoltare, interpretorul este `.venv/bin/python` și are Python 3.14.
3. Deschide `main.py` și alege **Run 'main'**.
4. Apasă **Start** ca să acumulezi detecții. Trage de scenă ca să o vezi din orice parte, de sus sau de jos. Folosește **Compare detections** ca să compari histograma cu predicția.

Din terminalul PyCharm poți porni aplicația și astfel:

```bash
python -m tkinter
python main.py
```

Prima comandă verifică instalarea Tkinter. Închide fereastra de verificare înainte de a continua. Pe Linux, dacă lipsește modulul `tkinter`, instalează pachetul Tkinter al distribuției pentru versiunea de Python folosită. Aplicația folosește doar biblioteca standard Python.

## Arhitectură

| Strat | Fișiere | Responsabilitate |
|---|---|---|
| Prezentare | `main.py`, `app.py`, `scene.py` | Pornire, controale, randarea băncii optice și a graficului |
| Servicii | `simulation.py` | Validare, profil discret, eșantionare, istoric și histogramă |
| Matematică | `optics.py`, `geometry.py` | Difracție, interferență și proiecție ortografică |

Modelul optic folosește aproximația Fraunhofer pentru fante rectangulare identice. La o fantă apare anvelopa de difracție. Cu două fante coerente, anvelopa este modulată de interferență. În modul cu trasee distingibile se adună intensitățile celor două fante. Graficul de intensitate folosește aceeași scară în toate cele trei moduri, cu `1` la maximul central coerent. Punctele sunt detecții simulate condiționat pe zona vizibilă a ecranului. Pe verticală sunt distribuite uniform, conform ipotezei de fante lungi. Dimensiunile scenei sunt schematice și camera folosește proiecție ortografică.

Comparația împarte ecranul în 89 de intervale egale. Pentru fiecare interval, curba arată numărul total de detecții înmulțit cu probabilitatea de detecție în acel interval. Barele numără evenimentele din aceeași rulare, inclusiv detecțiile mai vechi decât punctele încă vizibile pe detector.

Referințe fizice: [interferența la două fante](https://openstax.org/books/university-physics-volume-3/pages/3-1-youngs-double-slit-interference), [difracția la două fante cu lățime finită](https://openstax.org/books/university-physics-volume-3/pages/4-3-double-slit-diffraction).

## Teste și acoperire

Rulează din directorul proiectului, cu același interpretor Python. Testele de interfață deschid ferestre Tk pe durata rulării.

```bash
python -m pip install -r requirements-dev.txt
python -m coverage run --branch --source=main,app,scene,geometry,simulation,optics -m unittest discover -s tests -v
python -m coverage report -m --fail-under=99
```

Raportul verificat se află în [docs/acoperire.txt](docs/acoperire.txt). Pentru testele modelului pe un calculator fără sesiune grafică, folosește `python -m unittest discover -s tests -p test_model.py -v`.

## Documentație

- [Manual pas cu pas, cu capturi](docs/manual.md)
- [Explicația codului pentru prima versiune 3D (`5ad3d04`)](docs/cod-explicat.md)
