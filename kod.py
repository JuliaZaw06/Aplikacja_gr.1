import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import (
    Circle, Rectangle, Polygon, Ellipse, FancyBboxPatch
)

# Ustawienia strony Streamlit
st.set_page_config(page_title="Interaktywny Mikołaj", layout="centered")
st.title("🎄 Generator Świątecznego Mikołaja 🎅")
st.write("Dostosuj wygląd Mikołaja i sprawdź, ile prezentów otrzymasz!")

# ==========================================
# PANEL BOCZNY - KONTROLKI UŻYTKOWNIKA
# ==========================================
st.sidebar.header("⚙️ Ustawienia Mikołaja")

# 1. Zmiana koloru ubrania
kolor_ubrania = st.sidebar.color_picker("Wybierz kolor ubrania Mikołaja", "#C90024")

# 2. Wybór koloru/stylu brody i włosów
styl_brody = st.sidebar.selectbox(
    "Wybierz styl/kolor brody i włosów",
    ["Klasyczny biały", "Złoty (Magiczny)", "Siwy (Tradycyjny)", "Różowy (Szalony)"]
)

if styl_brody == "Klasyczny biały":
    kolor_brody = "#FFFFFF"
    kolor_szczegolow = "#E6E6E6"
elif styl_brody == "Złoty (Magiczny)":
    kolor_brody = "#FFD700"
    kolor_szczegolow = "#DAA520"
elif styl_brody == "Siwy (Tradycyjny)":
    kolor_brody = "#D3D3D3"
    kolor_szczegolow = "#A9A9A9"
else:
    kolor_brody = "#FFB6C1"
    kolor_szczegolow = "#FF69B4"

# 3. Poziom grzeczności (wpływa na ilość prezentów)
grzecznosc = st.sidebar.slider("Jak grzeczny byłeś w tym roku? (0 - 100)", 0, 100, 75)

# Obliczanie liczby prezentów na podstawie suwaka grzeczności
if grzecznosc < 20:
    ilosc_prezentow = 0
elif grzecznosc < 40:
    ilosc_prezentow = 1
elif grzecznosc < 60:
    ilosc_prezentow = 2
elif grzecznosc < 80:
    ilosc_prezentow = 3
elif grzecznosc < 95:
    ilosc_prezentow = 4
else:
    ilosc_prezentow = 5

# ==========================================
# GENEROWANIE RYSUNKU MATPLOTLIB
# ==========================================
fig, ax = plt.subplots(figsize=(13, 9))

# Granatowe świąteczne tło
ax.set_facecolor("#071936")
fig.patch.set_facecolor("#071936")

ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.axis("off")

# Funkcje pomocnicze do rysowania
def kolo(x, y, r, kolor, obrys="none", grubosc=1):
    figura = Circle((x, y), r, facecolor=kolor, edgecolor=obrys, linewidth=grubosc)
    ax.add_patch(figura)

def prostokat(x, y, szer, wys, kolor, obrys="none"):
    figura = FancyBboxPatch(
        (x, y), szer, wys,
        boxstyle="round,pad=0.03,rounding_size=0.12",
        facecolor=kolor, edgecolor=obrys, linewidth=1
    )
    ax.add_patch(figura)

def elipsa(x, y, szer, wys, kolor):
    figura = Ellipse((x, y), szer, wys, facecolor=kolor, edgecolor="none")
    ax.add_patch(figura)

def wielokat(punkty, kolor, obrys="none"):
    figura = Polygon(punkty, closed=True, facecolor=kolor, edgecolor=obrys, joinstyle="round", linewidth=2)
    ax.add_patch(figura)

# Płatki śniegu
np.random.seed(10)
for i in range(130):
    x_s = np.random.uniform(0, 14)
    y_s = np.random.uniform(0, 10)
    rozmiar = np.random.uniform(0.015, 0.055)
    kolor_s = "#FFFFFF" if rozmiar > 0.04 else "#B9DDF5"
    kolo(x_s, y_s, rozmiar, kolor_s)

# Mikołaj – Nogi i buty
prostokat(4.0, 0.8, 0.7, 1.3, "#222222")
prostokat(5.2, 0.8, 0.7, 1.3, "#222222")
prostokat(3.8, 0.6, 1.0, 0.4, "#111111")
prostokat(5.1, 0.6, 1.0, 0.4, "#111111")

