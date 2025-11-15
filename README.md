# Mox Five

## Key Points
- This project uses Vyper smart contracts to demonstrate storing and retrieving a favorite number.
- It showcases how to extend functionality by importing another contract and modifying its behavior.
- The `five_more` contract adds five to the favorite number before storing it.
- Additionally, the `five_more` contract allows adding a person's name and their favorite number to a list.
- The `minus_one` contract subtracts one from the favorite number before storing it.

## Quickstart

1. The purpose of this project is to demonstrate a simple smart contract written in Vyper that stores and retrieves a favorite number, with an additional feature to add five to the stored number.
2. This project demostrates how to utilize interfaces, imports, exports, and initializers in Vyper smart contracts using Moccasin.
3. Simple overview of the project structure:
   - `src/favorites.vy`: This contract allows storing and retrieving a favorite number, as well as adding a person's name and their favorite number to a list.
   - `src/five_more.vy`: This contract imports the `favorites` contract and extends its functionality by adding five to the stored favorite number before storing it.
   - `script/deploy.py`: This script deploys the `five_more` contract and demonstrates its functionality.

## Tips
- Make sure to run `mox run deploy` to deploy the contracts.
- Run `mox test` to run the tests.