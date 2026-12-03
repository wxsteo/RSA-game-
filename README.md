# RSA Game

• Progetto: CryptoCity – Liceo Scientifico "Evangelista Torricelli" (Bolzano)
• Classe e ruolo: Sviluppato da Anna Otero Prandini (classe 4E)
• Docente referente: Prof.ssa Sara Terzoni (progetto vincitore dell'Atlante Italian Teacher Award 2026)
RSA Game è un gioco sviluppato in Python per imparare le basi della crittografia RSA attraverso 9 livelli di difficoltà progressiva.

L'obiettivo è risolvere gli esercizi proposti e scoprire il messaggio segreto finale: **RSAiseasy**.

## Contenuti

I 9 livelli affrontano i seguenti argomenti:

1. Calcolo di `n = p × q`
2. Calcolo della funzione di Eulero `φ(n)`
3. Individuazione della chiave pubblica `e`
4. Calcolo della chiave privata `d`
5. Decifratura di un messaggio
6. Cifratura di un messaggio
7. Fattorizzazione di `n`
8. Ricostruzione della chiave privata
9. Challenge finale

## Requisiti

- Python 3
- Nessuna libreria esterna necessaria

## Installazione

Clona il repository:

```bash
git clone URL_DEL_REPOSITORY
```

Entra nella cartella:

```bash
cd NOME_CARTELLA
```

## Esecuzione

Avvia il programma con:

```bash
python rsa_game.py
```

Oppure:

```bash
python3 rsa_game.py
```

## Funzionamento

Ogni livello propone un esercizio con i dati necessari e un suggerimento.

Il giocatore deve inserire la risposta corretta per proseguire. Al completamento di ogni livello viene sbloccata una lettera del messaggio segreto.

## Parametri RSA

Il gioco utilizza i seguenti parametri:

| Parametro | Valore |
|---|---:|
| p | 11 |
| q | 17 |
| n | 187 |
| φ(n) | 160 |
| e | 3 |
| d | 107 |

Il progetto è stato realizzato esclusivamente a scopo didattico. I parametri RSA utilizzati sono troppo piccoli per garantire la sicurezza di comunicazioni reali.

## Licenza

Progetto realizzato a scopo didattico.
