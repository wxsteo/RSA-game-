#!/usr/bin/env python3
"""
 RSA GAME — Scopri il messaggio segreto!
Un gioco a 9 livelli per imparare la crittografia RSA.
"""

import os
import time

# ──────────────────────────────────────────────
#  Costanti globali RSA (p=11, q=17, n=187)
# ──────────────────────────────────────────────
P = 11
Q = 17
N = 187          # p * q
PHI = 160        # (p-1)*(q-1)
E = 3
D = 107

# Messaggio nascosto: "RSAiseasy"  (lettere delle M dei livelli)
# Livelli: 82=R, 83=S, 65=A, 105=i, 115=s, 101=e, 97=a, 115=s, 121=y

LETTERE_LIVELLI = ['R', 'S', 'A', 'i', 's', 'e', 'a', 's', 'y']
MESSAGGIO_SEGRETO = "RSAiseasy"

# ──────────────────────────────────────────────
#  Utilità di visualizzazione
# ──────────────────────────────────────────────

def pulisci():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausa(sec=1.2):
    time.sleep(sec)

def titolo():
    pulisci()
    print("=" * 55)
    print("   R S A   G A M E  —  Scopri il messaggio segreto!")
    print("=" * 55)
    print()

def separatore():
    print("-" * 55)

def mostra_progresso(livello_corrente, lettere_trovate):
    """Mostra la stringa del messaggio con _ per le lettere non ancora trovate."""
    display = ""
    for i, lettera in enumerate(LETTERE_LIVELLI):
        if i < livello_corrente - 1:
            display += lettera
        else:
            display += "_"
    print(f"  Messaggio: [ {' '.join(display)} ]")
    print()

def chiedi_intero(prompt):
    """Legge un intero da tastiera, ripete se non valido."""
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("   Inserisci un numero intero valido.")

# ──────────────────────────────────────────────
#  Logica RSA
# ──────────────────────────────────────────────

def mcd(a, b):
    while b:
        a, b = b, a % b
    return a

def inverso_modulare(e, phi):
    """Algoritmo di Euclide esteso."""
    old_r, r = e, phi
    old_s, s = 1, 0
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
    return old_s % phi

def fattorizza(n):
    """Restituisce (p, q) fattorizzando n per forza bruta."""
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return i, n // i
    return None, None

# ──────────────────────────────────────────────
#  Definizione dei 9 livelli
# ──────────────────────────────────────────────

def livello_intro(num, titolo_liv, obiettivo, dati, suggerimento):
    """Stampa l'intestazione comune di un livello."""
    titolo()
    print(f"    LIVELLO {num} — {titolo_liv}")
    separatore()
    print(f"   Obiettivo : {obiettivo}")
    separatore()
    print("   Dati forniti:")
    for k, v in dati.items():
        print(f"      {k} = {v}")
    separatore()
    print(f"   Suggerimento: {suggerimento}")
    print()

def attendi_risposta(messaggio, risposta_corretta, tipo="int"):
    """Loop di input finché l'utente non dà la risposta giusta."""
    risposta_corretta_int = int(risposta_corretta) if tipo == "int" else risposta_corretta
    while True:
        if tipo == "int":
            tentativo = chiedi_intero(f"   {messaggio}: ")
            if int(tentativo) == int(risposta_corretta_int):
                print("   Corretto!\n")
                pausa()
                return True
            else:
                print(f"   Sbagliato! Riprova.\n")
        else:
            tentativo = input(f"   {messaggio}: ").strip()
            if tentativo.lower() == str(risposta_corretta).lower():
                print("   Corretto!\n")
                pausa()
                return True
            else:
                print(f"   Sbagliato! Riprova.\n")

# ── Livello 1 ── Trovare n ────────────────────
def lv1():
    livello_intro(
        num=1,
        titolo_liv="Trovare n",
        obiettivo="Calcola n = p × q",
        dati={"p": P, "q": Q, "M (da cifrare)": 82, "e": E},
        suggerimento="Moltiplica semplicemente p per q."
    )
    attendi_risposta("Quanto vale n?", N)
    # cifratura c = M^e mod n
    M = 82
    c = pow(M, E, N)
    print(f"  Il messaggio M={M} cifrato con e={E} e n={N} dà c = {c}")
    pausa(2)

# ── Livello 2 ── Trovare φ(n) ────────────────
def lv2():
    livello_intro(
        num=2,
        titolo_liv="Trovare φ(n)",
        obiettivo="Calcola φ(n) = (p-1) × (q-1)",
        dati={"p": P, "q": Q, "n": N, "M (da cifrare)": 83, "e": E},
        suggerimento="φ(n) = (p−1) × (q−1)"
    )
    attendi_risposta("Quanto vale φ(n)?", PHI)
    M = 83
    c = pow(M, E, N)
    print(f"   Il messaggio M={M} cifrato dà c = {c}")
    pausa(2)

