import { A as party, C as increase, E as p2pkh, M as profile, T as official, i as PartyKind, l as assets, m as confirmation, x as funding, y as fact } from "../_chunks/parts.mjs";
import { i as SingletonCollection, v as litecoinPuzzle } from "../_chunks/collection.mjs";
//#region src/collections/path-to-greatness.ts
const SITE = "https://p2gtreasure.com/";
const OLD = "https://p2gtreasure.com/old/index.html";
const CAPTURE = "https://web.archive.org/web/20210205193730/https://www.p2gtreasure.com/";
const CLUES_CAPTURE = "https://web.archive.org/web/20210516142206/https://www.p2gtreasure.com/";
const RULES = "https://p2gtreasure.com/old/rules.html";
const GAME = "https://p2gtreasure.com/old/p2g.html";
const TRAILER = "https://www.youtube.com/watch?v=T98D6Otefgs";
const ARG = "https://www.reddit.com/r/ARG/comments/orgh1k/i_made_a_treasure_hunt_with_a_crypto_prize/";
const ARG_REPLY = `${ARG}haakcwj/`;
const ALBUM = "https://music.apple.com/us/album/seconds-of-dream/1548289299";
const SOUNDTRACK = "https://www.youtube.com/watch?v=EojQgdZeTyM";
const treasureHunt = litecoinPuzzle({
	id: "path-to-greatness",
	address: p2pkh("LUtL7qnm3gzxKjHcfVLSjydqhhinTVmTmS", "69fb2ecbe0eed5feeb7e410b279048cd3891b789"),
	sourceUrl: SITE,
	startedAt: "2021-02-05 19:02:37",
	prize: 3.02608794,
	hints: [
		official("Clues can be found inside the demo, and will lead you to a Litecoin wallet's private key.", OLD, confirmation(CAPTURE, "Wayback capture of the first site, February 2021")),
		official("The first and last steps are the only steps I will ever provide.", RULES),
		official("The clues above will lead to a Litecoin wallet's private key.", SITE, confirmation(CLUES_CAPTURE, "Wayback capture of the site with the clue images, May 2021"))
	],
	transactions: [
		funding("7f7a13c612ccc937fede4802b24861c00b386fc116a3a57d6a4e386e93f45f21", "2021-02-02 14:57:06", .03477051),
		increase("1e2e74c76942b40b4f79a9d98c5ba00eda553e4f8ea60e2fb15b9a85fdd039f0", "2021-02-05 15:53:48", .06420958),
		increase("af864bcaa7e86a3c1de5e33dc22d8d528a07e79c349a74244358b0f647be0666", "2021-02-05 15:53:48", .57788622),
		increase("cb2462b981de7768245bc1951575c163010e0ce6dc3d3f80499fe3fe5f551458", "2021-02-05 16:05:38", .07233959),
		increase("37319ffe3ac77c1a9c413e411347938e973400761cea3c7890dfe2f9d65dc834", "2021-02-12 18:14:43", .06348393),
		increase("ebe20c79330a96bfd789b716bfa0f579088fafbb62c877bb6395ec2f25c92b86", "2021-05-15 22:54:29", .15546076),
		increase("16abed94cd0641bda707b21fcb6a9caf614524ff3590645af104d075bca10638", "2021-05-22 23:08:52", .15794155),
		increase("b83f8e1037bd07d8e82b1c4c35a3727b2919e709eecd570f83ecb743c8fa2711", "2021-07-22 18:02:39", 1.8999958)
	],
	assets: assets({
		puzzle: "computer-screen.jpg",
		hints: [
			"clue1-imagine.jpg",
			"clue2-scramble.jpg",
			"clue3-wasd.jpg",
			"clue4-chess.jpg",
			"clue5-wonders.jpg",
			"00111111.jpg",
			"qr1.jpg",
			"qr2.jpg"
		],
		sourceUrl: "https://p2gtreasure.com/Clues/p2g_clues.zip"
	})
});
var PathToGreatnessCollection = class PathToGreatnessCollection extends SingletonCollection {
	static key = "path-to-greatness";
	static author = party("Justin Patterson", {
		key: "justin-patterson",
		kind: PartyKind.Person,
		aliases: ["jpatt94"],
		about: "Game developer who hid a Litecoin treasure hunt in the gameplay demo of Path to Greatness, the 3D platformer he builds on his own, and signs the hunt's page as jpatt94.",
		profiles: [
			profile("website", SITE),
			profile("youtube", "https://www.youtube.com/@pathtogreatness8690"),
			profile("reddit", "https://www.reddit.com/user/jpatt94/"),
			profile("twitter", "https://x.com/jpatt94")
		],
		facts: [
			fact("Develops Path to Greatness, a 3D platformer about parkour movement, on his own, and wrote that donations would help him hire a level designer.", GAME),
			fact("Released the treasure hunt with a free gameplay demo of Path to Greatness and asked for donations to a second Litecoin address, half for the game and half for the prize.", CAPTURE),
			fact("Announced the treasure hunt in a 50 second trailer on the game's YouTube channel, pointing to p2gtreasure.com.", TRAILER, { date: "2021-02-05" }),
			fact("Released Seconds of Dream, a 13 track album with Few and Far Between, Nocturnal Sugars and Seconds of Dream among its titles.", ALBUM, { date: "2021-01-07" }),
			fact("Posted Seconds of Dream on the game's YouTube channel as the Path to Greatness soundtrack.", SOUNDTRACK, { date: "2019-03-18" }),
			fact("Shared the hunt on r/ARG with 3 LTC in the wallet, about $375 at the time, because he was having a hard time finding a community that would enjoy solving it.", ARG, { date: "2021-07-25" }),
			fact("Wrote a month later that he knew of no online community working on the hunt, only a few private efforts through DMs he got.", ARG_REPLY, { date: "2021-08-25" })
		]
	});
	static puzzles = [treasureHunt];
	constructor() {
		super(PathToGreatnessCollection.key, PathToGreatnessCollection.author, PathToGreatnessCollection.puzzles);
	}
};
const pathToGreatness = new PathToGreatnessCollection();
//#endregion
export { PathToGreatnessCollection, pathToGreatness, treasureHunt };