# Czerwony strój Mikołaja (teraz z dynamicznym kolorem)
figura_stroju = FancyBboxPatch(
    (3.3, 1.9), 3.2, 3.4,
    boxstyle="round,pad=0.05,rounding_size=0.4",
    facecolor=kolor_ubrania, edgecolor="#FFFFFF", linewidth=2
)
ax.add_patch(figura_stroju)

# Dodatki do stroju
prostokat(3.5, 1.9, 2.9, 0.35, kolor_brody)  # futro na dole dopasowane do stylu brody
prostokat(3.5, 3.2, 2.9, 0.35, "#F2C14E")
prostokat(4.65, 3.15, 0.55, 0.45, "#222222")
for y_guzik in [2.7, 3.8, 4.5]:
    kolo(5.0, y_guzik, 0.09, "#FFD700")

# Rękawy (dynamiczny kolor)
wielokat([(3.4, 5.0), (2.5, 4.5), (2.0, 3.0), (2.7, 2.8), (3.8, 4.0)], kolor_ubrania)
wielokat([(6.3, 5.0), (7.0, 4.3), (7.3, 3.0), (6.6, 2.8), (5.9, 4.0)], kolor_ubrania)

prostokat(1.95, 2.9, 0.8, 0.35, kolor_brody)
prostokat(6.7, 2.9, 0.8, 0.35, kolor_brody)
kolo(2.35, 2.7, 0.3, "#F2B38D")
kolo(7.1, 2.7, 0.3, "#F2B38D")

# Twarz Mikołaja
kolo(5.0, 6.1, 1.15, "#F2B38D")
kolo(3.92, 6.1, 0.2, "#F2B38D")
kolo(6.08, 6.1, 0.2, "#F2B38D")
kolo(4.6, 6.25, 0.09, "#222222")
kolo(5.4, 6.25, 0.09, "#222222")
kolo(5.0, 5.95, 0.17, "#E88B73")

# Uśmiech
x_usmiech = np.linspace(4.65, 5.35, 50)
y_usmiech = 5.75 - 0.15 * np.sin(np.pi * (x_usmiech - 4.65) / 0.7)
ax.plot(x_usmiech, y_usmiech, color="#8B2525", linewidth=2)

# Broda i wąsy (dynamiczne kolory)
kolo(5.0, 5.25, 0.85, kolor_brody)
kolo(4.45, 5.15, 0.55, kolor_brody)
kolo(5.55, 5.15, 0.55, kolor_brody)
kolo(5.0, 4.7, 0.55, kolor_brody)
kolo(4.65, 5.85, 0.3, kolor_brody)
kolo(5.35, 5.85, 0.3, kolor_brody)

# Czapka (dynamiczny kolor)
wielokat([(3.95, 6.8), (4.25, 8.0), (5.4, 8.5), (6.0, 6.8)], kolor_ubrania)
prostokat(3.95, 6.75, 2.05, 0.3, kolor_brody)
kolo(5.4, 8.5, 0.32, kolor_brody)

# Worek z prezentami
elipsa(2.0, 3.1, 2.0, 2.6, "#A65E19")
elipsa(2.0, 4.2, 1.5, 0.7, "#D49A42")
ax.plot([1.5, 2.0, 2.5], [4.5, 4.9, 4.5], color="#F5D6A0", linewidth=4, solid_capstyle="round")
for x_w, y_w in [(1.6, 3.4), (2.3, 2.9), (1.9, 2.5)]:
    kolo(x_w, y_w, 0.1, "#FFD700")

# Choinka
prostokat(9.7, 0.8, 0.55, 1.0, "#80502B")
wielokat([(8.4, 2.0), (11.5, 2.0), (10.0, 4.1)], "#087A45")
wielokat([(8.7, 3.1), (11.2, 3.1), (10.0, 5.0)], "#07934F")
wielokat([(9.0, 4.3), (11.0, 4.3), (10.0, 6.0)], "#12A85A")
kolo(10.0, 6.15, 0.18, "#FFD700")

