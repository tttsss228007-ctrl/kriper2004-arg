"""Разбор RSA, проверка и применимые криптоаналитические тесты.

Модуль не угадывает открытый текст. Он фиксирует то, что можно доказать по
открытому ключу и шифротексту, и явно записывает отрицательные результаты.
"""

from __future__ import annotations

import base64
import hashlib
import json
import math
import struct
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

from . import paths

try:  # gmpy2 — обязательная зависимость в pyproject, но оставляем запасной вариант для тестов.
    import gmpy2
    from gmpy2 import gcd as _gcd
    from gmpy2 import isqrt as _isqrt
    from gmpy2 import mpz
except Exception:  # pragma: no cover - проверяется только в минимальном окружении
    gmpy2 = None
    mpz = int
    _gcd = math.gcd
    _isqrt = math.isqrt

try:
    from sympy import isprime as _isprime
except Exception:  # pragma: no cover
    _isprime = None


@dataclass
class PublicKey:
    n: int
    e: int
    source: str
    pem_sha256: str = ""
    pem_bytes: int = 0
    parsed_with: str = ""
    notes: list[str] = field(default_factory=list)

    @property
    def bits(self) -> int:
        return self.n.bit_length()

    @property
    def bytes(self) -> int:
        return (self.bits + 7) // 8

    def as_dict(self) -> dict[str, Any]:
        return {
            "n_hex": format(self.n, "x"),
            "n_dec": str(self.n),
            "e": self.e,
            "bits": self.bits,
            "bytes": self.bytes,
            "source": self.source,
            "pem_sha256": self.pem_sha256,
            "pem_bytes": self.pem_bytes,
            "parsed_with": self.parsed_with,
            "notes": self.notes,
        }


def _parse_der_public_key(der: bytes) -> tuple[int, int, list[str]]:
    """Устойчивый парсер SubjectPublicKeyInfo.

    Возвращает ``(n, e, notes)``. Модуль восстанавливается даже при
    повреждённом теге или длине замыкающего INTEGER ``e`` (в повреждённой
    перепечатке ``public.pem`` стоит ``0x09 0x43`` там, где у корректного ключа
    ``0x02 0x03``). В этом случае ``e`` возвращается как ``0``, а примечание
    объясняет причину.
    """
    notes: list[str] = []
    # Внешняя SEQUENCE
    if der[0] != 0x30:
        raise ValueError("объект не является DER SEQUENCE")
    length, offset = _der_length(der, 1)
    end = offset + length
    if end > len(der):
        raise ValueError("усечённая внешняя SEQUENCE")
    # SEQUENCE AlgorithmIdentifier (алгоритм)
    if der[offset] != 0x30:
        raise ValueError("отсутствует AlgorithmIdentifier")
    alg_len, offset = _der_length(der, offset + 1)
    offset += alg_len
    # BIT STRING (битовая строка)
    if der[offset] != 0x03:
        raise ValueError("отсутствует BIT STRING")
    bit_len, offset = _der_length(der, offset + 1)
    if der[offset] != 0x00:
        raise ValueError("неподдерживаемый паддинг BIT STRING")
    offset += 1
    inner = der[offset : offset + bit_len - 1]
    # SEQUENCE RSAPublicKey (открытый ключ)
    if inner[0] != 0x30:
        raise ValueError("отсутствует RSAPublicKey SEQUENCE")
    seq_len, seq_off = _der_length(inner, 1)
    body = inner[seq_off : seq_off + seq_len]
    values = []
    pos = 0
    while pos < len(body):
        if body[pos] != 0x02:
            notes.append(
                f"ожидался тег INTEGER 0x02 со смещения {pos} в теле RSAPublicKey; "
                f"найден 0x{body[pos]:02x} (повреждённый или усечённый хвост)"
            )
            break
        try:
            int_len, int_off = _der_length(body, pos + 1)
        except (IndexError, ValueError) as exc:
            notes.append(f"некорректная длина INTEGER со смещения {pos}: {exc}")
            break
        raw = body[int_off : int_off + int_len]
        if len(raw) != int_len:
            notes.append(f"усечённый INTEGER со смещения {pos}")
            break
        values.append(int.from_bytes(raw, "big"))
        pos = int_off + int_len
    if not values:
        raise ValueError("неполный RSAPublicKey: не восстановлен ни один INTEGER")
    if len(values) < 2:
        notes.append("INTEGER показателя e RSA отсутствует или повреждён; e указано как 0")
        return values[0], 0, notes
    return values[0], values[1], notes


