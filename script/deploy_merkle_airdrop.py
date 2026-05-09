import boa
from src import merkle_airdrop 
from moccasin.boa_tools import VyperContract
from moccasin.config import get_active_network
from script.make_merkle import generate_merkle_tree

def deploy_merkle_airdrop() -> VyperContract:
    active_network = get_active_network()
    snek_token_contract = active_network.manifest_named("snek_token")
    _, root = generate_merkle_tree()
    print(f"Deploying contract Merkle Airdrop with snek_token at address {snek_token_contract.address} and root {root}")
    merkle_airdrop_contract: VyperContract = merkle_airdrop.deploy(root, snek_token_contract.address)
    print("Contract Merkle Airdrop deployed at: ", merkle_airdrop_contract.address)
    
    owner_balance = snek_token_contract.balanceOf(snek_token_contract.owner()) 
    with boa.env.prank(snek_token_contract.owner()):
       snek_token_contract.transfer(merkle_airdrop_contract.address, owner_balance)
        
    return merkle_airdrop_contract 

def moccasin_main() -> VyperContract:
    return deploy_merkle_airdrop()
