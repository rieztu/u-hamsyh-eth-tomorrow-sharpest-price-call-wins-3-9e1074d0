"""Call ETH besok, 7 Des 2026: $1.310.

Konteks saat entry dibuat (6 Des pagi WIB): ETH ~$1.350, turun ~5% dalam
24 jam dan ~19% seminggu, menahan pivot $1.312 setelah sempat menyentuh
$1.243. Arus ETF keluar ~$70jt dan likuidasi ~$600jt menjelang keputusan
The Fed — pembeli belum berani masuk, pantulan kehabisan bensin.
Support terdekat di $1.284, lalu low $1.243; call $1.310 duduk di antara
keduanya, jadi tesisnya butuh penjual lanjut menekan, bukan sekadar drift.
Invalidasi: tutup di atas $1.420 berarti penjual kehabisan tenaga."""

import os
from pathlib import Path

CALL_LINES = [
    "Call: ETH $1.310 besok (turun ~3% dari $1.350).",
    "Tesis: pantulan dari low $1.243 kehabisan bensin; ETF keluar $70jt dan likuidasi $600jt jelang The Fed, pembeli belum berani masuk.",
    "Salah kalau ETH tutup di atas $1.420 — reclaim high 24 jam berarti penjual kehabisan tenaga.",
]


def assemble_call() -> str:
    """Tiga baris pendek: call, tesis, invalidasi; total 1-280 karakter."""
    text = "\n".join(CALL_LINES)
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry harus 1-280 karakter, ini {len(text)}")
    return text


def main() -> None:
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    entry = assemble_call()
    (out / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
