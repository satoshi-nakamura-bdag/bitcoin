# XBT2 Genesis Specification

## Status

This document records the agreed network-launch requirements. It is not a claim that the XBT2 genesis block or consensus implementation is complete.

## Network identity

- Project: BitcoinKnots XBT2
- Main network: independent chain starting at its own genesis block.
- Test network: independent XBT2 test chain with a distinct genesis block and network identity.
- Upstream codebase: Bitcoin Knots.
- Preserve Bitcoin Knots proof-of-work mining and validation behavior unless a separately reviewed XBT2 consensus decision requires a change.
- Do not import Bitcoin mainnet history, checkpoints, assumeUTXO data, chainwork assumptions, transaction statistics, DNS seeds, or fixed seeds.

## Mainnet genesis coinbase message

The coinbase timestamp message must be preserved exactly:

`Bitcoinknots-XBTC2- Second Chance`

Capitalization, hyphenation, and spacing are consensus-relevant genesis construction inputs and must not be silently altered.

## Developer allocation

- Amount: 1,100,000 XBT2.
- Purpose: developer allocation.
- Recipient address: intentionally pending until the XBT2 wallet is built and the owner supplies a public receiving address.
- No private key or recovery phrase is to be requested, stored, transmitted, or committed to the repository.

### Spendability requirement

Bitcoin's historical genesis coinbase output is not spendable through the ordinary UTXO set. Therefore, the 1,100,000 XBT2 allocation MUST NOT be implemented merely as an output of the genesis coinbase transaction.

The allocation must instead be represented by a deterministic, consensus-validated initial UTXO/state allocation (or another explicitly reviewed spendable bootstrap mechanism) so that every fully validating XBT2 node derives exactly the same initial state. The final mechanism must:

1. Create exactly 1,100,000 XBT2, and no more, for this allocation.
2. Bind the allocation to the public recipient script/address supplied before mainnet launch.
3. Be included in the chain's reproducible genesis/state commitment and validation rules.
4. Be impossible to claim twice or recreate after reindex/restart.
5. Be covered by tests for amount, script, initial state, serialization, and replay/reindex behavior.
6. Avoid embedding private key material or inventing a recipient address.

The allocation recipient is a launch-blocking parameter. Do not finalize or publish mainnet genesis constants until the recipient and the spendable bootstrap mechanism have been validated.

## Genesis construction and verification

Genesis time, nonce, compact target, transaction serialization, merkle root, and block hash must be generated and independently verified from the final source parameters. Do not guess or copy Bitcoin's genesis nonce/hash. A genesis candidate is not final until its proof of work satisfies the selected XBT2 target and the implementation's own genesis assertions agree.

Mainnet and testnet must have distinct genesis identities and distinct P2P message-start values. All network constants must be checked against every existing Bitcoin/Knots network before use.

## Launch safety gates

- Keep the XBT2 startup safety guard until complete independent chain parameters exist.
- Do not reuse Bitcoin historical checkpoints, assumeUTXO snapshots, minimum chainwork, defaultAssumeValid, transaction-rate metadata, or seed lists.
- Review historical activation heights and chain-specific Knots deployments before enabling them on a new chain; do not blindly carry Bitcoin-history heights into XBT2.
- Verify Base58/WIF/extended-key prefixes and P2P message-start bytes for collisions before assigning them.
- Add automated tests for genesis hashes, merkle roots, proof-of-work, network magic, ports, address prefixes, HRPs, and separation between mainnet and testnet.
- Do not describe XBT2 as buildable, launch-ready, or wallet-compatible until builds and tests have actually passed.
