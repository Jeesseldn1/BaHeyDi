import { A as party, D as p2sh, M as profile, P as redeemScript, d as claim, i as PartyKind, x as funding, y as fact } from "../_chunks/parts.mjs";
import { t as Status } from "../_chunks/status.mjs";
import { h as bitcoinPuzzle, n as NamedCollection } from "../_chunks/collection.mjs";
//#region src/collections/hash-collision/sha1.ts
const hashCollisionPuzzleSha1 = bitcoinPuzzle({
	id: "hash-collision/sha1",
	address: p2sh("37k7toV1Nv4DfmQbmZ8KuZDQCYK9x5KpzP", "4266fc6f2c2861d7fe229b279a79803afca7ba34", redeemScript("4266fc6f2c2861d7fe229b279a79803afca7ba34", "6e879169a77ca787")),
	sourceUrl: "https://bitcointalk.org/index.php?topic=293382.0",
	startedAt: "2013-09-13 04:48:29",
	status: Status.Claimed,
	prize: 2.48,
	solvedAt: "2023-02-22 23:00:49",
	solveTime: 298059140,
	transactions: [funding("09de8e2de5f6261af40c522c8fcc008c6a8321368b4df707c0c2a8f431138a83", "2013-09-13 04:48:29", .01), claim("9ec2a0db0c4c3423a6b2c3cb2a26fc626b037121b4b5f3f57b08916196ff14e0", "2023-02-22 23:00:49", 96e-6)]
});
//#endregion
//#region src/collections/hash-collision/sha256.ts
const hashCollisionPuzzleSha256 = bitcoinPuzzle({
	id: "hash-collision/sha256",
	address: p2sh("35Snmmy3uhaer2gTboc81ayCip4m9DT4ko", "292fb39df7cd619a396069383928e6bfb74ebec5", redeemScript("292fb39df7cd619a396069383928e6bfb74ebec5", "6e879169a87ca887")),
	sourceUrl: "https://bitcointalk.org/index.php?topic=293382.0",
	startedAt: "2013-09-13 05:59:09",
	prize: .277343,
	transactions: [funding("397f12ee15f8a3d2ab25c0f6bb7d3c64d2038ca056af10dd8251b98ae0f076b0", "2013-09-13 05:59:09", .1)]
});
//#endregion
//#region src/collections/hash-collision/ripemd160.ts
const hashCollisionPuzzleRipemd160 = bitcoinPuzzle({
	id: "hash-collision/ripemd160",
	address: p2sh("3KyiQEGqqdb4nqfhUzGKN6KPhXmQsLNpay", "c89ab551eab767697bc4d9caca650c41b39497c6", redeemScript("c89ab551eab767697bc4d9caca650c41b39497c6", "6e879169a67ca687")),
	sourceUrl: "https://bitcointalk.org/index.php?topic=293382.0",
	startedAt: "2013-09-13 05:59:09",
	prize: .115769,
	transactions: [funding("397f12ee15f8a3d2ab25c0f6bb7d3c64d2038ca056af10dd8251b98ae0f076b0", "2013-09-13 05:59:09", .1)]
});
//#endregion
//#region src/collections/hash-collision/hash160.ts
const hashCollisionPuzzleHash160 = bitcoinPuzzle({
	id: "hash-collision/hash160",
	address: p2sh("39VXyuoc6SXYKp9TcAhoiN1mb4ns6z3Yu6", "55951b1e750beb68712edae7042ffeb7491c388d", redeemScript("55951b1e750beb68712edae7042ffeb7491c388d", "6e879169a97ca987")),
	sourceUrl: "https://bitcointalk.org/index.php?topic=293382.0",
	startedAt: "2013-09-13 05:59:09",
	prize: .100269,
	transactions: [funding("397f12ee15f8a3d2ab25c0f6bb7d3c64d2038ca056af10dd8251b98ae0f076b0", "2013-09-13 05:59:09", .1)]
});
//#endregion
//#region src/collections/hash-collision/hash256.ts
const hashCollisionPuzzleHash256 = bitcoinPuzzle({
	id: "hash-collision/hash256",
	address: p2sh("3DUQQvz4t57Jy7jxE86kyFcNpKtURNf1VW", "813ee00988dc0188450da05b77bd2d3e887f2ca4", redeemScript("813ee00988dc0188450da05b77bd2d3e887f2ca4", "6e879169aa7caa87")),
	sourceUrl: "https://bitcointalk.org/index.php?topic=293382.0",
	startedAt: "2013-09-13 05:59:09",
	prize: .100269,
	transactions: [funding("397f12ee15f8a3d2ab25c0f6bb7d3c64d2038ca056af10dd8251b98ae0f076b0", "2013-09-13 05:59:09", .1)]
});
//#endregion
//#region src/collections/hash-collision/op-abs.ts
const hashCollisionPuzzleOpAbs = bitcoinPuzzle({
	id: "hash-collision/op-abs",
	address: p2sh("3QsT6Sast6ghfsjZ9VJj9u8jkM2qTfDgHV", "fe441065b6532231de2fac563152205ec4f59c74", redeemScript("fe441065b6532231de2fac563152205ec4f59c74", "6e879169907c9087")),
	sourceUrl: "https://bitcointalk.org/index.php?topic=293382.0",
	startedAt: "2013-09-13 04:58:06",
	status: Status.Claimed,
	prize: .001,
	solvedAt: "2018-05-15 00:40:36",
	solveTime: 147296550,
	transactions: [funding("aa7768318c367b8d9b59d1529da9f6aa5eac45255f4752e01a58bdb80b4751bf", "2013-09-13 04:58:06", .001), claim("d48e41c95bb491f3077e27b8f3a0ebb40722381e5f6ff1a26c7c03ebf946603b", "2018-05-15 00:40:36", 1e-4)]
});
//#endregion
//#region src/collections/hash-collision.ts
var HashCollisionCollection = class HashCollisionCollection extends NamedCollection {
	static key = "hash-collision";
	static author = party("Peter Todd", {
		key: "peter-todd",
		kind: PartyKind.Person,
		about: "Bitcoin Core contributor and applied cryptography consultant, creator of OpenTimestamps, who paid for hash collisions with Bitcoin script in 2013.",
		addresses: ["1FCYd7j4CThTMzts78rh6iQJLBRGPW9fWv", "3MeoP8VzBURphKjrpkyY2GoW52z32ZmfK7"],
		profiles: [
			profile("website", "https://petertodd.org/"),
			profile("github", "https://github.com/petertodd"),
			profile("twitter", "https://x.com/peterktodd"),
			profile("keybase", "https://keybase.io/petertodd"),
			profile("bitcointalk", "https://bitcointalk.org/index.php?topic=293382.0")
		],
		facts: [
			fact("Posted the bounties on bitcointalk in September 2013: P2SH scripts that pay anyone who presents two different inputs with the same hash.", "https://bitcointalk.org/index.php?topic=293382.0", { date: "2013-09-13" }),
			fact("Created OpenTimestamps, a standard for timestamping data on Bitcoin with free calendar servers.", "https://opentimestamps.org/"),
			fact("Writes at petertodd.org since 2013: replace by fee, timestamping, consensus and code review of Segwit and V3 transactions.", "https://petertodd.org/"),
			fact("The Keybase account proves one key over petertodd.org, GitHub petertodd, Reddit petertodd and X peterktodd.", "https://keybase.io/petertodd")
		]
	});
	static puzzles = [
		hashCollisionPuzzleSha1,
		hashCollisionPuzzleSha256,
		hashCollisionPuzzleRipemd160,
		hashCollisionPuzzleHash160,
		hashCollisionPuzzleHash256,
		hashCollisionPuzzleOpAbs
	];
	constructor() {
		super(HashCollisionCollection.key, HashCollisionCollection.author, HashCollisionCollection.puzzles);
	}
};
const hashCollision = new HashCollisionCollection();
//#endregion
export { HashCollisionCollection, hashCollision };
