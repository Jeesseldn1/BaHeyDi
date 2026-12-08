import { H as Party, _ as Puzzle, i as SingletonCollection } from "./collection.mjs";
//#region src/collections/bitaps.d.ts
/** Bitaps Shamir secret-sharing puzzle. */
declare const bitapsPuzzle: Puzzle;
/** Bitaps Shamir secret-sharing puzzle. */
declare class BitapsCollection extends SingletonCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "bitaps";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const bitaps: BitapsCollection;
//#endregion
export { bitaps as n, bitapsPuzzle as r, BitapsCollection as t };