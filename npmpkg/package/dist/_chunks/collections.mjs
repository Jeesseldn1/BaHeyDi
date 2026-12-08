import { S as toJson, o as formatCollection } from "./utils2.mjs";
import { r as collectionSummaries } from "./dataset2.mjs";
import { i as printLine, t as jsonArg } from "./output.mjs";
import { defineCommand } from "citty";
//#region src/commands/collections.ts
var collections_default = defineCommand({
	meta: {
		name: "collections",
		description: "List every registered collection"
	},
	args: jsonArg,
	async run({ args }) {
		const summaries = await collectionSummaries();
		if (args.json) {
			printLine(toJson(summaries));
			return;
		}
		for (const entry of summaries) printLine(formatCollection(entry));
	}
});
//#endregion
export { collections_default as default };
