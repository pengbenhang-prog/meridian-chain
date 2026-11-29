# -*- coding: utf-8 -*-
"""
MERIDIAN 地址体系

地址只由三把公钥一起决定：

    body = SHA-256("MRD" || pk_ecdsa || pk_pq || root_hash)[:24]
    addr = "MRD" + Base32(body || checksum)[:40]

checksum = SHA-256("MRDCHK" || body)[:1]

换任何一把锁的算法，只要公钥层还是这三段拼接，地址就不变。
地址长度固定 43 字符，大写 Base32，无歧义字符。
"""
import hashlib, base64, binascii, re

PREFIX = "MRD"
ADDR_LEN = len(PREFIX) + 40
B32 = base64.b32encode


def _body(pk_ecdsa: bytes, pk_pq: bytes, root_hash: bytes) -> bytes:
    h = hashlib.sha256(b"MRD" + pk_ecdsa + pk_pq + root_hash).digest()
    return h[:24]


def address_of(pk_ecdsa: bytes, pk_pq: bytes, root_hash: bytes) -> str:
    body = _body(pk_ecdsa, pk_pq, root_hash)
    cs = hashlib.sha256(b"MRDCHK" + body).digest()[:1]
    b32 = B32(body + cs).decode("ascii").rstrip("=")
    return PREFIX + b32[:40]


_ADDR_RE = re.compile(r"^MRD[A-Z2-7]{40}$")


def is_address(a: str) -> bool:
    if not isinstance(a, str) or not _ADDR_RE.match(a):
        return False
    try:
        raw = base64.b32decode(a[len(PREFIX):] + "=" * ((8 - len(a[len(PREFIX):]) % 8) % 8))
    except Exception:
        return False
    if len(raw) != 25:
        return False
    body, cs = raw[:24], raw[24:]
    return hashlib.sha256(b"MRDCHK" + body).digest()[:1] == cs


def short(a: str) -> str:
    return a[:11] + "…" + a[-6:] if len(a) > 20 else a


if __name__ == "__main__":
    import os
    body = os.urandom(24)
    # 手工构造一个地址做格式往返测试
    cs = hashlib.sha256(b"MRDCHK" + body).digest()[:1]
    a = PREFIX + B32(body + cs).decode("ascii").rstrip("=")[:40]
    print("sample", a, len(a), "valid?", is_address(a))
    bad = a[:-1] + ("A" if a[-1] != "A" else "B")
    print("bad     ", bad, "valid?", is_address(bad))
    print("short   ", short(a))