def _der_length(data: bytes, offset: int) -> tuple[int, int]:
    first = data[offset]
    if first < 0x80:
        return first, offset + 1
    count = first & 0x7F
    if count == 0 or count > 4:
        raise ValueError("неподдерживаемая длина DER")
    length = int.from_bytes(data[offset + 1 : offset + 1 + count], "big")
    return length, offset + 1 + count


def parse_pem(text: str, source: str = "") -> PublicKey:
    """Разобрать открытый ключ RSA в PEM (SubjectPublicKeyInfo).

    Сначала выполняется строгий разбор через ``cryptography``. Если он не
    проходит, устойчивый DER-ридер восстанавливает то, что возможно. Это важно
    для фанатской перепечатки ``public.pem``: её Base64 отличается от настоящего
    ключа на 7 символов, поэтому она декодируется в корректное, но *другое*
    1024-битное число (n_pem) и повреждает DER-заголовок INTEGER ``e``. Значит,
    ``public.pem`` — повреждённая перепечатка того же ключа, показанного на
    экране как ``n_hex``/``e=65537``, а не второй ключ. Устойчивый разбор
    возвращает n_pem с ``e=0`` и примечанием; сравнивайте с ``public_from_n.pem``
    (перегенерированный корректный SPKI) по точным хешам в
    ``research/rsa/key_inventory.md``.
    """
    import re

    match = re.search(
        r"-----BEGIN (?:RSA )?PUBLIC KEY-----(.*?)-----END (?:RSA )?PUBLIC KEY-----",
        text,
        re.S,
    )
    if not match:
        raise ValueError("PEM-ключ public key не найден")
    body = "".join(match.group(1).split())
    der = base64.b64decode(body)
    pem_sha = hashlib.sha256(der).hexdigest()

    notes: list[str] = []
    try:
        from cryptography.hazmat.primitives.serialization import load_pem_public_key

        key = load_pem_public_key(
            f"-----BEGIN PUBLIC KEY-----\n{body}\n-----END PUBLIC KEY-----".encode()
        )
        numbers = key.public_numbers()
        return PublicKey(
            n=numbers.n,
            e=numbers.e,
            source=source,
            pem_sha256=pem_sha,
            pem_bytes=len(der),
            parsed_with="cryptography",
            notes=notes,
        )
    except Exception as exc:
        notes.append(f"строгий парсер отклонил ключ: {type(exc).__name__}: {exc}")

    n, e, der_notes = _parse_der_public_key(der)
    notes.extend(der_notes)
    notes.append(
        "разобрано устойчивым DER-ридером"
        + ("; e=0, так как INTEGER e повреждён" if e == 0 else "")
    )
    return PublicKey(
        n=n,
        e=e,
        source=source,
        pem_sha256=pem_sha,
        pem_bytes=len(der),
        parsed_with="tolerant-der",
        notes=notes,
    )


def parse_screen_block(text: str, source: str = "кадр видео") -> dict[str, Any]:
    """Разобрать текст экрана RSA (n hex, e, шифротекст Base64, PEM)."""
    import re

    result: dict[str, Any] = {"source": source}
    n_match = re.search(r"n\s*=\s*([0-9a-fA-F\s]{200,})", text)
    if n_match:
        n_hex = "".join(n_match.group(1).split())
        n_hex = re.split(r"\(hex\)", n_hex)[0]
        result["n_hex"] = n_hex
        result["n"] = int(n_hex, 16)
    e_match = re.search(r"e\s*=\s*(\d+)", text)
    if e_match:
        result["e"] = int(e_match.group(1))

    # Шифротекст — Base64-блок между «Ciphertext» и PEM-блоком.
    c_match = re.search(
        r"Ciphertext[^A-Za-z0-9+/=]*([A-Za-z0-9+/=\s]{150,}?)(?:\s*-{3,}|$)",
        text,
        re.S,
    )
    if c_match:
        b64 = "".join(c_match.group(1).split())
        try:
            raw = base64.b64decode(b64, validate=True)
            result["ciphertext_b64"] = b64
            result["ciphertext"] = raw
            result["ciphertext_sha256"] = hashlib.sha256(raw).hexdigest()
            result["ciphertext_bytes"] = len(raw)
        except Exception as exc:
            result["ciphertext_error"] = str(exc)

    pem_match = re.search(
        r"-----BEGIN (?:RSA )?PUBLIC KEY-----.*?-----END (?:RSA )?PUBLIC KEY-----",
        text,
        re.S,
    )
    if pem_match:
        try:
            key = parse_pem(pem_match.group(0), source=source + " (PEM)")
            result["pem"] = key.as_dict()
        except Exception as exc:
            result["pem_error"] = str(exc)
    return result


