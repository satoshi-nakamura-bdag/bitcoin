BitcoinKnots XBT2
=================

**An independent Bitcoin-based blockchain derived from Bitcoin Knots.**

XBT2 is a separate network project. It is not Bitcoin mainnet, and the XBT2
network must not connect to Bitcoin peers or reuse Bitcoin mainnet chain data.

## Project status

This repository currently contains the upstream Bitcoin Knots source baseline.
The XBT2 network conversion is in progress. A new genesis block, network
parameters, address formats, seed infrastructure, and consensus configuration
must be implemented and tested before any public testnet or mainnet launch.

See [the XBT2 network specification](doc/XBT2_NETWORK_SPEC.md) for the
isolation requirements and implementation sequence.

## Upstream

XBT2 is derived from [Bitcoin Knots](https://github.com/bitcoinknots/bitcoin).
Upstream copyright notices and the MIT license are preserved. See [COPYING](COPYING).

## Security notice

Do not use this experimental code to store or transfer funds. Network
parameters and genesis configuration are not yet finalized. No mainnet launch
or production readiness is claimed.

## Development and testing

This project is security-critical. Consensus and network changes require
independent review, reproducible builds, unit tests, functional tests, and
multi-node isolation tests before release.
