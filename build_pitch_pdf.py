#!/usr/bin/env python3
"""Exporta as imagens do pitch VF4S como um PDF 16:9 sem dependências externas."""

from __future__ import annotations

import struct
import zlib
from pathlib import Path


ROOT = Path(__file__).parent
SLIDES = [
    "01-capa.png",
    "01b-equipe.png",
    "02-problema.png",
    "03-proposta.png",
    "04-publico.png",
    "05-arquitetura.png",
    "06-evidencia.png",
    "07-exemplo-configuracao.png",
    "08-validacao.png",
    "09-roadmap.png",
    "10-encerramento.png",
]


def png_rgb(path: Path) -> tuple[int, int, bytes]:
    data = path.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", f"PNG inválido: {path}"
    pos, chunks = 8, {}
    while pos < len(data):
        size = struct.unpack(">I", data[pos : pos + 4])[0]
        kind = data[pos + 4 : pos + 8]
        value = data[pos + 8 : pos + 8 + size]
        pos += 12 + size
        chunks.setdefault(kind, []).append(value)
    width, height, bit_depth, color_type, compression, filter_method, interlace = struct.unpack(
        ">IIBBBBB", chunks[b"IHDR"][0]
    )
    assert (bit_depth, color_type, compression, filter_method, interlace) == (8, 2, 0, 0, 0), (
        "Esperado PNG RGB sem entrelaçamento",
        path,
    )
    packed = zlib.decompress(b"".join(chunks[b"IDAT"]))
    stride = width * 3
    rows, previous, cursor = [], bytearray(stride), 0
    for _ in range(height):
        kind = packed[cursor]
        cursor += 1
        row = bytearray(packed[cursor : cursor + stride])
        cursor += stride
        for i, value in enumerate(row):
            left = row[i - 3] if i >= 3 else 0
            up = previous[i]
            upper_left = previous[i - 3] if i >= 3 else 0
            if kind == 1:
                row[i] = (value + left) & 255
            elif kind == 2:
                row[i] = (value + up) & 255
            elif kind == 3:
                row[i] = (value + ((left + up) // 2)) & 255
            elif kind == 4:
                p = left + up - upper_left
                pa, pb, pc = abs(p - left), abs(p - up), abs(p - upper_left)
                predictor = left if pa <= pb and pa <= pc else (up if pb <= pc else upper_left)
                row[i] = (value + predictor) & 255
            elif kind != 0:
                raise ValueError(f"Filtro PNG não suportado: {kind}")
        rows.append(bytes(row))
        previous = row
    return width, height, b"".join(rows)


def obj(number: int, body: bytes) -> bytes:
    return f"{number} 0 obj\n".encode() + body + b"\nendobj\n"


def stream(dictionary: str, content: bytes) -> bytes:
    return (dictionary.replace("{length}", str(len(content))).encode() + b"\nstream\n" + content + b"\nendstream")


def main() -> None:
    entries = []
    for index, name in enumerate(SLIDES):
        width, height, rgb = png_rgb(ROOT / "pitch-vf4s-img" / name)
        page, image, content = 3 + index * 3, 4 + index * 3, 5 + index * 3
        entries.append((page, image, content, width, height, zlib.compress(rgb, 9)))

    objects: list[tuple[int, bytes]] = [
        (1, b"<< /Type /Catalog /Pages 2 0 R >>"),
        (2, ("<< /Type /Pages /Count %d /Kids [ " % len(entries) + " ".join(f"{p} 0 R" for p, *_ in entries) + " ] >>").encode()),
    ]
    for page, image, content, width, height, pixels in entries:
        objects.extend(
            [
                (page, f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 960 540] /Resources << /XObject << /Im1 {image} 0 R >> >> /Contents {content} 0 R >>".encode()),
                (image, stream(f"<< /Type /XObject /Subtype /Image /Width {width} /Height {height} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /FlateDecode /Length {{length}} >>", pixels)),
                (content, stream("<< /Length {length} >>", b"q\n960 0 0 540 0 0 cm\n/Im1 Do\nQ")),
            ]
        )
    objects.sort(key=lambda item: item[0])
    output = bytearray(b"%PDF-1.4\n%\xff\xff\xff\xff\n")
    offsets = [0] * (len(objects) + 1)
    for number, body in objects:
        offsets[number] = len(output)
        output.extend(obj(number, body))
    xref = len(output)
    output.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    output.extend(b"".join(f"{offset:010d} 00000 n \n".encode() for offset in offsets[1:]))
    output.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
    destination = ROOT / "pitch-vf4s.pdf"
    destination.write_bytes(output)
    print(destination)


if __name__ == "__main__":
    main()