# ── Livello 3 ── Trovare e ────────────────────
def lv3():
    livello_intro(
        num=3,
        titolo_liv="Trovare e",
        obiettivo="Trova e tale che M^e mod n = c",
        dati={"p": P, "q": Q, "n": N, "φ(n)": PHI, "M": 65, "c": pow(65, E, N)},
        suggerimento="Prova piccoli valori coprimi con φ(n) finché M^e mod n = c."
    )
    attendi_risposta("Quanto vale e?", E)
    M = 65
    c = pow(M, E, N)
    print(f"   Il messaggio M={M} cifrato con e={E} dà c = {c}")
    pausa(2)

# ── Livello 4 ── Trovare d ────────────────────
def lv4():
    c_input = 95
    M_atteso = pow(c_input, D, N)
    livello_intro(
        num=4,
        titolo_liv="Trovare d (chiave privata)",
        obiettivo="Calcola d = e⁻¹ mod φ(n), poi decifra c",
        dati={"n": N, "φ(n)": PHI, "e": E, "c (da decifrare)": c_input},
        suggerimento="d è l'inverso modulare di e rispetto a φ(n). Usa l'algoritmo esteso di Euclide."
    )
    attendi_risposta("Quanto vale d?", D)
    attendi_risposta(f"Decifra: c^d mod n = ?", M_atteso)
    print(f"   Messaggio decifrato: {M_atteso} → '{chr(M_atteso)}'")
    pausa(2)

# ── Livello 5 ── Decifratura "pura" ──────────
def lv5():
    c_input = 4
    M_atteso = pow(c_input, D, N)   # = 115 → 's'
    livello_intro(
        num=5,
        titolo_liv="Trovare M (decifratura pura)",
        obiettivo="Decifra il messaggio usando n, e, d e c",
        dati={"n": N, "e": E, "d": D, "c": c_input},
        suggerimento="M = c^d mod n"
    )
    attendi_risposta("Quanto vale M?", M_atteso)
    print(f"  Messaggio: {M_atteso} → '{chr(M_atteso)}'")
    pausa(2)

# ── Livello 6 ── Cifratura "pura" ────────────
def lv6():
    M_input = 101
    c_atteso = pow(M_input, E, N)   # = 118 → ma usiamo il valore corretto
    # Ricalcolo preciso
    c_atteso = pow(M_input, E, N)
    livello_intro(
        num=6,
        titolo_liv="Trovare c (cifratura pura)",
        obiettivo="Cifra il messaggio M usando la chiave pubblica (e, n)",
        dati={"n": N, "e": E, "M": M_input},
        suggerimento="c = M^e mod n"
    )
    attendi_risposta("Quanto vale c?", c_atteso)
    print(f"   Messaggio cifrato: {M_input} → c = {c_atteso}")
    pausa(2)

# ── Livello 7 ── Trovare p e q da n ──────────
def lv7():
    c_input = 113
    p_trov, q_trov = fattorizza(N)
    phi_trov = (p_trov - 1) * (q_trov - 1)
    d_trov = inverso_modulare(E, phi_trov)
    M_atteso = pow(c_input, d_trov, N)   # = 97 → 'a'
    livello_intro(
        num=7,
        titolo_liv="Trovare p e q da n (attacco a n)",
        obiettivo="Fattorizza n per trovare p e q, poi decifra c",
        dati={"n": N, "e": E, "c": c_input},
        suggerimento="Prova a dividere n per numeri primi piccoli."
    )
    attendi_risposta("Quanto vale p (il più piccolo)?", p_trov)
    attendi_risposta("Quanto vale q?", q_trov)
    attendi_risposta("Quindi φ(n) = ?", phi_trov)
    attendi_risposta("E d = ?", d_trov)
    attendi_risposta(f"Decifra: M = c^d mod n = ?", M_atteso)
    print(f"   Messaggio: {M_atteso} → '{chr(M_atteso)}'")
    pausa(2)

# ── Livello 8 ── Trovare M da n, e, c ────────
def lv8():
    c_input = 4
    p_trov, q_trov = fattorizza(N)
    phi_trov = (p_trov - 1) * (q_trov - 1)
    d_trov = inverso_modulare(E, phi_trov)
    M_atteso = pow(c_input, d_trov, N)   # = 115 → 's'
    livello_intro(
        num=8,
        titolo_liv="Trovare M da n, e, c (attacco completo)",
        obiettivo="Solo con n, e e c: fattorizza n → φ(n) → d → decifra",
        dati={"n": N, "e": E, "c": c_input},
        suggerimento="Fattorizza n, calcola φ(n), trova d, poi M = c^d mod n."
    )
    attendi_risposta("p = ?", p_trov)
    attendi_risposta("q = ?", q_trov)
    attendi_risposta("φ(n) = ?", phi_trov)
    attendi_risposta("d = ?", d_trov)
    attendi_risposta("M = ?", M_atteso)
    print(f"  Messaggio: {M_atteso} → '{chr(M_atteso)}'")
    pausa(2)

