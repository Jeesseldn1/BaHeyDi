import { H as Party, _ as Puzzle, i as SingletonCollection } from "./collection.mjs";
//#region src/collections/gsmg.d.ts
/** GSMG.IO multi-phase cryptographic challenge. */
declare const gsmgPuzzle: Puzzle;
/** GSMG.IO multi-phase cryptographic challenge. */
declare class GsmgCollection extends SingletonCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "gsmg";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const gsmg: GsmgCollection;
//#endregion
export { gsmg as n, gsmgPuzzle as r, GsmgCollection as t };