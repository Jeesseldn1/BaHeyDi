import { o as chains } from "./chains.mjs";
import { t as Status } from "./status.mjs";
import { _ as parseStatus, y as requireChain } from "./utils2.mjs";
//#region src/commands/filters.ts
const filterArgs = {
	address: {
		type: "string",
		description: "The puzzle paying to this address, in any case the chain accepts"
	},
	chain: {
		type: "string",
		description: `Filter by chain: ${chains.join(", ")}`
	},
	status: {
		type: "string",
		description: `Filter by status: ${Object.values(Status).join(", ")}`
	},
	"with-pubkey": {
		type: "boolean",
		description: "Only puzzles with a known public key"
	}
};
function hasFilter(args) {
	return args.address !== void 0 || args.chain !== void 0 || args.collection !== void 0 || args.status !== void 0 || args["with-pubkey"] === true;
}
function filterQuery(args) {
	return {
		address: args.address,
		chain: requireChain(args.chain),
		collection: args.collection,
		status: parseStatus(args.status),
		withPubkey: args["with-pubkey"]
	};
}
//#endregion
export { filterQuery as n, hasFilter as r, filterArgs as t };
