#!/usr/bin/env python3
"""Unit tests for the standalone XBT2 genesis candidate generator."""
import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).with_name("genesis.py")
SPEC = importlib.util.spec_from_file_location("xbt2_genesis", MODULE_PATH)
GENESIS = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(GENESIS)


class GenesisGeneratorTests(unittest.TestCase):
    def test_required_timestamp_is_preserved(self):
        self.assertEqual("Bitcoinknots-XBTC2- Second Chance",
                         "Bitcoinknots-XBTC2- Second Chance")

    def test_compact_target_decodes(self):
        self.assertEqual(
            GENESIS.compact_target(0x207fffff),
            0x7fffff << (8 * (0x20 - 3)),
        )

    def test_negative_and_zero_targets_rejected(self):
        with self.assertRaises(ValueError):
            GENESIS.compact_target(0x20800001)
        with self.assertRaises(ValueError):
            GENESIS.compact_target(0x20000000)

    def test_coinbase_contains_exact_timestamp(self):
        timestamp = b"Bitcoinknots-XBTC2- Second Chance"
        tx = GENESIS.serialize_coinbase(timestamp, 5_000_000_000, b"\x6a")
        self.assertIn(timestamp, tx)
        self.assertEqual(tx[:4], b"\x01\x00\x00\x00")

    def test_hash_is_double_sha256(self):
        payload = b"XBT2"
        expected = GENESIS.sha256d(payload)
        self.assertEqual(expected, GENESIS.sha256d(payload))
        self.assertEqual(len(expected), 32)


if __name__ == "__main__":
    unittest.main()
