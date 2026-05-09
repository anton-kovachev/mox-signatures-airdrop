import boa
import pytest
from script.deploy_merkle_airdrop import deploy_merkle_airdrop
from script.deploy_snek_token import deploy_snek_token
from src import snek_token 
from eth_account import Account
from eth_keys.datatypes import PrivateKey
from eth_utils import to_bytes
from eth_account._utils.signing import sign_message_hash

PRIVATE_KEY = "0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80"
MALICIOUS_PRIVATE_KEY = "0x2a871d0798f97d79848a013d4936a73bf4cc922c825d33c1cf7073dff6d409c6"
ADDRESS = "0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266"
AMOUNT_TO_CLAIM = 25000000000000000000
PROOF =  [
        bytes.fromhex("8ebcc963f0588d1ded1ebd0d349946755f27e95d1917f9427a207d8935e04d4b"),
        bytes.fromhex("e5ebd1e1b5a5478a944ecab36a9a954ac3b6b8216875f6524caa7a1d87096576")
    ]

@pytest.fixture(scope="function")
def merkle_airdrop():
    return deploy_merkle_airdrop()

@pytest.fixture(scope="function")
def token(merkle_airdrop):
    return snek_token.at(merkle_airdrop.AIRDROP_TOKEN())

@pytest.fixture(scope="function")
def user():
    account = Account.from_key(PRIVATE_KEY)
    with boa.env.prank(account.address):
        yield account


@pytest.fixture(scope="function")
def malicious_user():
    account = Account.from_key(MALICIOUS_PRIVATE_KEY)
    with boa.env.prank(account.address):
        yield account
        
@pytest.fixture(scope="function")
def merkle_airdrop_claimed(merkle_airdrop, token, user):
    account = user.address
    
    digest = merkle_airdrop.get_message_hash(account, AMOUNT_TO_CLAIM) 
    v, r, s, _ = sign_message_hash(PrivateKey(user.key), digest)
    
    merkle_airdrop.claim(account, AMOUNT_TO_CLAIM, PROOF, v, to_bytes(r), to_bytes(s))
    return merkle_airdrop