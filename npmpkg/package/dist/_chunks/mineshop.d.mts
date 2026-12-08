import { H as Party, _ as Puzzle, i as SingletonCollection } from "./collection.mjs";
//#region src/collections/mineshop.d.ts
/**
 * The 10 ETH challenge: a twelve-word seed phrase split in half between a YouTube video and the
 * blog post it links to. The author still holds the key and spends from the wallet himself, so a
 * falling balance is not a solve.
 */
declare const mineshopPuzzle: Puzzle;
/** The 10 ETH challenge, one puzzle by Guntis Vitolins. */
declare class MineshopCollection extends SingletonCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "mineshop";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const mineshop: MineshopCollection;
//#endregion
export { mineshop as n, mineshopPuzzle as r, MineshopCollection as t };