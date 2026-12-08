import { F as secretOf, a as PubkeyFormat } from "./parts.mjs";
//#region src/core/verify.ts
function unavailable(reason) {
	return {
		reason,
		unavailable: true
	};
}
function failed(reason) {
	return {
		reason,
		unavailable: false
	};
}
function resolveSeedKey(seed, chain, format, decoders) {
	if (seed.path === void 0) return unavailable("Seed has no derivation path");
	if (seed.passphrase === "Required") return unavailable("Seed requires an unknown passphrase");
	try {
		const hex = decoders.privateKeyFromSeed(seed.phrase, seed.path, chain, seed.passphrase?.Known);
		if (hex === void 0) return unavailable(`Seed derivation is not supported for ${chain}`);
		return {
			hex,
			format
		};
	} catch (error) {
		return failed(error instanceof Error ? error.message : "Seed derivation failed");
	}
}
function resolveWifKey(wif, chain, decoders) {
	try {
		const decoded = decoders.wifToPrivateKey(wif, chain);
		return {
			hex: decoded.hex,
			format: decoded.compressed ? PubkeyFormat.Compressed : PubkeyFormat.Uncompressed
		};
	} catch (error) {
		return failed(error instanceof Error ? error.message : "Invalid WIF");
	}
}
function hexFormat(puzzle, hex, decoders) {
	const format = puzzle.pubkey()?.format;
	if (format !== void 0) return format;
	const wif = puzzle.keyData()?.wif?.decrypted;
	if (wif !== void 0) {
		const decoded = resolveWifKey(wif, puzzle.chain(), decoders);
		if ("hex" in decoded && decoded.hex === hex.toLowerCase()) return decoded.format;
	}
	return PubkeyFormat.Compressed;
}
function resolveKey(puzzle, decoders) {
	const secret = secretOf(puzzle.keyData());
	if (secret === void 0) return unavailable("Puzzle has no private key");
	switch (secret.kind) {
		case "hex": return {
			hex: secret.hex,
			format: hexFormat(puzzle, secret.hex, decoders)
		};
		case "wif": return resolveWifKey(secret.wif, puzzle.chain(), decoders);
		case "encrypted": return unavailable("WIF is encrypted");
		case "seed": return resolveSeedKey(secret, puzzle.chain(), puzzle.pubkey()?.format ?? PubkeyFormat.Compressed, decoders);
		case "mini": return unavailable("Mini private keys are not verified");
	}
}
async function verify(puzzle) {
	const crypto = await import("./crypto.mjs");
	const id = puzzle.id();
	const chain = puzzle.chain();
	const address = puzzle.address();
	const expectedAddress = address.value;
	const fail = (error, unavailable, derivedAddress = null) => ({
		id,
		verified: false,
		privateKey: null,
		expectedAddress,
		derivedAddress,
		unavailable,
		error
	});
	const resolved = resolveKey(puzzle, crypto);
	if (!("hex" in resolved)) return fail(resolved.reason, resolved.unavailable);
	try {
		const derivedAddress = crypto.addressFromPrivateKey(resolved.hex, chain, resolved.format, address.kind);
		if (derivedAddress === void 0) return fail(`Unsupported verification chain: ${chain}`, true);
		if (!crypto.addressesEqual(chain, derivedAddress, expectedAddress)) return fail(`Verification mismatch: expected ${expectedAddress}, got ${derivedAddress}`, false, derivedAddress);
		return {
			id,
			verified: true,
			privateKey: resolved.hex,
			expectedAddress,
			derivedAddress,
			error: null
		};
	} catch (error) {
		return fail(error instanceof Error ? error.message : "Verification failed", error instanceof crypto.UnsupportedAddressKindError);
	}
}
//#endregion
export { verify as t };
