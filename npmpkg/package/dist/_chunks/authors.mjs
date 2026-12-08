import { r as getCollection } from "./registry.mjs";
import { S as toJson, i as formatAuthorRecord, r as formatAuthor } from "./utils2.mjs";
import { c as getAuthor, n as authors, u as requireAuthor } from "./dataset2.mjs";
import { i as printLine, t as jsonArg } from "./output.mjs";
import { defineCommand } from "citty";
//#region src/commands/authors.ts
var authors_default = defineCommand({
	meta: {
		name: "authors",
		description: "List every author, or show one by author or collection key"
	},
	args: {
		key: {
			type: "positional",
			description: "Author key, or a collection key",
			required: false
		},
		...jsonArg
	},
	async run({ args }) {
		if (args.key === void 0) {
			const entries = await authors();
			printLine(args.json ? toJson(entries) : entries.map(formatAuthor).join("\n"));
			return;
		}
		const fallback = await getAuthor(args.key) === void 0 ? await getCollection(args.key) : void 0;
		const entry = await requireAuthor(fallback?.author.key ?? args.key);
		printLine(args.json ? toJson(entry) : formatAuthorRecord(entry));
	}
});
//#endregion
export { authors_default as default };
