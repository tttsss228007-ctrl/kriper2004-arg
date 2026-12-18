"""Тесты набора инструментов arglab.

Тесты проверяют только чистые функции и небольшие фикстуры; они никогда не
обращаются к сети и не требуют полного исходного корпуса 494 МБ.
"""

from __future__ import annotations

import base64
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from arglab import chat, rsa  # noqa: E402
from arglab.cli import C_B64, E, N_HEX  # noqa: E402


def test_entity_text_plain_string():
    assert chat.entity_text("hello") == "hello"


def test_entity_text_entities():
    value = [
        "visit ",
        {"type": "link", "text": "https://example.com"},
        " now",
    ]
    assert chat.entity_text(value) == "visit https://example.com now"


def test_youtube_ids():
    text = "https://youtu.be/nZTLI2PK0fE and https://www.youtube.com/watch?v=mPEs-TdmdQk"
    assert chat.youtube_ids(text) == ["nZTLI2PK0fE", "mPEs-TdmdQk"]


def test_message_links_strips_punctuation():
    links = chat.message_links("see https://example.com/x).")
    assert links == ["https://example.com/x"]


def test_ciphertext_shape():
    raw = base64.b64decode(C_B64)
    assert len(raw) == 128
    assert raw[0] == 0x0A
    assert raw[1] == 0x20


def test_n_matches_documented_value():
    n = int(N_HEX, 16)
    assert n.bit_length() == 1024
    assert rsa.verify(n, E)["n_bytes"] == 128


def test_ciphertext_less_than_modulus():
    n = int(N_HEX, 16)
    c = int.from_bytes(base64.b64decode(C_B64), "big")
    assert c < n


def test_wiener_rejects_this_key():
    n = int(N_HEX, 16)
    assert rsa.wiener(n, E) is None


def test_fermat_small_semiprime():
    # 1000003 * 1000033 — намеренно близкие множители.
    p, q = 1_000_003, 1_000_033
    result = rsa.fermat(p * q, limit=100)
    assert result is not None
    assert result[0] * result[1] == p * q


def test_small_factors_detects_trivial_factor():
    assert rsa.small_factors(3 * 5 * 101, limit=200) == [3, 5, 101]


def test_ssh_fingerprint_stable():
    n = int(N_HEX, 16)
    fingerprint = rsa.ssh_fingerprint(n, E)
    assert fingerprint.startswith("SHA256:")
    assert len(fingerprint) > 20


def test_parse_pem_roundtrip(tmp_path):
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import rsa as cryptorsa

    key = cryptorsa.generate_private_key(public_exponent=65537, key_size=2048)
    pem = key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    parsed = rsa.parse_pem(pem.decode())
    assert parsed.n == key.public_key().public_numbers().n
    assert parsed.e == 65537
    assert parsed.parsed_with == "cryptography"


def test_inventory_detect_type(tmp_path):
    from arglab.inventory import detect_type

    png = tmp_path / "x.bin"
    png.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\x00" * 16)
    assert detect_type(png) == "png"

    text = tmp_path / "x.md"
    text.write_text("# hi", encoding="utf-8")
    assert detect_type(text) == "markdown"


def test_parse_pem_tolerates_corrupt_e_tag(tmp_path):
    """В фанатском public.pem байты 02 03 заменены на 09 43 перед e=65537.

    Строгий разбор должен завершиться ошибкой; устойчивый разбор всё равно
    обязан восстановить 1024-битный модуль и указать e=0 с пояснением.
    """
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import rsa as cryptorsa

    key = cryptorsa.generate_private_key(public_exponent=65537, key_size=1024)
    der = key.public_key().public_bytes(
        encoding=serialization.Encoding.DER,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )
    tail = b"\x02\x03\x01\x00\x01"
    assert der.endswith(tail)
    corrupt = der[: -len(tail)] + b"\x09\x43\x01\x00\x01"
    body = base64.b64encode(corrupt).decode()
    pem = (
        "-----BEGIN PUBLIC KEY-----\n"
        + "\n".join(body[i : i + 64] for i in range(0, len(body), 64))
        + "\n-----END PUBLIC KEY-----\n"
    )
    parsed = rsa.parse_pem(pem)
    assert parsed.parsed_with == "tolerant-der"
    assert parsed.n == key.public_key().public_numbers().n
    assert parsed.e == 0
    assert any("повреждён" in note for note in parsed.notes)


