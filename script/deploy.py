from moccasin.boa_tools import VyperContract

from src import favorites, favorites_factory, five_more, minus_one  # type: ignore[import]


def deploy_favorites() -> VyperContract:
    favorites_contract: VyperContract = favorites.deploy()
    favorites_contract.add_person("Bob", 37)
    favorites_contract.add_person("Alice", 42)
    print(f"List of people: {favorites_contract.list_of_people(0)}, {favorites_contract.list_of_people(1)}")
    return favorites_contract


def deploy_factory(favorites_contract: VyperContract):
    factory_contract: VyperContract = favorites_factory.deploy(
        favorites_contract.address
    )
    factory_contract.create_favorites_contract()

    new_favorites_address: str = factory_contract.list_of_favorite_contracts(0)
    new_favorites_contract: VyperContract = favorites.at(new_favorites_address)
    new_favorites_contract.store(77)
    print(f"Stored value is: {new_favorites_contract.retrieve()}")

    factory_contract.store_from_factory(0, 88)
    print(f"New contract stored value is: {new_favorites_contract.retrieve()}")
    print(f"Original contract stored value is: {favorites_contract.retrieve()}")


def deploy_five_more():
    five_more_contract: VyperContract = five_more.deploy()
    five_more_contract.store(90)
    five_more_contract.add_person("Tom", 99)
    print(f"The FiveMore contract retrieved value is: {five_more_contract.retrieve()}")


def deploy_minus_one():
    minus_one_contract: VyperContract = minus_one.deploy()
    minus_one_contract.store(27)
    print(f"The MinusOne contract retrieved value is: {minus_one_contract.retrieve()}")

def moccasin_main():
    favorites_contract = deploy_favorites()
    deploy_factory(favorites_contract)
    deploy_five_more()
    deploy_minus_one()