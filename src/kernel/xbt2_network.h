// Copyright (c) 2026 The BitcoinKnots XBT2 developers
// Distributed under the MIT software license.

#ifndef BITCOIN_KERNEL_XBT2_NETWORK_H
#define BITCOIN_KERNEL_XBT2_NETWORK_H

#include <cstdint>
#include <string_view>

namespace xbt2 {

// These identifiers and service ports isolate XBT2's configuration namespace.
// They do not define consensus, genesis, P2P message magic, or address-key
// prefixes. Those values must be independently specified and verified before
// either network is made selectable.
enum class Network {
    MAIN,
    TEST,
};

struct NetworkIdentity {
    std::string_view chain_name;
    std::string_view data_dir;
    std::string_view bech32_hrp;
    uint16_t p2p_port;
    uint16_t rpc_port;
};

inline constexpr NetworkIdentity MAINNET{
    .chain_name = "xbt2",
    .data_dir = "xbt2",
    .bech32_hrp = "xbt",
    .p2p_port = 28444,
    .rpc_port = 28443,
};

inline constexpr NetworkIdentity TESTNET{
    .chain_name = "xbt2-test",
    .data_dir = "xbt2-test",
    .bech32_hrp = "txbt",
    .p2p_port = 38444,
    .rpc_port = 38443,
};

static_assert(MAINNET.p2p_port != MAINNET.rpc_port);
static_assert(TESTNET.p2p_port != TESTNET.rpc_port);
static_assert(MAINNET.p2p_port != TESTNET.p2p_port);
static_assert(MAINNET.rpc_port != TESTNET.rpc_port);

} // namespace xbt2

#endif // BITCOIN_KERNEL_XBT2_NETWORK_H