def test_corpus_pem_pair_identifies_transcription_error():
    """Если фанатский архив присутствует, подтвердить, что два PEM — один ключ с опечаткой."""
    base = (
        Path(__file__).resolve().parents[1]
        / "data/extracted/archives/this_serves_no_purpose/this serves no purpose"
    )
    good_path, bad_path = base / "public_from_n.pem", base / "public.pem"
    if not (good_path.exists() and bad_path.exists()):
        pytest.skip("fan archive not extracted in this checkout")
    good = rsa.parse_pem(good_path.read_text(encoding="utf-8"))
    bad = rsa.parse_pem(bad_path.read_text(encoding="utf-8"))
    assert good.parsed_with == "cryptography"
    assert good.n == int(N_HEX, 16) and good.e == E
    assert good.pem_sha256 == "7c51d196ffd32b4dd3501e371c626cbb217816b6607aa4b368dcebeb85ecc9aa"
    assert bad.parsed_with == "tolerant-der"
    assert bad.e == 0 and bad.n != good.n and bad.n.bit_length() == 1024
    assert bad.pem_sha256 == "b871b64f89d490aa2cd15e529c95520879f2bc239bdcf9b3581cf015d187626f"
    assert __import__("math").gcd(bad.n, good.n) == 1


def test_ecm_bounded_finds_small_factor():
    # 999983 * 1000003; seed 1000, B1=2000, B2=20000 находит 1000003 на кривой 1.
    n = 999_983 * 1_000_003
    factor = rsa.ecm(n, curves=1, b1=2_000, b2=20_000)
    assert factor in (999_983, 1_000_003)
    assert n % factor == 0


def test_ecm_bounded_returns_none_for_prime():
    assert rsa.ecm(1_000_003, curves=2, b1=100, b2=1000) is None


# --- Проверки согласованности архива и отчётов ----------------------------

ROOT = Path(__file__).resolve().parents[1]
VALID_STATUSES = {
    "CONFIRMED",
    "STRONGLY_SUPPORTED",
    "PROBABLE",
    "HYPOTHESIS",
    "UNVERIFIED",
    "DISPROVEN",
    "INCONCLUSIVE",
    "NOT_TESTED",
}


def test_report_module_has_nine_required_sections():
    from arglab.report import SECTION_TITLES

    assert len(SECTION_TITLES) == 9
    assert SECTION_TITLES == (
        "Цель и рамки (Objective and scope)",
        "Состав источников и происхождение (Source inventory and provenance)",
        "Хронология (Timeline)",
        "Подтверждённые находки (Confirmed findings)",
        "Досье RSA-1024 (RSA-1024 dossier)",
        "Медиа и стеганография (Media and steganography)",
        "Открытые вопросы и гипотезы (Open questions and hypotheses)",
        "Воспроизведение (Reproduction)",
        "Уверенность и ограничения (Confidence and limitations)",
    )


def test_final_report_uses_required_section_order():
    from arglab.report import SECTION_TITLES

    text = (ROOT / "reports" / "FINAL_REPORT.md").read_text(encoding="utf-8")
    positions = []
    for index, title in enumerate(SECTION_TITLES, start=1):
        heading = f"## {index}. {title}"
        assert heading in text, heading
        positions.append(text.index(heading))
    assert positions == sorted(positions)


def test_build_summary_is_mechanical_and_private(tmp_path):
    from arglab import report

    destination = report.build_summary(tmp_path / "summary.md")
    text = destination.read_text(encoding="utf-8")
    for index, title in enumerate(report.SECTION_TITLES, start=1):
        assert f"{index}. {title}" in text
    assert "фактор в пределах границы не найден" in text
    assert "a4dcf53f-130a-291c-9bd6-1ac002e6bdab" in text
    assert "Зарегистрировано файлов в `evidence/`: **12**" in text

    summary_path = ROOT / "data" / "processed" / "text" / "chat_summary.json"
    if summary_path.exists():
        chat_summary = json.loads(summary_path.read_text(encoding="utf-8"))
        for export in chat_summary.values():
            for author, _count in export.get("top_authors", []):
                if len(author) >= 4:
                    assert author not in text


def test_hypothesis_registry_is_valid_and_sources_exist():
    path = ROOT / "hypotheses" / "registry.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data["hypotheses"]
    assert len(items) == 39
    ids = [item["id"] for item in items]
    assert len(ids) == len(set(ids))
    corpus_present = (ROOT / "data" / "extracted").exists()
    for item in items:
        assert item["status"] in VALID_STATUSES, item["id"]
        assert item["title"].strip()
        assert item["summary"].strip()
        assert isinstance(item["evidence"], list) and item["evidence"]
        if corpus_present:
            for relative in item["evidence"]:
                assert (ROOT / relative).exists(), f"{item['id']}: {relative}"
        for source in item.get("sources", []):
            if source.startswith(("http://", "https://")):
                continue
            if corpus_present or not source.startswith("data/"):
                assert (ROOT / source).exists(), f"{item['id']}: {source}"
    counts = {}
    for item in items:
        counts[item["status"]] = counts.get(item["status"], 0) + 1
    assert counts["CONFIRMED"] == 8
    assert counts["STRONGLY_SUPPORTED"] == 5
    assert counts["DISPROVEN"] == 10


