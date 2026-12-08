import { r as PuzzlesError } from "./errors.mjs";
//#region src/core/balance.ts
const apiKeyVariables = Object.freeze({
	bitcoincash: "BLOCKCHAIR_API_KEY",
	ethereum: "ETHERSCAN_API_KEY"
});
var BalanceError = class extends PuzzlesError {
	name = "BalanceError";
};
var InvalidAddressError = class extends BalanceError {
	name = "InvalidAddressError";
};
var UnsupportedChainError = class extends BalanceError {
	name = "UnsupportedChainError";
};
var BalanceProviderError = class extends BalanceError {
	name = "BalanceProviderError";
};
//#endregion
export { apiKeyVariables as a, UnsupportedChainError as i, BalanceProviderError as n, InvalidAddressError as r, BalanceError as t };
