import { Arweave, Bitcoin, BitcoinCash, Decred, Ethereum, InvalidAddressError, InvalidTxidError, Litecoin, Monero, UnknownChainError, UnsupportedChainError, getChain } from "@agntn/chains";
//#region src/core/chains.ts
const Chain = {
	Arweave: "arweave",
	Bitcoin: "bitcoin",
	BitcoinCash: "bitcoincash",
	Decred: "decred",
	Ethereum: "ethereum",
	Litecoin: "litecoin",
	Monero: "monero"
};
const chains = Object.freeze(Object.values(Chain));
const metadata = Object.freeze({
	arweave: new Arweave(),
	bitcoin: new Bitcoin(),
	bitcoincash: new BitcoinCash(),
	decred: new Decred(),
	ethereum: new Ethereum(),
	litecoin: new Litecoin(),
	monero: new Monero()
});
function isSupported(key) {
	return Object.hasOwn(metadata, key);
}
function chainSymbol(chain) {
	return metadata[chain].symbol;
}
function chainDecimals(chain) {
	return metadata[chain].decimals;
}
function chainName(chain) {
	return metadata[chain].name;
}
function parseChain(value) {
	try {
		const key = getChain(value).key;
		return isSupported(key) ? key : void 0;
	} catch (error) {
		if (error instanceof UnsupportedChainError || error instanceof UnknownChainError) return;
		throw error;
	}
}
function transactionExplorerUrl(chain, txid) {
	return `${metadata[chain].explorer}/tx/${encodeURIComponent(txid)}`;
}
function addressExplorerUrl(chain, address) {
	const encoded = encodeURIComponent(address);
	const base = metadata[chain].explorer;
	return chain === Chain.Monero ? `${base}/search?value=${encoded}` : `${base}/address/${encoded}`;
}
function isValidAddress(chain, address) {
	try {
		metadata[chain].assertAddress(address);
		return true;
	} catch (error) {
		if (error instanceof InvalidAddressError) return false;
		throw error;
	}
}
function isValidTransactionId(chain, txid) {
	try {
		metadata[chain].assertTxid(txid);
		return true;
	} catch (error) {
		if (error instanceof InvalidTxidError) return false;
		throw error;
	}
}
const bech32Prefixes = Object.freeze({
	bitcoin: ["bc1"],
	litecoin: ["ltc1"]
});
function caseFolds(chain, address) {
	if (chain === Chain.Ethereum || chain === Chain.BitcoinCash) return true;
	const prefixes = bech32Prefixes[chain];
	const lowered = address.toLowerCase();
	return prefixes !== void 0 && prefixes.some((prefix) => lowered.startsWith(prefix));
}
function sameAddress(chain, left, right) {
	return left === right || caseFolds(chain, left) && caseFolds(chain, right) && left.toLowerCase() === right.toLowerCase();
}
//#endregion
export { chainSymbol as a, isValidTransactionId as c, transactionExplorerUrl as d, chainName as i, parseChain as l, addressExplorerUrl as n, chains as o, chainDecimals as r, isValidAddress as s, Chain as t, sameAddress as u };