def test_evidence_registry_matches_files_on_disk():
    import hashlib

    path = ROOT / "evidence" / "registry.json"
    if not path.exists():
        pytest.skip("evidence registry not present in this checkout")
    registry = json.loads(path.read_text(encoding="utf-8"))
    files = registry["files"]
    assert registry["file_count"] == len(files) == 12
    assert registry["total_bytes"] == sum(entry["bytes"] for entry in files)
    registered = {entry["path"] for entry in files}
    disk = {
        p.relative_to(ROOT).as_posix()
        for p in (ROOT / "evidence").rglob("*")
        if p.is_file() and p.name not in {"registry.json", "REGISTRY.md"}
    }
    assert registered == disk
    for entry in files:
        raw = (ROOT / entry["path"]).read_bytes()
        assert len(raw) == entry["bytes"]
        assert hashlib.sha256(raw).hexdigest() == entry["sha256"]


def test_catalog_file_manifest_schema_and_row_count():
    import csv

    source = ROOT / "data" / "MANIFEST.csv"
    catalog = ROOT / "catalog" / "FILE_MANIFEST.csv"
    if not (source.exists() and catalog.exists()):
        pytest.skip("manifest or catalog not present in this checkout")
    source_rows = list(csv.DictReader(source.open(encoding="utf-8", newline="")))
    with catalog.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames
        catalog_rows = list(reader)
    assert fields == [
        "id",
        "filename",
        "source_archive",
        "path",
        "type",
        "size_bytes",
        "sha256",
        "description",
        "related_documents",
    ]
    assert len(source_rows) == len(catalog_rows) == 2091
    for source_row, catalog_row in zip(source_rows, catalog_rows):
        assert catalog_row["id"] == source_row["id"]
        assert catalog_row["path"] == source_row["working_path"]
        assert catalog_row["sha256"] == source_row["sha256"]
        assert catalog_row["size_bytes"] == source_row["size_bytes"]
        assert len(catalog_row["sha256"]) == 64


def test_catalog_attachments_are_aggregate_only():
    path = ROOT / "catalog" / "ATTACHMENTS.md"
    if not path.exists():
        pytest.skip("catalog not generated in this checkout")
    text = path.read_text(encoding="utf-8")
    summary_path = ROOT / "data" / "processed" / "text" / "chat_summary.json"
    if summary_path.exists():
        chat_summary = json.loads(summary_path.read_text(encoding="utf-8"))
        for export in chat_summary.values():
            for author, _count in export.get("top_authors", []):
                if len(author) >= 4:
                    assert author not in text
    assert "Имена авторов здесь не воспроизводятся." in text


def test_chat_links_has_no_tracking_parameters_or_author_names():
    import re

    path = ROOT / "references" / "chat-links.md"
    if not path.exists():
        pytest.skip("chat links not generated in this checkout")
    text = path.read_text(encoding="utf-8")
    urls = re.findall(r"https?://\S+", text)
    assert urls
    assert not any(re.search(r"[?&](si|is|pp)=", url) for url in urls)
    summary_path = ROOT / "data" / "processed" / "text" / "chat_summary.json"
    if summary_path.exists():
        chat_summary = json.loads(summary_path.read_text(encoding="utf-8"))
        for export in chat_summary.values():
            for author, _count in export.get("top_authors", []):
                if len(author) >= 4:
                    assert author not in text


def test_internal_markdown_links_resolve():
    import subprocess

    script = ROOT / "scripts" / "check_links.py"
    result = subprocess.run(
        [sys.executable, str(script)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_report_negative_or_value_helper():
    from arglab.report import _negative_or_value

    assert _negative_or_value({"factor": None}) == "фактор в пределах границы не найден"
    assert _negative_or_value({"factors": []}) == "фактор в пределах границы не найден"
    assert _negative_or_value({"result": None}) == "фактор в пределах границы не найден"
    assert _negative_or_value({"factor": 17}) == "фактор `17`"
    assert _negative_or_value({"factors": [3, 5]}) == "множители `3`, `5`"
