import boa
from eth_account._utils.signing import sign_message_hash
from eth_keys.datatypes import PrivateKey
from eth_utils import to_bytes
from conftest import AMOUNT_TO_CLAIM, PROOF

def test_merkle_airdrop(merkle_airdrop, token):
    assert merkle_airdrop.AIRDROP_TOKEN() == token.address
    
def test_claim_airdrop_emits_claimed_event(merkle_airdrop, token, user):
    _claim_airdrop(merkle_airdrop, token, user) 
    logs = merkle_airdrop.get_logs()
    
    assert type(logs[0]).__name__ == "Claimed"
    assert logs[0].account == user.address
    assert logs[0].amount == AMOUNT_TO_CLAIM
    
def test_claim_airdrop_claimant_token_balance_increase(merkle_airdrop, token, user):
    balance_before = token.balanceOf(user.address)

    _claim_airdrop(merkle_airdrop, token, user) 

    balance_after = token.balanceOf(user.address)
    
    assert balance_before + AMOUNT_TO_CLAIM == balance_after
    
def test_claim_airdrop_twice_reverts(merkle_airdrop_claimed, token, user):
    with boa.reverts("MerkleAirdrop_AirdropAlreadyClaimed"):
        _claim_airdrop(merkle_airdrop_claimed, token, user) 
    
def test_claim_airdrop_invalid_signature_reverts(merkle_airdrop, token, user, malicious_user):
    account = user.address
    
    digest = merkle_airdrop.get_message_hash(account, AMOUNT_TO_CLAIM) 
    v, r, s, _ = sign_message_hash(PrivateKey(malicious_user.key), digest)
    
    with boa.reverts("MerkleAirdrop_InvalidSignature"):
        merkle_airdrop.claim(account, AMOUNT_TO_CLAIM, PROOF, v, to_bytes(r), to_bytes(s))

def test_claim_airdrop_invalid_proof_reverts(merkle_airdrop, token, user):
    account = user.address
    
    digest = merkle_airdrop.get_message_hash(account, AMOUNT_TO_CLAIM) 
    v, r, s, _ = sign_message_hash(PrivateKey(user.key), digest)
    proof = [
        bytes.fromhex("8ebcc963f0588d1ded1ebd0d349946755f27e95d1917f9427a207d8935e04d4b"),
        bytes.fromhex("a27a5391e4f38546f311f987ca751ad79d8ee005527b38d7a35b5397bc9c05b6")
        ]
    
    with boa.reverts("MerkleAirdrop_InvalidProof"):
        merkle_airdrop.claim(account, AMOUNT_TO_CLAIM, proof, v, to_bytes(r), to_bytes(s))
    
def _claim_airdrop(merkle_airdrop, token, user):
    account = user.address
    
    digest = merkle_airdrop.get_message_hash(account, AMOUNT_TO_CLAIM) 
    v, r, s, _ = sign_message_hash(PrivateKey(user.key), digest)
    
    merkle_airdrop.claim(account, AMOUNT_TO_CLAIM, PROOF, v, to_bytes(r), to_bytes(s))