# Bombki choinkowe
ozdoby = [
    (9.5, 4.8, "#FF3333"), (10.5, 4.7, "#FFD700"), (9.8, 3.9, "#3399FF"),
    (10.7, 3.5, "#FF66CC"), (9.2, 2.8, "#FFD700"), (10.3, 2.5, "#FF3333"),
    (10.8, 2.2, "#3399FF")
]
for x_o, y_o, kol in ozdoby:
    kolo(x_o, y_o, 0.12, kol)

# Łańcuchy
x_lancuch = np.linspace(9.1, 10.9, 100)
y_lancuch = 3.5 + 0.35 * np.sin(4 * np.pi * (x_lancuch - 9.1) / 1.8)
ax.plot(x_lancuch, y_lancuch, color="#FFD700", linewidth=2, solid_capstyle="round")

x_lancuch2 = np.linspace(9.3, 10.7, 100)
y_lancuch2 = 4.5 + 0.25 * np.sin(4 * np.pi * (x_lancuch2 - 9.3) / 1.4)
ax.plot(x_lancuch2, y_lancuch2, color="#FFD700", linewidth=2, solid_capstyle="round")

# ==========================================
# DYNAMICZNE RYSOWANIE PREZENTÓW
# ==========================================
prezenty = [
    # 1. Czerwony prezent
    lambda: (prostokat(8.5, 0.8, 1.0, 0.8, "#E52B50"),
             prostokat(8.9, 0.8, 0.18, 0.8, "#FFD700"),
             prostokat(8.5, 1.1, 1.0, 0.15, "#FFD700"),
             kolo(8.9, 1.65, 0.12, "#FFD700"),
             kolo(9.14, 1.65, 0.12, "#FFD700")),
    # 2. Niebieski prezent
    lambda: (prostokat(10.7, 0.8, 1.2, 1.0, "#3366CC"),
             prostokat(11.2, 0.8, 0.2, 1.0, "#FFFFFF"),
             prostokat(10.7, 1.2, 1.2, 0.18, "#FFFFFF"),
             kolo(11.18, 1.8, 0.12, "#FFFFFF"),
             kolo(11.42, 1.8, 0.12, "#FFFFFF")),
    # 3. Zielony prezent
    lambda: (prostokat(9.5, 0.5, 1.0, 0.7, "#20A45B"),
             prostokat(9.9, 0.5, 0.18, 0.7, "#FFD700"),
             kolo(9.88, 1.2, 0.12, "#FFD700"),
             kolo(10.12, 1.2, 0.12, "#FFD700")),
    # 4. Fioletowy mały prezent
    lambda: (prostokat(7.8, 0.8, 0.7, 0.6, "#8A2BE2"),
             prostokat(8.05, 0.8, 0.15, 0.6, "#FFFF00"),
             kolo(8.05, 1.4, 0.09, "#FFFF00"),
             kolo(8.20, 1.4, 0.09, "#FFFF00")),
    # 5. Różowy prezent
    lambda: (prostokat(11.8, 0.5, 0.9, 0.8, "#FF69B4"),
             prostokat(12.15, 0.5, 0.15, 0.8, "#00FFFF"),
             kolo(12.15, 1.3, 0.1, "#00FFFF"),
             kolo(12.35, 1.3, 0.1, "#00FFFF"))
]

for i in range(ilosc_prezentow):
    prezenty[i]()

# Tekst świąteczny
ax.text(7, 9.35, "WESOŁYCH ŚWIĄT!", color="#FFD700", fontsize=24, fontweight="bold", ha="center")
ax.text(7, 8.85, f"Twoja grzeczność: {grzecznosc}% -> Liczba prezentów: {ilosc_prezentow}!", color="#FFFFFF", fontsize=13, ha="center")

# Wyświetlenie rysunku w Streamlit
st.pyplot(fig)

# Informacja zwrotna dla użytkownika
if ilosc_prezentow == 0:
    st.error("Oj! Musisz być bardziej grzeczny w przyszłym roku, żeby dostać prezenty! 😢")
elif ilosc_prezentow <= 2:
    st.warning("Całkiem nieźle, ale stać Cię na więcej! Masz skromne prezenty. 🎁")
else:
    st.success("Brawo! Święty Mikołaj zostawił pod choinką mnóstwo wspaniałych podarków! 🎁🎅✨")
