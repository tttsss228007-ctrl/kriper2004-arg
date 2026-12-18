"""Ограниченные воспроизводимые атаки на открытый ключ RSA-1024 kriper2004.

Каждая проверка ограничена по времени или числу итераций. Отрицательный
результат записывается как отрицательный *только в этих границах*; он не
является доказательством того, что модуль неразложим.

Запуск::

    python scripts/rsa_bounded_attacks.py

JSON-отчёт записывается в ``data/generated/rsa/bounded_attacks.json``.
"""

from __future__ import annotations

import base64
import hashlib
import json
import math
import time
from pathlib import Path

import gmpy2
from gmpy2 import mpz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "generated" / "rsa" / "bounded_attacks.json"

N_HEX = (
    "a202adab54b18f3db7ee00deaa4c88a5629e39ad6ce84595c0f581bd8644a539"
    "6b1bc0ba3df054280fb44b3512c4390b44b32a387442ca70cbb1c98a435049c0"
    "6a1247b20efa0e68406fa4a02273bddf62c55a0c6e954f4e5ec69a15d554f9d9"
    "6fafebdae0d217aa58f2ac8e8b4443657402bb3048374a3b1844d65d9df3f07f"
)
E = 65537
C_B64 = (
    "CiDCtRTjlqBj7ambkFrznmadXloFrzeCJxffEM7F5/TEzIFOkaMbM1Wazc6Hp46cOv3a"
    "ZNzV/R4T0QNzGjlSlqD+n4q2Yvl9CGJ1/jOk+w83pNpLjRjVu+byRM7m9kb5L9g2wx5a"
    "QxCQyNHSoFX9mxHWGJC1dkKTyh5AqiqG+ek="
)

# Быстрые таблицы отпечатка ROCA из crocs-muni/roca (простые 3..167).
ROCA_PRIMES = [
    3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
    73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
    151, 157, 163, 167,
]
ROCA_PRINTS = [
    6, 30, 126, 1026, 5658, 107286, 199410, 8388606, 536870910, 2147483646,
    67109890, 2199023255550, 8796093022206, 140737488355326,
    5310023542746834, 576460752303423486, 1455791217086302986,
    147573952589676412926, 20052041432995567486, 6041388139249378920330,
    207530445072488465666, 9671406556917033397649406,
    618970019642690137449562110, 79228162521181866724264247298,
    2535301200456458802993406410750, 1760368345969468176824550810518,
    50079290986288516948354744811034, 473022961816146413042658758988474,
    10384593717069655257060992658440190,
    144390480366845522447407333004847678774,
    2722258935367507707706996859454145691646,
    174224571863520493293247799005065324265470,
    696898287454081973172991196020261297061886,
    713623846352979940529142984724747568191373310,
    1800793591454480341970779146165214289059119882,
    126304807362733370595828809000324029340048915994,
    11692013098647223345629478661730264157247460343806,
    187072209578355573530071658587684226515959365500926,
]


def trial_division(n: int, limit: int = 1_000_000) -> dict:
    started = time.time()
    factors = []
    m = n
    for p in range(2, limit + 1):
        if m % p == 0:
            factors.append(p)
            while m % p == 0:
                m //= p
    return {
        "limit": limit,
        "factors": factors,
        "cofactor_bits": m.bit_length(),
        "seconds": round(time.time() - started, 3),
    }


def fermat(n: int, limit: int) -> dict:
    started = time.time()
    a = gmpy2.isqrt(n)
    if a * a < n:
        a += 1
    result = None
    for i in range(limit):
        b2 = a * a - n
        b = gmpy2.isqrt(b2)
        if b * b == b2:
            result = {"p": str(a - b), "q": str(a + b), "iterations": i}
            break
        a += 1
    return {
        "limit": limit,
        "result": result,
        "seconds": round(time.time() - started, 3),
    }


