from boa.contracts.abi.abi_contract import ABIContract
from typing import Tuple
from moccasin.config import get_active_network
import boa


# ------------------------------------------------------------------
#                         STATE VARIABLES
# ------------------------------------------------------------------
STARTING_ETH_BALANCE = int(1000e18)
STARTING_WETH_BALANCE = int(1e18)
STARTING_USDC_BALANCE = int(100e6)


# ------------------------------------------------------------------
#                            FUNCTIONS
# ------------------------------------------------------------------
def _add_eth_balance():
    boa.env.set_balance(boa.env.eoa, STARTING_ETH_BALANCE)


def _add_token_balance(usdc, weth, active_network):
    print(f"Starting balance of WETH: {weth.balanceOf(boa.env.eoa)}")
    print(f"USDC balance before: {usdc.balanceOf(boa.env.eoa)}")
    weth.deposit(value=STARTING_WETH_BALANCE)
    print(f"Ending balance of WETH: {weth.balanceOf(boa.env.eoa)}")
    our_address = boa.env.eoa
    with boa.env.prank(usdc.owner()):
        usdc.updateMasterMinter(our_address)

    usdc.configureMinter(our_address, STARTING_USDC_BALANCE)
    usdc.mint(our_address, STARTING_USDC_BALANCE)
    print(f"USDC balance after: {usdc.balanceOf(boa.env.eoa)}")


# ------------------------------------------------------------------
#                           SETUP SCRIPT
# ------------------------------------------------------------------
def setup_script() -> Tuple[ABIContract, ABIContract, ABIContract, ABIContract]:
    print("Starting setup script...")
    # 1. Give ourselves some ETH
    # 2. Give ourselves some USDC and WETH

    active_network = get_active_network()

    usdc = active_network.manifest_named("usdc")
    weth = active_network.manifest_named("weth")

    if (
        active_network.is_local_or_forked_network()
        and active_network.name != "mainnet-tenderly"
    ):
        _add_eth_balance()
        _add_token_balance(usdc, weth, active_network)
    print("Setup script complete.")


# ------------------------------------------------------------------
#                          MOCCASIN MAIN
# ------------------------------------------------------------------
def moccasin_main():
    setup_script()