def verify(n: int, e: int, c: int | None = None) -> dict[str, Any]:
    """Структурные проверки, не требующие факторизации."""
    result: dict[str, Any] = {
        "n_bits": n.bit_length(),
        "n_bytes": (n.bit_length() + 7) // 8,
        "n_odd": bool(n & 1),
        "n_mod_3": n % 3,
        "n_mod_5": n % 5,
        "e": e,
        "e_common": e == 65537,
        "n_probable_prime": bool(_isprime(n)) if _isprime else None,
    }
    if c is not None:
        result.update(
            {
                "c_bits": c.bit_length(),
                "c_bytes": (c.bit_length() + 7) // 8,
                "c_lt_n": c < n,
                "c_sha256": hashlib.sha256(c.to_bytes(result["n_bytes"], "big")).hexdigest(),
            }
        )
        result["oaep_sha256_max_message_bytes"] = result["n_bytes"] - 2 * 32 - 2
    return result


def small_factors(n: int, limit: int = 1_000_000) -> list[int]:
    """Пробное деление на все целые от 2 до *limit* включительно."""
    factors: list[int] = []
    # Простое пробное деление достаточно быстро для 1e6 с gmpy2.
    for p in range(2, limit + 1):
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
    return factors


def fermat(n: int, limit: int = 1_000_000) -> tuple[int, int, int] | None:
    """Факторизация Ферма; вернуть (p, q, итерации) или None."""
    a = _isqrt(n)
    if a * a < n:
        a += 1
    for i in range(limit):
        b2 = a * a - n
        b = _isqrt(b2)
        if b * b == b2:
            return int(a - b), int(a + b), i
        a += 1
    return None


def wiener(n: int, e: int) -> tuple[int, int, int] | None:
    """Атака Винера на малый закрытый показатель."""
    num0, den0 = 0, 1
    num1, den1 = 1, 0
    a, b = e, n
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
                t = _isqrt(disc)
                if t * t == disc and (s + t) % 2 == 0:
                    return d, (s + t) // 2, (s - t) // 2
    return None


def _primes_upto(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i in range(2, limit + 1) if sieve[i]]


def pollard_pm1(n: int, b1: int = 100_000, b2: int | None = None) -> int | None:
    """Поллард p−1. Только стадия 1, если primefac недоступен для стадии 2."""
    a = mpz(2)
    for p in _primes_upto(b1):
        power = p
        while power * p <= b1:
            power *= p
        a = pow(a, power, n)
    g = int(_gcd(a - 1, n))
    if 1 < g < n:
        return g
    if b2:
        try:
            import primefac

            factor = primefac.pollard_pm1(n, B1=b1, B2=b2)
            if factor and 1 < factor < n:
                return int(factor)
        except Exception:
            return None
    return None


def ecm(
    n: int,
    curves: int = 20,
    b1: int = 50_000,
    b2: int | None = None,
    timeout: float = 120.0,
    seed_start: int = 1000,
) -> int | None:
    """Ограниченное число ECM-кривых с фиксированными seed через ``primefac.secm``.

    ``primefac.ecm`` — неограниченный менеджер, возвращающий один множитель, а не
    генератор, поэтому его нельзя ограничить через ``itertools.islice``. Этот
    помощник вызывает ``primefac.secm(n, B1, B2, seed)`` по одному разу на кривую,
    проверяет время между кривыми и возвращает первый нетривиальный множитель
    или None.
    """
    try:
        import primefac
    except Exception:  # pragma: no cover - зависит от окружения
        return None
    b2 = b1 * 10 if b2 is None else b2
    start = time.time()
    for index in range(max(0, curves)):
        if time.time() - start > timeout:
            return None
        g = primefac.secm(n, b1, b2, seed_start + index)
        if 1 < g < n:
            return int(g)
    return None


