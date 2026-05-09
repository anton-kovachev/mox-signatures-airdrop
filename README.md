# 🪂 Merkle Airdrop Smart Contract

A gas-efficient ERC20 token airdrop system built with Vyper smart contracts, utilizing Merkle trees and EIP-712 signatures for secure and scalable token distribution.

[![Vyper](https://img.shields.io/badge/Vyper-0.4.3-blue.svg)](https://docs.vyperlang.org/)
[![Moccasin](https://img.shields.io/badge/Framework-Moccasin-orange.svg)](https://github.com/Cyfrin/moccasin)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📋 Table of Contents

- [Overview](#overview)
- [Business Case](#business-case)
- [Features](#features)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Testing](#testing)
- [Deployment](#deployment)
- [Security Considerations](#security-considerations)
- [Contributing](#contributing)
- [License](#license)

## 🎯 Overview

This project implements a Merkle tree-based airdrop system that allows efficient distribution of ERC20 tokens to multiple recipients without storing all addresses on-chain. Instead, it uses cryptographic proofs to verify eligibility, significantly reducing gas costs and improving scalability.

## 💼 Business Case

### Problem Statement

Traditional airdrops face several challenges:
1. **High Gas Costs**: Storing thousands of addresses in contract storage is expensive
2. **Scalability Issues**: Limited by blockchain storage constraints
3. **Inefficiency**: Processing large arrays of addresses increases transaction costs
4. **Security Concerns**: Need to prevent duplicate claims and unauthorized access

### Solution

Our Merkle Airdrop system solves these problems by:
- **Storing only a single root hash** (32 bytes) instead of all recipient addresses
- **Using cryptographic proofs** for verification, reducing on-chain storage by ~99%
- **Implementing EIP-712 signatures** for additional security layer
- **Preventing double claims** with efficient state tracking
- **Enabling scalability** to handle millions of recipients with minimal gas costs

### Use Cases

- Token launches and airdrops for new DeFi projects
- Reward distribution for community members
- Governance token allocation
- Retroactive airdrops for protocol users
- Marketing campaigns and user acquisition

## ✨ Features

- ✅ **Gas-Efficient**: Only stores Merkle root (32 bytes) regardless of recipient count
- ✅ **Secure**: EIP-712 signature verification prevents unauthorized claims
- ✅ **Scalable**: Can handle unlimited recipients with minimal on-chain data
- ✅ **Anti-Double-Claim**: Prevents users from claiming multiple times
- ✅ **Cryptographic Proofs**: Merkle tree verification ensures only eligible addresses can claim
- ✅ **Type-Safe**: Built with Vyper's strong type system
- ✅ **Well-Tested**: Comprehensive test suite with pytest and titanoboa
- ✅ **Event Logging**: Emits events for off-chain tracking and analytics

## 🛠 Technologies Used

### Smart Contract Development

- **[Vyper 0.4.3](https://docs.vyperlang.org/)**: Pythonic smart contract language for Ethereum
  - Type-safe and security-focused
  - Auditable and readable syntax
  - Built-in overflow protection

- **[Moccasin](https://github.com/Cyfrin/moccasin)**: Modern Vyper development framework
  - Fast compilation and deployment
  - Network management (Anvil, Sepolia, zkSync)
  - Dependency management

- **[Snekmate](https://github.com/pcaversaccio/snekmate)**: Vyper smart contract library
  - Merkle proof verification
  - EIP-712 domain separator
  - ECDSA signature utilities
  - Ownable access control

### Testing & Development Tools

- **[Titanoboa (boa)](https://github.com/vyperlang/titanoboa)**: Vyper testing framework
  - Fast Python-based EVM
  - Pytest integration
  - Contract interaction utilities

- **[pytest](https://pytest.org/)**: Python testing framework
- **[eth-utils](https://eth-utils.readthedocs.io/)**: Ethereum utility functions
- **[eth-abi](https://eth-abi.readthedocs.io/)**: ABI encoding/decoding
- **[eth-account](https://eth-account.readthedocs.io/)**: Account and signature utilities

### Blockchain Networks

- **Ethereum Sepolia Testnet**: For testing deployments
- **zkSync Sepolia**: For zkSync Era compatibility testing
- **Anvil**: Local development network

## 📁 Project Structure

```
mox-signatures/
│
├── src/                              # Smart contract source files
│   ├── merkle_airdrop.vy            # Main airdrop contract with Merkle verification
│   └── snek_token.vy                # ERC20 token contract for airdrop
│
├── script/                           # Deployment and utility scripts
│   ├── __init__.py
│   ├── deploy_merkle_airdrop.py     # Deployment script for airdrop contract
│   ├── deploy_snek_token.py         # Deployment script for token
│   └── make_merkle.py               # Generates Merkle tree and proofs
│
├── tests/                            # Test suite
│   ├── conftest.py                  # Pytest fixtures and configuration
│   └── test_merkle_airdrop.py       # Comprehensive airdrop tests
│
├── lib/                              # External dependencies
│   └── pypi/
│       └── snekmate/                # Snekmate library modules
│           ├── auth/                # Access control utilities
│           ├── utils/               # Crypto utilities (ECDSA, Merkle, EIP-712)
│           └── tokens/              # Token standards (ERC20, ERC721, ERC1155)
│
├── moccasin.toml                     # Moccasin configuration
├── pyproject.toml                    # Python project configuration
├── merkle_output.json                # Generated Merkle tree data
├── .gitignore                        # Git ignore rules
└── README.md                         # This file
```

### Key Files

#### Smart Contracts

- **`merkle_airdrop.vy`**: 
  - Implements Merkle tree verification for claim validation
  - EIP-712 signature verification for additional security
  - Prevents double claims with state tracking
  - Emits `Claimed` events for off-chain monitoring

- **`snek_token.vy`**: 
  - Standard ERC20 token implementation
  - Uses snekmate's token module
  - Ownable for access control

#### Scripts

- **`make_merkle.py`**: 
  - Generates Merkle tree from list of addresses and amounts
  - Creates proofs for each recipient
  - Outputs to `merkle_output.json`

- **`deploy_*.py`**: 
  - Deployment scripts for contracts
  - Handles network configuration
  - Sets up initial contract state

#### Tests

- **`test_merkle_airdrop.py`**: 
  - Tests successful claims
  - Verifies anti-double-claim mechanism
  - Tests signature verification
  - Tests Merkle proof validation
  - Edge case coverage

## 🔧 How It Works

### 1. Merkle Tree Generation

The airdrop organizer creates a list of eligible addresses and amounts:

```python
recipients = {
    "0x123...": 1000,  # address -> amount
    "0x456...": 2000,
    "0x789...": 1500,
}
```

The `make_merkle.py` script generates:
- Leaf nodes: `keccak256(abi.encode(keccak256(abi.encode(address, amount))))`
- Merkle tree from these leaves
- Root hash stored in contract
- Individual proofs for each recipient

### 2. Contract Deployment

```python
merkle_airdrop = MerkleAirdrop(
    merkle_root=root_hash,
    airdrop_token=token_address
)
```

### 3. User Claims Tokens

Users claim their tokens by providing:
1. Their address
2. Claim amount
3. Merkle proof (array of hashes)
4. EIP-712 signature (v, r, s)

```vyper
@external
def claim(
    account: address,
    amount: uint256,
    proof: DynArray[bytes32, 255],
    v: uint8,
    r: bytes32,
    s: bytes32
):
    # 1. Check not already claimed
    # 2. Verify signature
    # 3. Verify Merkle proof
    # 4. Transfer tokens
    # 5. Mark as claimed
```

### 4. Verification Process

The contract verifies:
- ✅ Address hasn't claimed before
- ✅ Signature is valid (EIP-712)
- ✅ Merkle proof is valid
- ✅ Transfers tokens if all checks pass

## 📦 Prerequisites

- **Python**: 3.11 or higher
- **pip**: Python package manager
- **Git**: For version control
- **Moccasin**: Vyper development framework

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/mox-signatures.git
cd mox-signatures
```

### 2. Install Moccasin

```bash
# Using pip
pip install moccasin

# Or using pipx (recommended)
pipx install moccasin
```

### 3. Install Dependencies

```bash
# Install Python dependencies
moccasin install

# This installs snekmate and other dependencies defined in moccasin.toml
```

### 4. Configure Environment

Create a `.env` file:

```bash
# Network RPC URLs (optional, defaults provided)
SEPOLIA_RPC_URL=https://ethereum-sepolia-rpc.publicnode.com
ZKSYNC_SEPOLIA_RPC_URL=https://sepolia.era.zksync.dev

# Private key for deployments (NEVER commit this!)
PRIVATE_KEY=your_private_key_here

# Etherscan API key for verification (optional)
ETHERSCAN_API_KEY=your_api_key_here
```

## 💻 Usage

### Generate Merkle Tree

1. Edit `script/make_merkle.py` to include your recipients:

```python
recipients = {
    "0xYourAddress1": 25000000000000000000,  # 25 tokens
    "0xYourAddress2": 50000000000000000000,  # 50 tokens
    # Add more recipients...
}
```

2. Generate the tree:

```bash
python script/make_merkle.py
```

This creates `merkle_output.json` with the root hash and proofs.

### Deploy Contracts

#### Deploy Token

```bash
moccasin run deploy_snek_token --network sepolia
```

#### Deploy Airdrop Contract

```bash
moccasin run deploy_merkle_airdrop --network sepolia
```

### Interact with Contracts

```python
import boa
from eth_utils import to_bytes

# Load contract
merkle_airdrop = boa.load("src/merkle_airdrop.vy", merkle_root, token_address)

# Claim tokens
merkle_airdrop.claim(
    account=user_address,
    amount=claim_amount,
    proof=merkle_proof,
    v=signature_v,
    r=to_bytes(signature_r),
    s=to_bytes(signature_s)
)
```

## 🧪 Testing

### Run All Tests

```bash
moccasin test
```

### Run Specific Test File

```bash
moccasin test tests/test_merkle_airdrop.py
```

### Run with Verbose Output

```bash
moccasin test -v
```

### Run with Coverage

```bash
moccasin test --coverage
```

### Test Coverage

Current test suite covers:
- ✅ Successful claim scenarios
- ✅ Event emission verification
- ✅ Balance changes after claims
- ✅ Double claim prevention
- ✅ Invalid signature rejection
- ✅ Invalid proof rejection
- ✅ Edge cases and error conditions

## 🚢 Deployment

### Local Development (Anvil)

```bash
# Start local node
moccasin run anvil

# Deploy to local network
moccasin run deploy_snek_token --network anvil
moccasin run deploy_merkle_airdrop --network anvil
```

### Testnet (Sepolia)

```bash
# Deploy to Sepolia
moccasin run deploy_snek_token --network sepolia
moccasin run deploy_merkle_airdrop --network sepolia
```

### zkSync Era

```bash
# Deploy to zkSync Sepolia
moccasin run deploy_snek_token --network zksync-sepolia
moccasin run deploy_merkle_airdrop --network zksync-sepolia
```

## 🔒 Security Considerations

### Implemented Security Features

1. **EIP-712 Signatures**: Prevents replay attacks and adds extra verification layer
2. **Double-Claim Prevention**: `has_claimed` mapping prevents duplicate claims
3. **Merkle Proof Verification**: Cryptographic proof of eligibility
4. **Immutable Storage**: Root hash and token address cannot be changed after deployment
5. **Type Safety**: Vyper's strong typing prevents common vulnerabilities

### Best Practices

- ⚠️ **Never commit private keys** to version control
- ⚠️ **Audit smart contracts** before mainnet deployment
- ⚠️ **Test thoroughly** on testnets before production
- ⚠️ **Use hardware wallets** for mainnet deployments
- ⚠️ **Verify contracts** on block explorers (Etherscan, etc.)
- ⚠️ **Monitor events** for suspicious activity
- ⚠️ **Keep dependencies updated** to latest secure versions

### Known Limitations

- Contract cannot be paused after deployment (consider adding pausable module)
- No admin functions to update Merkle root (intentional for immutability)
- Fixed maximum proof length (255 elements)

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Write tests for all new features
- Follow Vyper style guide
- Update documentation for API changes
- Ensure all tests pass before submitting PR

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Cyfrin](https://www.cyfrin.io/) for Moccasin framework
- [pcaversaccio](https://github.com/pcaversaccio) for snekmate library
- [Vyper](https://docs.vyperlang.org/) development team
- Ethereum community for EIP standards

## 📞 Contact & Support

- Issues: [GitHub Issues](https://github.com/yourusername/mox-signatures/issues)
- Discussions: [GitHub Discussions](https://github.com/yourusername/mox-signatures/discussions)

---

**⚠️ Disclaimer**: This code is provided as-is for educational purposes. Always conduct thorough testing and security audits before deploying to mainnet with real funds.
