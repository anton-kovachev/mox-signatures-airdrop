from src import snek_token
from moccasin.boa_tools import VyperContract
from eth_utils import to_wei

INITIAL_SUPPLY = to_wei(1000, "ether")

def deploy_snek_token() -> VyperContract: 
    snek_token_contract = snek_token.deploy(INITIAL_SUPPLY)
    return snek_token_contract

def moccasin_main() -> VyperContract:
    return deploy_snek_token()
    
    