# BitcoinKnots XBT2 Network Specification

**Status:** Engineering specification — parameters below are proposals, not an implemented or launched network.

## 1. Project identity

- Project name: BitcoinKnots XBT2
- Ticker: XBT2
- Codebase: Bitcoin Knots, preserving upstream copyright notices and MIT licensing.
- Network model: independent Bitcoin-derived UTXO blockchain.
- XBT2 must not share Bitcoin mainnet chain identity, peer discovery, data directories, or genesis block.

## 1.1 Current implementation status

The development branch currently contains the following preliminary wiring:

- The command-line chain-name parser recognizes `xbt2` and `xbt2-test`.
- Base parameter selection reserves the `xbt2` and `xbt2-test` data-directory suffixes and the proposed RPC ports.
- The network identity header defines the proposed P2P/RPC ports and Bech32 HRPs.
- Chain construction deliberately fails closed for both XBT2 names until independent consensus and genesis parameters are implemented. This prevents accidental startup with inherited Bitcoin parameters.

These changes are scaffolding only. They do not create a working XBT2 node, genesis block, testnet, or mainnet. No build or test result is claimed.

## 2. Network isolation requirements

The following values are reserved as an initial proposal and must be verified against every supported platform and test environment before implementation is considered complete.

| Parameter | Proposed XBT2 value | Status |
|---|---:|---|
| Mainnet P2P port | 28444/TCP | Proposed |
| Mainnet RPC port | 28443/TCP | Proposed |
| Testnet P2P port | 38444/TCP | Proposed |
| Testnet RPC port | 38443/TCP | Proposed |
| Mainnet data directory suffix | xbt2 | Proposed |
| Bech32 HRP | xbt | Proposed |
| P2P message start | To be selected and collision-checked | Not set |
| Base58 address/WIF prefixes | To be selected and collision-checked | Not set |
| Extended key prefixes | To be selected and collision-checked | Not set |
| DNS/fixed seeds | None until operated and verified | Not set |

A network is not isolated merely because its ports or address prefixes differ.
The chain identifier, genesis hash, P2P message start, peer seeds, chain parameters,
and data directory must all be independently configured.

## 3. Genesis block — mandatory design gate

The XBT2 genesis block must be generated from an explicitly approved set of values:

- Timestamp message and publication reference.
- Genesis coinbase output script and allocation policy.
- Block version, timestamp, difficulty bits, and nonce.
- Expected merkle root and expected genesis block hash.

The implementation must assert the exact expected merkle root and genesis hash.
The genesis block must not be copied from Bitcoin mainnet, testnet, signet, or regtest.
No genesis constants are approved by this document.

## 4. Consensus and monetary policy — not yet approved

The inherited Bitcoin Knots consensus rules are the starting code, not an approved
XBT2 economic or consensus specification. Before testnet activation, the project
must explicitly decide and test:

- Maximum supply and coin precision.
- Initial block subsidy and halving interval.
- Proof-of-work algorithm and difficulty adjustment behavior.
- Coinbase maturity and transaction policy.
- Activation heights/times for inherited soft forks and any XBT2-specific changes.
- Checkpoint and assume-UTXO policy (disabled until valid XBT2 data exists).

No Bitcoin mainnet checkpoints, assume-UTXO snapshots, minimum-chain-work values,
or assume-valid hashes may be carried over as XBT2 trust anchors.

## 5. Peer discovery

- Remove Bitcoin mainnet DNS seeds and fixed seeds from XBT2 mainnet parameters.
- Do not publish placeholder or fabricated seed hostnames.
- Add XBT2 seeds only after operators confirm availability and network isolation.
- Verify that XBT2 nodes reject peers speaking a different network magic.

## 6. Address and wallet compatibility

- XBT2 address encodings must be distinct from Bitcoin mainnet encodings.
- Wallet creation, import, backup, restore, signing, and transaction construction
  must be tested against XBT2 parameters.
- Never reuse Bitcoin mainnet private-key material or imply that changing an
  address prefix changes the underlying key or protects reused keys.

## 7. Required implementation sequence

1. Establish this project specification and freeze approved network parameters.
2. Implement a dedicated XBT2 chain type and independent mainnet/testnet parameters.
3. Generate and assert the XBT2 genesis block and its merkle root.
4. Replace inherited mainnet seeds, checkpoints, assume-UTXO data, chain work,
   and chain transaction statistics with XBT2-safe values.
5. Set distinct network magic, ports, data directory, address prefixes, and HRP.
6. Update client branding, version metadata, configuration examples, and RPC help.
7. Add unit tests for chain parameters, genesis identity, address encoding, and
   network selection.
8. Build and run unit, functional, and multi-node network-isolation tests.
9. Launch a public testnet only after reproducible builds and independent review.
10. Freeze mainnet parameters only after testnet operation and security review.

## 8. Release gates

A release must not be described as an XBT2 testnet until two or more independently
started nodes can connect only to XBT2 peers, mine and validate the same XBT2
genesis-descended chain, exchange transactions, and survive restart/reindex tests.

A mainnet release additionally requires a published consensus specification,
reviewed genesis allocation, reproducible release artifacts, wallet recovery tests,
and a documented upgrade policy.