# ── Livello 9 ── Challenge finale ────────────
def lv9():
    c_input = 110
    p_trov, q_trov = fattorizza(N)       # 11, 17
    phi_trov = (p_trov - 1) * (q_trov - 1)  # 160
    e_trov = E                            # 3
    d_trov = inverso_modulare(e_trov, phi_trov)  # 107
    M_atteso = pow(c_input, d_trov, N)   # 121 → 'y'

    livello_intro(
        num=9,
        titolo_liv=" Challenge finale — COMPLETO",
        obiettivo="Solo con n e c: trova tutto e decifra il messaggio!",
        dati={"n": N, "c": c_input},
        suggerimento="Fattorizza n → trova p,q → φ(n)=(p-1)(q-1) → scegli e coprimo → d=e⁻¹ mod φ(n) → M=c^d mod n"
    )

    # Step 1: fattorizzazione
    attendi_risposta("Step 1 — Fattorizza n=187. Qual è il fattore primo più piccolo? (p = ?)", p_trov)
    print(f"  → q = n/p = {N}/{p_trov} = {q_trov}")
    print()

    # Step 2: phi
    print(f"  Step 2 — φ(n) = (p-1)×(q-1) = ({p_trov}-1)×({q_trov}-1) = {p_trov-1}×{q_trov-1}")
    attendi_risposta("φ(n) = ?", phi_trov)

    # Step 3: e
    print(f"  Step 3 — Scegli e: un intero piccolo coprimo con φ(n)={phi_trov}.")
    print(f"           Prova e=3: MCD(3,{phi_trov})=1 ✓")
    attendi_risposta("e = ?", e_trov)

    # Step 4: d
    print(f"  Step 4 — d = e⁻¹ mod φ(n) = {e_trov}⁻¹ mod {phi_trov}")
    attendi_risposta("d = ?", d_trov)

    # Step 5: decifra
    print(f"  Step 5 — Decifra: M = c^d mod n = {c_input}^{d_trov} mod {N}")
    attendi_risposta("M = ?", M_atteso)
    print(f"  Messaggio decifrato: {M_atteso} → '{chr(M_atteso)}'")
    pausa(2)

# ──────────────────────────────────────────────
#  Schermata finale
# ──────────────────────────────────────────────

def schermata_finale():
    titolo()
    print()
    print("  COMPLIMENTI! Hai completato tutti i livelli! ")
    print()
    separatore()
    print()
    print("  Le lettere sbloccate ad ogni livello erano:")
    print()
    codici = [82, 83, 65, 105, 115, 101, 97, 115, 121]
    for i, (cod, let) in enumerate(zip(codici, LETTERE_LIVELLI), 1):
        print(f"    Livello {i}: ASCII {cod} → '{let}'")
    print()
    separatore()
    print()
    print(f"   Il messaggio segreto era:  \" {MESSAGGIO_SEGRETO} \"")
    print()
    print("  RSA is easy... una volta che sai come funziona! ")
    print()
    separatore()

# ──────────────────────────────────────────────
#  Schermata introduttiva
# ──────────────────────────────────────────────

def introduzione():
    titolo()
    print("  Benvenuto nel gioco della crittografia RSA!")
    print()
    print("  In questo gioco dovrai risolvere 9 livelli basati")
    print("  sull'algoritmo RSA. Ogni livello ti svelerà una")
    print("  lettera del messaggio segreto nascosto.")
    print()
    print("  I parametri RSA usati nel gioco sono:")
    print(f"    p = {P},  q = {Q},  n = p×q = {N}")
    print(f"    φ(n) = {PHI},  e = {E},  d = {D}")
    print()
    print("   Ricorda: c = M^e mod n  (cifratura)")
    print("             M = c^d mod n  (decifratura)")
    print()
    separatore()
    input("  Premi INVIO per iniziare...")

# ──────────────────────────────────────────────
#  Main
# ──────────────────────────────────────────────

LIVELLI = [lv1, lv2, lv3, lv4, lv5, lv6, lv7, lv8, lv9]

def main():
    introduzione()

    lettere_trovate = []

    for i, livello_fn in enumerate(LIVELLI, 1):
        # Mostra progresso prima del livello
        titolo()
        print(f"  Preparati per il Livello {i}...")
        mostra_progresso(i, lettere_trovate)
        pausa(1.5)

        # Esegui il livello
        livello_fn()

        # Sblocca la lettera
        lettera = LETTERE_LIVELLI[i - 1]
        lettere_trovate.append(lettera)

        titolo()
        print(f"   Hai sbloccato la lettera: '{lettera}'  (ASCII {ord(lettera)})")
        print()
        mostra_progresso(min(i + 1, len(LETTERE_LIVELLI) + 1), lettere_trovate)
        pausa(2)

    schermata_finale()

if __name__ == "__main__":
    main()