def batch_gcd(moduli: Iterable[int]) -> dict[str, Any]:
    """Попарные НОД всех модулей; общий множитель раскрывает оба ключа."""
    values = list(moduli)
    hits = []
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            g = int(_gcd(values[i], values[j]))
            if 1 < g < min(values[i], values[j]):
                hits.append({"i": i, "j": j, "gcd_bits": g.bit_length(), "gcd": str(g)})
    return {"keys": len(values), "shared_factor_pairs": hits}


def ssh_fingerprint(n: int, e: int) -> str:
    """Отпечаток OpenSSH SHA256 для открытого ключа RSA."""
    def mpint(value: int) -> bytes:
        if value == 0:
            return b"\x00\x00\x00\x00"
        raw = value.to_bytes((value.bit_length() + 7) // 8, "big")
        if raw[0] & 0x80:
            raw = b"\x00" + raw
        return struct.pack(">I", len(raw)) + raw

    blob = mpint(int.from_bytes(b"ssh-rsa", "big")) + mpint(e) + mpint(n)
    digest = hashlib.sha256(blob).digest()
    return "SHA256:" + base64.b64encode(digest).decode().rstrip("=")


def factordb(n: int, timeout: float = 30.0) -> dict[str, Any] | None:
    """Запросить FactorDB. При ошибке вернуть словарь с описанием ошибки."""
    try:
        import requests

        response = requests.get(
            "http://factordb.com/api", params={"query": str(n)}, timeout=timeout
        )
        response.raise_for_status()
        return response.json()
    except Exception as exc:
        return {"error": f"ошибка {type(exc).__name__}: {exc}"}


def audit(
    n: int,
    e: int,
    c: int | None = None,
    *,
    fermat_limit: int = 1_000_000,
    pm1_b1: int = 100_000,
    ecm_curves: int = 0,
    network: bool = False,
) -> dict[str, Any]:
    """Выполнить применимые проверки открытого ключа и вернуть отчёт для JSON."""
    report: dict[str, Any] = {
        "input": {"n_hex": format(n, "x"), "e": e},
        "verify": verify(n, e, c),
        "attacks": {},
        "conclusion": {},
    }
    started = time.time()

    t0 = time.time()
    report["attacks"]["small_factors_1e6"] = {
        "limit": 1_000_000,
        "factors": small_factors(n, 1_000_000),
        "seconds": round(time.time() - t0, 3),
    }

    t0 = time.time()
    f = fermat(n, fermat_limit)
    report["attacks"]["fermat"] = {
        "limit": fermat_limit,
        "result": {"p": str(f[0]), "q": str(f[1]), "iterations": f[2]} if f else None,
        "seconds": round(time.time() - t0, 3),
    }

    t0 = time.time()
    w = wiener(n, e)
    report["attacks"]["wiener"] = {
        "result": {"d": str(w[0]), "p": str(w[1]), "q": str(w[2])} if w else None,
        "seconds": round(time.time() - t0, 3),
    }

    t0 = time.time()
    p1 = pollard_pm1(n, pm1_b1)
    report["attacks"]["pollard_pm1"] = {
        "b1": pm1_b1,
        "factor": str(p1) if p1 else None,
        "seconds": round(time.time() - t0, 3),
    }

    if ecm_curves:
        t0 = time.time()
        factor = ecm(n, curves=ecm_curves)
        report["attacks"]["ecm"] = {
            "curves": ecm_curves,
            "factor": str(factor) if factor else None,
            "seconds": round(time.time() - t0, 3),
        }

    if network:
        report["factordb"] = factordb(n)

    found = any(
        report["attacks"][name].get("result") or report["attacks"][name].get("factor")
        for name in ("fermat", "wiener", "pollard_pm1", "ecm")
        if name in report["attacks"]
    ) or bool(report["attacks"]["small_factors_1e6"]["factors"])
    report["conclusion"] = {
        "factors_found": found,
        "private_key_recovered": False,
        "plaintext_recovered": False,
        "seconds_total": round(time.time() - started, 3),
        "note": (
            "Закрытый ключ не восстановлен. Отрицательный результат ограниченной "
            "атаки не является доказательством того, что модуль неразложим."
        ),
    }
    return report


def write_report(report: dict[str, Any], destination: Path) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return destination
