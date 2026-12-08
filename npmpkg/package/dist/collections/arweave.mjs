import { A as party, M as profile, V as standard, d as claim, i as PartyKind, x as funding, y as fact } from "../_chunks/parts.mjs";
import { t as Status } from "../_chunks/status.mjs";
import { _ as ethereumPuzzle, n as NamedCollection, p as arweavePuzzle } from "../_chunks/collection.mjs";
//#region src/collections/arweave/weave1.ts
const arweavePuzzleWeave1 = arweavePuzzle({
	id: "arweave/weave1",
	address: standard("PbdTDYikdddWfNFlDt2aZokALXKe1mJVSC9TALUBNv8"),
	sourceUrl: "https://arweave.net/byT7l6tkFq8mzqshwmju8fVi1rp8H9mYanlxzsJ7RjQ#instructions",
	startedAt: "2019-05-22 10:27:23",
	status: Status.Claimed,
	prize: 1e3,
	solvedAt: "2019-05-23 19:53:50",
	solveTime: 120387,
	transactions: [
		funding("Yd0DrtrEzTg3K9HCxQY5fKgnng4S9ShH2WYmObFTLmo", "2019-05-22 10:27:23", 500),
		funding("KZac9xX660vJQmymsawId_pdM-oJjBYIlCSVE__Vq7w", "2019-05-23 15:13:40", 500),
		claim("BYZEa-jS5pfY-dakErCemga4fkM-mjBDEONW0IzcYAs", "2019-05-23 19:53:50", 999.99978588)
	],
	solver: party("pogo", {
		key: "pogo",
		about: "Handle credited with the first two Arweave puzzles, each solved within two days of going up.",
		facts: [fact("ZorenX's write-up of Puzzle 01 names pogo as the solver: a row of mini riddles typed into the page in the exact format it wanted.", "https://zorenx.medium.com/arweave-puzzle-series-puzzle-01-solved-59aa19a0ea2f")]
	})
});
//#endregion
//#region src/collections/arweave/weave2.ts
const arweavePuzzleWeave2 = arweavePuzzle({
	id: "arweave/weave2",
	address: standard("4WDNiit5lNCZWgxGOK3tTJxS5dOwJjRmTqDnxOjMuWk"),
	sourceUrl: "https://yvmqerqbjzui3g2lnze7qwkaocl3ikhavhuvl2vvcek4u7f3e2la.arweave.net/xVkCRgFOaI2bS25J-FlAcJe0KOCp6VXqtREVyny7JpY",
	startedAt: "2019-05-24 06:23:05",
	status: Status.Claimed,
	prize: 1250,
	solvedAt: "2019-05-24 17:51:23",
	solveTime: 41298,
	transactions: [
		funding("TUNZkBsDP7N0stBp8VCUU86sYhLgYSa6aiPCTJ2kDYU", "2019-05-24 06:23:05", 250),
		funding("0lvvvE0Isy3TqmJwOhIWVidJNECLwdCI5L9vp1JLync", "2019-05-24 10:04:08", 1e3),
		claim("NgecvZjHWx9GTi3SdIQnw8SwPQBmJ8BIOVrIvKCQnRY", "2019-05-24 17:51:23", 1249.74967882)
	],
	solver: party("pogo", {
		key: "pogo",
		facts: [fact("ZorenX's write-up of Puzzle 02 names pogo as the solver: numbered paper pieces answered with a square count, a chess position and a cryptarithm.", "https://zorenx.medium.com/arweave-puzzle-series-puzzle-02-solved-71fd4c71bbc")]
	})
});
//#endregion
//#region src/collections/arweave/weave3.ts
const arweavePuzzleWeave3 = arweavePuzzle({
	id: "arweave/weave3",
	address: standard("wHP6OPG5GMF5dedo_CD8AAy6x8La-gfI5b5pk65Tx_0"),
	sourceUrl: "https://ur42unm2jhdm.arweave.net/VLJIGuTJewofKx8ad4JYQs93nEuGnkgjrIt_Sd2QPYw",
	startedAt: "2019-05-25 13:07:33",
	prize: 1e3,
	transactions: [
		funding("hTB5Ouv5nY11pQiGFXCJQZxNOkVlgPAAJ9IYSRu8v0E", "2019-05-25 13:07:33", 250),
		funding("_Aa5au3qzhCSIPxj5RfLkF_eSUuxAcnqoWY3PeKTaRg", "2019-05-27 08:30:39", 500),
		funding("7-sWojFc0sG3mTr34YGBGssYDvXjOPZf-xik8v1Ct24", "2019-08-28 14:09:38", 250)
	]
});
//#endregion
//#region src/collections/arweave/weave4.ts
const arweavePuzzleWeave4 = arweavePuzzle({
	id: "arweave/weave4",
	address: standard("2pwE_LEzD0z6m_ENCDIta9YTBKXW9FFCURrx1yJoO7w"),
	sourceUrl: "https://ojducxyzj2dirbt7xt2jod7dkwfqolxjre6tzp63fycuq5477vta.arweave.net/ckdBXxlOhoiGf7z0lw_jVYsHLumJPTy_2y4FSHef_WY#instructions",
	startedAt: "2019-05-25 15:39:57",
	status: Status.Claimed,
	prize: 500,
	solvedAt: "2019-11-10 10:25:40",
	solveTime: 14582743,
	transactions: [
		funding("e06EdrRKRFA-ymkfaAa1hNcBBO0yWKrf-ON9p6JmWd0", "2019-05-25 15:39:57", 250),
		funding("2UuC2087I_yNZ3Fc5bMUfjwPOAg2CEhLmQNuEDiRMjE", "2019-08-28 14:01:39", 250),
		claim("oAg07abF6rlrbZfn7P4AT05XN0VIAB_0V8j4L-0-Vt4", "2019-11-10 10:25:40", 499.99997828)
	],
	solver: party("arpox", {
		key: "arpox",
		kind: PartyKind.Person,
		aliases: ["Arpoxy"],
		about: "Twitter user who solved Arweave Puzzle 4 after five and a half months and replied to the author with the answer.",
		profiles: [profile("twitter", "https://twitter.com/Arpoxy")],
		facts: [fact("Replied to @ArweaveP with the answer string and a short I solved puzzle 4, thanking the author for the puzzles.", "https://x.com/Arpoxy/status/1193546824289832960", { date: "2019-11-10" }), fact("ZorenX's write-up of Puzzle 04 names arpox as the solver.", "https://zorenx.medium.com/arweave-puzzle-series-puzzle-04-solved-69ca109f3614")]
	})
});
//#endregion
//#region src/collections/arweave/weave5.ts
const arweavePuzzleWeave5 = arweavePuzzle({
	id: "arweave/weave5",
	address: standard("G2BaxD9phYHJ55VaEY-aX28FtQCKLORMMQSc74IaqYg"),
	sourceUrl: "https://arweave.net/H3NuKVKHTAkb5MqTUbyY77UqiqgExrnTBgc2uKiXq00#instructions",
	startedAt: "2019-05-25 15:45:15",
	status: Status.Claimed,
	prize: 500,
	solvedAt: "2023-09-03 16:38:10",
	solveTime: 134959975,
	transactions: [
		funding("H7PEY8brbrdhiz3EMDjEcVIiTI1EUcQYyO2B8TACPMI", "2019-05-25 15:45:15", 250),
		funding("lRzGOduxfmyb7X1gz9Q_sMJpjy0LgM7vP2izY72TIN8", "2019-06-03 06:45:40", 250),
		claim("ymccg1q8qOyRlF-P9lASjgjl6_2FLiaTbdJ2Tn9HmZQ", "2023-09-03 16:38:10", 499.98423607)
	]
});
//#endregion
//#region src/collections/arweave/weave7.ts
const arweavePuzzleWeave7 = ethereumPuzzle({
	id: "arweave/weave7",
	address: standard("0x13f968d3bb996f39838ade86109b8150ba890d7e"),
	sourceUrl: "https://arweave.net/I9b6im2OKIZh44eMEquRvsISkfl189esaoDSLOO0G9Y",
	startedAt: "2019-06-10 16:40:22",
	status: Status.Claimed,
	prize: 3,
	solvedAt: "2023-09-18 09:00:11",
	solveTime: 134842789,
	transactions: [
		funding("0xbf6dbe70baaa90dd90810ca9fc6e0012bf05419ae92aa7e1d17ecf892515071c", "2019-06-10 16:40:22", 1),
		funding("0x7f892d644529d231dccfbaf5127634996fbbaf7cc7f4b4866d1c4a9e39bd2c6f", "2019-06-12 10:15:06", 1),
		funding("0x7a06401c304248848bacdd596391745176888925ed09774aa28058de1148c723", "2019-06-12 15:49:55", 1),
		claim("0xb62ae885191bd5ef9d822e2ab0c49ce6127e0efcea09fd42f1a4f552b14dc068", "2023-09-18 09:00:11", 2.994808896749136)
	]
});
//#endregion
//#region src/collections/arweave/weave8.ts
const arweavePuzzleWeave8 = arweavePuzzle({
	id: "arweave/weave8",
	address: standard("ayJQH1S6Fi52OEokLVi2tl5kr_y39LSfhJcNV0z9Ny4"),
	sourceUrl: "https://mwgauw2twixdxh3fm6mywx7tvuxo442xtckttdbhpbctxz3em5fq.arweave.net/ZYwKW1OyLjufZWeZi1_zrS7uc1eYlTmMJ3hFO-dkZ0s",
	startedAt: "2020-01-08 11:19:09",
	status: Status.Claimed,
	prize: 400,
	solvedAt: "2020-03-07 05:57:26",
	solveTime: 5078297,
	transactions: [funding("QC2WG7BkxHLnlREz6DsdoFm4wlmmSnwXYAPn9NWEvF4", "2020-01-08 11:19:09", 400), claim("IyDIQkSbPFAe7Iunxr6A7Hwzt0QTbX6_NV8Vrn7L_5M", "2020-03-07 05:57:26", 399.99999394)],
	solver: party("lia", {
		key: "lia",
		about: "Handle credited with Arweave Puzzle 8, three riddles about famous deaths.",
		facts: [fact("ZorenX's write-up of Puzzle 08 names lia as the solver of the three death riddles: Rasputin, Wilhelm, Alekhine.", "https://medium.com/@zorenskye/arweave-puzzle-series-puzzle-08-solved-34a2b32fb308")]
	})
});
//#endregion
//#region src/collections/arweave/weave9.ts
const arweavePuzzleWeave9 = ethereumPuzzle({
	id: "arweave/weave9",
	address: standard("0x6f85d220c70abb69a1205b96b566c1ed5d9c3831"),
	sourceUrl: "https://arweave.net/1--NRFY3naNwTlxBSRjzDPNUq-Cn1yLG2RmgGHZem9c",
	startedAt: "2020-01-08 11:15:41",
	status: Status.Claimed,
	prize: 100,
	currency: "DAI",
	solvedAt: "2020-06-08 06:36:33",
	solveTime: 13116052,
	transactions: [funding("0x3f2a623857ca0378d14075256d7def3ec5cfffa435a05c3bbd7cbc14e5587ae8", "2020-01-08 11:15:41", 100), claim("0x91968c60519866e1a982177ffca22d60520904e53ae6d11814fbc501ad0289bd", "2020-06-08 06:36:33", 100)]
});
//#endregion
//#region src/collections/arweave/weave10.ts
const arweavePuzzleWeave10 = arweavePuzzle({
	id: "arweave/weave10",
	address: standard("bkjJGw3NLxs8OAyRxgTL-QFpiB3lBJqZ76kDhWdB-Rs"),
	sourceUrl: "https://arweave.net/1fLPMP_smP6ipdIYbYUAZtFPwO4crdYr4kMVf5uTivg",
	startedAt: "2020-04-14 09:17:16",
	prize: 500,
	transactions: [funding("uurk6fxEsygKJmr-fJyC-3sPneslNV3ZtUx0fZxZAG0", "2020-04-14 09:17:16", 500)]
});
//#endregion
//#region src/collections/arweave/weave11.ts
const arweavePuzzleWeave11 = ethereumPuzzle({
	id: "arweave/weave11",
	address: standard("0xff2142e98e09b5344994f9beb9c56c95506b9f17"),
	sourceUrl: "https://arweave.net/CzITHnEIlkQw9SbaX5futCzFrKk1qe_NwvWnIBmP2fY",
	startedAt: "2020-04-14 09:10:29",
	prize: 1,
	transactions: [funding("0x0d4738abf9d5c03c196eee4953feeb56ff06c385fa322bc9c76e105da38d7563", "2020-04-14 09:10:29", 1)]
});
//#endregion
//#region src/collections/arweave/weave12.ts
const arweavePuzzleWeave12 = arweavePuzzle({
	id: "arweave/weave12",
	address: standard("XRGEfkMbCMHeTY9mZI9Lh6hf8EmA8RstmBFUjDm40fg"),
	sourceUrl: "https://arweave.net/gymumAAsxGlzqPL5HzoEB8Xryu61o174j7vHwx21Qoo",
	startedAt: "2020-04-14 09:17:16",
	prize: 400,
	transactions: [funding("BregUvA5IRkePHvH6G5fL54ZI-L4JF2TfO7NyRj6U-Y", "2020-04-14 09:17:16", 400)]
});
//#endregion
//#region src/collections/arweave/weave13.ts
const arweavePuzzleWeave13 = ethereumPuzzle({
	id: "arweave/weave13",
	address: standard("0x0a5c81f5bfb8ec2f47deff466a1a4e55b8fc9319"),
	sourceUrl: "https://arweave.net/icRlgZbXVq01wPrFdllafMvKXoQ6Kfo1mQMdmeyX514",
	startedAt: "2020-05-18 23:53:09",
	status: Status.Claimed,
	prize: 1,
	solvedAt: "2020-05-23 01:26:15",
	solveTime: 351186,
	transactions: [funding("0x7638cc1662742f6e3fa07e48d010744ae7c08c0a144d8efe8e8d961cee5a89ac", "2020-05-18 23:53:09", 1), claim("0x489ee0b07653ca91c52b3201b795f55824529c1acbfadeb088b9493db78e136e", "2020-05-23 01:26:15", 1)],
	solver: party("lefevre", {
		key: "lefevre",
		about: "Handle credited with Arweave Puzzle 13, an image puzzle worth 1 ETH, four days after it went up.",
		facts: [fact("ZorenX's write-up of Puzzle 13 names lefevre as the solver: eight pictures identified, their labels hashed with SHA-256 into the key.", "https://medium.com/@zorenskye/arweave-puzzle-series-puzzle-13-solved-d770655f705b")]
	})
});
//#endregion
//#region src/collections/arweave.ts
var ArweaveCollection = class ArweaveCollection extends NamedCollection {
	static key = "arweave";
	static author = party("Tiamat", {
		key: "tiamat",
		kind: PartyKind.Person,
		aliases: ["ArweaveP"],
		about: "Pseudonymous programmer behind the Arweave Puzzle Weave series and the Chronobot.io node monitor. Self-described as based in France. No other name known.",
		profiles: [profile("website", "https://chronobot.io/"), profile("twitter", "https://twitter.com/ArweaveP")],
		facts: [
			fact("Told Arweave's Community Spotlight interview: country France, occupation programmer, watching the Arweave project since early 2018.", "https://arweave.medium.com/community-spotlight-meeting-tiamat-e484655b25e0", { date: "2019-10-10" }),
			fact("Built chronobot.io alone, because nothing public showed how Arweave nodes were doing at the time.", "https://arweave.medium.com/community-spotlight-meeting-tiamat-e484655b25e0", { date: "2019-10-10" }),
			fact("Names tangible puzzles like Hanayama's and a Bitcoin puzzle on Reddit as the inspiration for the weaves, and hosts them on the permaweb for its immutability.", "https://arweave.medium.com/community-spotlight-meeting-tiamat-e484655b25e0", { date: "2019-10-10" }),
			fact("Answered whether more puzzles would come with: Maybe, if I get ideas.", "https://arweave.medium.com/community-spotlight-meeting-tiamat-e484655b25e0", { date: "2019-10-10" })
		]
	});
	static puzzles = [
		arweavePuzzleWeave1,
		arweavePuzzleWeave2,
		arweavePuzzleWeave3,
		arweavePuzzleWeave4,
		arweavePuzzleWeave5,
		arweavePuzzleWeave7,
		arweavePuzzleWeave8,
		arweavePuzzleWeave9,
		arweavePuzzleWeave10,
		arweavePuzzleWeave11,
		arweavePuzzleWeave12,
		arweavePuzzleWeave13
	];
	constructor() {
		super(ArweaveCollection.key, ArweaveCollection.author, ArweaveCollection.puzzles);
	}
};
const arweave = new ArweaveCollection();
//#endregion
export { ArweaveCollection, arweave };
