import { a as PubkeyFormat, t as AddressKind } from "./parts.mjs";
import { t as Chain } from "./chains.mjs";
import { decodeWIF, encodeWIF } from "@agntn/keys";
import { Bitcoin } from "@agntn/keys/blockchains/bitcoin";
import { BitcoinCash } from "@agntn/keys/blockchains/bitcoincash";
import { Decred } from "@agntn/keys/blockchains/decred";
import { Ethereum } from "@agntn/keys/blockchains/ethereum";
import { Litecoin } from "@agntn/keys/blockchains/litecoin";
//#region src/core/crypto.ts
const bitcoin = new Bitcoin();
const bitcoinCash = new BitcoinCash();
const litecoin = new Litecoin();
const decred = new Decred();
const ethereum = new Ethereum();
var UnsupportedAddressKindError = class extends TypeError {
	name = "UnsupportedAddressKindError";
};
function walletFor(chain) {
	switch (chain) {
		case Chain.Bitcoin: return bitcoin;
		case Chain.BitcoinCash: return bitcoinCash;
		case Chain.Litecoin: return litecoin;
		case Chain.Decred: return decred;
		case Chain.Ethereum: return ethereum;
		case Chain.Arweave:
		case Chain.Monero: return;
	}
}
function wifChain(chain) {
	switch (chain) {
		case Chain.BitcoinCash: return Chain.Bitcoin;
		case Chain.Bitcoin:
		case Chain.Litecoin:
		case Chain.Decred: return chain;
		case Chain.Arweave:
		case Chain.Ethereum:
		case Chain.Monero: throw new TypeError(`${chain} has no WIF encoding`);
	}
}
function addressType(chain, kind) {
	if (chain === Chain.Ethereum) return;
	switch (kind) {
		case AddressKind.P2PKH: return "legacy";
		case AddressKind.P2WPKH: return "segwit";
		case AddressKind.P2SH:
		case AddressKind.P2WSH:
		case AddressKind.Standard: throw new UnsupportedAddressKindError(`Cannot derive a ${kind} address from a private key alone`);
	}
}
function privateKeyToWif(hexKey, chain, compressed) {
	return encodeWIF(hexKey, {
		chain: wifChain(chain),
		compressed
	});
}
function wifToPrivateKey(wif, chain) {
	const decoded = decodeWIF(wif, { chain: wifChain(chain) });
	return {
		compressed: decoded.compressed,
		hex: decoded.privateKey
	};
}
function privateKeyFromSeed(phrase, path, chain, passphrase) {
	const wallet = walletFor(chain);
	if (wallet === void 0 || chain === Chain.Decred) return;
	return wallet.deriveHDWallet(phrase, path, {
		allowInvalidChecksum: true,
		...passphrase === void 0 ? {} : { passphrase }
	}).keys.private;
}
function addressFromPrivateKey(hexKey, chain, format, kind) {
	const wallet = walletFor(chain);
	if (wallet === void 0) return;
	const publicKey = wallet.getKeyPublic(hexKey, { compressed: format === PubkeyFormat.Compressed });
	return wallet.getAddress(publicKey, addressType(chain, kind));
}
function addressesEqual(chain, left, right) {
	return chain === Chain.Ethereum ? left.toLowerCase() === right.toLowerCase() : left === right;
}
//#endregion
export { UnsupportedAddressKindError, addressFromPrivateKey, addressesEqual, privateKeyFromSeed, privateKeyToWif, wifToPrivateKey };
