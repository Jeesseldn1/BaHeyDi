#!/usr/bin/env node
import { t as version } from "./_chunks/version.mjs";
import { r as PuzzlesError, t as InvalidArgumentError } from "./_chunks/errors.mjs";
import { r as printError } from "./_chunks/output.mjs";
import { existsSync } from "node:fs";
import { sep } from "node:path";
import { fileURLToPath } from "node:url";
//#region src/cli.ts
const { stderr, stdout } = process;
if (!(stdout.isTTY && stdout.hasColors() && stderr.isTTY && stderr.hasColors())) process.env["NO_COLOR"] = "1";
const { defineCommand, runMain } = await import("citty");
process.stdout.on("error", (error) => {
	if (error.code === "EPIPE") process.exit(typeof process.exitCode === "number" ? process.exitCode : 0);
	throw error;
});
async function settle(value) {
	return typeof value === "function" ? value() : value;
}
function optionKeys(name, def) {
	const aliases = def.alias === void 0 ? [] : [def.alias].flat();
	return [
		name,
		name.replaceAll(/-([a-z0-9])/gu, (_, letter) => letter.toUpperCase()),
		...aliases
	];
}
function assertDeclared(name, defs, parsed) {
	const entries = Object.entries(defs);
	const positionals = entries.filter(([, def]) => def.type === "positional").map(([key]) => key);
	const options = entries.filter(([, def]) => def.type !== "positional");
	const known = /* @__PURE__ */ new Set([...positionals, ...options.flatMap(([key, def]) => optionKeys(key, def))]);
	const unknown = Object.keys(parsed).find((key) => key !== "_" && !known.has(key));
	if (unknown !== void 0) throw new InvalidArgumentError("option", `unknown ${unknown.length === 1 ? "-" : "--"}${unknown}, expected one of ${options.map(([key]) => `--${key}`).join(", ")}`);
	const surplus = parsed._[positionals.length];
	if (surplus !== void 0) {
		const takes = positionals.length === 0 ? "no positional argument" : positionals.join(" ").toUpperCase();
		throw new InvalidArgumentError("argument", `unexpected ${JSON.stringify(surplus)}, ${name} takes ${takes}`);
	}
}
async function command(load) {
	const loaded = (await load()).default;
	const run = loaded.run;
	if (run === void 0) return loaded;
	return {
		...loaded,
		async run(context) {
			try {
				const defs = loaded.args === void 0 ? void 0 : await settle(loaded.args);
				const meta = loaded.meta === void 0 ? void 0 : await settle(loaded.meta);
				if (defs !== void 0) assertDeclared(meta?.name ?? "the command", defs, context.args);
				await run(context);
			} catch (error) {
				if (!(error instanceof PuzzlesError)) throw error;
				printError(error.message);
				process.exitCode = 1;
			}
		}
	};
}
const sourceMcpCommand = new URL("../src/commands/mcp.ts", import.meta.url);
function isMcpModule(value) {
	return typeof value === "object" && value !== null && "default" in value;
}
async function loadMcpCommand() {
	const sourcePath = fileURLToPath(sourceMcpCommand);
	if (!(!import.meta.url.endsWith(".ts") && process.env["PUZZLES_DIST"] !== "1" && !sourcePath.includes(`${sep}node_modules${sep}`) && existsSync(sourcePath))) return import("./_chunks/mcp.mjs");
	const module = await import(sourceMcpCommand.href);
	if (!isMcpModule(module)) throw new TypeError(`${sourcePath} has no default command`);
	return module;
}
await runMain(defineCommand({
	meta: {
		name: "puzzles",
		version,
		description: "Crypto bounties, puzzles and challenges as typed records"
	},
	subCommands: {
		authors: () => command(() => import("./_chunks/authors.mjs")),
		balance: () => command(() => import("./_chunks/balance2.mjs")),
		collections: () => command(() => import("./_chunks/collections.mjs")),
		export: () => command(() => import("./_chunks/export.mjs")),
		hints: () => command(() => import("./_chunks/hints.mjs")),
		list: () => command(() => import("./_chunks/list.mjs")),
		mcp: () => command(loadMcpCommand),
		show: () => command(() => import("./_chunks/show.mjs")),
		solvers: () => command(() => import("./_chunks/solvers.mjs")),
		stages: () => command(() => import("./_chunks/stages.mjs")),
		stats: () => command(() => import("./_chunks/stats.mjs")),
		verify: () => command(() => import("./_chunks/verify3.mjs"))
	}
}));
//#endregion
export {};
