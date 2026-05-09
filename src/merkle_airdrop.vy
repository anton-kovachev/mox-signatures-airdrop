# pragma version 0.4.3

"""
@title Merkle Airdrop
@license MIT
"""
from lib.pypi.snekmate.utils import merkle_proof_verification
from lib.pypi.snekmate.utils import eip712_domain_separator as eip712
from lib.pypi.snekmate.utils import ecdsa
from ethereum.ercs import IERC20

struct AirdropClaim:
    account: address
    amount: uint256

initializes: eip712
PROOF_MAX_LENGTH: constant(uint8) = max_value(uint8)

MERKLE_ROOT: public(immutable(bytes32))
AIRDROP_TOKEN: public(immutable(address))
MESSAGE_TYPE_HASH: constant(bytes32) = keccak256("AirdropClaim(address account,uint256 amount)")
EIP712_NAME: constant(String[50]) = "MerkleAirdrop"
EIP712_VERSION: constant(String[20]) = "1"

has_claimd: public(HashMap[address, bool])

event Claimed:
    account: indexed(address)
    amount: indexed(uint256)

@deploy
def __init__(merkle_root: bytes32, airdrop_token: address):
    eip712.__init__(EIP712_NAME, EIP712_VERSION)
    MERKLE_ROOT = merkle_root
    AIRDROP_TOKEN = airdrop_token
    


@external
def claim(account: address, amount: uint256, proof: DynArray[bytes32, PROOF_MAX_LENGTH], v: uint8, r: bytes32, s: bytes32):
    """
    @notice Allow users to claim the airdropped tokens.
    """
    assert not self.has_claimd[account], "MerkleAirdrop_AirdropAlreadyClaimed"

    # signature verification
    message_hash: bytes32 = self._get_message_hash(account, amount)
    assert self._is_valid_signature(account, message_hash, v, r, s), "MerkleAirdrop_InvalidSignature"

    leaf: bytes32 = keccak256(abi_encode(keccak256(abi_encode(account, amount))))
    assert merkle_proof_verification._verify(proof, MERKLE_ROOT, leaf), "MerkleAirdrop_InvalidProof"

    self.has_claimd[account] = True
    log Claimed(account = account, amount = amount)

    success: bool = extcall IERC20(AIRDROP_TOKEN).transfer(account, amount)
    assert success, "MerkleAirdrop_TransferFailed"

@external
def get_message_hash(account: address, amount: uint256) -> bytes32:
    return self._get_message_hash(account, amount)

@internal
def _get_message_hash(account: address, amount: uint256) -> bytes32:
    return eip712._hash_typed_data_v4(keccak256(abi_encode(MESSAGE_TYPE_HASH, AirdropClaim(account=account, amount=amount))))

@internal
def _is_valid_signature(account: address, digest_hash: bytes32, v: uint8, r: bytes32, s: bytes32) -> bool:
    v_u: uint256 = convert(v, uint256)
    r_u: uint256 = convert(r, uint256)
    s_u: uint256 = convert(s, uint256)

    signer: address = ecdsa._recover_vrs(digest_hash, v_u, r_u, s_u)
    return signer == account
    
