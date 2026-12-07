import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path
import numpy as np
import random

def narysuj_idealnego_mikolaja():
    fig, ax = plt.subplots(figsize=(10, 10), dpi=250)
    ax.set_aspect('equal')

    # Ustalenie ścisłego i bezpiecznego kadru według wytycznych użytkownika
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)

    # 1. Gradient tła za pomocą imshow na pełnym zakresie [-10, 10, -10, 10]
    gradient = np.linspace(0, 1, 256).reshape(-1, 1)
    ax.imshow(gradient, extent=[-10, 10, -10, 10], origin='lower', cmap='Blues_r', aspect='auto', zorder=0, alpha=0.95)

    # 2. Zimowy, gładki pagórek na samym dole
    x_hill = np.linspace(-10, 10, 200)
    y_hill = -7.0 + 1.2 * np.cos(x_hill / 4.0)
    ax.fill_between(x_hill, -10, y_hill, color='#E2E8F0', zorder=1)

    # Generowanie puszystych płatków śniegu w tle
    random.seed(123)
    for _ in range(80):
        xs = random.uniform(-10, 10)
        ys = random.uniform(-6, 10)
        size = random.uniform(20, 110)
        alpha = random.uniform(0.3, 0.85)
        ax.scatter(xs, ys, s=size, color='white', alpha=alpha, edgecolors='none', zorder=2)

    # Pomocnicza funkcja do łatwego tworzenia organicznych ścieżek Beziera
    def dodaj_sciezke(punkty, kody, kolor, zorder, linia=None, gr_linii=1):
        path = Path(punkty, kody)
        patch = patches.PathPatch(path, facecolor=kolor, edgecolor=linia, lw=gr_linii, zorder=zorder)
        ax.add_patch(patch)
        return patch

    # 3. SPODNIE (zamiast nakładanych elips – zintegrowany, jednolity krok spodni za pomocą ścieżki)
    # Tworzymy naturalny kształt nogawek wychodzących z dołu tułowia
    spodnie_punkty = [
        (-1.8, -4.8), (-1.5, -6.0), (-0.5, -6.0), (0.0, -5.2),
        (0.5, -6.0), (1.5, -6.0), (1.8, -4.8), (0.0, -4.6), (-1.8, -4.8)
    ]
    spodnie_kody = [
        Path.MOVETO, Path.CURVE3, Path.CURVE3, Path.CURVE3,
        Path.CURVE3, Path.CURVE3, Path.CURVE3, Path.CURVE3, Path.LINETO
    ]
    dodaj_sciezke(spodnie_punkty, spodnie_kody, '#A61B1B', 3)

    # Zaokrąglone buty na samym dole nogawek
    lewy_but = patches.Ellipse((-1.0, -6.1), 1.4, 0.8, angle=-5, color='#1E293B', zorder=4)
    prawy_but = patches.Ellipse((1.0, -6.1), 1.4, 0.8, angle=5, color='#1E293B', zorder=4)
    ax.add_patch(lewy_but)
    ax.add_patch(prawy_but)

    # 4. Brzuchaty, obły tułów (Duża pionowa czerwona elipsa, nałożona lekko na spodnie)
    tulos = patches.Ellipse((0, -2.0), 6.5, 7.2, color='#D42426', zorder=3)
    ax.add_patch(tulos)

    # Puszyste futrzane obramowanie na dole płaszcza (elipsa maskująca przejście)
    futerko_dol = patches.Ellipse((0, -4.9), 5.4, 0.9, color='#F8FAFC', zorder=4)
    ax.add_patch(futerko_dol)

    # 5. Zakrzywiony pas wokół okrągłego brzuszka (Krzywe Beziera)
    pas_punkty = [
        (-3.0, -2.4), (0.0, -3.1), (3.0, -2.4),
        (2.9, -1.9), (0.0, -2.6), (-2.9, -1.9), (-3.0, -2.4)
    ]
    pas_kody = [Path.MOVETO, Path.CURVE3, Path.CURVE3, Path.LINETO, Path.CURVE3, Path.CURVE3, Path.LINETO]
    dodaj_sciezke(pas_punkty, pas_kody, '#1E1E1E', 5)

    # Złota, zaokrąglona klamra paska pasująca do wygięcia
    klamra = patches.FancyBboxPatch((-0.65, -2.75), 1.3, 0.8, boxstyle="round,pad=0.08,rounding_size=0.15", color='#F59E0B', zorder=6)
    ax.add_patch(klamra)
    klamra_srodek = patches.FancyBboxPatch((-0.35, -2.55), 0.7, 0.4, boxstyle="round,pad=0.05,rounding_size=0.1", color='#1E1E1E', zorder=7)
    ax.add_patch(klamra_srodek)

    # 6. Ręce Mikołaja (Zaokrąglone, zagięte)
    lewe_ramie = [
        (-2.6, -1.0), (-4.2, -1.8), (-3.8, -3.2), (-2.9, -2.8)
    ]
    dodaj_sciezke(lewe_ramie, [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4], '#D42426', 4)
    rekawica_l = patches.Circle((-3.8, -3.0), 0.45, color='#1E293B', zorder=5)
    ax.add_patch(rekawica_l)
    futerko_rekaw_l = patches.Ellipse((-3.3, -2.8), 0.6, 0.3, angle=30, color='#F8FAFC', zorder=5)
    ax.add_patch(futerko_rekaw_l)

    prawe_ramie = [
        (2.6, -1.0), (4.2, -0.6), (4.1, 0.8), (3.0, 0.5)
    ]
    dodaj_sciezke(prawe_ramie, [Path.MOVETO, Path.CURVE4, Path.CURVE4, Path.CURVE4], '#D42426', 4)
    rekawica_p = patches.Circle((4.0, 0.9), 0.45, color='#1E293B', zorder=5)
    ax.add_patch(rekawica_p)
    futerko_rekaw_p = patches.Ellipse((3.4, 0.5), 0.6, 0.3, angle=-30, color='#F8FAFC', zorder=5)
    ax.add_patch(futerko_rekaw_p)

    # 7. Okrągła Głowa i twarz
    twarz = patches.Circle((0, 1.6), 1.1, color='#FED7AA', zorder=4)
    ax.add_patch(twarz)

    # Policzki i Nosek
    policzek_l = patches.Circle((-0.6, 1.5), 0.22, color='#FDA4AF', alpha=0.6, zorder=5)
    policzek_p = patches.Circle((0.6, 1.5), 0.22, color='#FDA4AF', alpha=0.6, zorder=5)
    ax.add_patch(policzek_l)
    ax.add_patch(policzek_p)

    nos = patches.Circle((0, 1.7), 0.18, color='#F43F5E', zorder=7)
    ax.add_patch(nos)

    # Wesołe, uśmiechnięte oczy (łuki Beziera)
    lewe_oko = [
        (-0.55, 1.9), (-0.4, 2.05), (-0.2, 1.9)
    ]
    prawe_oko = [
        (0.2, 1.9), (0.4, 2.05), (0.55, 1.9)
    ]
    dodaj_sciezke(lewe_oko, [Path.MOVETO, Path.CURVE3, Path.CURVE3], 'none', 6, linia='#0F172A', gr_linii=3.5)
    dodaj_sciezke(prawe_oko, [Path.MOVETO, Path.CURVE3, Path.CURVE3], 'none', 6, linia='#0F172A', gr_linii=3.5)

    # 8. Puszysta broda
    broda_elipsy = [
        (0, 0.4, 1.3, 1.0), (-0.7, 0.6, 0.9, 0.8), (0.7, 0.6, 0.9, 0.8),
        (-1.1, 0.9, 0.8, 0.7), (1.1, 0.9, 0.8, 0.7), (-0.5, 0.1, 0.8, 0.8),
        (0.5, 0.1, 0.8, 0.8), (0, -0.3, 0.9, 0.8)
    ]
    for cx, cy, cw, ch in broda_elipsy:
        czesc_brody = patches.Ellipse((cx, cy), cw * 1.3, ch * 1.3, color='#F8FAFC', zorder=5)
        ax.add_patch(czesc_brody)

    # Eleganckie, wykręcone białe wąsy
    was_l = patches.Ellipse((-0.45, 1.45), 0.8, 0.35, angle=-20, color='white', zorder=7)
    was_p = patches.Ellipse((0.45, 1.45), 0.8, 0.35, angle=20, color='white', zorder=7)
    ax.add_patch(was_l)
    ax.add_patch(was_p)

    # 9. CZAPKA (Zunifikowana w jeden, płynny, wygięty kształt Beziera)
    # Zamiast dwóch osobnych nakładanych figur, definiujemy spójną, opadającą linię za pomocą jednej ścieżki
    czapka_punkty = [
        (-1.2, 2.5),    # Początek nad lewym uchem
        (-1.6, 4.4),    # Wygięcie lewej krawędzi w górę
        (-3.2, 4.5),    # Opadający grzbiet czapki
        (-3.0, 3.4),    # Koniec ogona tuż przy pomponie
        (-2.4, 3.9),    # Dolne wygięcie fałdy ogona
        (0.2, 5.0),     # Górny łuk
        (1.2, 4.3),     # Prawa strona czapki
        (1.2, 2.5),     # Koniec nad prawym uchem
        (-1.2, 2.5)     # Powrót
    ]
    czapka_kody = [
        Path.MOVETO,
        Path.CURVE4, Path.CURVE4, Path.CURVE4,
        Path.CURVE4, Path.CURVE4, Path.CURVE4,
        Path.CURVE3, Path.LINETO
    ]
    dodaj_sciezke(czapka_punkty, czapka_kody, '#D42426', 4)

    # Puszyste futerko czapki u nasady
    futerko_czapki = patches.FancyBboxPatch((-1.2, 2.2), 2.4, 0.5, boxstyle="round,pad=0.15,rounding_size=0.2", color='#F8FAFC', zorder=5)
    ax.add_patch(futerko_czapki)

    # Pompon na końcu zunifikowanej czapki
    ax.add_patch(patches.Circle((-2.9, 3.3), 0.45, color='#F8FAFC', zorder=5))
    ax.add_patch(patches.Circle((-3.1, 3.1), 0.35, color='#F8FAFC', zorder=5))
    ax.add_patch(patches.Circle((-2.7, 3.1), 0.35, color='#F8FAFC', zorder=5))

    # 10. Finalne renderowanie i konfiguracja
    ax.axis('off')
    plt.title("Wesołych Świąt! ❄️", fontsize=22, color='white', pad=15, weight='bold', name='DejaVu Sans')

    plt.tight_layout(pad=0.2)
    plt.savefig('mikolaj_idealny.png', bbox_inches='tight', pad_inches=0.15)
    plt.show()

narysuj_idealnego_mikolaja()
