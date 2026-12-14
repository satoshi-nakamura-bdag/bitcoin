# XBT2 Genesis Candidate Tool

`genesis.py` creates a reproducible Bitcoin-style genesis coinbase transaction and searches the 32-bit nonce space for a header satisfying the supplied compact proof-of-work target.

## Requirements

- Python 3.10 or newer.
- A reviewed timestamp, Unix time, compact target, reward, and output script.
- The timestamp defaults to the exact XBT2 project string:
  `Bitcoinknots-XBTC2- Second Chance`.

## Example

The following is a mechanics-only regtest-style example. It is not an XBT2 mainnet configuration:

```sh
python3 contrib/xbt2/genesis.py \
  --time 1800000000 \
  --bits 0x207fffff \
  --output-script-hex 6a \
  --max-tries 100000
```

The example uses an OP_RETURN output script and an easy target solely to demonstrate serialization and nonce search. It must not be used as a launch configuration.

## Output

The JSON result includes the serialized coinbase transaction, coinbase txid, merkle root, nonce, target, and displayed block hash. The hash is displayed in conventional reversed-byte hexadecimal form.

## Verification and launch restrictions

- Reproduce the candidate with the XBT2 node's own `CreateGenesisBlock` implementation and compare transaction serialization, merkle root, header fields, and block hash.
- Verify the compact target and proof of work with the exact consensus implementation that will validate the chain.
- Mainnet and testnet must use separately reviewed parameters and distinct genesis blocks.
- Do not select production `nTime`, `nBits`, reward, output script, or nonce from the example.
- A genesis coinbase output is not spendable through the ordinary Bitcoin UTXO set. The 1,100,000 XBT2 developer allocation therefore requires a separately implemented, deterministic, consensus-validated spendable bootstrap mechanism. Do not treat this tool as implementing that allocation.
- Do not finalize or enable XBT2 mainnet until the allocation recipient script is supplied by the owner, the bootstrap mechanism is reviewed, and node-level tests pass.

Run the unit tests with:

```sh
python3 -m unittest contrib/xbt2/test_genesis.py
```
