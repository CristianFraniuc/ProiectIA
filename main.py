# Problema 1: paritate
def regula_paritate(p1, p2, rezultat):
    return ([(p1, "?x"), (p2, "?y"), ("Suma", "?x", "?y", "?z")],
            (rezultat, "?z"))

REGULI_PARITATE = [
    regula_paritate("Par",   "Par",   "Par"),
    regula_paritate("Impar", "Impar", "Par"),
    regula_paritate("Par",   "Impar", "Impar"),
    regula_paritate("Impar", "Par",   "Impar"),
]
FAPTE_PARITATE = [
    ("Impar", 3), ("Impar", 5), ("Par", 2),
    ("Suma", 3, 5, 8), ("Suma", 8, 2, 10),
]
SCOP_PARITATE = ("Par", 10)

# Problema 2: divizibilitate
REGULI_DIVIZIBILITATE = [
    # tranzitivitate
    ([("Divide", "?x", "?y"), ("Divide", "?y", "?z")],
     ("Divide", "?x", "?z")),
    # divizibilitatea sumei
    ([("Divide", "?d", "?x"), ("Divide", "?d", "?y"),
      ("Suma", "?x", "?y", "?z")],
     ("Divide", "?d", "?z")),
]
FAPTE_DIVIZIBILITATE = [
    ("Divide", 3, 6), ("Divide", 6, 12), ("Divide", 3, 9),
    ("Suma", 12, 9, 21),
]
SCOP_DIVIZIBILITATE = ("Divide", 3, 21)