from random import choice
from math import inf

spielfeld = [[0, 0, 0],
             [0, 0, 0],
             [0, 0, 0]]

def zeige_spielfeld(spielfeld):
    zeichen = {1: 'X', -1: 'O', 0: ' '}
    for zeile in spielfeld:
        for feld in zeile:
            ch = zeichen[feld]
            print(f'| {ch} |', end='')
        print('\n' + '---------------')
    print('===============')

def leere_spielfeld(spielfeld):
    for x, zeile in enumerate(spielfeld):
        for y, spalte in enumerate(zeile):
            spielfeld[x][y] = 0

def spieler_hat_gewonnen(spielfeld, spieler):
    bedingungen = [
        [spielfeld[0][0], spielfeld[0][1], spielfeld[0][2]],
        [spielfeld[1][0], spielfeld[1][1], spielfeld[1][2]],
        [spielfeld[2][0], spielfeld[2][1], spielfeld[2][2]],
        [spielfeld[0][0], spielfeld[1][0], spielfeld[2][0]],
        [spielfeld[0][1], spielfeld[1][1], spielfeld[2][1]],
        [spielfeld[0][2], spielfeld[1][2], spielfeld[2][2]],
        [spielfeld[0][0], spielfeld[1][1], spielfeld[2][2]],
        [spielfeld[0][2], spielfeld[1][1], spielfeld[2][0]]
    ]

    return [spieler, spieler, spieler] in bedingungen

def spiel_zuende(spielfeld):
    return spieler_hat_gewonnen(spielfeld, 1) or spieler_hat_gewonnen(spielfeld, -1)

def drucke_ergebnis(spielfeld):
    if spieler_hat_gewonnen(spielfeld, 1):
        print('X hat gewonnen!\n')
    elif spieler_hat_gewonnen(spielfeld, -1):
        print('O hat gewonnen!\n')
    else:
        print('Unentschieden\n')

def freie_felder(spielfeld):
    freie = []
    for x, zeile in enumerate(spielfeld):
        for y, spalte in enumerate(zeile):
            if spielfeld[x][y] == 0:
                freie.append([x, y])
    return freie

def spielfeld_voll(spielfeld):
    return len(freie_felder(spielfeld)) == 0

def setze_zug(spielfeld, x, y, spieler):
    spielfeld[x][y] = spieler

def spieler_zug(spielfeld):
    gueltig = True
    zuege = {
        1: [0, 0], 2: [0, 1], 3: [0, 2],
        4: [1, 0], 5: [1, 1], 6: [1, 2],
        7: [2, 0], 8: [2, 1], 9: [2, 2]
    }

    while gueltig:
        try:
            zug = int(input('Geben Sie eine Zahl von 1-9 ein: '))
            if zug < 1 or zug > 9:
                print('Ungültiger Zug! Noch einmal!')
            elif not (zuege[zug] in freie_felder(spielfeld)):
                print('Ungültiger Zug! Noch einmal!')
            else:
                setze_zug(spielfeld, zuege[zug][0], zuege[zug][1], 1)
                zeige_spielfeld(spielfeld)
                gueltig = False
        except(KeyError, ValueError):
            print('Bitte eine Zahl eingeben!')

def punktewert(spielfeld):
    if spieler_hat_gewonnen(spielfeld, 1):
        return 10
    elif spieler_hat_gewonnen(spielfeld, -1):
        return -10
    else:
        return 0

def minimax_alpha_beta(spielfeld, tiefe, alpha, beta, spieler):
    zeile = -1
    spalte = -1

    if tiefe == 0 or spiel_zuende(spielfeld):
        return [zeile, spalte, punktewert(spielfeld)]

    for feld in freie_felder(spielfeld):
        setze_zug(spielfeld, feld[0], feld[1], spieler)
        wert = minimax_alpha_beta(spielfeld, tiefe - 1, alpha, beta, -spieler)

        if spieler == 1:
            # X maximiert
            if wert[2] > alpha:
                alpha = wert[2]
                zeile = feld[0]
                spalte = feld[1]
        else:
            # O minimiert
            if wert[2] < beta:
                beta = wert[2]
                zeile = feld[0]
                spalte = feld[1]

        setze_zug(spielfeld, feld[0], feld[1], 0)

        if alpha >= beta:
            break

    if spieler == 1:
        return [zeile, spalte, alpha]
    else:
        return [zeile, spalte, beta]

def o_computer(spielfeld):
    if len(freie_felder(spielfeld)) == 9:
        x = choice([0, 1, 2])
        y = choice([0, 1, 2])
        setze_zug(spielfeld, x, y, -1)
        zeige_spielfeld(spielfeld)
    else:
        ergebnis = minimax_alpha_beta(spielfeld, len(freie_felder(spielfeld)), -inf, inf, -1)
        setze_zug(spielfeld, ergebnis[0], ergebnis[1], -1)
        zeige_spielfeld(spielfeld)

def x_computer(spielfeld):
    if len(freie_felder(spielfeld)) == 9:
        x = choice([0, 1, 2])
        y = choice([0, 1, 2])
        setze_zug(spielfeld, x, y, 1)
        zeige_spielfeld(spielfeld)
    else:
        ergebnis = minimax_alpha_beta(spielfeld, len(freie_felder(spielfeld)), -inf, inf, 1)
        setze_zug(spielfeld, ergebnis[0], ergebnis[1], 1)
        zeige_spielfeld(spielfeld)

def mache_zug(spielfeld, spieler, modus):
    if modus == 1:
        if spieler == 1:
            spieler_zug(spielfeld)
        else:
            o_computer(spielfeld)
    else:
        if spieler == 1:
            o_computer(spielfeld)
        else:
            x_computer(spielfeld)

def spieler_gegen_computer():
    while True:
        try:
            wahl = int(input('Möchten Sie zuerst (1) oder zweit (2) spielen? '))
            if wahl not in (1, 2):
                print('Bitte wählen Sie 1 oder 2.')
            else:
                break
        except(ValueError):
            print('Bitte eine Zahl eingeben.')

    leere_spielfeld(spielfeld)

    aktueller_spieler = 1 if wahl == 1 else -1

    while not (spielfeld_voll(spielfeld) or spiel_zuende(spielfeld)):
        mache_zug(spielfeld, aktueller_spieler, 1)
        aktueller_spieler *= -1

    drucke_ergebnis(spielfeld)

# Hauptprogramm
print("=================================================")
print("TIC-TAC-TOE mit MINIMAX und ALPHA-BETA-SCHNITT")
print("=================================================")
spieler_gegen_computer()
