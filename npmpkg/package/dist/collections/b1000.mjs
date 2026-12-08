import { A as party, C as increase, E as p2pkh, H as sweep, M as profile, N as pubkeyReveal, S as hex, T as official, d as claim, i as PartyKind, m as confirmation, p as compressed, u as bits, x as funding, y as fact } from "../_chunks/parts.mjs";
import { t as Status } from "../_chunks/status.mjs";
import { h as bitcoinPuzzle, r as NumericCollection } from "../_chunks/collection.mjs";
//#region src/collections/b1000/1.ts
const b1000Puzzle1 = bitcoinPuzzle({
	id: "b1000/1",
	address: p2pkh("1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH", "751e76e8199196d454941c45d1b3a323f1433bd6"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2013-01-09 11:59:15",
	status: Status.Solved,
	pubkey: compressed("0279be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798"),
	key: hex("0000000000000000000000000000000000000000000000000000000000000001", 1).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU73sVHnoWn"),
	prize: .001,
	solvedAt: "2013-01-10 02:54:44",
	solveTime: 53729,
	preGenesis: true,
	transactions: [funding("9223da07e858c6f153fbb8a24db52374ca19d2639098207c71710610cfda808e", "2013-01-09 11:59:15", .03), claim("3da9b8e4a9c056b22d4fd09784402fd1caab1ecf621ba074efc20dc03ff04277", "2013-01-10 02:54:44", .03)]
});
//#endregion
//#region src/collections/b1000/2.ts
const b1000Puzzle2 = bitcoinPuzzle({
	id: "b1000/2",
	address: p2pkh("1CUNEBjYrCn2y1SdiUMohaKUi4wpP326Lb", "7dd65592d0ab2fe0d0257d571abf032cd9db93dc"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2014-07-29 21:53:54",
	status: Status.Solved,
	pubkey: compressed("02f9308a019258c31049344f85f89d5229b531c845836f99b08601f113bce036f9"),
	key: hex("0000000000000000000000000000000000000000000000000000000000000003", 2).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU74sHUHy8S"),
	prize: .002,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 14674400,
	preGenesis: true,
	transactions: [
		funding("9294c9d71d9da40bc4344b5755e7652789df3bc1a9f660e040725216361d1c54", "2014-07-29 21:53:54", 1e-4),
		pubkeyReveal("30ab16d9eb2777caa6d4734d620d618fc797f62b3f7a167b97b0edc0e0cf8973", "2014-07-29 21:53:54", 1e-4),
		increase("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .002),
		claim("4feb64593f6bd3ebc05906db6aeb7f6c9beb65a970d97b48c64fb4653774d79e", "2015-01-15 18:07:14", .002)
	]
});
//#endregion
//#region src/collections/b1000/3.ts
const b1000Puzzle3 = bitcoinPuzzle({
	id: "b1000/3",
	address: p2pkh("19ZewH8Kk1PDbSNdJ97FP4EiCjTRaZMZQA", "5dedfbf9ea599dd4e3ca6a80b333c472fd0b3f69"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("025cbdf0646e5db4eaa398f365f2ea7a0e3d419b7e0330e39ce92bddedcac4f9bc"),
	key: hex("0000000000000000000000000000000000000000000000000000000000000007", 3).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU76rnZwVdz"),
	prize: .003,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .003), claim("fa1b9a669a7c16f1d0b15cfb57e9830ccee36db984bd074de450e47088c8d078", "2015-01-15 18:07:14", .003)]
});
//#endregion
//#region src/collections/b1000/4.ts
const b1000Puzzle4 = bitcoinPuzzle({
	id: "b1000/4",
	address: p2pkh("1EhqbyUMvvs7BfL8goY6qcPbD6YKfPqb7e", "9652d86bedf43ad264362e6e6eba6eb764508127"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("022f01e5e15cca351daff3843fb70f3c2f0a1bdd05e5af888a67784ef3e10a2a01"),
	key: hex("0000000000000000000000000000000000000000000000000000000000000008", 4).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU77MfhviY5"),
	prize: .004,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .004), claim("7c4f3c3022a956e7ad80bd0d3642f7e2e0a3dd4b275b7241cf1963610250d65b", "2015-01-15 18:07:14", .004)]
});
//#endregion
//#region src/collections/b1000/5.ts
const b1000Puzzle5 = bitcoinPuzzle({
	id: "b1000/5",
	address: p2pkh("1E6NuFjCi27W5zoXg8TRdcSRq84zJeBW3k", "8f9dff39a81ee4abcbad2ad8bafff090415a2be8"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02352bbf4a4cdd12564f93fa332ce333301d9ad40271f8107181340aef25be59d5"),
	key: hex("0000000000000000000000000000000000000000000000000000000000000015", 5).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU7Dq8Au4Pv"),
	prize: .005,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .005), claim("4f5a32521f352d48cc4491c6de3485764997c0cd089f63e822f4e7ed05015d20", "2015-01-15 18:07:14", .005)]
});
//#endregion
//#region src/collections/b1000/6.ts
const b1000Puzzle6 = bitcoinPuzzle({
	id: "b1000/6",
	address: p2pkh("1PitScNLyp2HCygzadCh7FveTnfmpPbfp8", "f93ec34e9e34a8f8ff7d600cdad83047b1bcb45c"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03f2dac991cc4ce4b9ea44887e5c7c0bce58c80074ab9d4dbaeb28531b7739f530"),
	key: hex("0000000000000000000000000000000000000000000000000000000000000031", 6).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU7Tmu6qHxS"),
	prize: .006,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .006), claim("aa75e831a27d71dae09a5feeb7fec041ba0a55d1e9c3ac1d32ce88852dcedaa3", "2015-01-15 18:07:14", .006)]
});
//#endregion
//#region src/collections/b1000/7.ts
const b1000Puzzle7 = bitcoinPuzzle({
	id: "b1000/7",
	address: p2pkh("1McVt1vMtCC7yn5b9wgX1833yCcLXzueeC", "e2192e8a7dd8dd1c88321959b477968b941aa973"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0296516a8f65774275278d0d7420a88df0ac44bd64c7bae07c3fe397c5b3300b23"),
	key: hex("000000000000000000000000000000000000000000000000000000000000004c", 7).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU7hDgvu64y"),
	prize: .007,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .007), claim("09817b72199818d5610d44f9427f87c84ef3905004b751c5198059188e2de9b4", "2015-01-15 18:07:14", .007)]
});
//#endregion
//#region src/collections/b1000/8.ts
const b1000Puzzle8 = bitcoinPuzzle({
	id: "b1000/8",
	address: p2pkh("1M92tSqNmQLYw33fuBvjmeadirh1ysMBxK", "dce76b2613052ea012204404a97b3c25eac31715"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0308bc89c2f919ed158885c35600844d49890905c79b357322609c45706ce6b514"),
	key: hex("00000000000000000000000000000000000000000000000000000000000000e0", 8).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFU8xvGK1zpm"),
	prize: .008,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .008), claim("0827fb603364998f7f24724e2f4f4befd6ada60dbef28f91307fe7a79e98a4f8", "2015-01-15 18:07:14", .008)]
});
//#endregion
//#region src/collections/b1000/9.ts
const b1000Puzzle9 = bitcoinPuzzle({
	id: "b1000/9",
	address: p2pkh("1CQFwcjw1dwhtkVWBttNLDtqL7ivBonGPV", "7d0f6c64afb419bbd7e971e943d7404b0e0daab4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0243601d61c836387485e9514ab5c8924dd2cfd466af34ac95002727e1659d60f7"),
	key: hex("00000000000000000000000000000000000000000000000000000000000001d3", 9).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFUB3vfDKcxZ"),
	prize: .009,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .009), claim("49647889152f4f444e6007e94d59f24003e9f012687efbd7bc273c26371c3aba", "2015-01-15 18:07:14", .009)]
});
//#endregion
//#region src/collections/b1000/10.ts
const b1000Puzzle10 = bitcoinPuzzle({
	id: "b1000/10",
	address: p2pkh("1LeBZP5QCwwgXRtmVUvTVrraqPUokyLHqe", "d7729816650e581d7462d52ad6f732da0e2ec93b"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03a7a4c30291ac1db24b4ab00c442aa832f7794b5a0959bec6e8d7fee802289dcd"),
	key: hex("0000000000000000000000000000000000000000000000000000000000000202", 10).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFUBTL67V6dE"),
	prize: .01,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .01), claim("b70f19f2581acf4320cf069379982f2df6f9c8b8ef91ed59279e32453a81ad62", "2015-01-15 18:07:14", .01)]
});
//#endregion
//#region src/collections/b1000/11.ts
const b1000Puzzle11 = bitcoinPuzzle({
	id: "b1000/11",
	address: p2pkh("1PgQVLmst3Z314JrQn5TNiys8Hc38TcXJu", "f8c698da3164ef8fa4258692d118cc9a902c5acc"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("038b05b0603abd75b0c57489e451f811e1afe54a8715045cdf4888333f3ebc6e8b"),
	key: hex("0000000000000000000000000000000000000000000000000000000000000483", 11).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFUGxXgtm63M"),
	prize: .011,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .011), claim("5c2f4fc31a359f72a363488496365eff2e8eed1b59e4e6dc240d5b8dfa740376", "2015-01-15 18:07:14", .011)]
});
//#endregion
//#region src/collections/b1000/12.ts
const b1000Puzzle12 = bitcoinPuzzle({
	id: "b1000/12",
	address: p2pkh("1DBaumZxUkM4qMQRt2LVWyFJq5kDtSZQot", "85a1f9ba4da24c24e582d9b891dacbd1b043f971"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("038b00fcbfc1a203f44bf123fc7f4c91c10a85c8eae9187f9d22242b4600ce781c"),
	key: hex("0000000000000000000000000000000000000000000000000000000000000a7b", 12).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFUW5RtS2JN1"),
	prize: .012,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .012), claim("5bf0a6d4af73ac148a5b1d26c82d4c7567f45f868f427b48efad7cae08fb22df", "2015-01-15 18:07:14", .012)]
});
//#endregion
//#region src/collections/b1000/13.ts
const b1000Puzzle13 = bitcoinPuzzle({
	id: "b1000/13",
	address: p2pkh("1Pie8JkxBT6MGPz9Nvi3fsPkr2D8q3GBc1", "f932d0188616c964416b91fb9cf76ba9790a921e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03aadaaab1db8d5d450b511789c37e7cfeb0eb8b3e61a57a34166c5edc9a4b869d"),
	key: hex("0000000000000000000000000000000000000000000000000000000000001460", 13).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFUspniiQZds"),
	prize: .013,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .013), claim("2686aca4a211031b75396dbb9baecadfc01a1534d8682c8eacd307ab2c8f47e0", "2015-01-15 18:07:14", .013)]
});
//#endregion
//#region src/collections/b1000/14.ts
const b1000Puzzle14 = bitcoinPuzzle({
	id: "b1000/14",
	address: p2pkh("1ErZWg5cFCe4Vw5BzgfzB74VNLaXEiEkhk", "97f9281a1383879d72ac52a6a3e9e8b9a4a4f655"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03b4f1de58b8b41afe9fd4e5ffbdafaeab86c5db4769c15d6e6011ae7351e54759"),
	key: hex("0000000000000000000000000000000000000000000000000000000000002930", 14).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFVfZyiN5iEG"),
	prize: .014,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .014), claim("c0d88c38111f54c86e2f5f1921c8dedd6b8ca6052baf496010ab755dcece5b46", "2015-01-15 18:07:14", .014)]
});
//#endregion
//#region src/collections/b1000/15.ts
const b1000Puzzle15 = bitcoinPuzzle({
	id: "b1000/15",
	address: p2pkh("1QCbW9HWnwQWiQqVo5exhAnmfqKRrCRsvW", "fe7c45126731f7384640b0b0045fd40bac72e2a2"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02fea58ffcf49566f6e9e9350cf5bca2861312f422966e8db16094beb14dc3df2c"),
	key: hex("00000000000000000000000000000000000000000000000000000000000068f3", 15).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFY5iMZbuRxj"),
	prize: .015,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .015), claim("b82f780d5619131a0f98eb0bcfc2f01ce4b3997bc0066d9498b22073c163f4cf", "2015-01-15 18:07:14", .015)]
});
//#endregion
//#region src/collections/b1000/16.ts
const b1000Puzzle16 = bitcoinPuzzle({
	id: "b1000/16",
	address: p2pkh("1BDyrQ6WoF8VN3g9SAS1iKZcPzFfnDVieY", "7025b4efb3ff42eb4d6d71fab6b53b4f4967e3dd"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("029d8c5d35231d75eb87fd2c5f05f65281ed9573dc41853288c62ee94eb2590b7a"),
	key: hex("000000000000000000000000000000000000000000000000000000000000c936", 16).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFbjHrFMWzJp"),
	prize: .016,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .016), claim("4d102a549127e6fcdc4f6b4820a2c99eeba71af9fc0d6e79f43571f192bd09c8", "2015-01-15 18:07:14", .016)]
});
//#endregion
//#region src/collections/b1000/17.ts
const b1000Puzzle17 = bitcoinPuzzle({
	id: "b1000/17",
	address: p2pkh("1HduPEXZRdG26SUT5Yk83mLkPyjnZuJ7Bm", "b67cb6edeabc0c8b927c9ea327628e7aa63e2d52"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("033f688bae8321b8e02b7e6c0a55c2515fb25ab97d85fda842449f7bfa04e128c3"),
	key: hex("000000000000000000000000000000000000000000000000000000000001764f", 17).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFiHkRsp99uC"),
	prize: .017,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .017), claim("e1818d951b51d4a0ed05f49b52e3300524bbdd03ad5d29bad15a1a09a5431e50", "2015-01-15 18:07:14", .017)]
});
//#endregion
//#region src/collections/b1000/18.ts
const b1000Puzzle18 = bitcoinPuzzle({
	id: "b1000/18",
	address: p2pkh("1GnNTmTVLZiqQfLbAdp9DVdicEnB5GoERE", "ad1e852b08eba53df306ec9daa8c643426953f94"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("020ce4a3291b19d2e1a7bf73ee87d30a6bdbc72b20771e7dfff40d0db755cd4af1"),
	key: hex("000000000000000000000000000000000000000000000000000000000003080d", 18).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rFyWkjT5fywW"),
	prize: .018,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .018), claim("f785502a72d26cd6b6d26da5d5b4917f2fc5b74e57d7a139f4b7c2275acf2b62", "2015-01-15 18:07:14", .018)]
});
//#endregion
//#region src/collections/b1000/19.ts
const b1000Puzzle19 = bitcoinPuzzle({
	id: "b1000/19",
	address: p2pkh("1NWmZRpHH4XSPwsW6dsS3nrNWfL1yrJj4w", "ebfbe6819fcdebab061732ce91df7d586a037dee"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0385663c8b2f90659e1ccab201694f4f8ec24b3749cfe5030c7c3646a709408e19"),
	key: hex("000000000000000000000000000000000000000000000000000000000005749f", 19).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rGP2jMrxCfX3"),
	prize: .019,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .019), claim("ea746998394eafff179098d4df6a9c7caf79b2583a316ac0948276edfc58ba43", "2015-01-15 18:07:14", .019)]
});
//#endregion
//#region src/collections/b1000/20.ts
const b1000Puzzle20 = bitcoinPuzzle({
	id: "b1000/20",
	address: p2pkh("1HsMJxNiV7TLxmoF6uJNkydxPFDog4NQum", "b907c3a2a3b27789dfb509b730dd47703c272868"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("033c4a45cbd643ff97d77f41ea37e843648d50fd894b864b0d52febc62f6454f7c"),
	key: hex("00000000000000000000000000000000000000000000000000000000000d2c55", 20).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rHfuE2Tg4nJW"),
	prize: .02,
	solvedAt: "2015-01-15 18:07:14",
	solveTime: 0,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .02), claim("3121aba5b7cc4d766a1e1b937c456d299bd75c6f3059c82353a4918b714d66c4", "2015-01-15 18:07:14", .02)]
});
//#endregion
//#region src/collections/b1000/21.ts
const b1000Puzzle21 = bitcoinPuzzle({
	id: "b1000/21",
	address: p2pkh("14oFNXucftsHiUMY8uctg6N487riuyXs4h", "29a78213caa9eea824acf08022ab9dfc83414f56"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("031a746c78f72754e0be046186df8a20cdce5c79b2eda76013c647af08d306e49e"),
	key: hex("00000000000000000000000000000000000000000000000000000000001ba534", 21).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rL6JJvw6XUry"),
	prize: .021,
	solvedAt: "2015-01-15 19:11:31",
	solveTime: 3857,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .021), claim("cfbfafab6e04041ad36fb2395c2dd384f943ebdf61910c799f8f4a87276b2914", "2015-01-15 19:11:31", .021)]
});
//#endregion
//#region src/collections/b1000/22.ts
const b1000Puzzle22 = bitcoinPuzzle({
	id: "b1000/22",
	address: p2pkh("1CfZWK1QTQE3eS9qn61dQjV89KDjZzfNcv", "7ff45303774ef7a52fffd8011981034b258cb86b"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("023ed96b524db5ff4fe007ce730366052b7c511dc566227d929070b9ce917abb43"),
	key: hex("00000000000000000000000000000000000000000000000000000000002de40f", 22).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rP9Ja2dhtxoh"),
	prize: .022,
	solvedAt: "2015-01-15 22:15:25",
	solveTime: 14891,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .022), claim("0eb5b5c103e68eb0931430e7786cf1b6962f9eed5a2cb5271d4dd1699b77e86f", "2015-01-15 22:15:25", .022)]
});
//#endregion
//#region src/collections/b1000/23.ts
const b1000Puzzle23 = bitcoinPuzzle({
	id: "b1000/23",
	address: p2pkh("1L2GM8eE7mJWLdo3HZS6su1832NX2txaac", "d0a79df189fe1ad5c306cc70497b358415da579e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03f82710361b8b81bdedb16994f30c80db522450a93e8e87eeb07f7903cf28d04b"),
	key: hex("0000000000000000000000000000000000000000000000000000000000556e52", 23).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rVkthFNsQ6i7"),
	prize: .023,
	solvedAt: "2015-01-15 19:11:31",
	solveTime: 3857,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .023), claim("cfbfafab6e04041ad36fb2395c2dd384f943ebdf61910c799f8f4a87276b2914", "2015-01-15 19:11:31", .023)]
});
//#endregion
//#region src/collections/b1000/24.ts
const b1000Puzzle24 = bitcoinPuzzle({
	id: "b1000/24",
	address: p2pkh("1rSnXMr63jdCuegJFuidJqWxUPV7AtUf7", "0959e80121f36aea13b3bad361c15dac26189e2f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("036ea839d22847ee1dce3bfc5b11f6cf785b0682db58c35b63d1342eb221c3490c"),
	key: hex("0000000000000000000000000000000000000000000000000000000000dc2a04", 24).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7rtHyNcFoApRd"),
	prize: .024,
	solvedAt: "2015-01-15 22:15:25",
	solveTime: 14891,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .024), claim("0eb5b5c103e68eb0931430e7786cf1b6962f9eed5a2cb5271d4dd1699b77e86f", "2015-01-15 22:15:25", .024)]
});
//#endregion
//#region src/collections/b1000/25.ts
const b1000Puzzle25 = bitcoinPuzzle({
	id: "b1000/25",
	address: p2pkh("15JhYXn6Mx3oF4Y7PcTAv2wVVAuCFFQNiP", "2f396b29b27324300d0c59b17c3abc1835bd3dbb"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03057fbea3a2623382628dde556b2a0698e32428d3cd225f3bd034dca82dd7455a"),
	key: hex("0000000000000000000000000000000000000000000000000000000001fa5ee5", 25).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7siAXycwkwRQg"),
	prize: .025,
	solvedAt: "2015-01-15 22:15:25",
	solveTime: 14891,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .025), claim("0eb5b5c103e68eb0931430e7786cf1b6962f9eed5a2cb5271d4dd1699b77e86f", "2015-01-15 22:15:25", .025)]
});
//#endregion
//#region src/collections/b1000/26.ts
const b1000Puzzle26 = bitcoinPuzzle({
	id: "b1000/26",
	address: p2pkh("1JVnST957hGztonaWK6FougdtjxzHzRMMg", "bfebb73562d4541b32a02ba664d140b5a574792f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("024e4f50a2a3eccdb368988ae37cd4b611697b26b29696e42e06d71368b4f3840f"),
	key: hex("000000000000000000000000000000000000000000000000000000000340326e", 26).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7tefTXkqGMNis"),
	prize: .026,
	solvedAt: "2015-01-15 22:15:25",
	solveTime: 14891,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .026), claim("0eb5b5c103e68eb0931430e7786cf1b6962f9eed5a2cb5271d4dd1699b77e86f", "2015-01-15 22:15:25", .026)]
});
//#endregion
//#region src/collections/b1000/27.ts
const b1000Puzzle27 = bitcoinPuzzle({
	id: "b1000/27",
	address: p2pkh("128z5d7nN7PkCuX5qoA4Ys6pmxUYnEy86k", "0c7aaf6caa7e5424b63d317f0f8f1f9fa40d5560"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("031a864bae3922f351f1b57cfdd827c25b7e093cb9c88a72c1cd893d9f90f44ece"),
	key: hex("0000000000000000000000000000000000000000000000000000000006ac3875", 27).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M7wBBz2KJQdASx"),
	prize: .027,
	solvedAt: "2015-01-15 22:15:25",
	solveTime: 14891,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .027), claim("0eb5b5c103e68eb0931430e7786cf1b6962f9eed5a2cb5271d4dd1699b77e86f", "2015-01-15 22:15:25", .027)]
});
//#endregion
//#region src/collections/b1000/28.ts
const b1000Puzzle28 = bitcoinPuzzle({
	id: "b1000/28",
	address: p2pkh("12jbtzBb54r97TCwW3G1gCFoumpckRAPdY", "1306b9e4ff56513a476841bac7ba48d69516b1da"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03e9e661838a96a65331637e2a3e948dc0756e5009e7cb5c36664d9b72dd18c0a7"),
	key: hex("000000000000000000000000000000000000000000000000000000000d916ce8", 28).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M82GSgY8p5EkUe"),
	prize: .028,
	solvedAt: "2015-01-15 22:15:25",
	solveTime: 14891,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .028), claim("0eb5b5c103e68eb0931430e7786cf1b6962f9eed5a2cb5271d4dd1699b77e86f", "2015-01-15 22:15:25", .028)]
});
//#endregion
//#region src/collections/b1000/29.ts
const b1000Puzzle29 = bitcoinPuzzle({
	id: "b1000/29",
	address: p2pkh("19EEC52krRUK1RkUAEZmQdjTyHT7Gp1TYT", "5a416cc9148f4a377b672c8ae5d3287adaafadec"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("026caad634382d34691e3bef43ed4a124d8909a8a3362f91f1d20abaaf7e917b36"),
	key: hex("0000000000000000000000000000000000000000000000000000000017e2551e", 29).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M89tAnjFUUDRtJ"),
	prize: .029,
	solvedAt: "2015-01-16 02:46:38",
	solveTime: 31164,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .029), claim("c9878a6de4f0d482020411aa870eb3f6ca04b3dd1b2cf3ac5cf1ae265196e269", "2015-01-16 02:46:38", .029)]
});
//#endregion
//#region src/collections/b1000/30.ts
const b1000Puzzle30 = bitcoinPuzzle({
	id: "b1000/30",
	address: p2pkh("1LHtnpd8nU5VHEMkG2TMYYNUjjLc992bps", "d39c4704664e1deb76c9331e637564c257d68a08"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("030d282cf2ff536d2c42f105d0b8588821a915dc3f9a05bd98bb23af67a2e92a5b"),
	key: hex("000000000000000000000000000000000000000000000000000000003d94cd64", 30).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M8diLSC5MyERoW"),
	prize: .03,
	solvedAt: "2015-01-16 13:31:58",
	solveTime: 69884,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .03), claim("7c08f94495f5773e65c50d7a0a03e366802de9ac4063ed79316d9eba332d0e9d", "2015-01-16 13:31:58", .03)]
});
//#endregion
//#region src/collections/b1000/31.ts
const b1000Puzzle31 = bitcoinPuzzle({
	id: "b1000/31",
	address: p2pkh("1LhE6sCTuGae42Axu1L1ZB7L96yi9irEBE", "d805f6f251f7479ebd853b3d0f4b9b2656d92f1d"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0387dc70db1806cd9a9a76637412ec11dd998be666584849b3185f7f9313c8fd28"),
	key: hex("000000000000000000000000000000000000000000000000000000007d4fe747", 31).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9M9SmFMSCA4jQRW"),
	prize: .031,
	solvedAt: "2015-01-16 08:02:15",
	solveTime: 50101,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .031), claim("d482463d265ca83307f80ebcc2c3cb47b5b0e2347d08674ba0b7c2c6876155af", "2015-01-16 08:02:15", .031)]
});
//#endregion
//#region src/collections/b1000/32.ts
const b1000Puzzle32 = bitcoinPuzzle({
	id: "b1000/32",
	address: p2pkh("1FRoHA9xewq7DjrZ1psWJVeTer8gHRqEvR", "9e42601eeaedc244e15f17375adb0e2cd08efdc9"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0209c58240e50e3ba3f833c82655e8725c037a2294e14cf5d73a5df8d56159de69"),
	key: hex("00000000000000000000000000000000000000000000000000000000b862a62e", 32).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9MACNivtz8yMYTd"),
	prize: .032,
	solvedAt: "2015-01-16 04:57:19",
	solveTime: 39005,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .032), claim("919f5c226b8926d2203c6e1995738b7223b157740cb5c0fd33399860ded9866b", "2015-01-16 04:57:19", .032)]
});
//#endregion
//#region src/collections/b1000/33.ts
const b1000Puzzle33 = bitcoinPuzzle({
	id: "b1000/33",
	address: p2pkh("187swFMjz1G54ycVU56B7jZFHFTNVQFDiu", "4e15e5189752d1eaf444dfd6bff399feb0443977"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03a355aa5e2e09dd44bb46a4722e9336e9e3ee4ee4e7b7a0cf5785b283bf2ab579"),
	key: hex("00000000000000000000000000000000000000000000000000000001a96ca8d8", 33).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9MDGKrXXQL647jj"),
	prize: .033,
	solvedAt: "2015-01-16 16:43:28",
	solveTime: 81374,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .033), claim("718f7962432312acda2aeecdf18e94f5960f51013cc4d38134e7493c21e77baf", "2015-01-16 16:43:28", .033)]
});
//#endregion
//#region src/collections/b1000/34.ts
const b1000Puzzle34 = bitcoinPuzzle({
	id: "b1000/34",
	address: p2pkh("1PWABE7oUahG2AFFQhhvViQovnCr4rEv7Q", "f6d67d7983bf70450f295c9cb828daab265f1bfa"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("033cdd9d6d97cbfe7c26f902faf6a435780fe652e159ec953650ec7b1004082790"),
	key: hex("000000000000000000000000000000000000000000000000000000034a65911d", 34).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9MJaAKqns7PN9Ra"),
	prize: .034,
	solvedAt: "2015-01-17 00:14:34",
	solveTime: 108440,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .034), claim("03da907c6b671764ee78fcca78e126c781640efb691d011f5aff0f09072a6104", "2015-01-17 00:14:34", .034)]
});
//#endregion
//#region src/collections/b1000/35.ts
const b1000Puzzle35 = bitcoinPuzzle({
	id: "b1000/35",
	address: p2pkh("1PWCx5fovoEaoBowAvF5k91m2Xat9bMgwb", "f6d8ce225ffbdecec170f8298c3fc28ae686df25"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02f6a8148a62320e149cb15c544fe8a25ab483a0095d2280d03b8a00a7feada13d"),
	key: hex("00000000000000000000000000000000000000000000000000000004aed21170", 35).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9MP7J9oTbu6KuRr"),
	prize: .035,
	solvedAt: "2015-01-17 07:33:27",
	solveTime: 134773,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .035), claim("9308722efdd45b5e4f6efbad73c9b0e5172bbc4db877a54d47b99caa31f08ab0", "2015-01-17 07:33:27", .035)]
});
//#endregion
//#region src/collections/b1000/36.ts
const b1000Puzzle36 = bitcoinPuzzle({
	id: "b1000/36",
	address: p2pkh("1Be2UF9NLfyLFbtm3TCbmuocc9N1Kduci1", "74b1e012be1521e5d8d75e745a26ced845ea3d37"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02b3e772216695845fa9dda419fb5daca28154d8aa59ea302f05e916635e47b9f6"),
	key: hex("00000000000000000000000000000000000000000000000000000009de820a7c", 36).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9Mg1Upu7eJAtiDr"),
	prize: .036,
	solvedAt: "2015-01-17 17:14:40",
	solveTime: 169646,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .036), claim("ef14a1ad1e267ffa71c2d6d719e094a444a0fce6658b47132df7b7c1d95b95b2", "2015-01-17 17:14:40", .036)]
});
//#endregion
//#region src/collections/b1000/37.ts
const b1000Puzzle37 = bitcoinPuzzle({
	id: "b1000/37",
	address: p2pkh("14iXhn8bGajVWegZHJ18vJLHhntcpL4dex", "28c30fb9118ed1da72e7c4f89c0164756e8a021d"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("027d2c03c3ef0aec70f2c7e1e75454a5dfdd0e1adea670c1b3a4643c48ad0f1255"),
	key: hex("0000000000000000000000000000000000000000000000000000001757756a93", 37).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9NRuiZFAX6XciCX"),
	prize: .037,
	solvedAt: "2015-01-18 23:32:11",
	solveTime: 278697,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .037), claim("21552e7e7e07498972ebf6e3ef56d7fc91dadbc7af32790e36ca2eeb4fd575c5", "2015-01-18 23:32:11", .037)]
});
//#endregion
//#region src/collections/b1000/38.ts
const b1000Puzzle38 = bitcoinPuzzle({
	id: "b1000/38",
	address: p2pkh("1HBtApAFA9B2YZw3G2YKSMCtb3dVnjuNe2", "b190e2d40cfdeee2cee072954a2be89e7ba39364"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03c060e1e3771cbeccb38e119c2414702f3f5181a89652538851d2e3886bdd70c6"),
	key: hex("00000000000000000000000000000000000000000000000000000022382facd0", 38).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9P3MahktLW5315v"),
	prize: .038,
	solvedAt: "2015-01-19 10:27:27",
	solveTime: 318013,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .038), claim("3def611be07c9e5866c9cf293fcb52ca132e56abcd8fa19130bd7a8d5d4b7c28", "2015-01-19 10:27:27", .038)]
});
//#endregion
//#region src/collections/b1000/39.ts
const b1000Puzzle39 = bitcoinPuzzle({
	id: "b1000/39",
	address: p2pkh("122AJhKLEfkFBaGAd84pLp1kfE7xK3GdT8", "0b304f2a79a027270276533fe1ed4eff30910876"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("022d77cd1467019a6bf28f7375d0949ce30e6b5815c2758b98a74c2700bc006543"),
	key: hex("0000000000000000000000000000000000000000000000000000004b5f8303e9", 39).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9RMTSCcQzX3EjMZ"),
	prize: .039,
	solvedAt: "2015-01-21 06:35:26",
	solveTime: 476892,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .039), claim("41abfd3419ec99b62c571c05a8183214c1ee21bc35acd0a2f24c4097c62b291f", "2015-01-21 06:35:26", .039)]
});
//#endregion
//#region src/collections/b1000/40.ts
const b1000Puzzle40 = bitcoinPuzzle({
	id: "b1000/40",
	address: p2pkh("1EeAxcprB2PpCnr34VfZdFrkUWuxyiNEFv", "95a156cd21b4a69de969eb6716864f4c8b82a82a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03a2efa402fd5268400c77c20e574ba86409ededee7c4020e4b9f0edbee53de0d4"),
	key: hex("000000000000000000000000000000000000000000000000000000e9ae4933d6", 40).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9aFJuCJDo5F6Jm7"),
	prize: .04,
	solvedAt: "2015-01-30 18:24:18",
	solveTime: 1297024,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .04), claim("26dbcd4f8bbd5007385fc79954ba238bc684c305d565c60146549bb5acc3f329", "2015-01-30 18:24:18", .04)]
});
//#endregion
//#region src/collections/b1000/41.ts
const b1000Puzzle41 = bitcoinPuzzle({
	id: "b1000/41",
	address: p2pkh("1L5sU9qvJeuwQUdt4y1eiLmquFxKjtHr3E", "d1562eb37357f9e6fc41cb2359f4d3eda4032329"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03b357e68437da273dcf995a474a524439faad86fc9effc300183f714b0903468b"),
	key: hex("00000000000000000000000000000000000000000000000000000153869acc5b", 41).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9gCD9CBomewdcUD"),
	prize: .041,
	solvedAt: "2015-01-30 18:24:18",
	solveTime: 1297024,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .041), claim("26dbcd4f8bbd5007385fc79954ba238bc684c305d565c60146549bb5acc3f329", "2015-01-30 18:24:18", .041)]
});
//#endregion
//#region src/collections/b1000/42.ts
const b1000Puzzle42 = bitcoinPuzzle({
	id: "b1000/42",
	address: p2pkh("1E32GPWgDyeyQac4aJxm9HVoLrrEYPnM4N", "8efb85f9c5b5db2d55973a04128dc7510075ae23"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03eec88385be9da803a0d6579798d977a5d0c7f80917dab49cb73c9e3927142cb6"),
	key: hex("000000000000000000000000000000000000000000000000000002a221c58d8f", 42).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgd9zzYEemjCVJ3vo9"),
	prize: .042,
	solvedAt: "2015-01-30 18:24:18",
	solveTime: 1297024,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .042), claim("26dbcd4f8bbd5007385fc79954ba238bc684c305d565c60146549bb5acc3f329", "2015-01-30 18:24:18", .042)]
});
//#endregion
//#region src/collections/b1000/43.ts
const b1000Puzzle43 = bitcoinPuzzle({
	id: "b1000/43",
	address: p2pkh("1PiFuqGpG8yGM5v6rNHWS3TjsG6awgEGA1", "f92044c7924e5525c61207972c253c9fc9f086f7"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02a631f9ba0f28511614904df80d7f97a4f43f02249c8909dac92276ccf0bcdaed"),
	key: hex("000000000000000000000000000000000000000000000000000006bd3b27c591", 43).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgdB23bP5LsYN8Krv7"),
	prize: .043,
	solvedAt: "2015-01-30 18:24:18",
	solveTime: 1297024,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .043), claim("26dbcd4f8bbd5007385fc79954ba238bc684c305d565c60146549bb5acc3f329", "2015-01-30 18:24:18", .043)]
});
//#endregion
//#region src/collections/b1000/44.ts
const b1000Puzzle44 = bitcoinPuzzle({
	id: "b1000/44",
	address: p2pkh("1CkR2uS7LmFwc3T2jV8C1BhWb5mQaoxedF", "80df54e1f612f2fc5bdc05c9d21a83aa8d20791e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("025e466e97ed0e7910d3d90ceb0332df48ddf67d456b9e7303b50a3d89de357336"),
	key: hex("00000000000000000000000000000000000000000000000000000e02b35a358f", 44).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgdCpdGyxm7PWoNQdr"),
	prize: .044,
	solvedAt: "2015-01-30 18:24:18",
	solveTime: 1297024,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .044), claim("26dbcd4f8bbd5007385fc79954ba238bc684c305d565c60146549bb5acc3f329", "2015-01-30 18:24:18", .044)]
});
//#endregion
//#region src/collections/b1000/45.ts
const b1000Puzzle45 = bitcoinPuzzle({
	id: "b1000/45",
	address: p2pkh("1NtiLNGegHWE3Mp9g2JPkgx6wUg4TW7bbk", "f0225bfc68a6e17e87cd8b5e60ae3be18f120753"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("026ecabd2d22fdb737be21975ce9a694e108eb94f3649c586cc7461c8abf5da71a"),
	key: hex("0000000000000000000000000000000000000000000000000000122fca143c05", 45).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgdDrgx63tbte4scLA"),
	prize: .045,
	solvedAt: "2015-01-30 18:24:18",
	solveTime: 1297024,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .045), claim("26dbcd4f8bbd5007385fc79954ba238bc684c305d565c60146549bb5acc3f329", "2015-01-30 18:24:18", .045)]
});
//#endregion
//#region src/collections/b1000/46.ts
const b1000Puzzle46 = bitcoinPuzzle({
	id: "b1000/46",
	address: p2pkh("1F3JRMWudBaj48EhwcHDdpeuy2jwACNxjP", "9a012260d01c5113df66c8a8438c9f7a1e3d5dac"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03fd5487722d2576cb6d7081426b66a3e2986c1ce8358d479063fb5f2bb6dd5849"),
	key: hex("00000000000000000000000000000000000000000000000000002ec18388d544", 46).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgdLwb42sQhwTBJDnG"),
	prize: .046,
	solvedAt: "2015-01-30 21:04:12",
	solveTime: 1306618,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .046), claim("ff02b5d1efe2c95c6efadae4384eb7fb654e64b8bef2cbeb3d45774665555504", "2015-01-30 21:04:12", .046)]
});
//#endregion
//#region src/collections/b1000/47.ts
const b1000Puzzle47 = bitcoinPuzzle({
	id: "b1000/47",
	address: p2pkh("1Pd8VvT49sHKsmqrQiP61RsVwmXCZ6ay7Z", "f828005d41b0f4fed4c8dca3b06011072cfb07d4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("023a12bd3caf0b0f77bf4eea8e7a40dbe27932bf80b19ac72f5f5a64925a594196"),
	key: hex("00000000000000000000000000000000000000000000000000006cd610b53cba", 47).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgdcLTenJYVVVTRzxN"),
	prize: .047,
	solvedAt: "2015-09-01 20:20:24",
	solveTime: 19793590,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .047), claim("39553513f731ae20f98f3307e863f0aecee9842f22273bb2ddfc0fb6ba481c5e", "2015-09-01 20:20:24", .047)]
});
//#endregion
//#region src/collections/b1000/48.ts
const b1000Puzzle48 = bitcoinPuzzle({
	id: "b1000/48",
	address: p2pkh("1DFYhaB2J9q1LLZJWKTnscPWos9VBqDHzv", "8661cb56d9df0a61f01328b55af7e56a3fe7a2b2"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0291bee5cf4b14c291c650732faa166040e4c18a14731f9a930c1e87d3ec12debb"),
	key: hex("0000000000000000000000000000000000000000000000000000ade6d7ce3b9b", 48).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgdtUGWxHzvDi28MfR"),
	prize: .048,
	solvedAt: "2015-09-01 20:20:24",
	solveTime: 19793590,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .048), claim("39553513f731ae20f98f3307e863f0aecee9842f22273bb2ddfc0fb6ba481c5e", "2015-09-01 20:20:24", .048)]
});
//#endregion
//#region src/collections/b1000/49.ts
const b1000Puzzle49 = bitcoinPuzzle({
	id: "b1000/49",
	address: p2pkh("12CiUhYVTTH33w3SPUBqcpMoqnApAV4WCF", "0d2f533966c6578e1111978ca698f8add7fffdf3"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02591d682c3da4a2a698633bf5751738b67c343285ebdc3492645cb44658911484"),
	key: hex("000000000000000000000000000000000000000000000000000174176b015f4d", 49).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgejcjwprJ4MAYLw8e"),
	prize: .049,
	solvedAt: "2015-09-01 20:20:24",
	solveTime: 19793590,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .049), claim("39553513f731ae20f98f3307e863f0aecee9842f22273bb2ddfc0fb6ba481c5e", "2015-09-01 20:20:24", .049)]
});
//#endregion
//#region src/collections/b1000/50.ts
const b1000Puzzle50 = bitcoinPuzzle({
	id: "b1000/50",
	address: p2pkh("1MEzite4ReNuWaL5Ds17ePKt2dCxWEofwk", "de081b76f840e462fa2cdf360173dfaf4a976a47"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03f46f41027bbf44fafd6b059091b900dad41e6845b2241dc3254c7cdd3c5a16c6"),
	key: hex("00000000000000000000000000000000000000000000000000022bd43c2e9354", 50).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgfXBMYdNVA4EjUMzg"),
	prize: .05,
	solvedAt: "2015-09-01 20:20:24",
	solveTime: 19793590,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .05), claim("39553513f731ae20f98f3307e863f0aecee9842f22273bb2ddfc0fb6ba481c5e", "2015-09-01 20:20:24", .05)]
});
//#endregion
//#region src/collections/b1000/51.ts
const b1000Puzzle51 = bitcoinPuzzle({
	id: "b1000/51",
	address: p2pkh("1NpnQyZ7x24ud82b7WiRNvPm6N8bqGQnaS", "ef6419cffd7fad7027994354eb8efae223c2dbe7"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("028c6c67bef9e9eebe6a513272e50c230f0f91ed560c37bc9b033241ff6c3be78f"),
	key: hex("00000000000000000000000000000000000000000000000000075070a1a009d4", 51).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjgm9fa43QnU2CpULaK"),
	prize: .051,
	solvedAt: "2017-04-05 10:11:20",
	solveTime: 70041846,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .051), claim("70ee9ab241829a6f49ebf9f109e97f6e466d938e558bade1c5fe341310bc356e", "2017-04-05 10:11:20", .051)]
});
//#endregion
//#region src/collections/b1000/52.ts
const b1000Puzzle52 = bitcoinPuzzle({
	id: "b1000/52",
	address: p2pkh("15z9c9sVpu6fwNiK7dMAFgMYSK4GqsGZim", "36af659edbe94453f6344e920d143f1778653ae7"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0374c33bd548ef02667d61341892134fcf216640bc2201ae61928cd0874f6314a7"),
	key: hex("000000000000000000000000000000000000000000000000000efae164cb9e3c", 52).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjguYJTZsntce5oQQrh"),
	prize: .052,
	solvedAt: "2017-04-21 18:10:05",
	solveTime: 71452971,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .052), claim("b0df330141225a2253c375b7b6c36c0016a9633934295916df6b0fd31afb4a8b", "2017-04-21 18:10:05", .052)]
});
//#endregion
//#region src/collections/b1000/53.ts
const b1000Puzzle53 = bitcoinPuzzle({
	id: "b1000/53",
	address: p2pkh("15K1YKJMiJ4fpesTVUcByoz334rHmknxmT", "2f4870ef54fa4b048c1365d42594cc7d3d269551"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("020faaf5f3afe58300a335874c80681cf66933e2a7aeb28387c0d28bb048bc6349"),
	key: hex("00000000000000000000000000000000000000000000000000180788e47e326c", 53).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjh5SmqrUoK2mhwSYFV"),
	prize: .53,
	solvedAt: "2017-09-04 20:23:27",
	solveTime: 83211373,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .053),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .477),
		claim("0e343c3640fa8cc1f7a97556255f46a08b89bd7d1b62ca94b86b37e51835b3b3", "2017-09-04 20:23:27", .53)
	]
});
//#endregion
//#region src/collections/b1000/54.ts
const b1000Puzzle54 = bitcoinPuzzle({
	id: "b1000/54",
	address: p2pkh("1KYUv7nSvXx4642TKeuC2SNdTk326uUpFy", "cb66763cf7fde659869ae7f06884d9a0f879a092"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("034af4b81f8c450c2c870ce1df184aff1297e5fcd54944d98d81e1a545ffb22596"),
	key: hex("00000000000000000000000000000000000000000000000000236fb6d5ad1f43", 54).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjhHvuTMSDchRp5hktc"),
	prize: .54,
	solvedAt: "2017-11-16 11:04:22",
	solveTime: 89485028,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .054),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .486),
		claim("02e9c6ccae985a6485e633b56a084dae2a32736e5b866c3b9622db9d3c57078f", "2017-11-16 11:04:22", .54)
	]
});
//#endregion
//#region src/collections/b1000/55.ts
const b1000Puzzle55 = bitcoinPuzzle({
	id: "b1000/55",
	address: p2pkh("1LzhS3k3e9Ub8i2W1V8xQFdB8n2MYCHPCa", "db53d9bbd1f3a83b094eeca7dd970bd85b492fa2"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0385a30d8413af4f8f9e6312400f2d194fe14f02e719b24c3f83bf1fd233a8f963"),
	key: hex("000000000000000000000000000000000000000000000000006abe1f9b67e114", 55).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjidyYKE5NcJQZYvknA"),
	prize: .55,
	solvedAt: "2018-05-29 08:13:52",
	solveTime: 106236398,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .055),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .495),
		increase("0cec4460b09db31a00ff1475c32b6a02a89fde2ff89d8ff8fd79535a21474d90", "2018-03-11 04:50:13", 11515e-8),
		claim("ecc8c09284a6f9e6d52cccf7f8f4aef1d0c4a33984375dea4cea70923066078d", "2018-05-29 08:13:52", .55011515)
	]
});
//#endregion
//#region src/collections/b1000/56.ts
const b1000Puzzle56 = bitcoinPuzzle({
	id: "b1000/56",
	address: p2pkh("17aPYR1m6pVAacXg1PTDDU7XafvK1dxvhi", "48214c5969ae9f43f75070cea1e2cb41d5bdcccd"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("033f2db2074e3217b3e5ee305301eeebb1160c4fa1e993ee280112f6348637999a"),
	key: hex("000000000000000000000000000000000000000000000000009d18b63ac4ffdf", 56).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjjb65nDHeqyjiBaJXv"),
	prize: .56,
	solvedAt: "2018-09-08 05:45:09",
	solveTime: 115040275,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .056),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .504),
		claim("5317fdbea32034f8f983bd2324e99e5da593aaf3c4aed6425d8104dc3b8c77d2", "2018-09-08 05:45:09", .504)
	]
});
//#endregion
//#region src/collections/b1000/57.ts
const b1000Puzzle57 = bitcoinPuzzle({
	id: "b1000/57",
	address: p2pkh("15c9mPGLku1HuW9LRtBf4jcHVpBUt8txKz", "328660ef43f66abe2653fa178452a5dfc594c2a1"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02a521a07e98f78b03fc1e039bc3a51408cd73119b5eb116e583fe57dc8db07aea"),
	key: hex("00000000000000000000000000000000000000000000000001eb25c90795d61c", 57).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjqtiAvYTJzYEmqup7b"),
	prize: .57,
	solvedAt: "2018-11-08 01:03:19",
	solveTime: 120293765,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .057),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .513),
		claim("fd773819f5fb5d672d32bfe99e30af086e86c2c2b35dd7cfe337bf8960a96aa7", "2018-11-08 01:03:19", .57)
	]
});
//#endregion
//#region src/collections/b1000/58.ts
const b1000Puzzle58 = bitcoinPuzzle({
	id: "b1000/58",
	address: p2pkh("1Dn8NF8qDyyfHMktmuoQLGyjWmZXgvosXf", "8c2a6071f89c90c4dab5ab295d7729d1b54ea60f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0311569442e870326ceec0de24eb5478c19e146ecd9d15e4666440f2f638875f42"),
	key: hex("00000000000000000000000000000000000000000000000002c675b852189a21", 58).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYjv2kTamEYQT9BNC7o1"),
	prize: .58,
	solvedAt: "2018-12-03 06:03:22",
	solveTime: 122471768,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .058),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .522),
		claim("17d31de2bd300bc1bad430ec0db77ca27466bbb97bf03df6a3ff386d60e58996", "2018-12-03 06:03:22", .58)
	]
});
//#endregion
//#region src/collections/b1000/59.ts
const b1000Puzzle59 = bitcoinPuzzle({
	id: "b1000/59",
	address: p2pkh("1HAX2n9Uruu9YDt4cqRgYcvtGvZj1rbUyt", "b14ed3146f5b2c9bde1703deae9ef33af8110210"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0241267d2d7ee1a8e76f8d1546d0d30aefb2892d231cee0dde7776daf9f8021485"),
	key: hex("00000000000000000000000000000000000000000000000007496cbb87cab44f", 59).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYkHpsTBP19HvTFqiU6i"),
	prize: .59,
	solvedAt: "2019-02-11 22:39:32",
	solveTime: 128579538,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .059),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .531),
		claim("66cd4fd4b240df28c5f61c4c86865f57e5f4e203dc8ea36d520e553e61d96e04", "2019-02-11 22:39:32", .59)
	]
});
//#endregion
//#region src/collections/b1000/60.ts
const b1000Puzzle60 = bitcoinPuzzle({
	id: "b1000/60",
	address: p2pkh("1Kn5h2qpgw9mWE5jKpk8PP4qvvJ1QVy8su", "cdf8e5c7503a9d22642e3ecfc87817672787b9c5"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0348e843dc5b1bd246e6309b4924b81543d02b16c8083df973a89ce2c7eb89a10d"),
	key: hex("0000000000000000000000000000000000000000000000000fc07a1825367bbe", 60).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYkzijLsc5qE43yZ5eLV"),
	prize: .6,
	solvedAt: "2019-02-17 11:59:52",
	solveTime: 129059558,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .06),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .54),
		claim("6c08747ecd15904128c3f15f3bf47f6f365405da2661f17eb5119008807cee3e", "2019-02-17 11:59:52", .6)
	]
});
//#endregion
//#region src/collections/b1000/61.ts
const b1000Puzzle61 = bitcoinPuzzle({
	id: "b1000/61",
	address: p2pkh("1AVJKwzs9AskraJLGHAZPiaZcrpDr1U6AB", "68133e19b2dfb9034edf9830a200cfdf38c90cbd"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0249a43860d115143c35c09454863d6f82a95e47c1162fb9b2ebe0186eb26f453f"),
	key: hex("00000000000000000000000000000000000000000000000013c96a3742f64906", 61).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYmLDHsih379uP9zbHSD"),
	prize: .61,
	solvedAt: "2019-05-11 12:53:18",
	solveTime: 136233964,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .061),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .549),
		increase("cdae2da8fe4b18dc264e568a29e804f2b32529b8018a9d28e271ac7e9077c718", "2019-02-24 21:48:34", 793e-8),
		claim("481d2b7ceb253520336fbbe681126ae58d14ecd552320d88203b2e806e76358d", "2019-05-11 12:53:18", .61)
	]
});
//#endregion
//#region src/collections/b1000/62.ts
const b1000Puzzle62 = bitcoinPuzzle({
	id: "b1000/62",
	address: p2pkh("1Me6EfpwZK5kQziBwBfvLiHjaPGxCKLoJi", "e26646db84b0602f32b34b5a62ca3cae1f91b779"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03231a67e424caf7d01a00d5cd49b0464942255b8e48766f96602bdfa4ea14fea8"),
	key: hex("000000000000000000000000000000000000000000000000363d541eb611abee", 62).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYpCemuaUp7NigjvtJug"),
	prize: .62,
	solvedAt: "2019-09-08 10:51:01",
	solveTime: 146594627,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .062),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .558),
		increase("1377682be6c1b875153d7c2d5bceb9985cdf6b6d1054d96b20c4e8ccc7963195", "2019-06-11 10:21:45", 61e-6),
		increase("c6c7ec1a1435c9f049857fc8cf37ab14b90ee2a83e28e9bd059175ae17e955f8", "2019-06-20 19:31:16", 1e-5),
		increase("c725a765997cf82ca4a40cb2166f9ed2c2677e9ad9446112dd94920db7034a07", "2019-06-20 20:49:30", 1e-5),
		increase("9623ca8da4f10db5ca90a0673674571a3150e568cb82c2e2ad6ca55af77a67f9", "2019-06-20 21:20:44", 1e-5),
		claim("d96269bdbae871174f629f4ec136d8c2c99cb1a1db15d12903418dfc92df5465", "2019-09-08 10:51:01", .620091)
	]
});
//#endregion
//#region src/collections/b1000/63.ts
const b1000Puzzle63 = bitcoinPuzzle({
	id: "b1000/63",
	address: p2pkh("1NpYjtLira16LfGbGwZJ5JbDPh3ai9bjf4", "ef58afb697b094423ce90721fbb19a359ef7c50e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0365ec2994b8cc0a20d40dd69edfe55ca32a54bcbbaa6b0ddcff36049301a54579"),
	key: hex("0000000000000000000000000000000000000000000000007cce5efdaccf6808", 63).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qYv5Z9J7hv7VYYN3XL3Y"),
	prize: .63,
	solvedAt: "2019-07-12 12:26:39",
	solveTime: 141589165,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .063),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .567),
		increase("5738c12f1c607609b6a33b870981c79d67bbbe4e43bfdf0799f7efd5d866aac2", "2019-06-20 19:31:16", 1e-5),
		increase("c725a765997cf82ca4a40cb2166f9ed2c2677e9ad9446112dd94920db7034a07", "2019-06-20 20:49:30", 1e-5),
		increase("9623ca8da4f10db5ca90a0673674571a3150e568cb82c2e2ad6ca55af77a67f9", "2019-06-20 21:20:44", 1e-5),
		claim("195876f004cb9cfa4ff22f4d3df94feda86c5a481fde6979889ea568ac2ca4ac", "2019-07-12 12:26:39", .63003)
	]
});
//#endregion
//#region src/collections/b1000/64.ts
const b1000Puzzle64 = bitcoinPuzzle({
	id: "b1000/64",
	address: p2pkh("16jY7qLJnxb7CHZyqBP8qca9d51gAjyXQN", "3ee4133d991f52fdf6a25c9834e0745ac74248a4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03100611c54dfef604163b8358f7b7fac13ce478e02cb224ae16d45526b25d9d4d"),
	key: hex("000000000000000000000000000000000000000000000000f7051f27b09112d4", 64).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qZ6FxoaD5r1kYegmtbaT"),
	prize: .64,
	solvedAt: "2022-09-09 22:49:03",
	solveTime: 241418509,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .064),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .576),
		increase("c725a765997cf82ca4a40cb2166f9ed2c2677e9ad9446112dd94920db7034a07", "2019-06-20 20:49:30", 1e-5),
		increase("9623ca8da4f10db5ca90a0673674571a3150e568cb82c2e2ad6ca55af77a67f9", "2019-06-20 21:20:44", 1e-5),
		increase("ed53ace1d284e1b9c5b2058fd296ee7d5be43efd6ce87d0a03adfe039c171e28", "2019-10-31 00:45:03", 564e-8),
		increase("5815ecc9699c32adbfc77e2f7bd0e35c87e3ffeacd248cac7eb35452b49d508d", "2020-11-23 03:00:39", 1e-5),
		increase("e6e7ee7bcb9a9b616121faa56cdd6e8a1d9c5fd93a67b41c93c705d396b8ea26", "2020-12-08 18:48:04", 12e-5),
		increase("776b63fc5506eb23ec7aec5b89db0c51c228a3c592939af1a6f802faa97f5d13", "2020-12-20 05:03:18", 1e-5),
		increase("7696793c052f4ed3362a0036f8cb7aa11302c134f2e4af2eae933af54809969c", "2021-05-07 22:44:07", 2021e-8),
		increase("8058cbfcbe89688aaac3a48c65f461a3efa5e09c536b4c4211b4030f311588b3", "2021-08-29 11:30:32", 2e-5),
		increase("5ba85ff53e1c4816d96490d9b4ff06cd8b07751298a846e7579131c5973d348b", "2022-02-22 11:26:14", 696e-8),
		increase("07af703e54e326116144536a2da7fe732224cb07de96d99be9031b443e74a619", "2022-03-31 20:58:56", 101e-7),
		increase("294e3134d6fbb970131236ca947965b23b5bfb8e1e5eeb070b567f06a903f4e3", "2022-05-17 19:19:30", 642e-8),
		increase("a63f1b15dd736529b29f92b443bf401c41d190403923f8fc913d377c2acea1c4", "2022-06-01 00:14:56", 10026e-8),
		claim("9c1d797c34e3b04f9b721bac45fe3a410393bdd25d169bc62dcbca46b069fa9f", "2022-09-09 22:49:03", .64032959)
	]
});
//#endregion
//#region src/collections/b1000/65.ts
const b1000Puzzle65 = bitcoinPuzzle({
	id: "b1000/65",
	address: p2pkh("18ZMbwUFLMHoZBbfpCjUJQTCMCbktshgpe", "52e763a7ddc1aa4fa811578c491c1bc7fd570137"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0230210c23b1a047bc9bdbb13448e67deddc108946de6de639bcc75d47c0216b1b"),
	key: hex("000000000000000000000000000000000000000000000001a838b13505b26867", 65).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qZM21gaY8WN2CdwnTG57"),
	prize: .65,
	solvedAt: "2019-06-07 16:39:02",
	solveTime: 138580308,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .065),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .585),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("43bb89f7d16fb47fee3eaeee0fa26aa2d0d6874c8907b2eca4ec2420bf4a9dc3", "2019-06-07 16:39:02", .65)
	]
});
//#endregion
//#region src/collections/b1000/66.ts
const b1000Puzzle66 = bitcoinPuzzle({
	id: "b1000/66",
	address: p2pkh("13zb1hQbWVsc2S7ZTZnP2G4undNNpdh5so", "20d45a6a762535700ce9e0b216e31994335db8a5"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("024ee2be2d4e9f92d2f5a4a03058617dc45befe22938feed5b7a6b7282dd74cbdd"),
	key: hex("000000000000000000000000000000000000000000000002832ed74f2b5e35ee", 66).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qZfFoWMiwBt943V7CQeX"),
	prize: 6.6,
	solvedAt: "2024-09-12 22:59:39",
	solveTime: 304836745,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .066),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .594),
		increase("c725a765997cf82ca4a40cb2166f9ed2c2677e9ad9446112dd94920db7034a07", "2019-06-20 20:49:30", 1e-5),
		increase("9623ca8da4f10db5ca90a0673674571a3150e568cb82c2e2ad6ca55af77a67f9", "2019-06-20 21:20:44", 1e-5),
		increase("ab571acb61ec96a4759da551ae37a1fe5accbd353dfca3e1a57cb254e5e0e790", "2019-10-31 20:18:31", 666e-8),
		increase("33ea377a3c0aa2e10f498a41f746d7489e06bf9b6e45b406b817ee96e4cec96b", "2021-01-18 01:01:38", 195e-7),
		increase("4461b388764735edf0b8b35456846c251dc7e281a8837df42f684b4bfce91f72", "2022-09-25 04:13:35", 1e-5),
		increase("c1a490e56f7faea9c064fd30023647780d5b3fa330cd7ec10c60c513c3f36813", "2022-10-18 11:43:20", 1533e-8),
		increase("1602e46f048a7466db2f630f74e6f83a6e72fb2726067ac719c7de3ab784689c", "2022-10-31 14:29:20", 6e-6),
		increase("3615aa6fc46e190a9d542844172a105191c902402ff753c96f6bd591ea2aecad", "2022-11-19 16:31:43", 1e-5),
		increase("acdf413e69ab69a2628e50225096f14fab57483b1d908387e00d593d56abe425", "2023-02-23 03:23:43", 908e-8),
		increase("7cce2dde07daaa77a0c2159ae079cf56a1b9ca8196c0b122666d3d40d5314e22", "2023-03-01 22:38:23", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 5.94),
		increase("a453faa9ef528a3b7918f79f01c07c3fe93f2b8f3d193c89e29a69f40f53b577", "2023-04-27 04:47:38", 3526e-8),
		increase("b33947a7c57fc75ecf94bf4b8809ed0d8cc2c8c0ac0008cfe44c91ebd6854605", "2023-04-30 05:02:59", 1279e-8),
		increase("085fd326dc36377342bbe915533c3c94453875a4408ae9f9f60025e2793b98e1", "2023-05-03 14:39:54", 13364e-8),
		increase("236806fad5606e2a496b6671868f3d4efd77f3b4da7942322b62ebff3a00028b", "2023-07-27 19:04:45", 2869e-8),
		increase("cf7ad170e2f58aea83686095607b12a04cbef15679383a11c124d953bd2c5a6d", "2023-08-25 08:22:59", 749e-8),
		increase("f3db7c0088b6d2f357008854441cfab93583d4cc0d4dc026de0f158f7ce5ac9b", "2023-09-25 15:00:17", 3769e-8),
		increase("6a76cd295c5fe4037511c2e5c2945b99aa52e2fd41d014943c0a975e08a5ce17", "2024-02-19 11:23:46", 67e-6),
		increase("8da7b3599f9fec422ace5d290443c17f685d6e45ce89ca1ee0a334b711f10745", "2024-03-12 21:29:44", 66e-7),
		increase("8cc982de6db7539fa665840ff774d69807a9d85c01e17620205da67de995ea29", "2024-03-14 03:22:22", 1277e-8),
		increase("cff6de5c21176e8cb9d60fcf1e2a2d9a44b9267860126cfddee5d7fa39ab27e1", "2024-03-21 10:13:55", 6018e-8),
		increase("55571ca5e1f86c11a5ec5837aa1edf4262042b4b18379373585047ce8f8938cf", "2024-05-12 00:07:46", 546e-8),
		increase("acdeeb926e2eacd19024867cd7df0b4339c4940687c8562853ef499683f0a064", "2024-05-18 14:37:26", 812e-7),
		increase("b6064fe616abb0221da96652bbdce82b545e4069084cdcdb5cad717b2f301bd2", "2024-06-27 20:23:46", 1629e-8),
		increase("7e8c361a44646e7016d316ce777f838f15cd1cf7440684e884bf37c28f97a642", "2024-07-14 01:09:57", 8382e-8),
		increase("4bac263083823b95b8cac1ece40e5c288bb084eb94efba1b2d73b6dcb6ac30e3", "2024-07-14 05:10:53", 6e-6),
		increase("95dd4f8609851cd7477a5b2e8744a18b7e24e9c8adcb964a4dcaa6e360f17690", "2024-07-25 13:54:46", 66e-7),
		increase("25f02f5997e30cacce3efda3036803fec56c41e96634551ea814a93075a675b4", "2024-07-25 15:11:25", 66e-7),
		increase("0c10efa88389fd8d3ec14930270a1a5bfaab55488e0014cbec092e42a01ab416", "2024-08-03 20:47:01", 16e-6),
		increase("1e298e15cc35a3b195e79acc602cd3e1c503c616ba1bf3a19e1cd0feb1e8db71", "2024-08-19 06:46:05", 5e-4),
		increase("1384102b7955d1c56a2501641d619fccc253a2270003ac6a1d42ad0fde3bb8d7", "2024-08-19 10:45:37", 15e-6),
		increase("619e8eca7bf5ce834f5cee2f49c6cbf4e32a8ec697f49230172691ef1686c024", "2024-09-08 12:46:11", 1448e-8),
		claim("57a88f47e4c047740b782a5562fca143ce85de0373cbff3a7d406e9ae7fc2f5f", "2024-09-12 22:59:39", 5.94)
	],
	solver: party(void 0, { addresses: ["bc1qpkp47q5cucrvnyepsdnjcv2kzyav5ze0ta7n67"] })
});
//#endregion
//#region src/collections/b1000/67.ts
const b1000Puzzle67 = bitcoinPuzzle({
	id: "b1000/67",
	address: p2pkh("1BY8GQbnueYofwSuFAT3USAhGjPrkxDdW9", "739437bb3dd6d1983e66629c5f08c70e52769371"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0212209f5ec514a1580a2937bd833979d933199fc230e204c6cdc58872b7d46f75"),
	key: hex("00000000000000000000000000000000000000000000000730fc235c1942c1ae", 67).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qbP2K5cm35XKMND1X1KW"),
	prize: 6.7,
	solvedAt: "2025-02-21 01:41:01",
	solveTime: 318756827,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .067),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .603),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 6.03),
		increase("63da7a056b214b7de07511366662a889cc916dde2b7421fc4606bc1ed63e6fc6", "2023-09-25 15:00:17", 3769e-8),
		increase("55571ca5e1f86c11a5ec5837aa1edf4262042b4b18379373585047ce8f8938cf", "2024-05-12 00:07:46", 546e-8),
		increase("69888f5e55d414b8de65f3a9307a1f414d7035cf9142239045300ce018984bd4", "2024-09-24 16:44:24", 3703e-8),
		increase("ee5bf15d6e65f87353d46cd084b4f3052d8315c6a157ef757acff58f8b5b2429", "2024-10-17 00:54:49", 2e-5),
		increase("d26e3fdad584be13a085094c0668a61f84326a5f9ec316baaf2ce7931b8a8863", "2024-10-21 01:11:34", 678e-8),
		increase("22e955db5c02e10f89045df063af7c320b8e813916cb974d4452fd5eed57687a", "2025-01-28 07:27:07", 6e-6),
		increase("354a780bb64d0c953262389833531c32e45a6e041fddff43babf0f7360c7adfb", "2025-02-05 09:09:28", 398e-8),
		increase("d528fad306f89d7e2cafc8474dc9c1579bd4ae2f9a4f3f19c7a30fef6410d5b4", "2025-02-11 14:13:02", 547e-8),
		increase("222f724a59f4bb8e3d6ed81bf07a13a65bed21b2d33843d2654e221bdba8f7ce", "2025-02-11 14:20:07", 1e-5),
		claim("0be77ec8bec331da8750c8b715085c6cf6c374ca31f829a515c62b9846e32986", "2025-02-21 01:41:01", 6.70013241)
	],
	solver: party(void 0, { addresses: ["bc1qfk357t8n045f8mwx672rx2re4pftm5gmjzdwq7"] })
});
//#endregion
//#region src/collections/b1000/68.ts
const b1000Puzzle68 = bitcoinPuzzle({
	id: "b1000/68",
	address: p2pkh("1MVDYgVaSN6iKKEsbzRUAYFrYJadLYZvvZ", "e0b8a2baee1b77fc703455f39d51477451fc8cfc"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("031fe02f1d740637a7127cdfe8a77a8a0cfc6435f85e7ec3282cb6243c0a93ba1b"),
	key: hex("00000000000000000000000000000000000000000000000bebb3940cd0fc1491", 68).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qd7sDG4F2sdMtzNe8y2U"),
	prize: 6.8,
	solvedAt: "2025-04-06 22:52:42",
	solveTime: 322634728,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .068),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .612),
		increase("65264bade4a3cf484d649b058a6482fc66bbf3b710d342c83fdf311e97567b05", "2023-03-26 00:46:41", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 6.12),
		increase("e2d8d24e4ce591bebc0dd92c55596d4e6f21e38ce4118de9625cad351a732ce5", "2023-09-25 15:00:17", 3768e-8),
		increase("55571ca5e1f86c11a5ec5837aa1edf4262042b4b18379373585047ce8f8938cf", "2024-05-12 00:07:46", 546e-8),
		increase("82663b99c18c61a81515342df76ad42560d9c3a91bdc5695830a114c874e94b1", "2025-01-28 07:26:42", 6e-6),
		increase("d8ac1247594800c6de2cf8fe72bf0a8431016af708a741b46c753a16c9a855b3", "2025-02-04 12:20:30", 1e-5),
		increase("2ae40c9480cd4608754636bf14ae0b978e589b59f38f9e48a21f03bd084ce622", "2025-03-06 21:44:48", 1e-8),
		increase("6907f589ffc4eb2889f154c292c3ae54cb046b395066485d6d598dddd88e38d0", "2025-03-07 06:51:25", 22e-6),
		increase("5be41d92b4a9829e2555cf7389dfc8f62209a1ff7f60bae5634518f5287d881f", "2025-03-16 03:24:47", 1e-8),
		increase("42cfb3573cdb540cffdca9376802234bf04e843c1dfaae9a877447c57626e286", "2025-03-22 03:10:27", 833e-8),
		increase("0f58191b0bedc574e0ca12026f66066f6a919aa4687d7216b89812ca64eaa5bb", "2025-03-28 20:09:27", 8e-6),
		increase("0e0fe0335638be35190b4b251d2ae67579feb5a14774cbcd4180b40b9a793a3c", "2025-03-29 01:18:50", 666e-8),
		increase("aff11a074048fba3b545f1498d0b0d32dd2f2309864deb4550d4dd29727324b4", "2025-03-29 11:13:43", 775e-8),
		increase("017cfc42405a2dae6417b9137e452268f1d936ef7410c1b5e387dee755387edb", "2025-03-29 16:41:47", 647e-8),
		increase("e3b4d2f6971099039b7b47869bdc2217fc37119bf98fbe2e44be85cc29c133c1", "2025-03-30 00:50:59", 775e-8),
		increase("4328caeff6a8679a6a64e9b835d3c08ab26554c4b89042c77581f7a6904f0eb9", "2025-03-30 01:23:03", 783e-8),
		increase("47e20f8b984c3bf2740ab724204d3fe74ce8f1fc68f0060967ef7d94e0e16504", "2025-03-30 01:23:03", 771e-8),
		increase("285a933772c91d5202225015ed6fc9f8a24f3140042a0893dead42ce140e4e14", "2025-04-03 06:38:53", 1e-8),
		claim("a5635eb2205bd3024e55156ee353110415829d1c6bc947f42bfa162488b0eb08", "2025-04-06 22:52:42", 6.80015167)
	],
	solver: party(void 0, { addresses: ["bc1qfwpccz2udt3efk7y2wt9l44h34cs5yevjc80lk"] })
});
//#endregion
//#region src/collections/b1000/69.ts
const b1000Puzzle69 = bitcoinPuzzle({
	id: "b1000/69",
	address: p2pkh("19vkiEajfhuZ8bs8Zu2jgmC6oqZbWqhxhG", "61eb8a50c86b0584bb727dd65bed8d2400d6d5aa"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("024babadccc6cfd5f0e5e7fd2a50aa7d677ce0aa16fdce26a0d0882eed03e7ba53"),
	key: hex("0000000000000000000000000000000000000000000000101d83275fb2bc7e0c", 69).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qefJjCmLAPHbQ4x7D9Qy"),
	prize: 6.9,
	solvedAt: "2025-04-30 14:45:54",
	solveTime: 324679120,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .069),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .621),
		increase("0401d3fd3016076ac5a81dc51b3b6198375ae70c3e7b63be2f33ae9469b7527e", "2022-04-01 06:05:22", 547e-8),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 6.21),
		increase("a9334d335e59aa30832d57641085d0ff4c61a26fc16c4bed22368b0659539463", "2023-09-25 15:00:17", 3768e-8),
		increase("55571ca5e1f86c11a5ec5837aa1edf4262042b4b18379373585047ce8f8938cf", "2024-05-12 00:07:46", 546e-8),
		increase("e4d9ea3521786bc65afaa9150935146d4068c8638bde45e76c9d09462f19da9b", "2024-07-21 16:43:01", 82e-6),
		increase("598d68ece8df8ca9baf6de361ce8c40bb7956342348d569f219d65e5725b627c", "2025-01-28 07:27:07", 6e-6),
		claim("a52c5046f3097a8c2bd3b9889df2fb47b104d47a16cc679d3357feec003db753", "2025-04-30 14:45:54", 6.9)
	],
	solver: party(void 0, { addresses: ["15g7XHM6u921DvvPrgguxYkxDL8ruPGHXZ"] })
});
//#endregion
//#region src/collections/b1000/70.ts
const b1000Puzzle70 = bitcoinPuzzle({
	id: "b1000/70",
	address: p2pkh("19YZECXj3SxEZMoUeJ1yiPsw8xANe7M7QR", "5db8cda53a6a002db10365967d7f85d19e171b10"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0290e6900a58d33393bc1097b5aed31f2e4e7cbd3e5466af958665bc0121248483"),
	key: hex("0000000000000000000000000000000000000000000000349b84b6431a6c4ef1", 70).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3qt5RQNhFCn1r58in2E78"),
	prize: .7,
	solvedAt: "2019-06-09 17:08:45",
	solveTime: 138754891,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .07),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .63),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("482232a3d21b7062d1aaf88a63466fd00eabcb248ae8b92aae82e4bb833afcd7", "2019-06-09 17:08:45", .7)
	],
	solver: party(void 0, { addresses: ["3MpeFYTuwfrxSnUXNmTnY3XTgvhPp5k7vF"] })
});
//#endregion
//#region src/collections/b1000/71.ts
const b1000Puzzle71 = bitcoinPuzzle({
	id: "b1000/71",
	address: p2pkh("1PWo3JeB9jrGwfHDNpdGK54CRas7fsVzXU", "f6f5431d25bbf7b12e8add9af5e3475c44a0a5b8"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(71),
	prize: 7.100226,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .071),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .639),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 6.39),
		increase("5863063e1fdc2ef84cbb3cea03181faec9e62356a56dc330e7511f67ec50d610", "2023-09-25 15:00:17", 377e-7),
		increase("8c75b040d6f335cd1965b205938435baa6bb1b8a2b00038f71d991fd3c7dc0b7", "2025-01-28 02:11:50", 6e-6),
		increase("b30914607fed925b42a87004ed3b373bd413ac35302d007f28ffbb738c63245e", "2025-05-03 09:59:35", 1e-5),
		increase("076d820e3100580012a1bcca15987c0d8638cae912f1f4421f05e97cbcdec3b9", "2025-05-19 18:56:09", 1e-8),
		increase("e29e1a2200867cbd886a42c8222f0dee1a53b83aa577df5e477d11e3fa9e90cc", "2025-05-21 10:01:44", 888e-7),
		increase("72fa88fe21d2cb40c1af0a3022d4e5736ae1c66c6f1afe72463e1791706629c5", "2025-07-30 09:32:34", 1e-5),
		increase("966c854ce03054ef38f6fdf5ee9a746f03bb34d2ec86101e214d22b2f15b0f0f", "2025-08-22 06:05:53", 1767e-8),
		increase("dc895ad8b1eb570560326bd0f9c8504304cf03f51c0ce2a753fc4cf29108d24b", "2025-09-01 21:47:45", 71e-7),
		increase("c03df28a719a110c50b51e92a0831c28433d6b12180a94e63c4c519b28654e1b", "2025-09-02 21:04:37", 898e-8),
		increase("9540c7d4ca42c32cafa643f4dd3f0a4c3beca2fc3c585cd980f474acb6a0267c", "2025-09-03 02:48:52", 1e-5),
		increase("8aa20456d64c7969d0546cd819437275e78d9bcbc692e93b26129faa98de5cd7", "2025-10-07 08:31:00", 2e-8),
		increase("2a18ccf613b076d633099a4da35fd7f72bc3c2a87a2f72a111176dc64271cc11", "2025-10-18 00:18:40", 1e-5),
		increase("eefa0ac5426b7b6df98d7d85d172d7e42cb714c649ac8fb9629e5571ee7dd78f", "2025-12-13 13:35:31", 1941e-8),
		increase("a2808acb455f636dc988186219d025e6507bd80640b0056b46583232aee7cfa5", "2025-12-14 21:33:17", 1e-8)
	]
});
//#endregion
//#region src/collections/b1000/72.ts
const b1000Puzzle72 = bitcoinPuzzle({
	id: "b1000/72",
	address: p2pkh("1JTK7s9YVYywfm5XUH7RNhHJH1LshCaRFR", "bf7413e8df4e7a34ce9dc13e2f2648783ec54adb"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(72),
	prize: 7.200144,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .072),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .648),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 6.48),
		increase("7d7dc5027ad971387295921620df609642fb4040a782a6b795be71c1e821ae93", "2023-09-25 15:00:17", 3779e-8),
		increase("caa959d2e425bd209e5ae73348b247716c71e56b8216aeccf7685733edd08631", "2025-01-28 07:27:07", 6e-6),
		increase("4b7c35b7ca546193090d58aaf4746f2d5c08fa024bab23f13d8aff3d7a15e030", "2025-08-06 12:50:58", 1e-4)
	]
});
//#endregion
//#region src/collections/b1000/73.ts
const b1000Puzzle73 = bitcoinPuzzle({
	id: "b1000/73",
	address: p2pkh("12VVRNPi4SJqUTsp6FmqDqY5sGosDtysn4", "105b7f253f0ebd7843adaebbd805c944bfb863e4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(73),
	prize: 7.300138,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .073),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .657),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 6.57),
		increase("cd85afbaa9901d8ede400248713942ff56cfe92806500940624b671f947f508b", "2023-09-25 15:00:17", 3777e-8),
		increase("d1824b78030f9d670b2e8aaedd1cc9b042951f96a59ad59790a35917bfbdfc54", "2025-01-27 14:10:18", 6e-6),
		increase("d39bfb73aa05305025c7179d0477201403219556d8d56c7d038c934a08e85e91", "2025-11-24 09:49:26", 9472e-8)
	]
});
//#endregion
//#region src/collections/b1000/74.ts
const b1000Puzzle74 = bitcoinPuzzle({
	id: "b1000/74",
	address: p2pkh("1FWGcVDK3JGzCC3WtkYetULPszMaK2Jksv", "9f1adb20baeacc38b3f49f3df6906a0e48f2df3d"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(74),
	prize: 7.40005,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .074),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .666),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 6.66),
		increase("49548037c2bc4a22da68dd097be67d98a1e8f47aeaaac6fb92751f755e7d89eb", "2023-09-25 15:00:17", 3777e-8),
		increase("480f8e96b46315d494fecc06f035e782179e5d9aae7e7417be55c63ff96f06e8", "2025-01-28 03:11:55", 6e-6),
		increase("89993b4ff06bc6ee94af5b7e78888cbcbdefa38335a53342e4d371f70fa472e6", "2025-02-10 06:05:27", 6e-6)
	]
});
//#endregion
//#region src/collections/b1000/75.ts
const b1000Puzzle75 = bitcoinPuzzle({
	id: "b1000/75",
	address: p2pkh("1J36UjUByGroXcCvmj13U6uwaVv9caEeAt", "badf8b0d34289e679ec65c6c61d3a974353be5cf"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03726b574f193e374686d8e12bc6e4142adeb06770e0a2856f5e4ad89f66044755"),
	key: hex("0000000000000000000000000000000000000000000004c5ce114686a1336e07", 75).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZi3yHuxB7NfERRuDTNy2kbr"),
	prize: .75,
	solvedAt: "2019-06-10 21:05:57",
	solveTime: 138855523,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .075),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .675),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("e1a5d5ac5db02801828ec79e6c94fa724525eaa0f6f7fd303dc14a1e9d0f4c64", "2019-06-10 21:05:57", .75)
	]
});
//#endregion
//#region src/collections/b1000/76.ts
const b1000Puzzle76 = bitcoinPuzzle({
	id: "b1000/76",
	address: p2pkh("1DJh2eHFYQfACPmrvpyWc8MSTYKh7w9eRF", "86f9fea5cdecf033161dd2f8f8560768ae0a6d14"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(76),
	prize: 7.6,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .076),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .684),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 6.84)
	]
});
//#endregion
//#region src/collections/b1000/77.ts
const b1000Puzzle77 = bitcoinPuzzle({
	id: "b1000/77",
	address: p2pkh("1Bxk4CQdqL9p22JEtDfdXMsng1XacifUtE", "783c138ac81f6a52398564bb17455576e8525b29"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(77),
	prize: 7.700024,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .077),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .693),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 6.93),
		increase("8c161394a9cd1f201b0f6d4898cb5cfdff9399f618eee6c1ddf1b76b56e96e71", "2023-11-29 09:47:58", 1826e-8),
		increase("599bfd6ded754b082dcff0eec969a436ffa9cc888ac515dfe2d5ad4fa96f287f", "2025-01-27 18:29:28", 6e-6)
	]
});
//#endregion
//#region src/collections/b1000/78.ts
const b1000Puzzle78 = bitcoinPuzzle({
	id: "b1000/78",
	address: p2pkh("15qF6X51huDjqTmF9BJgxXdt1xcj46Jmhb", "35003c3ef8759c92092f8488fca59a042859018c"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(78),
	prize: 7.8,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .078),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .702),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 7.02)
	]
});
//#endregion
//#region src/collections/b1000/79.ts
const b1000Puzzle79 = bitcoinPuzzle({
	id: "b1000/79",
	address: p2pkh("1ARk8HWJMn8js8tQmGUJeQHjSE7KRkn2t8", "67671d5490c272e3ab7ddd34030d587738df33da"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(79),
	prize: 7.9,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .079),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .711),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 7.11)
	]
});
//#endregion
//#region src/collections/b1000/80.ts
const b1000Puzzle80 = bitcoinPuzzle({
	id: "b1000/80",
	address: p2pkh("1BCf6rHUW6m3iH2ptsvnjgLruAiPQQepLe", "6fe5a36eef0684af0b91f3b6cfc972d68c4f6fab"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("037e1238f7b1ce757df94faa9a2eb261bf0aeb9f84dbf81212104e78931c2a19dc"),
	key: hex("00000000000000000000000000000000000000000000ea1a5c66dcc11b5ad180", 80).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZiAPRB6KvN7FnKsw69PP7vW"),
	prize: .8,
	solvedAt: "2019-06-11 11:08:53",
	solveTime: 138906099,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .08),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .72),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("bb05d206d64e20c706a7da14cd49b4f80d0c92995db193428ebda753e578ce79", "2019-06-11 11:08:53", .8)
	]
});
//#endregion
//#region src/collections/b1000/81.ts
const b1000Puzzle81 = bitcoinPuzzle({
	id: "b1000/81",
	address: p2pkh("15qsCm78whspNQFydGJQk5rexzxTQopnHZ", "351e605fac813965951ba433b7c2956bf8ad95ce"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(81),
	prize: 8.100015,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .081),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .729),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 7.29),
		increase("3f83b6358b828308e0e64bca18b727c0169636519ecb6643118c9a68d302b9e2", "2025-10-14 12:07:24", 15e-6)
	]
});
//#endregion
//#region src/collections/b1000/82.ts
const b1000Puzzle82 = bitcoinPuzzle({
	id: "b1000/82",
	address: p2pkh("13zYrYhhJxp6Ui1VV7pqa5WDhNWM45ARAC", "20d28d4e87543947c7e4913bcdceaa16e2f8f061"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(82),
	prize: 8.2,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .082),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .738),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 7.38)
	]
});
//#endregion
//#region src/collections/b1000/83.ts
const b1000Puzzle83 = bitcoinPuzzle({
	id: "b1000/83",
	address: p2pkh("14MdEb4eFcT3MVG5sPFG4jGLuHJSnt1Dk2", "24cef184714bbd030833904f5265c9c3e12a95a2"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(83),
	prize: 8.30002,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .083),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .747),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 7.47),
		increase("cead5b26ed54835eeb0ac603c983a9c052512eb5d2655e6bfb60e6a8e3fb74d9", "2024-12-05 00:52:40", 546e-8),
		increase("2d87bb6d81ae091a0c07a69131c404c32b68d55070d913a41263389a1f5a244b", "2025-10-28 12:50:52", 15e-6)
	]
});
//#endregion
//#region src/collections/b1000/84.ts
const b1000Puzzle84 = bitcoinPuzzle({
	id: "b1000/84",
	address: p2pkh("1CMq3SvFcVEcpLMuuH8PUcNiqsK1oicG2D", "7c99ce73e19f9fbfcce4825ae88261e2b0b0b040"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(84),
	prize: 8.400015,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .084),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .756),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 7.56),
		increase("99e69ed74aa55f1f92e946909dd2f7e7b488721e3b82aee27fe82f30aef47d0e", "2025-10-28 12:03:12", 15e-6)
	]
});
//#endregion
//#region src/collections/b1000/85.ts
const b1000Puzzle85 = bitcoinPuzzle({
	id: "b1000/85",
	address: p2pkh("1Kh22PvXERd2xpTQk3ur6pPEqFeckCJfAr", "cd03c1e6268ce9b89e3c3eeab8d0f1b6e8cac281"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0329c4574a4fd8c810b7e42a4b398882b381bcd85e40c6883712912d167c83e73a"),
	key: hex("00000000000000000000000000000000000000000011720c4f018d51b8cebba8", 85).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrZkCnRjpBspr8M5K8YnUtDNa"),
	prize: .85,
	solvedAt: "2019-06-17 00:09:39",
	solveTime: 139384945,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .085),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .765),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("bb26e67de6f1b67de29155b6fcd51aa459382803d9b3142091b0373abccc9f81", "2019-06-17 00:09:39", .85)
	]
});
//#endregion
//#region src/collections/b1000/86.ts
const b1000Puzzle86 = bitcoinPuzzle({
	id: "b1000/86",
	address: p2pkh("1K3x5L6G57Y494fDqBfrojD28UJv4s5JcK", "c60111ed3d63b49665747b0e31eb382da5193535"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(86),
	prize: 8.6,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .086),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .774),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 7.74)
	]
});
//#endregion
//#region src/collections/b1000/87.ts
const b1000Puzzle87 = bitcoinPuzzle({
	id: "b1000/87",
	address: p2pkh("1PxH3K1Shdjb7gSEoTX7UPDZ6SH4qGPrvq", "fbc708d671c03e26661b9c08f77598a529858b5e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(87),
	prize: 8.7,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .087),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .783),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 7.83)
	]
});
//#endregion
//#region src/collections/b1000/88.ts
const b1000Puzzle88 = bitcoinPuzzle({
	id: "b1000/88",
	address: p2pkh("16AbnZjZZipwHMkYKBSfswGWKDmXHjEpSf", "38a968fdfb457654c51bcfc4f9174d6ee487bb41"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(88),
	prize: 8.8,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .088),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .792),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 7.92)
	]
});
//#endregion
//#region src/collections/b1000/89.ts
const b1000Puzzle89 = bitcoinPuzzle({
	id: "b1000/89",
	address: p2pkh("19QciEHbGVNY4hrhfKXmcBBCrJSBZ6TaVt", "5c3862203d1e44ab3af441503e22db97b1c5097e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(89),
	prize: 8.9,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .089),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .801),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 8.01)
	]
});
//#endregion
//#region src/collections/b1000/90.ts
const b1000Puzzle90 = bitcoinPuzzle({
	id: "b1000/90",
	address: p2pkh("1L12FHH2FHjvTviyanuiFVfmzCy46RRATU", "d06b6e206691295ec345782d7ea0686969d8674b"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("035c38bd9ae4b10e8a250857006f3cfd98ab15a6196d9f4dfd25bc7ecc77d788d5"),
	key: hex("000000000000000000000000000000000000000002ce00bb2136a445c71e85bf", 90).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVrbEiEhLWVU4Yn1RCfnX51KrT"),
	prize: .9,
	solvedAt: "2019-07-01 18:09:22",
	solveTime: 140659328,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .09),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .81),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("93037990e3739041347cb63563731c0a302d856e21c2c46b7ff491a2ff1ba9fe", "2019-07-01 18:09:22", .9)
	]
});
//#endregion
//#region src/collections/b1000/91.ts
const b1000Puzzle91 = bitcoinPuzzle({
	id: "b1000/91",
	address: p2pkh("1EzVHtmbN4fs4MiNk3ppEnKKhsmXYJ4s74", "9978f61b92d16c5f1a463a0995df70da1f7a7d2a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(91),
	prize: 9.1,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .091),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .819),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 8.19)
	]
});
//#endregion
//#region src/collections/b1000/92.ts
const b1000Puzzle92 = bitcoinPuzzle({
	id: "b1000/92",
	address: p2pkh("1AE8NzzgKE7Yhz7BWtAcAAxiFMbPo82NB5", "6534b31208fe6e100d29f9c9c75aac8bf06fbb38"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(92),
	prize: 9.2,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .092),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .828),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 8.28)
	]
});
//#endregion
//#region src/collections/b1000/93.ts
const b1000Puzzle93 = bitcoinPuzzle({
	id: "b1000/93",
	address: p2pkh("17Q7tuG2JwFFU9rXVj3uZqRtioH3mx2Jad", "463013cd41279f2fd0c31d0a16db3972bfffac8d"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(93),
	prize: 9.3,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .093),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .837),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 8.37)
	]
});
//#endregion
//#region src/collections/b1000/94.ts
const b1000Puzzle94 = bitcoinPuzzle({
	id: "b1000/94",
	address: p2pkh("1K6xGMUbs6ZTXBnhw1pippqwK6wjBWtNpL", "c6927a00970d0165327d0a6db7950f05720c295c"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(94),
	prize: 9.4,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .094),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .846),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 8.46)
	]
});
//#endregion
//#region src/collections/b1000/95.ts
const b1000Puzzle95 = bitcoinPuzzle({
	id: "b1000/95",
	address: p2pkh("19eVSDuizydXxhohGh8Ki9WY9KsHdSwoQC", "5ed822125365274262191d2b77e88d436dd56d88"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02967a5905d6f3b420959a02789f96ab4c3223a2c4d2762f817b7895c5bc88a045"),
	key: hex("0000000000000000000000000000000000000000527a792b183c7f64a0e8b1f4", 95).wif("KwDiBf89QgGbjEhKnhXJuH7LrciVsLfMYB8ydZ3QXMqEra1sapfT"),
	prize: .95,
	solvedAt: "2019-07-06 06:53:41",
	solveTime: 141050787,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .095),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .855),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("2b46d8d754b712c0c481185f07fa7b11100fe48f807069fc2e0779735d81c99e", "2019-07-06 06:53:41", .95)
	]
});
//#endregion
//#region src/collections/b1000/96.ts
const b1000Puzzle96 = bitcoinPuzzle({
	id: "b1000/96",
	address: p2pkh("15ANYzzCp5BFHcCnVFzXqyibpzgPLWaD8b", "2da63cbd251d23c7b633cb287c09e6cf888b3fe4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(96),
	prize: 9.600006,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .096),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .864),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 8.64),
		increase("4fc70c0b7d7ad5a07e8841eb3e6e724bac7b94c59b86b8844c2e13575a2b8901", "2025-04-07 14:14:43", 6e-6)
	]
});
//#endregion
//#region src/collections/b1000/97.ts
const b1000Puzzle97 = bitcoinPuzzle({
	id: "b1000/97",
	address: p2pkh("18ywPwj39nGjqBrQJSzZVq2izR12MDpDr8", "578d94dc6f40fff35f91f6fba9b71c46b361dff2"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(97),
	prize: 9.700026,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .097),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .873),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 8.73),
		increase("41ea4b706003301ad5481e7a15125fa056a0179aa2daf774477b4afc44415194", "2025-10-23 08:05:49", 2613e-8)
	]
});
//#endregion
//#region src/collections/b1000/98.ts
const b1000Puzzle98 = bitcoinPuzzle({
	id: "b1000/98",
	address: p2pkh("1CaBVPrwUxbQYYswu32w7Mj4HR4maNoJSX", "7eefddd979a1d6bb6f29757a1f463579770ba566"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(98),
	prize: 9.8,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .098),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .882),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 8.82)
	]
});
//#endregion
//#region src/collections/b1000/99.ts
const b1000Puzzle99 = bitcoinPuzzle({
	id: "b1000/99",
	address: p2pkh("1JWnE6p6UN7ZJBN7TtcbNDoRcjFtuDWoNL", "c01bf430a97cbcdaedddba87ef4ea21c456cebdb"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(99),
	prize: 9.912573,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .099),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .891),
		increase("cc3fb8769d4e928dab2f5ddbb65838ada2bc0d4e33cfd933d8a1a09fc4b6fa7e", "2022-12-13 23:51:04", 94933e-8),
		increase("17324bb2efbfa6826d6923f580751f28d8c5297f262a764e27d62bc4e9ba5b68", "2023-01-23 02:46:23", .00189209),
		increase("7de20a1b73abad37d2af5ced79297f33b38f724ef4477901765ddbfb740cc834", "2023-02-16 02:52:13", 69016e-8),
		increase("b425616ced3391587a8f778c36a949336c0717c62db71953a658bc16a8c7f748", "2023-02-16 13:39:42", .0090418),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 8.91)
	]
});
//#endregion
//#region src/collections/b1000/100.ts
const b1000Puzzle100 = bitcoinPuzzle({
	id: "b1000/100",
	address: p2pkh("1KCgMv8fo2TPBpddVi9jqmMmcne9uSNJ5F", "c7a7b23f6bd98b8aaf527beb724dda9460b1bc6e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03d2063d40402f030d4cc71331468827aa41a8a09bd6fd801ba77fb64f8e67e617"),
	key: hex("000000000000000000000000000000000000000af55fc59c335c8ec67ed24826", 100).wif("KwDiBf89QgGbjEhKnhXJuH7LrciWJvjTPYdp4sSLwstc63avmfRA"),
	prize: 1,
	solvedAt: "2019-07-08 04:57:04",
	solveTime: 141216590,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .1),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .9),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("d4087636f7c54d382164e4cd9548a1bad6c603664268f74537b6aed8a6371704", "2019-07-08 04:57:04", 1)
	]
});
//#endregion
//#region src/collections/b1000/101.ts
const b1000Puzzle101 = bitcoinPuzzle({
	id: "b1000/101",
	address: p2pkh("1CKCVdbDJasYmhswB6HKZHEAnNaDpK7W4n", "7c1a77205c03b9909663b2034faa0b544e6bc96b"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(101),
	prize: 10.1,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .101),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .909),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 9.09)
	]
});
//#endregion
//#region src/collections/b1000/102.ts
const b1000Puzzle102 = bitcoinPuzzle({
	id: "b1000/102",
	address: p2pkh("1PXv28YxmYMaB8zxrKeZBW8dt2HK7RkRPX", "f72b812932f6d7102233971d65cec0a22b89e136"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(102),
	prize: 10.2,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .102),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .918),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 9.18)
	]
});
//#endregion
//#region src/collections/b1000/103.ts
const b1000Puzzle103 = bitcoinPuzzle({
	id: "b1000/103",
	address: p2pkh("1AcAmB6jmtU6AiEcXkmiNE9TNVPsj9DULf", "695fd6dcf33f47166b25de968b2932b351b0afc4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(103),
	prize: 10.3,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .103),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .927),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 9.27)
	]
});
//#endregion
//#region src/collections/b1000/104.ts
const b1000Puzzle104 = bitcoinPuzzle({
	id: "b1000/104",
	address: p2pkh("1EQJvpsmhazYCcKX5Au6AZmZKRnzarMVZu", "93022af9a38f3ebb0c3f15dd1c83f8fadaf64e74"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(104),
	prize: 10.400016,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .104),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .936),
		increase("a83225cc95582f66fb42d285c64c52a6a6b6b2cec715e2429c67e3f3243071d0", "2023-02-02 21:40:21", 6e-6),
		increase("123c8804d6d28510c7c11a1b56ea36b4caa1e86f7e6edaf64ee65d16bf9fad67", "2023-02-04 01:25:54", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 9.36)
	]
});
//#endregion
//#region src/collections/b1000/105.ts
const b1000Puzzle105 = bitcoinPuzzle({
	id: "b1000/105",
	address: p2pkh("1CMjscKB3QW7SDyQ4c3C3DEUHiHRhiZVib", "7c957db6fdd0733bb83bc6d6d747711263ba50b0"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03bcf7ce887ffca5e62c9cabbdb7ffa71dc183c52c04ff4ee5ee82e0c55c39d77b"),
	key: hex("000000000000000000000000000000000000016f14fc2054cd87ee6396b33df3", 105).wif("KwDiBf89QgGbjEhKnhXJuH7Lrcim5eBMkFQwQtRbW6wxT1ajoNqE"),
	prize: 1.05,
	solvedAt: "2019-09-23 01:29:47",
	solveTime: 147856953,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .105),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .945),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("1f31aa69f56972c08e70da07c92903949fb0f4cd6b02462c1d0de81130113f14", "2019-09-23 01:29:47", 1.05)
	]
});
//#endregion
//#region src/collections/b1000/106.ts
const b1000Puzzle106 = bitcoinPuzzle({
	id: "b1000/106",
	address: p2pkh("18KsfuHuzQaBTNLASyj15hy4LuqPUo1FNB", "505aaa63a5e209dfb90cee683a8e227a8c278e47"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(106),
	prize: 10.6,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .106),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .954),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 9.54)
	]
});
//#endregion
//#region src/collections/b1000/107.ts
const b1000Puzzle107 = bitcoinPuzzle({
	id: "b1000/107",
	address: p2pkh("15EJFC5ZTs9nhsdvSUeBXjLAuYq3SWaxTc", "2e644e46b042ffa86da35c54d7275f1abe6d4911"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(107),
	prize: 10.7,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .107),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .963),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 9.63)
	]
});
//#endregion
//#region src/collections/b1000/108.ts
const b1000Puzzle108 = bitcoinPuzzle({
	id: "b1000/108",
	address: p2pkh("1HB1iKUqeffnVsvQsbpC6dNi1XKbyNuqao", "b166c44f12c7fc565f37ff6288ee64e0f0ec9a0b"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(108),
	prize: 10.8,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .108),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .972),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 9.72)
	]
});
//#endregion
//#region src/collections/b1000/109.ts
const b1000Puzzle109 = bitcoinPuzzle({
	id: "b1000/109",
	address: p2pkh("1GvgAXVCbA8FBjXfWiAms4ytFeJcKsoyhL", "aeb0a0197442d4ade8ef41442d557b0e22b85ac0"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(109),
	prize: 10.900105,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .109),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .981),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 9.81),
		increase("5478d5178f0d80ad412b5f5de7d28bb1f31ec1d0eecd0c74f4447bad6d31fc3d", "2025-11-21 18:58:34", 105e-6)
	]
});
//#endregion
//#region src/collections/b1000/110.ts
const b1000Puzzle110 = bitcoinPuzzle({
	id: "b1000/110",
	address: p2pkh("12JzYkkN76xkwvcPT6AWKZtGX6w2LAgsJg", "0e5f3c406397442996825fd395543514fd06f207"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0309976ba5570966bf889196b7fdf5a0f9a1e9ab340556ec29f8bb60599616167d"),
	key: hex("00000000000000000000000000000000000035c0d7234df7deb0f20cf7062444", 110).wif("KwDiBf89QgGbjEhKnhXJuH7LrctLcZtumiizzSmSckgpxQu6ieu6"),
	prize: 1.1,
	solvedAt: "2020-05-30 20:04:06",
	solveTime: 169523812,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .11),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .99),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		increase("ed53ace1d284e1b9c5b2058fd296ee7d5be43efd6ce87d0a03adfe039c171e28", "2019-10-31 00:45:03", 7e-6),
		increase("03217c5fa3ab110901d53c998d8ea67e6d9b57f957815a9bd973c7d7fb7ed0f0", "2019-11-11 19:37:03", 997e-8),
		increase("b0a92ea5ae2a58bdf7c6252edc10e6a5a0f1cc4a05455792e4984ca84d2607f4", "2019-11-11 20:54:30", 1636e-8),
		claim("8978a26d73ed11fec60d88f5cdb5f6d762c8e4fdb1dcae924ba5b06eb7fda456", "2020-05-30 20:04:06", 1.10003333)
	]
});
//#endregion
//#region src/collections/b1000/111.ts
const b1000Puzzle111 = bitcoinPuzzle({
	id: "b1000/111",
	address: p2pkh("1824ZJQ7nKJ9QFTRBqn7z7dHV5EGpzUpH3", "4cfc43fe12a330c8164251e38c0c0c3c84cf86f6"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(111),
	prize: 11.1001,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .111),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .999),
		increase("0278037d401dd66fab16d5688a203bc776a344232ae107fee0113be1f2d617cd", "2022-03-20 22:30:43", 1e-4),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 9.99)
	]
});
//#endregion
//#region src/collections/b1000/112.ts
const b1000Puzzle112 = bitcoinPuzzle({
	id: "b1000/112",
	address: p2pkh("18A7NA9FTsnJxWgkoFfPAFbQzuQxpRtCos", "4e81efec43c5195aeca0e3877664330418b8e48e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(112),
	prize: 11.2,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .112),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.008),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 10.08)
	]
});
//#endregion
//#region src/collections/b1000/113.ts
const b1000Puzzle113 = bitcoinPuzzle({
	id: "b1000/113",
	address: p2pkh("1NeGn21dUDDeqFQ63xb2SpgUuXuBLA4WT4", "ed673389e4b12925316f9166d56d701829e53cf8"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(113),
	prize: 11.3,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .113),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.017),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 10.17)
	]
});
//#endregion
//#region src/collections/b1000/114.ts
const b1000Puzzle114 = bitcoinPuzzle({
	id: "b1000/114",
	address: p2pkh("174SNxfqpdMGYy5YQcfLbSTK3MRNZEePoy", "42773005f9594cd16b10985d428418acb7f352ec"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(114),
	prize: 11.4,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .114),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.026),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 10.26)
	]
});
//#endregion
//#region src/collections/b1000/115.ts
const b1000Puzzle115 = bitcoinPuzzle({
	id: "b1000/115",
	address: p2pkh("1NLbHuJebVwUZ1XqDjsAyfTRUPwDQbemfv", "ea0f2b7576bd098921fce9bfebe37f6383e639a4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0248d313b0398d4923cdca73b8cfa6532b91b96703902fc8b32fd438a3b7cd7f55"),
	key: hex("0000000000000000000000000000000000060f4d11574f5deee49961d9609ac6", 115).wif("KwDiBf89QgGbjEhKnhXJuH7LrhcVkatbczm7Y9ZaB56U1jLNU2Xh"),
	prize: 1.15,
	solvedAt: "2020-06-16 07:33:42",
	solveTime: 170947588,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .115),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.035),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("15df42c8d957ca66700a7c6455da76c5d88ee847b47819447527f0985827b1ce", "2020-06-16 07:33:42", 1.15)
	]
});
//#endregion
//#region src/collections/b1000/116.ts
const b1000Puzzle116 = bitcoinPuzzle({
	id: "b1000/116",
	address: p2pkh("1MnJ6hdhvK37VLmqcdEwqC3iFxyWH2PHUV", "e3f381c34a20da049779b44cae0417c7fb2898d0"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(116),
	prize: 11.600012,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .116),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.044),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 10.44),
		increase("0e10fc1cc2288bb2df6dc15a29827aaa71724e1f93bc29b9bc7b9882fde97645", "2025-03-16 03:24:47", 121e-7)
	]
});
//#endregion
//#region src/collections/b1000/117.ts
const b1000Puzzle117 = bitcoinPuzzle({
	id: "b1000/117",
	address: p2pkh("1KNRfGWw7Q9Rmwsc6NT5zsdvEb9M2Wkj5Z", "c97f9591e28687be1c4d972e25be7c372a3221b4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(117),
	prize: 11.7,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .117),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.053),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 10.53)
	]
});
//#endregion
//#region src/collections/b1000/118.ts
const b1000Puzzle118 = bitcoinPuzzle({
	id: "b1000/118",
	address: p2pkh("1PJZPzvGX19a7twf5HyD2VvNiPdHLzm9F6", "f4a4e1c11a5bbbd2fc139d221825407c66e0b8b4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(118),
	prize: 11.800007,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .118),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.062),
		increase("8c389a5038ef933ad14b81781971e91679cbd563c4ee29c1efa7a9e629ab2d8b", "2021-10-05 07:06:59", 661e-8),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 10.62)
	]
});
//#endregion
//#region src/collections/b1000/119.ts
const b1000Puzzle119 = bitcoinPuzzle({
	id: "b1000/119",
	address: p2pkh("1GuBBhf61rnvRe4K8zu8vdQB3kHzwFqSy7", "ae6804b35c82f47f8b0a42d8c5e514fe5ef0a883"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(119),
	prize: 11.9,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .119),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.071),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 10.71)
	]
});
//#endregion
//#region src/collections/b1000/120.ts
const b1000Puzzle120 = bitcoinPuzzle({
	id: "b1000/120",
	address: p2pkh("17s2b9ksz5y7abUm92cHwG8jEPCzK3dLnT", "4b46e10a541aeec6be3fac709c256fb7da69308e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02ceb6cbbcdbdf5ef7150682150f4ce2c6f4807b349827dcdbdd1f2efa885a2630"),
	key: hex("0000000000000000000000000000000000b10f22572c497a836ea187f2e1fc23", 120).wif("KwDiBf89QgGbjEhKnhXJuH7Lu5nahGjEQZB8k82itXNSb1Aa2Woh"),
	prize: 1.2,
	solvedAt: "2023-02-27 09:40:55",
	solveTime: 256145621,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .12),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.08),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		claim("9628d6d234b57075709a74215bfe2869b4d80b8ada11dd7be1030541ff8a0a53", "2023-02-27 09:40:55", 1.2)
	],
	solver: party("RetiredCoder", {
		key: "retired-coder",
		kind: PartyKind.Person,
		addresses: ["3Emiwzxme7Mrj4d89uqohXNncnRM15YESs", "1Prestige1zSYorBdz94KA2UbJW3hYLTn4"],
		profiles: [profile("github", "https://github.com/RetiredC"), profile("bitcointalk", "https://bitcointalk.org/index.php?action=profile;u=3657819")]
	})
});
//#endregion
//#region src/collections/b1000/121.ts
const b1000Puzzle121 = bitcoinPuzzle({
	id: "b1000/121",
	address: p2pkh("1GDSuiThEV64c166LUFC9uDcVdGjqkxKyh", "a6e4818537e42f7b3f021daa810367dad4dda16f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(121),
	prize: 12.1,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .121),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.089),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 10.89)
	]
});
//#endregion
//#region src/collections/b1000/122.ts
const b1000Puzzle122 = bitcoinPuzzle({
	id: "b1000/122",
	address: p2pkh("1Me3ASYt5JCTAK2XaC32RMeH34PdprrfDx", "e263b62ea294b9650615a13b926e75944c823990"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(122),
	prize: 12.2,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .122),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.098),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 10.98)
	]
});
//#endregion
//#region src/collections/b1000/123.ts
const b1000Puzzle123 = bitcoinPuzzle({
	id: "b1000/123",
	address: p2pkh("1CdufMQL892A69KXgv6UNBD17ywWqYpKut", "7fa4515066ba6905f894b2078f9af7b1379169cf"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(123),
	prize: 12.3,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .123),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.107),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.07)
	]
});
//#endregion
//#region src/collections/b1000/124.ts
const b1000Puzzle124 = bitcoinPuzzle({
	id: "b1000/124",
	address: p2pkh("1BkkGsX9ZM6iwL3zbqs7HWBV7SvosR6m8N", "75f74467ce7214f1767406d5ed12012aa523c48e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(124),
	prize: 12.4,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .124),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.116),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.16)
	]
});
//#endregion
//#region src/collections/b1000/125.ts
const b1000Puzzle125 = bitcoinPuzzle({
	id: "b1000/125",
	address: p2pkh("1PXAyUB8ZoH3WD8n5zoAthYjN15yN5CVq5", "f7079256aa027dc437cbb539f955472416725fc8"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("0233709eb11e0d4439a729f21c2c443dedb727528229713f0065721ba8fa46f00e"),
	key: hex("000000000000000000000000000000001c533b6bb7f0804e09960225e44877ac", 125).wif("KwDiBf89QgGbjEhKnhXJuH7Nbdz1FhKePEPcr4to6PqoSc6KxQy6"),
	prize: 12.5,
	solvedAt: "2023-07-09 10:24:07",
	solveTime: 267553013,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .125),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.125),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.25),
		claim("25427dc1fa67f259601750d5fbb98427a51d8b319d179557030ff3c4cb66af7e", "2023-07-09 10:24:07", 12.5)
	],
	solver: party("RetiredCoder", {
		key: "retired-coder",
		kind: PartyKind.Person,
		addresses: ["3Emiwzxme7Mrj4d89uqohXNncnRM15YESs", "1Prestige1zSYorBdz94KA2UbJW3hYLTn4"],
		profiles: [profile("github", "https://github.com/RetiredC"), profile("bitcointalk", "https://bitcointalk.org/index.php?action=profile;u=3657819")]
	})
});
//#endregion
//#region src/collections/b1000/126.ts
const b1000Puzzle126 = bitcoinPuzzle({
	id: "b1000/126",
	address: p2pkh("1AWCLZAjKbV1P7AHvaPNCKiB7ZWVDMxFiz", "683ea8a1ef06eada90556017d44323b5c04e00f1"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(126),
	prize: 12.6,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .126),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.134),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.34)
	]
});
//#endregion
//#region src/collections/b1000/127.ts
const b1000Puzzle127 = bitcoinPuzzle({
	id: "b1000/127",
	address: p2pkh("1G6EFyBRU86sThN3SSt3GrHu1sA7w7nzi4", "a58708aa98ad35c889bb36d8049bf9e9cacfd02a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(127),
	prize: 12.7,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .127),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.143),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.43)
	]
});
//#endregion
//#region src/collections/b1000/128.ts
const b1000Puzzle128 = bitcoinPuzzle({
	id: "b1000/128",
	address: p2pkh("1MZ2L1gFrCtkkn6DnTT2e4PFUTHw9gNwaj", "e170ef514689d7230da362a0c121a07723550512"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(128),
	prize: 12.8,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .128),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.152),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.52)
	]
});
//#endregion
//#region src/collections/b1000/129.ts
const b1000Puzzle129 = bitcoinPuzzle({
	id: "b1000/129",
	address: p2pkh("1Hz3uv3nNZzBVMXLGadCucgjiCs5W9vaGz", "ba4c2748360a6b66263e11d1dc8658463ca5ff18"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(129),
	prize: 12.9,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .129),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.161),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.61)
	]
});
//#endregion
//#region src/collections/b1000/130.ts
const b1000Puzzle130 = bitcoinPuzzle({
	id: "b1000/130",
	address: p2pkh("1Fo65aKq8s8iquMt6weF1rku1moWVEd5Ua", "a24922852051a9002ebf4c864a55acb75bb4cf75"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("03633cbe3ec02b9401c5effa144c5b4d22f87940259634858fc7e59b1c09937852"),
	key: hex("000000000000000000000000000000033e7665705359f04f28b88cf897c603c9", 130).wif("KwDiBf89QgGbjEhKnhXJuH8DvUBxVmJ3761ahfZuohBr53Zh9M3t"),
	prize: 13,
	solvedAt: "2024-09-23 08:13:37",
	solveTime: 305733983,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .13),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.17),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.7),
		increase("6fc3dd6147c26e6458a04de586e24330c70b320ec31a67e968ca3eb2f8d5cc70", "2023-12-23 00:22:51", 6e-5),
		claim("91ec88f5d6d6cc727e0205d3aa3709fee507df05140d187846cf22aef784621a", "2024-09-23 08:13:37", 13.00006)
	],
	solver: party("RetiredCoder", {
		key: "retired-coder",
		kind: PartyKind.Person,
		addresses: ["3Emiwzxme7Mrj4d89uqohXNncnRM15YESs", "1Prestige1zSYorBdz94KA2UbJW3hYLTn4"],
		profiles: [profile("github", "https://github.com/RetiredC"), profile("bitcointalk", "https://bitcointalk.org/index.php?action=profile;u=3657819")],
		facts: [fact("Registered the bitcointalk account on October 5, 2024.", "https://bitcointalk.org/index.php?action=profile;u=3657819", { date: "2024-10-05" })]
	})
});
//#endregion
//#region src/collections/b1000/131.ts
const b1000Puzzle131 = bitcoinPuzzle({
	id: "b1000/131",
	address: p2pkh("16zRPnT8znwq42q7XeMkZUhb1bKqgRogyy", "41b4b36a6c036568972380177eca2916cacd71de"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(131),
	prize: 13.1,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .131),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.179),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.79)
	]
});
//#endregion
//#region src/collections/b1000/132.ts
const b1000Puzzle132 = bitcoinPuzzle({
	id: "b1000/132",
	address: p2pkh("1KrU4dHE5WrW8rhWDsTRjR21r8t3dsrS3R", "cecd3ca4319651bd3afd1e23ab66e111ed38d16d"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(132),
	prize: 13.2,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .132),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.188),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.88)
	]
});
//#endregion
//#region src/collections/b1000/133.ts
const b1000Puzzle133 = bitcoinPuzzle({
	id: "b1000/133",
	address: p2pkh("17uDfp5r4n441xkgLFmhNoSW1KWp6xVLD", "014e15e4ea6da460cc7835e262676baa37988e4f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(133),
	prize: 13.3,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .133),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.197),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 11.97)
	]
});
//#endregion
//#region src/collections/b1000/134.ts
const b1000Puzzle134 = bitcoinPuzzle({
	id: "b1000/134",
	address: p2pkh("13A3JrvXmvg5w9XGvyyR4JEJqiLz8ZySY3", "17a5ebfaf62e73f149e33ba674836801f13a80b9"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(134),
	prize: 13.4,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .134),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.206),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.06)
	]
});
//#endregion
//#region src/collections/b1000/135.ts
const b1000Puzzle135 = bitcoinPuzzle({
	id: "b1000/135",
	address: p2pkh("16RGFo6hjq9ym6Pj7N5H7L1NR1rVPJyw2v", "3b6f58a75a54bfd85d1bc6c51180fdc732992326"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Solved,
	pubkey: compressed("02145d2611c823a396ef6712ce0f712f09b9b4f3135e3e0aa3230fb9b6d08d1e16"),
	key: hex("0000000000000000000000000000006d9392a16883f90903d5f78da57af07eb2", 135).wif("KwDiBf89QgGbjEhKnhXJuHd5nqdUrAnYX4EBqgA3Lxm2rHQuQMih"),
	prize: 13.500034,
	solvedAt: "2026-07-28 08:20:16",
	solveTime: 363881582,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .135),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.215),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.15),
		increase("e876a49f4f04d687b0b227bf554fbf1878289288291d17339413dd287af27c64", "2024-10-09 14:58:21", 2208e-8),
		increase("32ea2049816f4bc776a2152bff801a32582d75287d0d79b6b4388b5ba7527fb8", "2025-01-28 02:11:50", 6e-6),
		increase("3f2ec8791ec73c2216bf1dba98d79624c30bc9bf86abc314404eeec87d43f0c0", "2025-03-30 01:49:24", 6e-6),
		claim("817535430c600810080662dd425a2e335f771effd950d28fc443bce4a92fa812", "2026-07-28 08:20:16", 13.5),
		claim("840d3ed5183fd1309c364d5f5a71a9686e78b24ec2e8a502062fc5a9258a9ba7", "2026-07-29 19:35:34", 3408e-8)
	],
	solver: party("RetiredCoder", {
		key: "retired-coder",
		kind: PartyKind.Person,
		about: "Author of RCKangaroo, an open source Pollard kangaroo solver for Nvidia GPUs, who took four of the puzzle transaction's keys and then retired from the race.",
		addresses: ["3Emiwzxme7Mrj4d89uqohXNncnRM15YESs", "1Prestige1zSYorBdz94KA2UbJW3hYLTn4"],
		profiles: [profile("github", "https://github.com/RetiredC"), profile("bitcointalk", "https://bitcointalk.org/index.php?action=profile;u=3657819")],
		facts: [
			fact("The GitHub profile says: I've solved 134-bit range point on Secp256k1 (Bitcoin challenges #120, #125, #130, #135). Probably, it's a world record.", "https://github.com/RetiredC"),
			fact("Publishes RCKangaroo, a CUDA implementation of Pollard's kangaroo method with symmetry that solves the discrete log in a known range.", "https://github.com/RetiredC/RCKangaroo"),
			fact("Announced #135 on bitcointalk: about 5 months on 200 GPUs, and I quit, officially.", "https://bitcointalk.org/index.php?topic=5517607.msg66986617#msg66986617", { date: "2026-07-28" }),
			fact("Released RCKangaroo v4.0 with the ASM turbo kernels the same day, calling its main loop without inversions the Triple Montgomery trick.", "https://bitcointalk.org/index.php?topic=5517607.msg66986810#msg66986810", { date: "2026-07-28" }),
			fact("Said the run paid, but never again: it was too boring to pay bills for five months.", "https://bitcointalk.org/index.php?topic=5517607.msg66987408#msg66987408", { date: "2026-07-28" })
		]
	})
});
//#endregion
//#region src/collections/b1000/136.ts
const b1000Puzzle136 = bitcoinPuzzle({
	id: "b1000/136",
	address: p2pkh("1UDHPdovvR985NrWSkdWQDEQ1xuRiTALq", "05257be4b57ee43fc09762d5d3a9ad4a6e1a0364"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(136),
	prize: 13.6,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .136),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.224),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.24)
	]
});
//#endregion
//#region src/collections/b1000/137.ts
const b1000Puzzle137 = bitcoinPuzzle({
	id: "b1000/137",
	address: p2pkh("15nf31J46iLuK1ZkTnqHo7WgN5cARFK3RA", "3482f8986e13c018692053a784481c63a3554c9c"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(137),
	prize: 13.7,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .137),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.233),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.33)
	]
});
//#endregion
//#region src/collections/b1000/138.ts
const b1000Puzzle138 = bitcoinPuzzle({
	id: "b1000/138",
	address: p2pkh("1Ab4vzG6wEQBDNQM1B2bvUz4fqXXdFk2WT", "692a8e583866fc9056f5c61a45969fb9d868a08c"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(138),
	prize: 13.8,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .138),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.242),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.42)
	]
});
//#endregion
//#region src/collections/b1000/139.ts
const b1000Puzzle139 = bitcoinPuzzle({
	id: "b1000/139",
	address: p2pkh("1Fz63c775VV9fNyj25d9Xfw3YHE6sKCxbt", "a45dae9cd5d3fde21e5aa9a95367d107267b3b8a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(139),
	prize: 13.9,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .139),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.251),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.51)
	]
});
//#endregion
//#region src/collections/b1000/140.ts
const b1000Puzzle140 = bitcoinPuzzle({
	id: "b1000/140",
	address: p2pkh("1QKBaU6WAeycb3DbKbLBkX7vJiaS8r42Xo", "ffbb35a7bb9bbe16c1aa2534f7ff11d59c8e3d1a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	pubkey: compressed("031f6a332d3c5c4f2de2378c012f429cd109ba07d69690c6c701b6bb87860d6640"),
	key: bits(140),
	prize: 14.000016,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .14),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.26),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		increase("d8c38d06fe7ea6adf44c5cc2cbf50083ec9cd8a3fc6c537e8d39db30639e8a77", "2022-11-19 17:06:31", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.6),
		increase("dd23b1079095ec6821f003b5a1acd5942152f478411157d717c8bddf8f67fb94", "2025-01-28 07:26:00", 6e-6)
	]
});
//#endregion
//#region src/collections/b1000/141.ts
const b1000Puzzle141 = bitcoinPuzzle({
	id: "b1000/141",
	address: p2pkh("1CD91Vm97mLQvXhrnoMChhJx4TP9MaQkJo", "7af50f73fd580f1713af3a6f9c5de49643ec6fc6"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(141),
	prize: 14.100148,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .141),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.269),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.69),
		increase("51fd194a442ad0955b0fc4a0f725d50c196c1b09c6c1d64699b8e48c3880a15e", "2024-12-11 23:00:49", 5924e-8),
		increase("1bfba1dc3d340b4c4b416f9c1e5c5df4c13324e49113624dc2639941043a8fda", "2024-12-12 00:52:52", 8922e-8)
	]
});
//#endregion
//#region src/collections/b1000/142.ts
const b1000Puzzle142 = bitcoinPuzzle({
	id: "b1000/142",
	address: p2pkh("15MnK2jXPqTMURX4xC3h4mAZxyCcaWWEDD", "2fcea55e6d027a2ba7c7ebe95eedf47766730fe2"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(142),
	prize: 14.2,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .142),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.278),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.78)
	]
});
//#endregion
//#region src/collections/b1000/143.ts
const b1000Puzzle143 = bitcoinPuzzle({
	id: "b1000/143",
	address: p2pkh("13N66gCzWWHEZBxhVxG18P8wyjEWF9Yoi1", "19ed3e03d19ddcedd5fa86543be820b3a7951650"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(143),
	prize: 14.3,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .143),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.287),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.87)
	]
});
//#endregion
//#region src/collections/b1000/144.ts
const b1000Puzzle144 = bitcoinPuzzle({
	id: "b1000/144",
	address: p2pkh("1NevxKDYuDcCh1ZMMi6ftmWwGrZKC6j7Ux", "ed87120066e244ff5331d5f8625873d7a3acc39c"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(144),
	prize: 14.4,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .144),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.296),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 12.96)
	]
});
//#endregion
//#region src/collections/b1000/145.ts
const b1000Puzzle145 = bitcoinPuzzle({
	id: "b1000/145",
	address: p2pkh("19GpszRNUej5yYqxXoLnbZWKew3KdVLkXg", "5abf369388deb8072741b4eb43ef10fa9388a729"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	pubkey: compressed("03afdda497369e219a2c1c369954a930e4d3740968e5e4352475bcffce3140dae5"),
	key: bits(145),
	prize: 14.500006,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .145),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.305),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.05),
		increase("35c62ac2e2118aea9167f918670ea9e60e4c82029da01b33f82756372faa53e7", "2025-01-28 03:11:55", 6e-6)
	]
});
//#endregion
//#region src/collections/b1000/146.ts
const b1000Puzzle146 = bitcoinPuzzle({
	id: "b1000/146",
	address: p2pkh("1M7ipcdYHey2Y5RZM34MBbpugghmjaV89P", "dca7ebfb78ce21884300f133d89244bc4b1b756f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(146),
	prize: 14.6,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .146),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.314),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.14)
	]
});
//#endregion
//#region src/collections/b1000/147.ts
const b1000Puzzle147 = bitcoinPuzzle({
	id: "b1000/147",
	address: p2pkh("18aNhurEAJsw6BAgtANpexk5ob1aGTwSeL", "5318b9d7fcc93873f768725eb68ba2c924bb07ee"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(147),
	prize: 14.7,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .147),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.323),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.23)
	]
});
//#endregion
//#region src/collections/b1000/148.ts
const b1000Puzzle148 = bitcoinPuzzle({
	id: "b1000/148",
	address: p2pkh("1FwZXt6EpRT7Fkndzv6K4b4DFoT4trbMrV", "a3e3612e586fd206efb8eee6ccd58318e182829a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(148),
	prize: 14.8,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .148),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.332),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.32)
	]
});
//#endregion
//#region src/collections/b1000/149.ts
const b1000Puzzle149 = bitcoinPuzzle({
	id: "b1000/149",
	address: p2pkh("1CXvTzR6qv8wJ7eprzUKeWxyGcHwDYP1i2", "7e827e3b90da24c2a15f7b67e3bbece39955a5d0"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(149),
	prize: 14.90001,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .149),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.341),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.41)
	]
});
//#endregion
//#region src/collections/b1000/150.ts
const b1000Puzzle150 = bitcoinPuzzle({
	id: "b1000/150",
	address: p2pkh("1MUJSJYtGPVGkBCTqGspnxyHahpt5Te8jy", "e08c4d3bc9cf2b3e2cb88de2bfaa4fe8c7aa3f24"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	pubkey: compressed("03137807790ea7dc6e97901c2bc87411f45ed74a5629315c4e4b03a0a102250c49"),
	key: bits(150),
	prize: 15.000016,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .15),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.35),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.5),
		increase("284ef13f3a81cb301fa1bf570f2cdfeb27d8d93140b9a14950a1a5769ac60071", "2025-01-27 14:15:16", 6e-6)
	]
});
//#endregion
//#region src/collections/b1000/151.ts
const b1000Puzzle151 = bitcoinPuzzle({
	id: "b1000/151",
	address: p2pkh("13Q84TNNvgcL3HJiqQPvyBb9m4hxjS3jkV", "1a4fb632f0de0c53a0a31d57f840a19e56c645ee"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(151),
	prize: 15.10001,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .151),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.359),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.59)
	]
});
//#endregion
//#region src/collections/b1000/152.ts
const b1000Puzzle152 = bitcoinPuzzle({
	id: "b1000/152",
	address: p2pkh("1LuUHyrQr8PKSvbcY1v1PiuGuqFjWpDumN", "da56cd815fa2f0d6a4ce6d25ed7b1a01d9f9bc6b"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(152),
	prize: 15.20001,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .152),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.368),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.68)
	]
});
//#endregion
//#region src/collections/b1000/153.ts
const b1000Puzzle153 = bitcoinPuzzle({
	id: "b1000/153",
	address: p2pkh("18192XpzzdDi2K11QVHR7td2HcPS6Qs5vg", "4ccf94a1b0efd63cddeee0ef5eee5ebe720cfcbf"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(153),
	prize: 15.30001,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .153),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.377),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.77)
	]
});
//#endregion
//#region src/collections/b1000/154.ts
const b1000Puzzle154 = bitcoinPuzzle({
	id: "b1000/154",
	address: p2pkh("1NgVmsCCJaKLzGyKLFJfVequnFW9ZvnMLN", "edd2e206825fa8949d1304cd82c08d64b222f2eb"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(154),
	prize: 15.40001,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .154),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.386),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.86)
	]
});
//#endregion
//#region src/collections/b1000/155.ts
const b1000Puzzle155 = bitcoinPuzzle({
	id: "b1000/155",
	address: p2pkh("1AoeP37TmHdFh8uN72fu9AqgtLrUwcv2wJ", "6b8b7830f73c5bf9e8beb9f161ad82b3bde992e4"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	pubkey: compressed("035cd1854cae45391ca4ec428cc7e6c7d9984424b954209a8eea197b9e364c05f6"),
	key: bits(155),
	prize: 15.500116,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .155),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.395),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 13.95),
		increase("ddf0c3de51e34363c756e5850f4a2fc1b9af8dcb76a2d7f9e61cebc5526e95de", "2025-01-28 07:26:42", 6e-6),
		increase("21f8ff5f3bd280004239e4b0c4a4e82f2e8919cf91245800656cf2bb7ec25aa0", "2025-05-02 13:12:32", 1e-4)
	]
});
//#endregion
//#region src/collections/b1000/156.ts
const b1000Puzzle156 = bitcoinPuzzle({
	id: "b1000/156",
	address: p2pkh("1FTpAbQa4h8trvhQXjXnmNhqdiGBd1oraE", "9ea3f29aaedf7da10b1488934c50a39e271b0b64"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(156),
	prize: 15.60001,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .156),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.404),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 14.04)
	]
});
//#endregion
//#region src/collections/b1000/157.ts
const b1000Puzzle157 = bitcoinPuzzle({
	id: "b1000/157",
	address: p2pkh("14JHoRAdmJg3XR4RjMDh6Wed6ft6hzbQe9", "242d790e5a168043c76f0539fd894b73ee67b3b3"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(157),
	prize: 15.70001,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .157),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.413),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 14.13)
	]
});
//#endregion
//#region src/collections/b1000/158.ts
const b1000Puzzle158 = bitcoinPuzzle({
	id: "b1000/158",
	address: p2pkh("19z6waranEf8CcP8FqNgdwUe1QRxvUNKBG", "628dacebb0faa7f81670e174ca4c8a95a7e37029"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(158),
	prize: 15.80001,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .158),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.422),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 14.22)
	]
});
//#endregion
//#region src/collections/b1000/159.ts
const b1000Puzzle159 = bitcoinPuzzle({
	id: "b1000/159",
	address: p2pkh("14u4nA5sugaswb6SZgn5av2vuChdMnD9E5", "2ac1295b4e54b3f15bb0a99f84018d2082495645"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	key: bits(159),
	prize: 15.900026,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .159),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.431),
		increase("e1f668b8cc9915fcd3de6ec922acf98cdf4c14f75de9530b6ad750693d44076b", "2021-08-19 15:55:55", 1e-5),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 14.31),
		increase("a22040a32e5f5772ff9def5c371150e03ac4a5736bad0df527063882f03ac8cc", "2024-07-13 19:07:25", 1e-5),
		increase("5603c7ee6b025c823009b28e4ccb476e72eec94ef202155cfbc10f5cc94ea697", "2025-01-28 07:26:42", 6e-6)
	]
});
//#endregion
//#region src/collections/b1000/160.ts
const b1000Puzzle160 = bitcoinPuzzle({
	id: "b1000/160",
	address: p2pkh("1NBC8uXJy1GiJ6drkiZa1WuKn51ps7EPTv", "e84818e1bf7f699aa6e28ef9edfb582099099292"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	pubkey: compressed("02e0a8b039282faf6fe0fd769cfbc4b6b4cf8758ba68220eac420e32b91ddfa673"),
	key: bits(160),
	prize: 16.001191,
	transactions: [
		funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .16),
		increase("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", 1.44),
		increase("336043f3a5f08e4f08dc25bf7ae61aa74d008641a55e4a8e37d2a71a2d0fbd65", "2019-02-24 21:48:34", 793e-8),
		increase("7c432398c7631600af01695c9767eff109cbfae4f7ecccaff388043a474d4f1e", "2019-05-16 04:25:45", 1e-5),
		pubkeyReveal("17e4e323cfbc68d7f0071cad09364e8193eedf8fefbcbd8a21b4b65717a4b3d3", "2019-06-01 02:07:26", 1e-5),
		increase("6b2f1287b8e6f9b4394977a2d389313647ef0f004d6ef0f752a03d014a10a021", "2022-11-14 13:12:25", 15e-6),
		increase("12f34b58b04dfb0233ce889f674781c0e0c7ba95482cca469125af41a78d13b3", "2023-04-16 06:29:48", 14.4),
		increase("f28d7dda479bc61ac34fc762226634e51135b6a6609b2a774e1e4495f9f996ed", "2023-09-25 15:00:17", 3768e-8),
		increase("d864c1a02f3ba7028d4a0723bc64102b04d3afea7e2a114e2d6db515489750ff", "2023-10-23 08:45:40", 6e-6),
		increase("4cab5e1213071d60d6e452a6b4e9caefbbae44611c3dc2bd757a639a1f85fdd2", "2024-06-29 08:18:58", 821e-8),
		increase("9ad34108526a0491386df4055dae20456551288aba2a8893fccdd6842ab29f7e", "2024-07-13 16:22:21", 1e-4),
		increase("e2e8e1988044d6195dc6f076a9d5810eec4f3493667b536ddec898dcacc10d4f", "2024-07-13 19:07:25", 1e-5),
		increase("65ef98ecd6392c4add3fd280f322baa252b697a1b1ab240db0876f004a88a405", "2025-01-09 18:32:51", 6e-6),
		increase("ae3c5d4277175a604a125f7b4461a083ca1a4dcfd5110b4c77ee773dea7a6877", "2025-05-02 09:59:40", .001)
	]
});
//#endregion
//#region src/collections/b1000/161.ts
const b1000Puzzle161 = bitcoinPuzzle({
	id: "b1000/161",
	address: p2pkh("1JkqBQcC4tHcb1JfdCH6nrWYwTPGznHANh", "c2c43e2b16f53c713bc00307140eaae188413544"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("031dcf49b480cee5f1a7200ea94795a1c7f69e144f11f031123c14c65077823dcb"),
	key: bits(161),
	prize: .161,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .161), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .161)]
});
//#endregion
//#region src/collections/b1000/162.ts
const b1000Puzzle162 = bitcoinPuzzle({
	id: "b1000/162",
	address: p2pkh("17DTUTXUcUYEgrr5GhivxYei4Lrs1xMnS2", "442bd85a46d4acd7b082c1d731fb13c8474ffa6f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03294d33f5e7b98c885ff540fd3f747010999f640d8fdb021f5a13ef3d06c36a58"),
	key: bits(162),
	prize: .162,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .162), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .162)]
});
//#endregion
//#region src/collections/b1000/163.ts
const b1000Puzzle163 = bitcoinPuzzle({
	id: "b1000/163",
	address: p2pkh("1H6e7SLxv6ZUbuAaZpeUdVNfh3cKBWJRmx", "b093122f7fb36d11c9f2c80cff2971fba7c9c1ff"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02ee740ba74efc08bf39d01ccb7e34f50afe2f4677a9e09755e7fe3808e0cbbac9"),
	key: bits(163),
	prize: .163,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .163), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .163)]
});
//#endregion
//#region src/collections/b1000/164.ts
const b1000Puzzle164 = bitcoinPuzzle({
	id: "b1000/164",
	address: p2pkh("1LjQKurNtEDgMdqeCoWRFhHp1FPnLU77Q4", "d86f54f73e343d76dd7401639e427d828ba31eab"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0312163c60548244d6e565bd877b98808b73830c537efde357c8b5f8c623fb2028"),
	key: bits(164),
	prize: .164,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .164), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .164)]
});
//#endregion
//#region src/collections/b1000/165.ts
const b1000Puzzle165 = bitcoinPuzzle({
	id: "b1000/165",
	address: p2pkh("1F7ZjibYug9bLW3YvkkwBZLrhfLtNjgYrX", "9acf9573eb7b4376beca979cfa769f0677cfd949"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("037c6fcde6a2e0fd57ce21bb4352f7bb38859d2af5388b27ebfed107907e060c5c"),
	key: bits(165),
	prize: .165,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .165), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .165)]
});
//#endregion
//#region src/collections/b1000/166.ts
const b1000Puzzle166 = bitcoinPuzzle({
	id: "b1000/166",
	address: p2pkh("12BtvPaamiBCpXmoDrsCxAa1b6hMRnASZ4", "0d07a05f7687824fb4dd4a160ddbdc3808655004"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02b02f753542201387815c4754b66202ef6dc4b3415e4c4cc826d6534394702f50"),
	key: bits(166),
	prize: .166,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .166), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .166)]
});
//#endregion
//#region src/collections/b1000/167.ts
const b1000Puzzle167 = bitcoinPuzzle({
	id: "b1000/167",
	address: p2pkh("1AvLwGpkwTZH4qiwy1L4v6TuWXLMNrATN5", "6ccfd1cdb43788738536e11e247b0ce31c093f0f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03779c01b4badc5c3883f6ea2b93214a24796154c8eb967695dfc802bf074b4941"),
	key: bits(167),
	prize: .167,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .167), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .167)]
});
//#endregion
//#region src/collections/b1000/168.ts
const b1000Puzzle168 = bitcoinPuzzle({
	id: "b1000/168",
	address: p2pkh("1PojqbbzJHnn1X2mv6DCECNLUaD2nMssDp", "fa29a9264b9c18fa5925e38d201934ed89e64dd6"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02788f82521d7557d30c9c4f8bc7098cda23c59729e9cf96057ea1dc49799bd399"),
	key: bits(168),
	prize: .168,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .168), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .168)]
});
//#endregion
//#region src/collections/b1000/169.ts
const b1000Puzzle169 = bitcoinPuzzle({
	id: "b1000/169",
	address: p2pkh("1G3uazv67BcKRmPFvgvX4ijBTa2898cvCm", "a5169d8bc79e8cc94a36246de6bde7596cc9f4bb"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("026efbd90dfd84d5bfb7a8ceb2755155d1d39a16be88db336ff18a8d844a269cba"),
	key: bits(169),
	prize: .169,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .169), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .169)]
});
//#endregion
//#region src/collections/b1000/170.ts
const b1000Puzzle170 = bitcoinPuzzle({
	id: "b1000/170",
	address: p2pkh("1EW9W5sGdxVDxAtjRbCjgkZNtPH8ZzikeP", "941ccb7383109b47b841044c9f865785676b0918"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03e56c48f1bc4a6d06a2e0a4ad53c7674403dbfdaaeee3ecc86aff294b04997d61"),
	key: bits(170),
	prize: .17,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .17), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .17)]
});
//#endregion
//#region src/collections/b1000/171.ts
const b1000Puzzle171 = bitcoinPuzzle({
	id: "b1000/171",
	address: p2pkh("17zzMMnj5h8StLhnrXpw8iBP21uujNC4Ap", "4cc856b74f1be643a3a0ac65f5399e018aed7ae5"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("021b6f7d2e3d33f99fa44985c68ae85827282c64701a2c663bd81e18a229a3562d"),
	key: bits(171),
	prize: .171,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .171), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .171)]
});
//#endregion
//#region src/collections/b1000/172.ts
const b1000Puzzle172 = bitcoinPuzzle({
	id: "b1000/172",
	address: p2pkh("15LJKhwQJ7dYMBZX1mktskZqxX1aUCibkr", "2f86ddd3fac7bf830020f97c46b33aabc891e132"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02ed75f534f534c536d0732acd70af3e0d173c1f6885381edf8469d1e5a4cae716"),
	key: bits(172),
	prize: .172,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .172), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .172)]
});
//#endregion
//#region src/collections/b1000/173.ts
const b1000Puzzle173 = bitcoinPuzzle({
	id: "b1000/173",
	address: p2pkh("1Mkodin3C3drVaV9JNk1o3i4n4gVGe9GVx", "e3ab5452f79c3ba677d230621f865667114ace03"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0233d5bd5790203edab5c63839bee1765735c35254ec24f3073f65d99e1dabf90e"),
	key: bits(173),
	prize: .173,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .173), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .173)]
});
//#endregion
//#region src/collections/b1000/174.ts
const b1000Puzzle174 = bitcoinPuzzle({
	id: "b1000/174",
	address: p2pkh("1C6dHU1gQtVUXZmeXQuQc3EgDJbiLbxFZJ", "79b9c06f479cde2a04c871b7534f1d4706c6411a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03c11209f91946eb81b603d046a296f5754967897d471980fe43ea1aec8bf2ad7c"),
	key: bits(174),
	prize: .174,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .174), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .174)]
});
//#endregion
//#region src/collections/b1000/175.ts
const b1000Puzzle175 = bitcoinPuzzle({
	id: "b1000/175",
	address: p2pkh("1DxZJy7AkqLVAQ5rtSUKfrR3yPE5u5ygk6", "8e235bafd009b1bf67a8475cf1687b09b23c525f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02cb5f1f0d3dd67f0f162353490d98219982f5095bd32daa6c020806cf59ea2c2e"),
	key: bits(175),
	prize: .175,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .175), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .175)]
});
//#endregion
//#region src/collections/b1000/176.ts
const b1000Puzzle176 = bitcoinPuzzle({
	id: "b1000/176",
	address: p2pkh("1NcytLwdqJa8DsQPa9NwkxJTQcx1rZy85A", "ed28af7ebd057c69f2f9f5852fcff8da51b32571"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02ba9f479c758f5b2842ddef8414e70acfc943d2584258709352061a100e410ee4"),
	key: bits(176),
	prize: .176,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .176), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .176)]
});
//#endregion
//#region src/collections/b1000/177.ts
const b1000Puzzle177 = bitcoinPuzzle({
	id: "b1000/177",
	address: p2pkh("163vG9mKmAsrvmq42MBDPjf9axZyEgBc9R", "3765ebcb90c64c4167674c8c2f35ad3d12245fb5"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("028ae59ec009a07fad636a066f72d567a1fe9a37492b40688c2edfe18de00f284c"),
	key: bits(177),
	prize: .177,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .177), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .177)]
});
//#endregion
//#region src/collections/b1000/178.ts
const b1000Puzzle178 = bitcoinPuzzle({
	id: "b1000/178",
	address: p2pkh("12ATwA5VvoPDinSymcQpCAXPLApAVLN24z", "0cc25a433319a84636805fd00f8862aeb3fc8cdd"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("035fd8708ca357691c50a49b0d339227360049b3156c3d32d1c54a315393bda35e"),
	key: bits(178),
	prize: .178,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .178), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .178)]
});
//#endregion
//#region src/collections/b1000/179.ts
const b1000Puzzle179 = bitcoinPuzzle({
	id: "b1000/179",
	address: p2pkh("12fXbBE7kTfqYk8dYyU9bw7XfKVwEqXnzg", "12417789f9448e8d151699534c43c5b419e4ab7a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02064bbc39fd98afca5085c5e9a006c8bb0e466adef24a911e635f835c8061c15f"),
	key: bits(179),
	prize: .179,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .179), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .179)]
});
//#endregion
//#region src/collections/b1000/180.ts
const b1000Puzzle180 = bitcoinPuzzle({
	id: "b1000/180",
	address: p2pkh("1EkYsB1C7deWxiVUULeZpr42AdYWhv4PEX", "96d61f034c1d3db504e6c84e1d9b5e47b3bbb6ef"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0329420514190479e81640f967e686e2d950e231edd021fc63a17193dac2969a3d"),
	key: bits(180),
	prize: .18,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .18), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .18)]
});
//#endregion
//#region src/collections/b1000/181.ts
const b1000Puzzle181 = bitcoinPuzzle({
	id: "b1000/181",
	address: p2pkh("1MPQyhXBT2FpUMCiv5YX3yacKvmc9P5x6S", "df9faeaaf5c84fb9aca49f923d7ae0286754f13f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02cd62a1cefed68821c2fc3a0e763a0178a323cfba08cde5c0321caa644f1052de"),
	key: bits(181),
	prize: .181,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .181), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .181)]
});
//#endregion
//#region src/collections/b1000/182.ts
const b1000Puzzle182 = bitcoinPuzzle({
	id: "b1000/182",
	address: p2pkh("1GZyxmpgtRJNaW1zEhPAa81xZDEJSdwbbZ", "aac6bf269ddce4d550f9c58eedc720b85ba1dc49"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03f7aafd4bcc8478efb01ff830655d88cb60399e3179e24eb0146b013ee5c4d6a1"),
	key: bits(182),
	prize: .182,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .182), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .182)]
});
//#endregion
//#region src/collections/b1000/183.ts
const b1000Puzzle183 = bitcoinPuzzle({
	id: "b1000/183",
	address: p2pkh("12E2HWQVHzuGKAQVvPUkHWwibAJfnmcHW1", "0d6e9b09e523e71ad7b9873dadee0d0bc788033c"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("036d249dae9d1f3afe5c85ec6f34561a2373d6c0b6cfa8ca1b4ae00d1937e7a59b"),
	key: bits(183),
	prize: .183,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .183), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .183)]
});
//#endregion
//#region src/collections/b1000/184.ts
const b1000Puzzle184 = bitcoinPuzzle({
	id: "b1000/184",
	address: p2pkh("14J1fXY2E3fbxjp1zpfqRhk5BNQ4pb97Rs", "242000d101c4c5b143c63f12ae08caa81d837c28"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0377059f597c2e14d648807db27c8540f7cdd7e176c5baf979dcc00f251bdec6aa"),
	key: bits(184),
	prize: .184,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .184), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .184)]
});
//#endregion
//#region src/collections/b1000/185.ts
const b1000Puzzle185 = bitcoinPuzzle({
	id: "b1000/185",
	address: p2pkh("1HqHHuFzZhtTtyGbAWCS49qGnCBSEhBSFT", "b8a393fd03783ac177243e8c4313a4221b049b8a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0208ce81549c729647d7747a6a7e304104435fae445afb4fa90fd384f2640f0ed9"),
	key: bits(185),
	prize: .185,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .185), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .185)]
});
//#endregion
//#region src/collections/b1000/186.ts
const b1000Puzzle186 = bitcoinPuzzle({
	id: "b1000/186",
	address: p2pkh("1BJXBDt4e1uaorXPototucUGNRme57nAqt", "710184e0443717cc62b086824b793f4e011b4456"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03ab1c8c3d6b773758c2a765dd33fa0b9804c55754f9a9278a158a2d02a6edd1a6"),
	key: bits(186),
	prize: .186,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .186), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .186)]
});
//#endregion
//#region src/collections/b1000/187.ts
const b1000Puzzle187 = bitcoinPuzzle({
	id: "b1000/187",
	address: p2pkh("19ct7Egfi5j6jSefj8X4d5eXJQUmyhtXjC", "5e8a3a32df85af78e2ce3493985ff4ae2da00623"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("028393d6e394d960b1b7e239707d87595f85b7bdca480dafd39d4797124740d9ef"),
	key: bits(187),
	prize: .187,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .187), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .187)]
});
//#endregion
//#region src/collections/b1000/188.ts
const b1000Puzzle188 = bitcoinPuzzle({
	id: "b1000/188",
	address: p2pkh("1DyWSY1dA3wyjo4eMuQCPfrm3dV96xDDSU", "8e5160f5d3f432f7421f189d1888b85ed8337180"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("039705ff013b8514ee6eded8af52879598d19306f3e252f153dbfa02baa06d7dde"),
	key: bits(188),
	prize: .188,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .188), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .188)]
});
//#endregion
//#region src/collections/b1000/189.ts
const b1000Puzzle189 = bitcoinPuzzle({
	id: "b1000/189",
	address: p2pkh("1PiLrDyeXtncnsvcVAGGcNnpzQVRCG3fwS", "f92463f967ffc9cea3e1ef846ff106b591e38e68"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("027a9e387d83df7847566373ef601f2b6dd9adbaf3fde5582199ed71f4b8ca9e08"),
	key: bits(189),
	prize: .189,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .189), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .189)]
});
//#endregion
//#region src/collections/b1000/190.ts
const b1000Puzzle190 = bitcoinPuzzle({
	id: "b1000/190",
	address: p2pkh("1HUoYzoEn2a4WxKvnYYbnR9GKrVqAfq7oY", "b4c41a566543c9133f45361d6df0895319113538"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03eb37cc02df3bd83f67e581116b2e08b1b4f27354a21d6345fe17484f4ba2ab8a"),
	key: bits(190),
	prize: .19,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .19), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .19)]
});
//#endregion
//#region src/collections/b1000/191.ts
const b1000Puzzle191 = bitcoinPuzzle({
	id: "b1000/191",
	address: p2pkh("19vnME8b28SzJDuEFNShAG5JCR63V1zzV", "01b038f889ed602266f2c6647f657713e52d8cac"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03bd9d14ad1d7d2c3d1f46b5f2c82142a5c0784ff4506c04ae0a99d9737e1630d1"),
	key: bits(191),
	prize: .191,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .191), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .191)]
});
//#endregion
//#region src/collections/b1000/192.ts
const b1000Puzzle192 = bitcoinPuzzle({
	id: "b1000/192",
	address: p2pkh("1GWTEv76C8cusq4h5gV3rLjeFhBkGBHSKg", "aa1bda87c542102bc484b1fc54f93764f0ccd701"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("024e1799de117b044ea4778a77f0a6267bb84b182f55093be7ed0e8f703b74e5bd"),
	key: bits(192),
	prize: .192,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .192), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .192)]
});
//#endregion
//#region src/collections/b1000/193.ts
const b1000Puzzle193 = bitcoinPuzzle({
	id: "b1000/193",
	address: p2pkh("1NHh2fQDm7KyBs8HRFkVtHgMzkmufk6mNW", "e982b609d7049607fb087a936464fe8915087aee"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02a7cbaf2cc78bf6686b7a2a2cbcd2d0ed6e03e56f481e18212508364b682ca711"),
	key: bits(193),
	prize: .193,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .193), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .193)]
});
//#endregion
//#region src/collections/b1000/194.ts
const b1000Puzzle194 = bitcoinPuzzle({
	id: "b1000/194",
	address: p2pkh("1oW8VFRNVKhbzzq8NWNutDYDzv1CzAHAj", "08cb7331dccb902b5db0a30dcc1ba8adbd6fe4d0"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("024e951c7b8d0630a84f5f79b6a8ddae01ff2166f322fc4558d20c97aacd8f2839"),
	key: bits(194),
	prize: .194,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .194), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .194)]
});
//#endregion
//#region src/collections/b1000/195.ts
const b1000Puzzle195 = bitcoinPuzzle({
	id: "b1000/195",
	address: p2pkh("16q15tpaHQFUENUmRPLgiidCMWLcDpVEgs", "3fecaa5f1295e3374ef2b04a365523cfcb56305a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("029cfb4b5b2830188161b359fc1fb7ef3023b3212889ee8565a7989de774af192d"),
	key: bits(195),
	prize: .195,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .195), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .195)]
});
//#endregion
//#region src/collections/b1000/196.ts
const b1000Puzzle196 = bitcoinPuzzle({
	id: "b1000/196",
	address: p2pkh("1AH4d8Bss6eFyugZaN2qPXMBH69T946dSK", "65c2cfc6b38650c00242435f1b041a5fb1b733ee"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02e56e407ea984475f21ee82e96822c541967dae2a68e85ef883ec46c7646d6f67"),
	key: bits(196),
	prize: .196,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .196), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .196)]
});
//#endregion
//#region src/collections/b1000/197.ts
const b1000Puzzle197 = bitcoinPuzzle({
	id: "b1000/197",
	address: p2pkh("12gDPuHvZBh6FSjyhHhyDDkM38Y2wyDGQt", "1262b1eb58a0e55dc874e8c2d097e61194358388"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("028ab0a2c3a3413f9ea995a2bd5c7a72b79b2c6f76bf7cf49d840028a618046fd3"),
	key: bits(197),
	prize: .197,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .197), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .197)]
});
//#endregion
//#region src/collections/b1000/198.ts
const b1000Puzzle198 = bitcoinPuzzle({
	id: "b1000/198",
	address: p2pkh("12jFRwZFUrxUTtuyVzw9FNJsJa7mjBgfca", "12f5a4496acc2393b6b56408ae7b3e07b6dc9b93"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0245f61026852cde2db15de4b129ad0e3c54aba03ed9b0f676eb9dfb680277d569"),
	key: bits(198),
	prize: .198,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .198), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .198)]
});
//#endregion
//#region src/collections/b1000/199.ts
const b1000Puzzle199 = bitcoinPuzzle({
	id: "b1000/199",
	address: p2pkh("1BNkFNU3eJz8jDfTkTwe7XmF18BfQwfqW7", "71ce182dba6c2838d69248017141117721a7200a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03ec5cd862b5699f09e5341b4315b2a548024718fe9ce70d205dbfbbface07d7ee"),
	key: bits(199),
	prize: .199,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .199), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .199)]
});
//#endregion
//#region src/collections/b1000/200.ts
const b1000Puzzle200 = bitcoinPuzzle({
	id: "b1000/200",
	address: p2pkh("1DEDEKJVEmXvEqwg3wbq8c1ZNobo4tNw4h", "8621202a5e010769fb0fd1a08027f41e173c3bb5"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03fe993e313ad3c5e8ae4d7e99a8cd5131ae04896270e48082d5965dba9616032d"),
	key: bits(200),
	prize: .2,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .2), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .2)]
});
//#endregion
//#region src/collections/b1000/201.ts
const b1000Puzzle201 = bitcoinPuzzle({
	id: "b1000/201",
	address: p2pkh("1DA2RexqNkbVhzfkmQDHRMfKrdesgyMMdQ", "85567151f330b69bac3eba86bb3aedd8813ec2b7"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03346fd1b1ca7a7eb88e4b7af48d678a42e8ca8d607d8e4e2967d16394c360d014"),
	key: bits(201),
	prize: .201,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .201), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .201)]
});
//#endregion
//#region src/collections/b1000/202.ts
const b1000Puzzle202 = bitcoinPuzzle({
	id: "b1000/202",
	address: p2pkh("19Ho5YB6y8qRCdUMxWpXqrm8N4AKAq7ZWS", "5aee20366a5523246e1c43dc48462878b0d4806e"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02669d985185d1894541f6ab7ea7fd57dace5bf97f2c73736b205ab07a5685354b"),
	key: bits(202),
	prize: .202,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .202), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .202)]
});
//#endregion
//#region src/collections/b1000/203.ts
const b1000Puzzle203 = bitcoinPuzzle({
	id: "b1000/203",
	address: p2pkh("1DVWn7PuRBmsdTBKiboBdSREHdAtSoN6BB", "89060378aec62c83cd6e20d92865cf9ca80549b1"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("034fd997afbe4608f743661ae417c5706b044d9d5532a51aef5f4cb244f5f5dce1"),
	key: bits(203),
	prize: .203,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .203), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .203)]
});
//#endregion
//#region src/collections/b1000/204.ts
const b1000Puzzle204 = bitcoinPuzzle({
	id: "b1000/204",
	address: p2pkh("14CMU6qvv55Y7xJdVw64ey5yfUP4BZAjct", "230e09c32f5aa23763f8e7c770cee5b5cf4359c1"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("038e2790adcbe6d0c89c0c23763c52608ad0fe2a757e9910550f45bfb1855ad54c"),
	key: bits(204),
	prize: .204,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .204), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .204)]
});
//#endregion
//#region src/collections/b1000/205.ts
const b1000Puzzle205 = bitcoinPuzzle({
	id: "b1000/205",
	address: p2pkh("1DHL5NuXPjwDsNnXyzAgZTAMM4aYUc1zFW", "86b816944ed6fce46ca955b80897996b016f8be0"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("030fad8d46d7a7f4e5b5c76a09a05166c8f7515651f0c73bf8329353f412699c99"),
	key: bits(205),
	prize: .205,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .205), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .205)]
});
//#endregion
//#region src/collections/b1000/206.ts
const b1000Puzzle206 = bitcoinPuzzle({
	id: "b1000/206",
	address: p2pkh("1UwsEPMF1NZTWJAuymsLVJpqetBZ3Q9sJ", "054907e50b2feceb0b75f850fd764c197844fea0"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0291a1ff9572bcbafd8dabe85c90e10a458a4f71e759747918d4aa1f56af8a66af"),
	key: bits(206),
	prize: .206,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .206), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .206)]
});
//#endregion
//#region src/collections/b1000/207.ts
const b1000Puzzle207 = bitcoinPuzzle({
	id: "b1000/207",
	address: p2pkh("16aELF1f75o464ZhtAZUwbc4ctFQZxS8qi", "3d217c047cabb55395cd9618cee124683ea5c998"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("030fb4b479aaa51c07c2f660501ccf73a6aaef84e2065ad1dcf97125a5d7248258"),
	key: bits(207),
	prize: .207,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .207), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .207)]
});
//#endregion
//#region src/collections/b1000/208.ts
const b1000Puzzle208 = bitcoinPuzzle({
	id: "b1000/208",
	address: p2pkh("15TJ3wPvdviupvKQFm8hLeXSzeMSq7LSJ2", "30d98d22a09bf062c9b3706af3c059a72bcb7879"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03762e52fe281f880581dcd00bf80a7fd949af3439b479aba16b6fa5b04733f4b4"),
	key: bits(208),
	prize: .208,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .208), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .208)]
});
//#endregion
//#region src/collections/b1000/209.ts
const b1000Puzzle209 = bitcoinPuzzle({
	id: "b1000/209",
	address: p2pkh("1JgrGoQbvJS7UnX6j4myiCxo6Q3gyo5Ujk", "c2037dcac7d46e66c4e06c289c3ccd3170438332"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0243874c891b55668295d5fb6a734fa8b9c4f73eb80cd4f3be3ed7de520e974e9f"),
	key: bits(209),
	prize: .209,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .209), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .209)]
});
//#endregion
//#region src/collections/b1000/210.ts
const b1000Puzzle210 = bitcoinPuzzle({
	id: "b1000/210",
	address: p2pkh("14Xm5DjBUQTJCzeGhyrhVsxkK8p35srk1S", "26b9a572ce3f674c9c8d3a0f15386d6848783c25"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03628e54188ca8c8c0b73fdb12064f195417f9fd98a7b0763d83eda2518c526f44"),
	key: bits(210),
	prize: .21,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .21), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .21)]
});
//#endregion
//#region src/collections/b1000/211.ts
const b1000Puzzle211 = bitcoinPuzzle({
	id: "b1000/211",
	address: p2pkh("19yhSoza8oK3ioCSydMuAGJs4Mm3FwCTht", "627a0fd9f1c2034f9d643a355621842288cf4551"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("036f164c6a628d94338a9dc9dfc1cc2f91a3a9382c198bb05f51fbbc34c6cc583e"),
	key: bits(211),
	prize: .211,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .211), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .211)]
});
//#endregion
//#region src/collections/b1000/212.ts
const b1000Puzzle212 = bitcoinPuzzle({
	id: "b1000/212",
	address: p2pkh("1JXw9i8dEZGH29mUiuKjWXK9L27r2TerLQ", "c053d1c7b2e7e27c624dcb8087549876af73aa03"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("020df4abc8bae9c000ea2357b014befe3e6d13dd63951ac0b2b66b37eab76b7ead"),
	key: bits(212),
	prize: .212,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .212), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .212)]
});
//#endregion
//#region src/collections/b1000/213.ts
const b1000Puzzle213 = bitcoinPuzzle({
	id: "b1000/213",
	address: p2pkh("1CNNth43uiVypxHmZLC8hWZsb7UiP7wSkY", "7cb4648719aedaf874354cadf986e89458eb58cc"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("024b5c68b748907bc07afa2f4d9cfeef5524d0675ee4b5a39f2e9e7b7b85f2bd9f"),
	key: bits(213),
	prize: .213,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .213), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .213)]
});
//#endregion
//#region src/collections/b1000/214.ts
const b1000Puzzle214 = bitcoinPuzzle({
	id: "b1000/214",
	address: p2pkh("16ocVeZDpqcvyMvzAH1r2LR75uEzRhkyV2", "3fa96459d3e03e94794724b8605c9ae47a106862"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("033fb8f6eb9cd60aca4f5ec48c7bd81fbe2c221c7701bcb93be5f50a810055c965"),
	key: bits(214),
	prize: .214,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .214), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .214)]
});
//#endregion
//#region src/collections/b1000/215.ts
const b1000Puzzle215 = bitcoinPuzzle({
	id: "b1000/215",
	address: p2pkh("15x3tRVyn9SRaxfbFUzqETmCJiz46Vs247", "3649ca67657d482484f49f8f5c8cdb5222c8700f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02dcab1861d56d3b6ca4d741f885c9f7b34d91b460f90b3dc1983acf701ca8092f"),
	key: bits(215),
	prize: .215,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .215), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .215)]
});
//#endregion
//#region src/collections/b1000/216.ts
const b1000Puzzle216 = bitcoinPuzzle({
	id: "b1000/216",
	address: p2pkh("197K7MdYhnN88gcJouJRxMiSAHHfWuPrXC", "58f29e811ffece9aaf65c7a360382ebcea3a2f18"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("022f02cc3458301883c9bd15fe341384f94ce48076f836815f7b89901f3a27abc4"),
	key: bits(216),
	prize: .216,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .216), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .216)]
});
//#endregion
//#region src/collections/b1000/217.ts
const b1000Puzzle217 = bitcoinPuzzle({
	id: "b1000/217",
	address: p2pkh("1MDsNYfC4LErgwUDqfQ5BgFJqv5bs4Frkn", "ddd18e224de138253a990a4cc8d8e7aaa3998914"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("023dccddd7460b8000e6ac7bb14f98cad9aeb4b4f858c2a655738ce141d71224fb"),
	key: bits(217),
	prize: .217,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .217), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .217)]
});
//#endregion
//#region src/collections/b1000/218.ts
const b1000Puzzle218 = bitcoinPuzzle({
	id: "b1000/218",
	address: p2pkh("1BDTXmiyyzq9i79RGGTW7cjmYJbxKoV27e", "700c655d586d1a06b0185b12007a1b195d60271c"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03d8c17e24c72388998ebe82837a555e57d1db6162738cec8963384c367e393906"),
	key: bits(218),
	prize: .218,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .218), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .218)]
});
//#endregion
//#region src/collections/b1000/219.ts
const b1000Puzzle219 = bitcoinPuzzle({
	id: "b1000/219",
	address: p2pkh("1EiJ59LPWDezXwfAGFTcoEKdNhvRTriBXy", "9668f0ad5f1eaa5c8e68baf1eaa07c1ea16a88de"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02ef830a543b3b50c3fc7e42bbc0938039f8d3e19a1e862012f281c51f3581d77d"),
	key: bits(219),
	prize: .219,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .219), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .219)]
});
//#endregion
//#region src/collections/b1000/220.ts
const b1000Puzzle220 = bitcoinPuzzle({
	id: "b1000/220",
	address: p2pkh("1rirV4Y2NxGwKNQNojJhz61jEctni8fvb", "096751c3cb56d4d163186085c81fc8dcf5bfa4ec"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("022cc796d5a8ec2c871640152a0db6ffd2b4ea957c8f5ecf706fbc383fa5ad7696"),
	key: bits(220),
	prize: .22,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .22), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .22)]
});
//#endregion
//#region src/collections/b1000/221.ts
const b1000Puzzle221 = bitcoinPuzzle({
	id: "b1000/221",
	address: p2pkh("1NxgWntAdMugSNFHEXYizYwk3UjxKPxcDF", "f0e280f15876be99ab63c8aaa4f934f777ed369b"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("028a874fe6f1ab00358d0b610d536fd67f049c98069eeb35585549250ef9fff4c5"),
	key: bits(221),
	prize: .221,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .221), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .221)]
});
//#endregion
//#region src/collections/b1000/222.ts
const b1000Puzzle222 = bitcoinPuzzle({
	id: "b1000/222",
	address: p2pkh("17A75vEkPPVeY9MMMXUY9M2JUHbbNyVAWC", "438993e343b3317a4833a709894145f2374a95f9"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("021536a0aa8cdb5061debba4f236d311a570f6de6d483419fa23c147f543765602"),
	key: bits(222),
	prize: .222,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .222), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .222)]
});
//#endregion
//#region src/collections/b1000/223.ts
const b1000Puzzle223 = bitcoinPuzzle({
	id: "b1000/223",
	address: p2pkh("1NUVBXgX35Uax4fpziV7VGMJyji3mUzZbt", "eb8d65ae18eba8f6a1fcffe0b37e87fa34b09a70"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("034cfb3bcb83ed739ecc9abc84f68ffaa430f2d685bebfaf8cefaaabcd2b53d984"),
	key: bits(223),
	prize: .223,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .223), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .223)]
});
//#endregion
//#region src/collections/b1000/224.ts
const b1000Puzzle224 = bitcoinPuzzle({
	id: "b1000/224",
	address: p2pkh("1F6yxcbDzjumeN77DiABMXzPcvtAdnaoPF", "9ab3633c60100b0dd631bf1c6755abaea7bc0445"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02a1cf7a8cb1bdd05701aa57ef6e5a9ce28950d93e2369d5fa11ec5bdc8d4ce9d1"),
	key: bits(224),
	prize: .224,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .224), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .224)]
});
//#endregion
//#region src/collections/b1000/225.ts
const b1000Puzzle225 = bitcoinPuzzle({
	id: "b1000/225",
	address: p2pkh("16YvGEYhAwjf2duwvH8jbFMfVCnY6XiQTq", "3ce1fc3304d09e7984c5766fd1134c1e8979821a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03e1819c7597f314943bf847e6ec36c4c95ac1b3ead9948b90e9a2729357712ff7"),
	key: bits(225),
	prize: .225,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .225), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .225)]
});
//#endregion
//#region src/collections/b1000/226.ts
const b1000Puzzle226 = bitcoinPuzzle({
	id: "b1000/226",
	address: p2pkh("1HtbZg9mPjYcMDMDNyXaFjHX5e7ZPUwWAp", "b944142155bef6fa7280d5f7f8eae49511349ebf"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("020d896eac113fac98c2a4a44b1488087b3b4c2d8f2563d2a41789f0324ad62cc7"),
	key: bits(226),
	prize: .226,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .226), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .226)]
});
//#endregion
//#region src/collections/b1000/227.ts
const b1000Puzzle227 = bitcoinPuzzle({
	id: "b1000/227",
	address: p2pkh("15a9nXpjnQzw2o5kmvGyKzv7anZkYFHwdK", "32259030b93d8f20268aaa2c5222f9366faa2fc3"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02f73589feb03e8ed1de43cc7748111e2f1d73a2a06679951addeee165d378f23e"),
	key: bits(227),
	prize: .227,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .227), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .227)]
});
//#endregion
//#region src/collections/b1000/228.ts
const b1000Puzzle228 = bitcoinPuzzle({
	id: "b1000/228",
	address: p2pkh("18zsQK8ezT32qCqgLJQMkhqyKNwpCP3JU3", "57baa9ea3f683b444a06702492443a9057ce2c96"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("037ac4f241f6ba433da340b08a081323a93c0966fca5c0757685005f8396b09628"),
	key: bits(228),
	prize: .228,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .228), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .228)]
});
//#endregion
//#region src/collections/b1000/229.ts
const b1000Puzzle229 = bitcoinPuzzle({
	id: "b1000/229",
	address: p2pkh("1AaBhpTnfCin9nCrai2msXzCHoVmwkAe2N", "68ffcb39707615a254428f084c859376fa7144be"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("020d64789d26c0363a2f284a1cddad7b6ab7dd41d65d5afe6ce7554214d4666518"),
	key: bits(229),
	prize: .229,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .229), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .229)]
});
//#endregion
//#region src/collections/b1000/230.ts
const b1000Puzzle230 = bitcoinPuzzle({
	id: "b1000/230",
	address: p2pkh("13Jtm1mm33Uke7PbmTBYGNZGU7rXUsVs3e", "1952876e85b0e6fe7c2557c8345975fd44700f06"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0216dc9de7fd808beff7fb3bc63767ef34beb0a51b4daf40151bc346781185ceec"),
	key: bits(230),
	prize: .23,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .23), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .23)]
});
//#endregion
//#region src/collections/b1000/231.ts
const b1000Puzzle231 = bitcoinPuzzle({
	id: "b1000/231",
	address: p2pkh("18aBXRctVrWN9naDGhKrLdZViNfLJfCdbF", "530f6487090bda616a7846f68160ddd886fbdf24"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0378a0cae3e8275916f41b25838e45a8f4c8829c3b1b937c1b1749fd77b23177c1"),
	key: bits(231),
	prize: .231,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .231), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .231)]
});
//#endregion
//#region src/collections/b1000/232.ts
const b1000Puzzle232 = bitcoinPuzzle({
	id: "b1000/232",
	address: p2pkh("1MEEjd99pkEyCdiqVSCa8Jqjaun7fsEXaG", "dde3637371e3638ef51b3753c028d84902153ea8"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03d9dd7c018dcf2a57a4d6c4299983c631ff8ab32eb72b57cfcf25be5366a9ed21"),
	key: bits(232),
	prize: .232,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .232), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .232)]
});
//#endregion
//#region src/collections/b1000/233.ts
const b1000Puzzle233 = bitcoinPuzzle({
	id: "b1000/233",
	address: p2pkh("1NnefTEeKQQAts37cQHzVx8oPrUu8LWyUK", "eefccc98b21f6748888b7b682d9f3ead55796890"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("021b6cde6068c69f1156c044dabdf4cf4bef6cc4eb020ff0dc74e03633f72403a8"),
	key: bits(233),
	prize: .233,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .233), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .233)]
});
//#endregion
//#region src/collections/b1000/234.ts
const b1000Puzzle234 = bitcoinPuzzle({
	id: "b1000/234",
	address: p2pkh("1FYbLcutmRbvu4yUeLmC4TES2Q3ChhXYY", "02c031f6bc39053653a093d95511eb1197c5029c"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02d274968fe3b7f79074b9aad3221d71f42f4c0be9bb3a8e22e20396b9a63a847d"),
	key: bits(234),
	prize: .234,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .234), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .234)]
});
//#endregion
//#region src/collections/b1000/235.ts
const b1000Puzzle235 = bitcoinPuzzle({
	id: "b1000/235",
	address: p2pkh("1Pp61TfkztZ9ckpdeUVCzbyA7vMqXAVsdV", "fa3a7f736604e038a0a7fe5945a114467baba159"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02df2647ed50cded7c031a702c72b5b09209e5fd4a48c7cee7bf847f88c85bf4bd"),
	key: bits(235),
	prize: .235,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .235), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .235)]
});
//#endregion
//#region src/collections/b1000/236.ts
const b1000Puzzle236 = bitcoinPuzzle({
	id: "b1000/236",
	address: p2pkh("1PytbQzRaf9eTpGax3c6ofKwtbxaLLSNy1", "fc152109a2102e72ae6aca2192065e909170d2c3"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03e8c806fd610232c5b68d824b3a284e213e523492657965073c54ccaa8a58e8c6"),
	key: bits(236),
	prize: .236,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .236), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .236)]
});
//#endregion
//#region src/collections/b1000/237.ts
const b1000Puzzle237 = bitcoinPuzzle({
	id: "b1000/237",
	address: p2pkh("194bRtNQVRq4xi26UJZYTHexvLXijpzp3e", "586efe7cb41fc58c651225492e5c706a3af15d35"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0288bc8b2d55ebc48d906478e7c37a78899632543dce63e6a9330a0a0c933e2095"),
	key: bits(237),
	prize: .237,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .237), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .237)]
});
//#endregion
//#region src/collections/b1000/238.ts
const b1000Puzzle238 = bitcoinPuzzle({
	id: "b1000/238",
	address: p2pkh("1DxBvzRMdvzop21DhnDJv4xJDYFGVtu7KZ", "8e11830db460be44112d0d0150016fed31172246"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("039a1c77eb960be561f622d14ad0de0d2660245e629c1b11033f769aec28270b77"),
	key: bits(238),
	prize: .238,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .238), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .238)]
});
//#endregion
//#region src/collections/b1000/239.ts
const b1000Puzzle239 = bitcoinPuzzle({
	id: "b1000/239",
	address: p2pkh("1QLHLvM6XKwygyWqo2cCPbfbf6woZzGEKH", "fff0706a3d7d599d40406165ad0daaa0fe9dfc9f"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02dd983a8c8c8c25d3a16b014ad3e09b8188a3dc0333fc3d4b1504b1d3013b344e"),
	key: bits(239),
	prize: .239,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .239), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .239)]
});
//#endregion
//#region src/collections/b1000/240.ts
const b1000Puzzle240 = bitcoinPuzzle({
	id: "b1000/240",
	address: p2pkh("1C8Hw6T5jypz92cNFr9Lkx4Xmr4DtP7zGA", "7a0a6e15efc2350d3dd45b88d855062a810ca619"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03d569cafd2c67ce649d9b3484ae8cd392ad7019f0b7963fac095912d545070466"),
	key: bits(240),
	prize: .24,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .24), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .24)]
});
//#endregion
//#region src/collections/b1000/241.ts
const b1000Puzzle241 = bitcoinPuzzle({
	id: "b1000/241",
	address: p2pkh("1L7ZNx5gFPvdVPfdgFBnEUgA64woQwopqr", "d1a7e9f072b3ebc159327bec2f9ed46362a85bc9"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03fbf9615ddcc9c0c9e88fb69ed62465ba694f4694f0ea94a7f3476dbf666ba56d"),
	key: bits(241),
	prize: .241,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .241), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .241)]
});
//#endregion
//#region src/collections/b1000/242.ts
const b1000Puzzle242 = bitcoinPuzzle({
	id: "b1000/242",
	address: p2pkh("1EMhTbC4Kp8DYBk5zoLsTqZ2YakhiTgQYh", "9283ba38d0bb048fb69d6aafc9a32b666f1c0977"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0387d4589510248cb352b5c82d7ee75454c507574cb281042eaf5dee2547abd2b2"),
	key: bits(242),
	prize: .242,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .242), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .242)]
});
//#endregion
//#region src/collections/b1000/243.ts
const b1000Puzzle243 = bitcoinPuzzle({
	id: "b1000/243",
	address: p2pkh("19CqmBBJ3H8FjxSSeSjv2Kn1cVQFXMY6AM", "59fe4938c08cfa18b39d68a376ed2c065a98a55a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0243609cd608d2d4744f3b11ff57875067ff2ac9966b87edc24e2daf2c784fc97d"),
	key: bits(243),
	prize: .243,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .243), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .243)]
});
//#endregion
//#region src/collections/b1000/244.ts
const b1000Puzzle244 = bitcoinPuzzle({
	id: "b1000/244",
	address: p2pkh("1KMHDrCGho2QuK59UNvfjuiPdDZSgRbneC", "c9481fd7d3d294113c5e53990d9451e32844c0ec"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02eaa8294f7cba1ddf4a990032a2a6d9f07eef4309ab1a27a3446f591efe189314"),
	key: bits(244),
	prize: .244,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .244), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .244)]
});
//#endregion
//#region src/collections/b1000/245.ts
const b1000Puzzle245 = bitcoinPuzzle({
	id: "b1000/245",
	address: p2pkh("1HzpmnHxpu4tCJ23ZS9TfWCoX8mXfpdHiq", "ba7199b9bcac99a8ee39e6f103ab3cb049e7dd86"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03c763aeffae32371612f8585c10710aaf7bf4a211a632c8a18b969a4f4e42db54"),
	key: bits(245),
	prize: .245,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .245), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .245)]
});
//#endregion
//#region src/collections/b1000/246.ts
const b1000Puzzle246 = bitcoinPuzzle({
	id: "b1000/246",
	address: p2pkh("1LrrNP28PYg1N1z5Uo1gR8cmoPc8h4orBZ", "d9d7fb9cf1d10075b0515591e2570c7efabc80c1"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0396ba2cc3d83caad1a3970670557417e627b7cf32ba4e6219604f8f5e7ca09752"),
	key: bits(246),
	prize: .246,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .246), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .246)]
});
//#endregion
//#region src/collections/b1000/247.ts
const b1000Puzzle247 = bitcoinPuzzle({
	id: "b1000/247",
	address: p2pkh("14D2d3WnHThUxyPhGoj2AabBTxpZcoHy3t", "232eb8ef367fc06217fbaa43848df87567b2696d"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("03c3f97e2896f15b0dbe0dcf12fe9ef3d62af375d683a4a93761d3f31785971dd3"),
	key: bits(247),
	prize: .247,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .247), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .247)]
});
//#endregion
//#region src/collections/b1000/248.ts
const b1000Puzzle248 = bitcoinPuzzle({
	id: "b1000/248",
	address: p2pkh("18oqrdP6uBKsn57gvmWzLuKMAY4ShapiAU", "55a4cc2020c1769dce6c05e560bcff5db9f27f3a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("031037fc1784819309a913864372322768fee8ba8c3d3bf0566936096dab4157db"),
	key: bits(248),
	prize: .248,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .248), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .248)]
});
//#endregion
//#region src/collections/b1000/249.ts
const b1000Puzzle249 = bitcoinPuzzle({
	id: "b1000/249",
	address: p2pkh("1Bun4VzuBJ7SUoQn97dinVfDyWAS336Ldg", "77ac8098d4726a592aed489e3880c23cfaf719ae"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02d1d5728abc050fc1c5fefc276616e50573139f89fdd01ac4ce2e52a19f945f8c"),
	key: bits(249),
	prize: .249,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .249), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .249)]
});
//#endregion
//#region src/collections/b1000/250.ts
const b1000Puzzle250 = bitcoinPuzzle({
	id: "b1000/250",
	address: p2pkh("1Ruu3JwvGeSmhQV9GzWAnyLCz6g3evmTY", "04b623b48cc42741d0c9ec3b1fa297664bcec49b"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0230465312b31af6b26c64d58ebc8a890c41f52f57a5c0eb305d83b0351c4bf968"),
	key: bits(250),
	prize: .25,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .25), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .25)]
});
//#endregion
//#region src/collections/b1000/251.ts
const b1000Puzzle251 = bitcoinPuzzle({
	id: "b1000/251",
	address: p2pkh("1M3u4q5Q35qtQPmDHeubVbk7APYi3VVoBX", "dbeecf6406c1569a483a88e35ed349a521a414ca"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("02ec2ca969860c67210de88b622f37fd4c02488d8ff9cc879ae91405523724eb0e"),
	key: bits(251),
	prize: .251,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .251), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .251)]
});
//#endregion
//#region src/collections/b1000/252.ts
const b1000Puzzle252 = bitcoinPuzzle({
	id: "b1000/252",
	address: p2pkh("1CaTxB3YwmXZkDnTK4rRvq61SRqs48xmui", "7efd9baf1d6e21bd5f920e7e9e468b5a45ec92c7"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0316bbf51b1574f580cd5ec84fe2371b4fd5644637b713f3a795474a1be794001c"),
	key: bits(252),
	prize: .252,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .252), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .252)]
});
//#endregion
//#region src/collections/b1000/253.ts
const b1000Puzzle253 = bitcoinPuzzle({
	id: "b1000/253",
	address: p2pkh("1JqRqUPHHcQu2yrr8JZzxSYDx2jbZxEqFj", "c3a2d618736baf0d5df7d81d5b8235cf8a266448"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0322ae607614dedc7261f4214dada55f1a0f11926174c3bf1689351c1783f3da48"),
	key: bits(253),
	prize: .253,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .253), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .253)]
});
//#endregion
//#region src/collections/b1000/254.ts
const b1000Puzzle254 = bitcoinPuzzle({
	id: "b1000/254",
	address: p2pkh("1NKkjFvXmovmjwgUujw655n3BbEvnncyza", "e9e6a1ad0ddaf3c372e2e1eae83c8cf9f9163b3a"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("0255d81444d53e97bf282ed8c505a686ca08d270493404c1db86e64b9494ee36cf"),
	key: bits(254),
	prize: .254,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .254), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .254)]
});
//#endregion
//#region src/collections/b1000/255.ts
const b1000Puzzle255 = bitcoinPuzzle({
	id: "b1000/255",
	address: p2pkh("17PEUvQmgqPkkvRkMowoR1wRDXYzre4b9Z", "460528d920ce045d9f6fc319182960707b248064"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("030cea4a0ee0a03b7a5f77b85bb455b10979c2220f0e470ce5e0d4e0c786c04f66"),
	key: bits(255),
	prize: .255,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .255), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .255)]
});
//#endregion
//#region src/collections/b1000/256.ts
const b1000Puzzle256 = bitcoinPuzzle({
	id: "b1000/256",
	address: p2pkh("1FMcotmnqqE5M2x9DDX3VfPAPuBWArGisa", "9d77f8bcfd56b6a095703aae85bbe003a9cff5eb"),
	sourceUrl: "https://bitcointalk.org/index.php?topic=5218972",
	startedAt: "2015-01-15 18:07:14",
	status: Status.Swept,
	pubkey: compressed("029125aed5e5342de7c6163a4158a716ac982ba7d2ed85835c6ff99c68702ce710"),
	key: bits(256),
	prize: .256,
	transactions: [funding("08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", "2015-01-15 18:07:14", .256), sweep("5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", "2017-07-11 05:00:53", .256)]
});
//#endregion
//#region src/collections/b1000.ts
var B1000Collection = class B1000Collection extends NumericCollection {
	static key = "b1000";
	static author = party("saatoshi_rising", {
		key: "saatoshi-rising",
		kind: PartyKind.Person,
		about: "A bitcointalk account that spoke for the puzzle transaction once, in 2017, and never said who was behind it. The rest is on the chain.",
		addresses: [
			"1Czoy8xtddvcGrEhUUCZDQ9QqdRfKh697F",
			"1CENDvi6tmKGrR8RxqwURpX9WHbbKip1db",
			"bc1quksn4yxlxp80tn929gqnh8xpnngqj0fqr99q4z"
		],
		profiles: [profile("bitcointalk", "https://bitcointalk.org/index.php?action=profile;u=991321")],
		facts: [
			fact("The bitcointalk account was registered on 2017-04-27 at 05:43 UTC and posted once, 58 minutes later. Its last activity is dated 2019-06-09.", "https://bitcointalk.org/index.php?action=profile;u=991321", { date: "2017-04-27" }),
			fact("The one post says the keys are consecutive keys from a deterministic wallet, masked with leading zeros to set difficulty, and calls the puzzle a crude measuring instrument of the cracking strength of the community.", "https://bitcointalk.org/index.php?topic=1306983.msg18765941#msg18765941", { date: "2017-04-27" }),
			fact("The 2015 funding came from 1Czoy8xtddvcGrEhUUCZDQ9QqdRfKh697F, which received 32.9 BTC earlier the same day and has not been spent from since.", "https://blockstream.info/tx/08389f34c98c606322740c0be6a7125d9860bb8d5cb182c02f98461e5fa6cd15", { date: "2015-01-15" }),
			fact("The 2017-07-11 sweep spent puzzles 161 to 256 together with 1CENDvi6tmKGrR8RxqwURpX9WHbbKip1db, a wallet funded on the morning of the post, and raised puzzles 51 to 160 tenfold.", "https://blockstream.info/tx/5d45587cfd1d5b0fb826805541da7d94c61fe432259e68ee26f4a04544384164", { date: "2017-07-11" })
		]
	});
	static hints = [official("There is no pattern. It is just consecutive keys from a deterministic wallet (masked with leading 000...0001 to set difficulty).", "https://bitcointalk.org/index.php?topic=1306983.msg18765941#msg18765941", confirmation("https://web.archive.org/web/20200509045914/https://bitcointalk.org/index.php?topic=1306983.msg18765941", "Wayback capture of the thread page"), { date: "2017-04-27 06:41:08" })];
	static puzzles = [
		b1000Puzzle1,
		b1000Puzzle2,
		b1000Puzzle3,
		b1000Puzzle4,
		b1000Puzzle5,
		b1000Puzzle6,
		b1000Puzzle7,
		b1000Puzzle8,
		b1000Puzzle9,
		b1000Puzzle10,
		b1000Puzzle11,
		b1000Puzzle12,
		b1000Puzzle13,
		b1000Puzzle14,
		b1000Puzzle15,
		b1000Puzzle16,
		b1000Puzzle17,
		b1000Puzzle18,
		b1000Puzzle19,
		b1000Puzzle20,
		b1000Puzzle21,
		b1000Puzzle22,
		b1000Puzzle23,
		b1000Puzzle24,
		b1000Puzzle25,
		b1000Puzzle26,
		b1000Puzzle27,
		b1000Puzzle28,
		b1000Puzzle29,
		b1000Puzzle30,
		b1000Puzzle31,
		b1000Puzzle32,
		b1000Puzzle33,
		b1000Puzzle34,
		b1000Puzzle35,
		b1000Puzzle36,
		b1000Puzzle37,
		b1000Puzzle38,
		b1000Puzzle39,
		b1000Puzzle40,
		b1000Puzzle41,
		b1000Puzzle42,
		b1000Puzzle43,
		b1000Puzzle44,
		b1000Puzzle45,
		b1000Puzzle46,
		b1000Puzzle47,
		b1000Puzzle48,
		b1000Puzzle49,
		b1000Puzzle50,
		b1000Puzzle51,
		b1000Puzzle52,
		b1000Puzzle53,
		b1000Puzzle54,
		b1000Puzzle55,
		b1000Puzzle56,
		b1000Puzzle57,
		b1000Puzzle58,
		b1000Puzzle59,
		b1000Puzzle60,
		b1000Puzzle61,
		b1000Puzzle62,
		b1000Puzzle63,
		b1000Puzzle64,
		b1000Puzzle65,
		b1000Puzzle66,
		b1000Puzzle67,
		b1000Puzzle68,
		b1000Puzzle69,
		b1000Puzzle70,
		b1000Puzzle71,
		b1000Puzzle72,
		b1000Puzzle73,
		b1000Puzzle74,
		b1000Puzzle75,
		b1000Puzzle76,
		b1000Puzzle77,
		b1000Puzzle78,
		b1000Puzzle79,
		b1000Puzzle80,
		b1000Puzzle81,
		b1000Puzzle82,
		b1000Puzzle83,
		b1000Puzzle84,
		b1000Puzzle85,
		b1000Puzzle86,
		b1000Puzzle87,
		b1000Puzzle88,
		b1000Puzzle89,
		b1000Puzzle90,
		b1000Puzzle91,
		b1000Puzzle92,
		b1000Puzzle93,
		b1000Puzzle94,
		b1000Puzzle95,
		b1000Puzzle96,
		b1000Puzzle97,
		b1000Puzzle98,
		b1000Puzzle99,
		b1000Puzzle100,
		b1000Puzzle101,
		b1000Puzzle102,
		b1000Puzzle103,
		b1000Puzzle104,
		b1000Puzzle105,
		b1000Puzzle106,
		b1000Puzzle107,
		b1000Puzzle108,
		b1000Puzzle109,
		b1000Puzzle110,
		b1000Puzzle111,
		b1000Puzzle112,
		b1000Puzzle113,
		b1000Puzzle114,
		b1000Puzzle115,
		b1000Puzzle116,
		b1000Puzzle117,
		b1000Puzzle118,
		b1000Puzzle119,
		b1000Puzzle120,
		b1000Puzzle121,
		b1000Puzzle122,
		b1000Puzzle123,
		b1000Puzzle124,
		b1000Puzzle125,
		b1000Puzzle126,
		b1000Puzzle127,
		b1000Puzzle128,
		b1000Puzzle129,
		b1000Puzzle130,
		b1000Puzzle131,
		b1000Puzzle132,
		b1000Puzzle133,
		b1000Puzzle134,
		b1000Puzzle135,
		b1000Puzzle136,
		b1000Puzzle137,
		b1000Puzzle138,
		b1000Puzzle139,
		b1000Puzzle140,
		b1000Puzzle141,
		b1000Puzzle142,
		b1000Puzzle143,
		b1000Puzzle144,
		b1000Puzzle145,
		b1000Puzzle146,
		b1000Puzzle147,
		b1000Puzzle148,
		b1000Puzzle149,
		b1000Puzzle150,
		b1000Puzzle151,
		b1000Puzzle152,
		b1000Puzzle153,
		b1000Puzzle154,
		b1000Puzzle155,
		b1000Puzzle156,
		b1000Puzzle157,
		b1000Puzzle158,
		b1000Puzzle159,
		b1000Puzzle160,
		b1000Puzzle161,
		b1000Puzzle162,
		b1000Puzzle163,
		b1000Puzzle164,
		b1000Puzzle165,
		b1000Puzzle166,
		b1000Puzzle167,
		b1000Puzzle168,
		b1000Puzzle169,
		b1000Puzzle170,
		b1000Puzzle171,
		b1000Puzzle172,
		b1000Puzzle173,
		b1000Puzzle174,
		b1000Puzzle175,
		b1000Puzzle176,
		b1000Puzzle177,
		b1000Puzzle178,
		b1000Puzzle179,
		b1000Puzzle180,
		b1000Puzzle181,
		b1000Puzzle182,
		b1000Puzzle183,
		b1000Puzzle184,
		b1000Puzzle185,
		b1000Puzzle186,
		b1000Puzzle187,
		b1000Puzzle188,
		b1000Puzzle189,
		b1000Puzzle190,
		b1000Puzzle191,
		b1000Puzzle192,
		b1000Puzzle193,
		b1000Puzzle194,
		b1000Puzzle195,
		b1000Puzzle196,
		b1000Puzzle197,
		b1000Puzzle198,
		b1000Puzzle199,
		b1000Puzzle200,
		b1000Puzzle201,
		b1000Puzzle202,
		b1000Puzzle203,
		b1000Puzzle204,
		b1000Puzzle205,
		b1000Puzzle206,
		b1000Puzzle207,
		b1000Puzzle208,
		b1000Puzzle209,
		b1000Puzzle210,
		b1000Puzzle211,
		b1000Puzzle212,
		b1000Puzzle213,
		b1000Puzzle214,
		b1000Puzzle215,
		b1000Puzzle216,
		b1000Puzzle217,
		b1000Puzzle218,
		b1000Puzzle219,
		b1000Puzzle220,
		b1000Puzzle221,
		b1000Puzzle222,
		b1000Puzzle223,
		b1000Puzzle224,
		b1000Puzzle225,
		b1000Puzzle226,
		b1000Puzzle227,
		b1000Puzzle228,
		b1000Puzzle229,
		b1000Puzzle230,
		b1000Puzzle231,
		b1000Puzzle232,
		b1000Puzzle233,
		b1000Puzzle234,
		b1000Puzzle235,
		b1000Puzzle236,
		b1000Puzzle237,
		b1000Puzzle238,
		b1000Puzzle239,
		b1000Puzzle240,
		b1000Puzzle241,
		b1000Puzzle242,
		b1000Puzzle243,
		b1000Puzzle244,
		b1000Puzzle245,
		b1000Puzzle246,
		b1000Puzzle247,
		b1000Puzzle248,
		b1000Puzzle249,
		b1000Puzzle250,
		b1000Puzzle251,
		b1000Puzzle252,
		b1000Puzzle253,
		b1000Puzzle254,
		b1000Puzzle255,
		b1000Puzzle256
	];
	constructor() {
		super(B1000Collection.key, B1000Collection.author, B1000Collection.puzzles, B1000Collection.hints);
	}
};
const b1000 = new B1000Collection();
//#endregion
export { B1000Collection, b1000 };
