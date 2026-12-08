//#region src/core/suggest.ts
function fold(text) {
	return text.toLowerCase().replaceAll(/[\s_-]+/gu, "");
}
function oneEditApart(a, b) {
	if (Math.abs(a.length - b.length) > 1) return false;
	let i = 0;
	while (i < a.length && a[i] === b[i]) i += 1;
	return a.slice(i + 1) === b.slice(i + 1) || a.slice(i) === b.slice(i + 1) || a.slice(i + 1) === b.slice(i);
}
function only(matches) {
	return matches.length === 1 ? matches[0] : void 0;
}
function closestKey(query, keys) {
	const wanted = fold(query);
	if (wanted === "") return;
	return only(keys.filter((key) => fold(key) === wanted)) ?? only(keys.filter((key) => oneEditApart(fold(key), wanted)));
}
function choice(matches) {
	const last = matches.at(-1);
	return matches.length < 2 ? last : `${matches.slice(0, -1).join(", ")} or ${last}`;
}
function closestPuzzle(name, puzzles) {
	const wanted = fold(name);
	if (wanted === "") return;
	return choice(puzzles.map((puzzle) => puzzle.id()).filter((id) => {
		const slash = id.indexOf("/");
		return slash !== -1 && fold(id.slice(slash + 1)) === wanted;
	}));
}
//#endregion
export { closestPuzzle as n, closestKey as t };
