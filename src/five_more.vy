# pragma version ^0.4.1
# @license MIT
import favorites

initializes: favorites 
exports: (
    favorites.retrieve,
    favorites.add_person
)

@deploy
def __init__():
    favorites.__init__()    

@external
def store(favorite_number: uint256):
    favorites.my_favorite_number = favorite_number + 5

@external
@view 
def people_list() -> favorites.Person[5]:
    return favorites.list_of_people