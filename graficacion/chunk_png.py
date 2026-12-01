"""Codifica un bloque PNG con su longitud y CRC."""
import struct
import zlib


def chunk_png(tipo, datos):
    c = struct.pack(">I", len(datos)) + tipo + datos
    return c + struct.pack(">I", zlib.crc32(tipo + datos) & 0xFFFFFFFF)
