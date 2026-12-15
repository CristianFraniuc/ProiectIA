"""Tema 7 - Inferența predictiva prin rationament inainte
Divizibilitatea si paritatea unei sume de doua numere intregi. """

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Regula:
    nume: str
    conditie: Callable[[set[tuple]], bool]
    concluzie: Callable[[set[tuple]], tuple | None]


def paritate(n: int) -> str:
    return "par" if n % 2 == 0 else "impar"


def construieste_reguli() -> list[Regula]:
    return [
        Regula(
            "R1: suma a două numere pare este pară",
            lambda f: ("paritate", "A", "par") in f and ("paritate", "B", "par") in f,
            lambda f: ("paritate_suma", "par"),
        ),
        Regula(
            "R2: suma a două numere impare este pară",
            lambda f: ("paritate", "A", "impar") in f and ("paritate", "B", "impar") in f,
            lambda f: ("paritate_suma", "par"),
        ),
        Regula(
            "R3: suma unui număr par și a unuia impar este impară",
            lambda f: (
                ("paritate", "A", "par") in f and ("paritate", "B", "impar") in f
            ) or (
                ("paritate", "A", "impar") in f and ("paritate", "B", "par") in f
            ),
            lambda f: ("paritate_suma", "impar"),
        ),
        Regula(
            "R4: dacă d divide ambii termeni, atunci d divide suma lor",
            lambda f: any(
                ("divizibil", d, "A") in f and ("divizibil", d, "B") in f
                for d in divisori_activi
            ),
            lambda f: next(
                (("divizibil_suma", d) for d in divisori_activi
                 if ("divizibil", d, "A") in f and ("divizibil", d, "B") in f),
                None,
            ),
        ),
    ]


def inferenta_inainte(fapte_initiale: set[tuple], reguli: list[Regula]) -> tuple[set[tuple], list[str]]:
    """Aplică repetat regulile până când nu mai apar fapte noi."""
    fapte = set(fapte_initiale)
    reguli_aplicate: list[str] = []
    schimbare = True

    while schimbare:
        schimbare = False
        for regula in reguli:
            if regula.conditie(fapte):
                fapt_nou = regula.concluzie(fapte)
                if fapt_nou is not None and fapt_nou not in fapte:
                    fapte.add(fapt_nou)
                    reguli_aplicate.append(regula.nume)
                    schimbare = True
    return fapte, reguli_aplicate


def citeste_intreg(mesaj: str) -> int:
    while True:
        try:
            return int(input(mesaj))
        except ValueError:
            print("Introduceți un număr întreg valid.")


def main() -> None:
    global divisori_activi

    print("Tema 7 Divizibilitatea și paritatea unei sume")
    print("\nPARITATEA SUMEI")
    a = citeste_intreg("Primul numar pentru suma de verificat paritatea: ")
    b = citeste_intreg("Al doilea număr pentru suma de verificat paritatea: ")
    suma_paritate = a + b

    print("\nDIVIZIBILITATEA SUMEI")
    x = citeste_intreg("Primul numar pentru verificarea divizibilitatii: ")
    y = citeste_intreg("Al doilea număr pentru verificarea divizibilitatii: ")
    suma_divizibilitate = x + y

    while True:
        d = citeste_intreg("Divizorul pozitiv d pentru verificarea divizibilitatii: ")
        if d > 0:
            break
        print("Divizorul trebuie să fie pozitiv.")

    divisori_activi = [d]
    fapte_initiale = {
        ("valoare_paritate", "A", a),
        ("valoare_paritate", "B", b),
        ("valoare_suma_paritate", suma_paritate),
        ("valoare_divizibilitate", "A", x),
        ("valoare_divizibilitate", "B", y),
        ("valoare_suma_divizibilitate", suma_divizibilitate),
        ("paritate", "A", paritate(a)),
        ("paritate", "B", paritate(b)),
    }

    # Fapte initiale despre divizibilitatea numerelor x și y cu d.
    if x % d == 0:
        fapte_initiale.add(("divizibil", d, "A"))
    if y % d == 0:
        fapte_initiale.add(("divizibil", d, "B"))

    fapte_finale, reguli_aplicate = inferenta_inainte(
        fapte_initiale, construieste_reguli()
    )

    print("\n=== REZULTAT: PARITATEA SUMEI ===")
    print(f"Numere introduse: {a} și {b}; suma: {suma_paritate}.")
    print(f"Paritatea lui {a}: {paritate(a)}; paritatea lui {b}: {paritate(b)}.")
    paritate_dedusa = next(
        (fapt[1] for fapt in fapte_finale if fapt[0] == "paritate_suma"), None
    )
    if paritate_dedusa:
        print(f"Concluzie: suma {suma_paritate} este {paritate_dedusa}.")
        regula_paritate = next((r for r in reguli_aplicate if r.startswith(("R1:", "R2:", "R3:"))), None)
        if regula_paritate:
            print(f"Regulă aplicată: {regula_paritate}")
    else:
        print("Paritatea sumei nu a putut fi dedusa.")

    print("\n=== REZULTAT: DIVIZIBILITATEA SUMEI ===")
    print(f"Numere introduse: {x} și {y}; suma: {suma_divizibilitate}; divizor: {d}.")
    print(f"{d} divide {x}: {'da' if x % d == 0 else 'nu'}.")
    print(f"{d} divide {y}: {'da' if y % d == 0 else 'nu'}.")
    if ("divizibil_suma", d) in fapte_finale:
        print(f"Concluzie: {d} divide suma {suma_divizibilitate}.")
        print("Regula aplicata: dacă d divide ambii termeni, atunci d divide suma lor.")
    else:
        print(f"Concluzie: regula nu poate deduce că {d} divide suma {suma_divizibilitate}.")
        print(f"Verificare aritmetică: {suma_divizibilitate} % {d} = {suma_divizibilitate % d}.")
        if suma_divizibilitate % d == 0:
            print(f"Totusi, verificarea directă arată că {d} divide suma.")


if __name__ == "__main__":
    # Lista divisorilor este configurată în main înainte de evaluarea regulilor.
    divisori_activi: list[int] = []
    main()
