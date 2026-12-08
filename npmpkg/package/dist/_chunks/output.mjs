//#region src/commands/output.ts
function printLine(value) {
	process.stdout.write(`${value}\n`);
}
function oneLine(value) {
	return value.replaceAll(/[\p{Cc}\p{Cf}\p{Zl}\p{Zp}]/gu, " ");
}
function printError(value) {
	process.stderr.write(`${oneLine(value)}\n`);
}
const jsonArg = { json: {
	type: "boolean",
	description: "Print machine-readable JSON"
} };
//#endregion
export { printLine as i, oneLine as n, printError as r, jsonArg as t };
