#!/usr/bin/env python3
"""Reproducible Bitcoin-style XBT2 genesis header miner.

This utility generates a candidate only. It does not modify consensus code,
select launch parameters, or make a candidate safe for mainnet use.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import struct
import sys


GENESIS_TIMESTAMP = "Bitcoinknots-XBTC2- Second Chance"


def sha256d(data: bytes) -> bytes:
    return hashlib.sha256(hashlib.sha256(data).digest()).digest()


def encode_script_num(value: int) -> bytes:
    if value == 0:
        return b""
    negative = value < 0
    absolute = -value if negative else value
    result = bytearray()
    while absolute:
        result.append(absolute & 0xff)
        absolute >>= 8
    if result[-1] & 0x80:
        result.append(0x80 if negative else 0)
    elif negative:
        result[-1] |= 0x80
    return bytes(result)


def push_data(data: bytes) -> bytes:
    size = len(data)
    if size < 0x4c:
        return bytes([size]) + data
    if size <= 0xff:
        return b"\x4c" + bytes([size]) + data
    if size <= 0xffff:
        return b"\x4d" + struct.pack("<H", size) + data
    raise ValueError("genesis script push exceeds 65535 bytes")


def push_script_num(value: int) -> bytes:
    encoded = encode_script_num(value)
    if value == -1:
        return b"\x4f"
    if 1 <= value <= 16:
        return bytes([0x50 + value])
    return push_data(encoded)


def compact_target(bits: int) -> int:
    exponent = bits >> 24
    mantissa = bits & 0x007fffff
    if bits & 0x00800000:
        raise ValueError("negative compact targets are invalid")
    if mantissa == 0:
        raise ValueError("zero compact target is invalid")
    target = mantissa >> (8 * (3 - exponent)) if exponent <= 3 else mantissa << (8 * (exponent - 3))
    if target <= 0 or target >= 1 << 256:
        raise ValueError("compact target is out of range")
    return target


def serialize_coinbase(timestamp: bytes, reward: int, output_script: bytes) -> bytes:
    # Mirrors Bitcoin's historical genesis scriptSig construction:
    # CScript() << 486604799 << CScriptNum(4) << timestamp.
    script_sig = push_script_num(486604799) + push_script_num(4) + push_data(timestamp)
    if len(script_sig) > 100:
        raise ValueError("coinbase scriptSig exceeds consensus size limit")
    txin = (b"\x00" * 32 + struct.pack("<I", 0xffffffff)
            + bytes([len(script_sig)]) + script_sig + struct.pack("<I", 0xffffffff))
    txout = struct.pack("<q", reward) + encode_varint(len(output_script)) + output_script
    return (struct.pack("<i", 1) + b"\x01" + txin + b"\x01" + txout
            + struct.pack("<I", 0))


def encode_varint(value: int) -> bytes:
    if value < 0xfd:
        return bytes([value])
    if value <= 0xffff:
        return b"\xfd" + struct.pack("<H", value)
    if value <= 0xffffffff:
        return b"\xfe" + struct.pack("<I", value)
    return b"\xff" + struct.pack("<Q", value)


def mine(args: argparse.Namespace) -> dict[str, object]:
    timestamp = args.timestamp.encode("utf-8")
    output_script = bytes.fromhex(args.output_script_hex)
    if args.reward_sats < 0 or args.reward_sats > 21_000_000 * 100_000_000:
        raise ValueError("reward is outside the XBT2 21,000,000 coin cap")
    target = compact_target(args.bits)
    coinbase = serialize_coinbase(timestamp, args.reward_sats, output_script)
    merkle = sha256d(coinbase)
    prefix = (struct.pack("<i", args.version) + b"\x00" * 32 + merkle
              + struct.pack("<I", args.time) + struct.pack("<I", args.bits))
    start = args.start_nonce
    end = min(start + args.max_tries, 1 << 32)
    for nonce in range(start, end):
        header = prefix + struct.pack("<I", nonce)
        digest = sha256d(header)
        if int.from_bytes(digest, "little") <= target:
            return {
                "timestamp": args.timestamp,
                "time": args.time,
                "version": args.version,
                "bits": f"0x{args.bits:08x}",
                "nonce": nonce,
                "reward_sats": args.reward_sats,
                "coinbase_txid": sha256d(coinbase)[::-1].hex(),
                "merkle_root": merkle[::-1].hex(),
                "block_hash": digest[::-1].hex(),
                "target": f"{target:064x}",
                "coinbase_transaction": coinbase.hex(),
                "output_script": output_script.hex(),
                "warning": "Candidate only; verify with the XBT2 node implementation and reviewed consensus parameters.",
            }
    raise RuntimeError(f"No valid nonce in [{start}, {end}); increase --max-tries or adjust reviewed parameters.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timestamp", default=GENESIS_TIMESTAMP)
    parser.add_argument("--time", type=lambda x: int(x, 0), required=True, help="Unix timestamp")
    parser.add_argument("--bits", type=lambda x: int(x, 0), required=True, help="Compact PoW target")
    parser.add_argument("--version", type=int, default=1)
    parser.add_argument("--reward-sats", type=int, default=5_000_000_000)
    parser.add_argument("--output-script-hex", required=True, help="Hex-encoded genesis coinbase output script")
    parser.add_argument("--start-nonce", type=lambda x: int(x, 0), default=0)
    parser.add_argument("--max-tries", type=int, default=10_000_000)
    args = parser.parse_args()
    try:
        print(json.dumps(mine(args), indent=2))
    except (ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
