# XBT2 Chain Parameters Implementation Audit

## Audit status

This audit is based on the current Bitcoin Knots source at the XBT2 development branch base. It records source-level dependencies that must be handled before enabling XBT2 startup. It does not claim that XBT2 chain parameters, genesis, or a build are complete.

## Confirmed integration points

- `ChainType::XBT2` and `ChainType::XBT2_TEST` are recognized by the chain-type parser.
- Base parameter selection assigns separate data directories and RPC ports:
  - Mainnet: `xbt2`, RPC `28443`.
  - Testnet: `xbt2-test`, RPC `38443`.
- The documented P2P ports are mainnet `28444` and testnet `38444`.
- The address HRPs currently reserved by the project are `xbt` and `txbt`.
- `CreateChainParams()` deliberately throws for both XBT2 chain types. This guard must remain until complete parameters and tests exist.

## Required CChainParams implementation

A new XBT2 mainnet and testnet parameter implementation must initialize every relevant inherited field, not merely set the genesis block and ports. In particular:

1. `Consensus::Params`: subsidy halving interval, buried deployment heights and hashes, version-bits deployment schedules, proof-of-work limit, target spacing and timespan, retarget policy, minimum chainwork, and assume-valid marker.
2. P2P identity: unique four-byte message-start values for each network, checked against all networks supported by this source tree.
3. Genesis: independently generated block, coinbase transaction, merkle root, compact target, timestamp, nonce, and asserted block hash. Mainnet and testnet must have distinct genesis identities.
4. Network discovery: empty DNS/fixed-seed lists until XBT2-operated seed infrastructure exists. Do not inherit Bitcoin seed hosts or fixed-seed data.
5. Historical validation metadata: empty XBT2 checkpoints and assumeUTXO entries until independently generated XBT2 chain data exists. Minimum chainwork and defaultAssumeValid must not contain Bitcoin values.
6. Wallet encodings: unique Base58 address, script, WIF, extended public-key, and extended private-key prefixes. The current HRPs `xbt` and `txbt` must be retained.
7. Chain metadata: initialize pruning and assumed storage sizes conservatively; transaction-rate metadata must describe no fabricated XBT2 history.

## Knots-specific consensus review

The upstream Knots parameter constructor contains consensus behavior beyond stock Bitcoin Core, including BLAKE2b activation, RDTS expiry, and long coinbase maturity rules. These fields cannot be copied with Bitcoin's historical activation heights, headline, expiry, or chainstate revalidation ranges.

Before XBT2 parameters are enabled, each Knots-specific feature must be assigned one of the following explicit policies:

- enabled from genesis with a precisely defined XBT2 rule;
- scheduled at an XBT2-specific height/time with reviewed activation semantics; or
- disabled for XBT2 where the implementation safely supports that choice.

The policy must be applied consistently to both XBT2 networks and covered by consensus tests. Default-initialized scalar consensus fields must not be assumed safe; every field consumed by validation must have an intentional value.

## Genesis and developer allocation dependency

The mainnet coinbase timestamp text remains exactly:

`Bitcoinknots-XBTC2- Second Chance`

The 1,100,000 XBT2 developer allocation is a launch-blocking dependency. The genesis coinbase output alone is not a spendable allocation in Bitcoin's chainstate model. The implementation must use a deterministic, consensus-validated spendable bootstrap state/output mechanism bound to the public recipient script supplied by the owner before launch. It must survive reindex and restart without creating duplicate value. Do not invent an address, include private key material, or publish final mainnet genesis constants before this mechanism and recipient are fixed.

## Network magic and address-prefix selection

No new magic bytes or Base58 prefixes are assigned by this audit. They must be selected only after checking all existing mainnet, testnet, testnet4, signet, regtest, and any project-specific networks in the repository. Mainnet and testnet must not share an identity.

## Test requirements before removing the startup guard

- Construct both XBT2 parameter objects and assert their chain types.
- Assert different mainnet/testnet genesis hashes and merkle roots.
- Independently verify each genesis proof of work against its configured `powLimit`.
- Assert distinct and collision-free message-start values.
- Assert P2P/RPC ports, data-directory names, HRPs, and every Base58 prefix.
- Assert no Bitcoin historical checkpoints, assumeUTXO entries, minimum chainwork, defaultAssumeValid, DNS seeds, or fixed seeds are inherited.
- Assert the exact mainnet coinbase timestamp text.
- Test the 1,100,000 XBT2 bootstrap allocation for amount, recipient script, initial UTXO/state commitment, serialization, replay, reindex, and restart behavior.
- Test the XBT2-specific Knots deployment policy at activation boundaries.

The startup guard in `src/chainparams.cpp` must not be removed until the implementation and these tests are complete and passing in CI.
