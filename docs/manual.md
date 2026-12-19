# Manual de utilizare

## 1. Rulează experimentul

Pornește `main.py` din PyCharm. În stânga sunt comenzile, în dreapta sus apar sursa, placa și detectorul, iar jos vezi profilul teoretic. Configurația inițială folosește două fante coerente.

1. Apasă **Add one**. Detectorul înregistrează o singură detecție, în poziția unui punct.
2. Alege o valoare la **Detections per second**, apoi apasă **Start**. Aplicația generează detecții până la **Pause**.
3. Compară coloanele dense de puncte cu maximele graficului. Contorul arată totalul și detectorul păstrează vizibile cele mai recente 1.800 detecții.
4. Apasă **Clear** pentru a șterge punctele și a reseta contorul. Dacă simularea rulează, imediat se vor acumula detecții noi. Pentru un ecran gol persistent apasă întâi **Pause**.

![Banca optică după acumularea detecțiilor](screenshots/01-interference.png)

## 2. Rotește scena și afișează predicția

Trage scena cu butonul stâng al mouse-ului pentru a schimba unghiul orizontal și înclinarea. **Reset view** readuce unghiul inițial. Bifează **Show predicted fringes** pentru a colora suprafața detectorului după intensitatea calculată. Punctele rămân vizibile deasupra culorii.

![Scena rotită, cu predicția și punctele desenate pe detector](screenshots/02-orbit-and-prediction.png)

## 3. Schimbă parametrii

Editează un câmp, apoi apasă **Apply settings** sau **Enter** din câmp. Zecimalele pot fi scrise cu punct sau cu virgulă. O configurație validă nouă pune simularea pe pauză și golește detectorul. Dacă valorile coincid cu cele curente, punctele rămân.

| Control | Domeniu acceptat | Ce schimbă |
|---|---|---|
| Wavelength | 380–750 nm | Lungimea de undă a luminii |
| Slit width | 10–140 µm | Lățimea unei fante și anvelopa de difracție |
| Slit spacing | 50–400 µm | Distanța dintre centrele fantelor |
| Screen distance | 0,5–5 m | Distanța dintre placă și detector |
| Screen half-width | 5–30 mm | Intervalul observat în stânga și în dreapta centrului |

De exemplu, mărește **Screen distance** de la `1.2` la `2.4`, apoi aplică schimbarea. În configurația cu interferență, compară distanța dintre maximele din grafic înainte și după schimbare.

## 4. Compară configurațiile fantelor

1. Selectează **Two slits · distinguishable paths**, apasă **Apply settings**, apoi pornește detecțiile. Intensitățile celor două contribuții se adună și rămâne anvelopa lată de difracție.
2. Selectează **One slit · diffraction** și aplică. Scena afișează o singură deschidere. Intensitatea centrală este `0.25` pe scara maximului central cu două fante coerente.
3. Revino la **Two slits · interference**. În grafic reapar maximele și minimele înguste.

![Ambele fante cu trasee distingibile](screenshots/03-distinguishable-paths.png)

![Placa cu o singură fantă deschisă](screenshots/04-single-slit.png)

## 5. Corectează o valoare invalidă

Introdu `999` la **Slit width** și apasă **Apply settings**. Mesajul indică intervalul permis. Modelul activ rămâne cel de dinaintea apăsării. Încearcă și o lățime egală cu distanța dintre centrele fantelor pentru a vedea verificarea de suprapunere.

![Mesaj de validare pentru o lățime în afara domeniului](screenshots/05-validation.png)
