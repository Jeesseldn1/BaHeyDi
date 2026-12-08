import { H as Party, _ as Puzzle, i as SingletonCollection } from "./collection.mjs";
//#region src/collections/80-bit.d.ts
/** 80 unknown bits in a 511-bit key, public key only in a pending spend. Taken 39 minutes in. */
declare const kTimesG80Bit: Puzzle;
/** kTimesG's 80-bit key cracking challenge from Bitcointalk. */
declare class EightyBitCollection extends SingletonCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "80-bit";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const eightyBit: EightyBitCollection;
//#endregion
export { eightyBit as n, kTimesG80Bit as r, EightyBitCollection as t };