def wiener(n: int, e: int) -> dict:
    started = time.time()
    num0, den0 = 0, 1
    num1, den1 = 1, 0
    a, b = e, n
    result = None
    while b:
        q = a // b
        a, b = b, a - q * b
        num0, num1 = num1, q * num1 + num0
        den0, den1 = den1, q * den1 + den0
        k, d = num1, den1
        if k and (e * d - 1) % k == 0:
            phi = (e * d - 1) // k
            s = n - phi + 1
            disc = s * s - 4 * n
            if disc >= 0:
                t = gmpy2.isqrt(disc)
                if t * t == disc and (s + t) % 2 == 0:
                    result = {"d": str(d), "p": str((s + t) // 2), "q": str((s - t) // 2)}
                    break
    return {"result": result, "seconds": round(time.time() - started, 3)}


def brent_rho(n: int, seed: int, max_iterations: int, max_seconds: float) -> dict:
    """Ограниченный вариант Брента для ро Полларда с явным подсчётом итераций."""
    started = time.time()
    if n % 2 == 0:
        return {"seed": seed, "factor": "2", "iterations": 0, "seconds": 0.0}
    y, c, m = mpz(seed), mpz(seed + 1), 128
    g, r, q = mpz(1), 1, mpz(1)
    iterations = 0
    factor = None
    while g == 1 and iterations < max_iterations:
        if time.time() - started > max_seconds:
            break
        x = y
        for _ in range(r):
            y = (y * y + c) % n
            iterations += 1
        k = 0
        while k < r and g == 1:
            ys = y
            for _ in range(min(m, r - k)):
                y = (y * y + c) % n
                q = (q * abs(x - y)) % n
                iterations += 1
            g = gmpy2.gcd(q, n)
            k += m
            if iterations >= max_iterations or time.time() - started > max_seconds:
                break
        r *= 2
    if g == n:
        # Один обратный проход в пределах оставшегося бюджета.
        while iterations < max_iterations and time.time() - started <= max_seconds:
            ys = (ys * ys + c) % n
            g = gmpy2.gcd(abs(x - ys), n)
            iterations += 1
            if g > 1:
                break
    if 1 < g < n:
        factor = str(g)
    return {
        "seed": seed,
        "factor": factor,
        "iterations": iterations,
        "seconds": round(time.time() - started, 3),
        "exhausted": iterations >= max_iterations or time.time() - started > max_seconds,
    }


def ecm_bounded(n: int, curves: int, b1: int, b2: int, max_seconds: float) -> dict:
    import primefac

    started = time.time()
    factor = None
    done = 0
    for i in range(curves):
        if time.time() - started > max_seconds:
            break
        seed = 1000 + i
        g = primefac.secm(n, b1, b2, seed)
        done += 1
        if 1 < g < n:
            factor = str(g)
            break
    return {
        "curves_requested": curves,
        "curves_done": done,
        "b1": b1,
        "b2": b2,
        "factor": factor,
        "seconds": round(time.time() - started, 3),
        "time_capped": done < curves,
    }


def roca_quick(n: int) -> dict:
    failed = []
    for p, allowed in zip(ROCA_PRIMES, ROCA_PRINTS):
        if (1 << int(n % p)) & allowed == 0:
            failed.append(p)
    return {
        "method": "быстрый отпечаток crocs-muni (необходимое условие)",
        "primes_checked": len(ROCA_PRIMES),
        "failed_primes": failed,
        "fingerprint_present": not failed,
        "conclusion": "не уязвим к ROCA" if failed else "возможно, уязвим к ROCA; нужен тест dlog",
    }


def main() -> int:
    n = int(N_HEX, 16)
    c = int.from_bytes(base64.b64decode(C_B64), "big")
    started = time.time()
    report = {
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "input": {
            "n_hex": N_HEX,
            "n_bits": n.bit_length(),
            "e": E,
            "c_b64": C_B64,
            "c_sha256": hashlib.sha256(base64.b64decode(C_B64)).hexdigest(),
            "c_bits": c.bit_length(),
            "c_lt_n": c < n,
            "gcd_c_n": str(gmpy2.gcd(c, n)),
            "jacobi_c_n": int(gmpy2.jacobi(c, n)),
        },
        "attacks": {},
        "conclusion": {},
    }

    report["attacks"]["trial_division"] = trial_division(n)
    report["attacks"]["fermat_10m"] = fermat(n, 10_000_000)
    report["attacks"]["wiener"] = wiener(n, E)
    report["attacks"]["brent_rho"] = [
        brent_rho(n, seed, max_iterations=20_000_000, max_seconds=120.0)
        for seed in (2, 3, 5)
    ]
    report["attacks"]["ecm_small"] = ecm_bounded(n, curves=60, b1=2_000, b2=20_000, max_seconds=180.0)
    report["attacks"]["ecm_medium"] = ecm_bounded(
        n, curves=40, b1=11_000, b2=110_000, max_seconds=420.0
    )
    report["attacks"]["roca"] = roca_quick(n)
    report["attacks"]["perfect_power"] = {
        "is_power": bool(gmpy2.is_power(n)),
        "note": "gmpy2.is_power проверяет, является ли число точной совершенной степенью",
    }

    try:
        import requests

        response = requests.get(
            "http://factordb.com/api", params={"query": str(n)}, timeout=30
        )
        response.raise_for_status()
        report["factordb"] = response.json()
    except Exception as exc:  # pragma: no cover - зависит от сети
        report["factordb"] = {"error": f"{type(exc).__name__}: {exc}"}

    found = bool(
        report["attacks"]["trial_division"]["factors"]
        or report["attacks"]["fermat_10m"]["result"]
        or report["attacks"]["wiener"]["result"]
        or any(item["factor"] for item in report["attacks"]["brent_rho"])
        or report["attacks"]["ecm_small"]["factor"]
        or report["attacks"]["ecm_medium"]["factor"]
    )
    report["conclusion"] = {
        "factors_found": found,
        "private_key_recovered": False,
        "plaintext_recovered": False,
        "seconds_total": round(time.time() - started, 3),
        "note": (
            "Все проверки ограничены. Ни один результат здесь не доказывает, что "
            "модуль неразложим; он лишь фиксирует, что эти методы ничего не нашли "
            "в указанных границах."
        ),
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report["conclusion"], ensure_ascii=False, indent=2))
    print(f"записано {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
