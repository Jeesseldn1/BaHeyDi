import { g as defined } from "./parts.mjs";
import { t as Chain } from "./chains.mjs";
import { t as Balance } from "./types.mjs";
import { i as UnsupportedChainError$1, n as BalanceProviderError, r as InvalidAddressError$1, t as BalanceError } from "./balance.mjs";
import { InvalidAddressError } from "@agntn/chains";
import { HTTPError, RateLimitError, TransportError } from "@agntn/explorers";
import { Arweave as Arweave$1 } from "@agntn/explorers/providers/arweave";
import { Blockchair } from "@agntn/explorers/providers/blockchair";
import { Blockscout } from "@agntn/explorers/providers/blockscout";
import { Blockstream } from "@agntn/explorers/providers/blockstream";
import { Dcrdata } from "@agntn/explorers/providers/dcrdata";
import { Etherscan } from "@agntn/explorers/providers/etherscan";
import { Mempool } from "@agntn/explorers/providers/mempool";
//#region src/core/providers.ts
function ethereumBalance(address, config) {
	const { apiKey, ...keyless } = config;
	return apiKey === void 0 || apiKey.length === 0 ? new Blockscout({
		...keyless,
		defaultChain: "ethereum"
	}).getBalance(address, "ethereum") : new Etherscan({
		...config,
		defaultChain: "ethereum"
	}).getBalance(address, "ethereum");
}
const lookups = {
	arweave: (address, config) => new Arweave$1(config).getBalance(address, "arweave"),
	bitcoin: (address, config) => new Mempool(config).getBalance(address, "bitcoin"),
	bitcoincash: (address, config) => new Blockchair(config).getBalance(address, "bitcoincash"),
	decred: (address, config) => new Dcrdata(config).getBalance(address, "decred"),
	ethereum: ethereumBalance,
	litecoin: (address, config) => new Mempool(config).getBalance(address, "litecoin")
};
const fallbacks = { bitcoin: (address, config) => new Blockstream(config).getBalance(address, "bitcoin") };
function isTransient(error) {
	return error instanceof RateLimitError || error instanceof TransportError || error instanceof HTTPError && error.statusCode >= 500;
}
function baseUnits(value, label) {
	if (!/^-?\d+$/.test(value)) throw new BalanceProviderError(`Invalid ${label} base unit value`);
	return BigInt(value);
}
function toBalance(chain, snapshot) {
	const confirmed = baseUnits(snapshot.balance, "balance");
	if (confirmed < 0n) throw new BalanceProviderError("Balance provider returned a negative confirmed balance");
	const unconfirmed = snapshot.unconfirmed === void 0 ? 0n : baseUnits(snapshot.unconfirmed, "unconfirmed");
	return new Balance(chain, confirmed, unconfirmed);
}
function redact(message, apiKey) {
	return apiKey === void 0 || apiKey.length === 0 ? message : message.replaceAll(apiKey, "REDACTED");
}
function translate(error, address, apiKey, first) {
	if (error instanceof BalanceError) return error;
	if (error instanceof InvalidAddressError || error instanceof HTTPError && [400, 422].includes(error.statusCode)) return new InvalidAddressError$1(`Invalid address: ${address}`);
	const message = (first === void 0 ? [error] : [first, error]).map((failure) => failure instanceof Error ? failure.message : String(failure)).join("; then ");
	return new BalanceProviderError(`Balance lookup failed: ${redact(message, apiKey)}`);
}
async function fallBack(chain, address, config, error) {
	const fallback = fallbacks[chain];
	if (fallback === void 0 || config.baseUrl !== void 0 || !isTransient(error)) throw translate(error, address, config.apiKey);
	try {
		return toBalance(chain, await fallback(address, config));
	} catch (second) {
		throw translate(second, address, config.apiKey, error);
	}
}
async function lookupBalance(puzzle, options) {
	const chain = puzzle.chain();
	if (chain === Chain.Monero) throw new UnsupportedChainError$1(`Unsupported balance chain: ${chain}`);
	const address = puzzle.address().value;
	const config = defined({
		apiKey: options.apiKey,
		baseUrl: options.baseUrl,
		timeout: options.timeout
	});
	try {
		return toBalance(chain, await lookups[chain](address, config));
	} catch (error) {
		return fallBack(chain, address, config, error);
	}
}
//#endregion
export { lookupBalance };
