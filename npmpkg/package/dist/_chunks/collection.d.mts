//#region src/core/chains.d.ts
/** Supported blockchain identifiers, a subset of the `@agntn/chains` keys. */
declare const Chain: {
  readonly Arweave: "arweave";
  readonly Bitcoin: "bitcoin";
  readonly BitcoinCash: "bitcoincash";
  readonly Decred: "decred";
  readonly Ethereum: "ethereum";
  readonly Litecoin: "litecoin";
  readonly Monero: "monero";
};
/** A blockchain supported by the puzzle data. */
type Chain = (typeof Chain)[keyof typeof Chain];
/** Every supported blockchain identifier. */
declare const chains: readonly ("arweave" | "bitcoin" | "bitcoincash" | "decred" | "ethereum" | "litecoin" | "monero")[];
/**
 * The native currency symbol for a chain.
 *
 * @param {Chain} chain - Chain the value belongs to.
 * @returns {string} `BTC`, `ETH` and so on.
 */
declare function chainSymbol(chain: Chain): string;
/**
 * The number of base unit decimal places in a chain's native token.
 *
 * @param {Chain} chain - Chain the value belongs to.
 * @returns {number} 8 for Bitcoin, 18 for Ethereum.
 */
declare function chainDecimals(chain: Chain): number;
/**
 * The display name for a chain.
 *
 * @param {Chain} chain - Chain the value belongs to.
 * @returns {string} `Bitcoin`, `Ethereum` and so on.
 */
declare function chainName(chain: Chain): string;
/**
 * Parses a chain key, display name, symbol, or `@agntn/chains` alias into a supported chain.
 *
 * @param {string} value - Chain key, display name, symbol, or alias.
 * @returns {Chain | undefined} The supported chain, or `undefined` when the value names none.
 */
declare function parseChain(value: string): Chain | undefined;
/**
 * Builds a transaction explorer URL on the chain's default explorer.
 *
 * @param {Chain} chain - Chain the value belongs to.
 * @param {string} txid - Transaction identifier.
 * @returns {string} The transaction explorer URL.
 */
declare function transactionExplorerUrl(chain: Chain, txid: string): string;
/**
 * Builds an address explorer URL on the chain's default explorer.
 *
 * @param {Chain} chain - Chain the value belongs to.
 * @param {string} address - Address to describe.
 * @returns {string} The address explorer URL.
 */
declare function addressExplorerUrl(chain: Chain, address: string): string;
/**
 * Whether an address matches its chain's format rules.
 *
 * @param {Chain} chain - Chain the value belongs to.
 * @param {string} address - Address to describe.
 * @returns {boolean} `true` when the chain's format check passes.
 */
declare function isValidAddress(chain: Chain, address: string): boolean;
/**
 * Whether a transaction identifier matches its chain's encoding.
 *
 * @param {Chain} chain - Chain the value belongs to.
 * @param {string} txid - Transaction identifier.
 * @returns {boolean} `true` when the chain's format check passes.
 */
declare function isValidTransactionId(chain: Chain, txid: string): boolean;
/**
 * Whether two strings name the same address on one chain. Use it instead of `===` whenever one
 * side came from a person or a model: an Ethereum address pasted from a block explorer carries an
 * EIP-55 checksum the records do not, and a bech32 address is just as valid shouted in capitals.
 *
 * @param {Chain} chain - Chain both addresses live on.
 * @param {string} left - One address.
 * @param {string} right - The other address.
 * @returns {boolean} `true` when both name the same address.
 */
declare function sameAddress(chain: Chain, left: string, right: string): boolean;
//#endregion
//#region src/core/errors.d.ts
/** Base error for puzzle data access. */
declare class PuzzlesError extends Error {
  readonly name: string;
}
/** Raised when a puzzle identifier can't be resolved. */
declare class PuzzleNotFoundError extends PuzzlesError {
  readonly name = "PuzzleNotFoundError";
  /** The unresolved puzzle identifier. */
  readonly puzzleId: string;
  /**
   * Constructs a not found error for a puzzle identifier. The optional detail says what the
   * caller could have asked for instead, so a miss does not cost a second lookup.
   */
  constructor(puzzleId: string, detail?: string);
}
/** Raised when a caller supplied argument breaks the contract every surface shares. */
declare class InvalidArgumentError extends PuzzlesError {
  readonly name = "InvalidArgumentError";
  /** The argument that failed. */
  readonly argument: string;
  /** Constructs an invalid argument error. */
  constructor(argument: string, reason: string);
}
/** Raised when an author key can't be resolved. */
declare class UnknownAuthorError extends PuzzlesError {
  readonly name = "UnknownAuthorError";
  /** The unresolved author key. */
  readonly author: string;
  /** Constructs an unknown author error, with the keys that do resolve when known. */
  constructor(author: string, detail?: string);
}
/** Raised when a solver key can't be resolved. */
declare class UnknownSolverError extends PuzzlesError {
  readonly name = "UnknownSolverError";
  /** The unresolved solver key. */
  readonly solver: string;
  /** Constructs an unknown solver error, with the keys that do resolve when known. */
  constructor(solver: string, detail?: string);
}
/** Raised when a collection name can't be resolved. */
declare class UnknownCollectionError extends PuzzlesError {
  readonly name = "UnknownCollectionError";
  /** The unresolved collection name. */
  readonly collection: string;
  /** Constructs an unknown collection error, with the keys that do resolve when known. */
  constructor(collection: string, detail?: string);
}
//#endregion
//#region src/core/balance.d.ts
/** Options for an online balance lookup through `@agntn/explorers`. */
interface BalanceOptions {
  /** API key for the chain's provider. On Ethereum it picks Etherscan over Blockscout. */
  readonly apiKey?: string | undefined;
  /** Overrides the provider's default base URL. */
  readonly baseUrl?: string | undefined;
  /** Request timeout in milliseconds; providers default to 15 seconds. */
  readonly timeout?: number | undefined;
}
/** Base error for balance lookups. */
declare class BalanceError extends PuzzlesError {
  readonly name: string;
}
/** Address rejected by a balance provider. */
declare class InvalidAddressError extends BalanceError {
  readonly name = "InvalidAddressError";
}
/** Chain without a balance provider. */
declare class UnsupportedChainError extends BalanceError {
  readonly name = "UnsupportedChainError";
}
/** Provider failed or returned an unexpected response. */
declare class BalanceProviderError extends BalanceError {
  readonly name = "BalanceProviderError";
}
//#endregion
//#region src/core/types.d.ts
/** Immutable native token balance in base units. */
declare class Balance {
  /** Confirmed base unit balance. */
  readonly confirmed: bigint;
  /** Chain whose native token is represented. */
  readonly chain: Chain;
  /** Number of decimal places in the native token, taken from the chain. */
  readonly decimals: number;
  /** Unconfirmed signed base unit balance. */
  readonly unconfirmed: bigint;
  /** Constructs a native token balance. */
  constructor(chain: Chain, confirmed: bigint, unconfirmed: bigint);
  /**
   * Returns confirmed plus unconfirmed base units.
   *
   * @returns {bigint} Confirmed plus unconfirmed base units.
   */
  total(): bigint;
  /**
   * Returns the confirmed balance in whole native token units. The double rounds a chain
   * with many decimal places; `confirmedAmount()` keeps every digit.
   *
   * @returns {number} The confirmed balance in whole native token units.
   */
  confirmedUnits(): number;
  /**
   * Returns the confirmed balance in whole native token units, exactly.
   *
   * @returns {string} The confirmed balance as a decimal string.
   */
  confirmedAmount(): string;
  /**
   * Returns the total balance in whole native token units. The double rounds a chain with
   * many decimal places; `totalAmount()` keeps every digit.
   *
   * @returns {number} The total balance in whole native token units.
   */
  totalUnits(): number;
  /**
   * Returns the total balance in whole native token units, exactly.
   *
   * @returns {string} The total balance as a decimal string.
   */
  totalAmount(): string;
}
//#endregion
//#region src/core/parts.d.ts
/** Address encodings used by puzzle targets. */
declare const AddressKind: {
  readonly P2PKH: "p2pkh";
  readonly P2SH: "p2sh";
  readonly P2WPKH: "p2wpkh";
  readonly P2WSH: "p2wsh";
  readonly Standard: "standard";
};
/** An address encoding. */
type AddressKind = (typeof AddressKind)[keyof typeof AddressKind];
/** A P2SH redeem script and its HASH160. */
interface RedeemScript {
  readonly hash: string;
  readonly script: string;
}
/** A puzzle target address. */
interface Address {
  readonly hash160?: string;
  readonly kind: AddressKind;
  readonly redeem_script?: RedeemScript;
  readonly value: string;
}
/** Public key serializations. */
declare const PubkeyFormat: {
  readonly Compressed: "compressed";
  readonly Uncompressed: "uncompressed";
};
/** A public key serialization. */
type PubkeyFormat = (typeof PubkeyFormat)[keyof typeof PubkeyFormat];
/** A public key exposed by a puzzle address. */
interface Pubkey {
  readonly format: PubkeyFormat;
  readonly value: string;
}
/** Transaction roles recorded for a puzzle address. */
declare const TransactionType: {
  readonly Claim: "claim";
  readonly Decrease: "decrease";
  readonly Funding: "funding";
  readonly Increase: "increase";
  readonly PubkeyReveal: "pubkey_reveal";
  readonly Sweep: "sweep";
};
/** A transaction role. */
type TransactionType = (typeof TransactionType)[keyof typeof TransactionType];
/** A recorded on-chain transaction. */
interface Transaction {
  readonly amount: number;
  readonly date: string;
  readonly tx_type: TransactionType;
  readonly txid: string;
}
/** A public profile link. */
interface Profile {
  readonly name: string;
  readonly url: string;
}
/** What a party is: one person, or a company or team publishing under its name. */
declare const PartyKind: {
  readonly Organization: "organization";
  readonly Person: "person";
};
/** A party's kind. */
type PartyKind = (typeof PartyKind)[keyof typeof PartyKind];
/** One thing a public source states about a party, with where it was published. */
interface Fact {
  readonly date?: string;
  readonly source: string;
  readonly text: string;
}
/**
 * A puzzle author or solver. An author or a solver with a `key` has a page of its own, and a solver
 * credited on several puzzles carries the same key on each, so the registry joins the records.
 */
interface Party {
  readonly about?: string;
  readonly addresses?: readonly string[];
  readonly aliases?: readonly string[];
  readonly facts?: readonly Fact[];
  readonly key?: string;
  readonly kind?: PartyKind;
  readonly name?: string;
  readonly profiles?: readonly Profile[];
}
/** Everything a party record takes beside its display name. */
interface PartyOptions {
  readonly about?: string;
  readonly addresses?: readonly string[];
  readonly aliases?: readonly string[];
  readonly facts?: readonly Fact[];
  readonly key?: string;
  readonly kind?: PartyKind;
  readonly profiles?: readonly Profile[];
}
/** Files shipped with a puzzle. */
interface Assets {
  readonly hints?: readonly string[];
  readonly puzzle?: string;
  readonly solution?: string;
  readonly source_url?: string;
}
/** One thing the author published for a stage: where it lives, and the repository's copy. */
interface Artifact {
  readonly file?: string;
  readonly name: string;
  readonly url: string;
}
/** One stage of a puzzle that runs in several: what it is, and what its author published for it. */
interface Stage {
  readonly about: string;
  readonly answer?: Answer;
  readonly artifacts: readonly Artifact[];
  readonly name: string;
}
/** Who gave a hint: the puzzle's author, or someone else. */
declare const HintKind: {
  readonly Community: "community";
  readonly Official: "official";
};
/** A hint's origin. */
type HintKind = (typeof HintKind)[keyof typeof HintKind];
/** An archive capture or another publication of the same hint by its author. */
interface Confirmation {
  readonly description?: string;
  readonly url: string;
}
/** A published answer to one hint, not a verified solution of the puzzle. */
interface Answer {
  readonly text: string;
  readonly source: string;
  readonly date?: string;
}
/** Optional hint metadata; an answer has its own source and publication date. */
interface HintOptions {
  readonly date?: string;
  readonly answer?: Answer;
}
/**
 * A hint with its publication source and optional corroborating link, not a verdict on its truth.
 */
interface Hint {
  readonly answer?: Answer;
  readonly confirmation?: Confirmation;
  readonly date?: string;
  readonly kind: HintKind;
  readonly source: string;
  readonly text: string;
}
/** Where external entropy came from. */
interface EntropySource {
  readonly description?: string;
  readonly url?: string;
}
/** A known or required-but-unknown BIP39 passphrase. */
type Passphrase = "Required" | {
  readonly Known: string;
};
/** External entropy used to derive a seed. */
interface Entropy {
  readonly hash: string;
  readonly passphrase?: Passphrase;
  readonly source?: EntropySource;
}
/** BIP39 seed material and its derivation path. */
interface Seed {
  readonly entropy?: Entropy;
  readonly path?: string;
  readonly phrase?: string;
  readonly xpub?: string;
}
/** Wallet Import Format material. */
interface Wif {
  readonly decrypted?: string;
  readonly encrypted?: string;
  readonly passphrase?: string;
  readonly salt?: string;
}
/** One published secret sharing share. */
interface Share {
  readonly data: string;
  readonly index: number;
}
/** Secret-sharing scheme metadata. */
interface Shares {
  readonly shares: readonly Share[];
  readonly threshold: number;
  readonly total: number;
}
/** Serialized private key material. */
interface KeyData {
  readonly bits?: number;
  /** No source printed the secret; the record rebuilt it from a published recipe. */
  readonly derived?: true;
  readonly hex?: string;
  readonly mini?: string;
  readonly seed?: Seed;
  readonly shares?: Shares;
  readonly wif?: Wif;
}
/** The one private key representation a key record exposes, in precedence order. */
type Secret = {
  readonly kind: "hex";
  readonly hex: string;
} | {
  readonly kind: "wif";
  readonly wif: string;
} | {
  readonly kind: "encrypted";
  readonly encrypted: string;
} | {
  readonly kind: "seed";
  readonly phrase: string;
  readonly path?: string | undefined;
  readonly passphrase?: Passphrase | undefined;
} | {
  readonly kind: "mini";
  readonly mini: string;
};
/**
 * The private key representation a key record exposes. `hasPrivateKey()` and verification read the
 * same answer, so a path or an xpub alone counts as no key for both.
 *
 * @param {KeyData | undefined} key - Serialized key material.
 * @returns {Secret | undefined} The secret, or `undefined` when the record has none.
 */
declare function secretOf(key: KeyData | undefined): Secret | undefined;
/**
 * Builds a legacy pay-to-public key-hash address.
 *
 * @param {string} value - Encoded address.
 * @param {string} [hash160] - HASH160 of the public key, in hex.
 * @returns {Address} The legacy pay-to-public key-hash address.
 */
declare function p2pkh(value: string, hash160?: string): Address;
/**
 * Builds a pay-to-witness-public key-hash address.
 *
 * @param {string} value - Encoded address.
 * @param {string} [hash160] - HASH160 of the public key, in hex.
 * @returns {Address} The pay-to-witness-public key-hash address.
 */
declare function p2wpkh(value: string, hash160?: string): Address;
/**
 * Records a P2WSH address without assuming a witness script.
 *
 * @param {string} value - Encoded address.
 * @returns {Address} The P2WSH address record.
 */
declare function p2wsh(value: string): Address;
/**
 * Builds a pay-to-script-hash address with its redeem script.
 *
 * @param {string} value - Encoded address.
 * @param {string} hash160 - HASH160 of the redeem script, in hex.
 * @param {RedeemScript} [redeemScript] - Redeem script, when the puzzle publishes it.
 * @returns {Address} The pay-to-script-hash address.
 */
declare function p2sh(value: string, hash160: string, redeemScript?: RedeemScript): Address;
/**
 * Builds an address for chains without Bitcoin script kinds.
 *
 * @param {string} value - Encoded address.
 * @param {string} [hash160] - HASH160 of the public key, in hex.
 * @returns {Address} The address record.
 */
declare function standard(value: string, hash160?: string): Address;
/**
 * Builds a redeem script record.
 *
 * @param {string} hash - HASH160 of the script, in hex.
 * @param {string} script - Redeem script in hex.
 * @returns {RedeemScript} The redeem script record.
 */
declare function redeemScript(hash: string, script: string): RedeemScript;
/**
 * Marks a public key as compressed.
 *
 * @param {string} value - Public key in hex.
 * @returns {Pubkey} The public key.
 */
declare function compressed(value: string): Pubkey;
/**
 * Marks a public key as uncompressed.
 *
 * @param {string} value - Public key in hex.
 * @returns {Pubkey} The public key.
 */
declare function uncompressed(value: string): Pubkey;
/**
 * Private key material assembled through chained calls. Each call returns a new builder and every
 * record is frozen, so what a puzzle hands back through `key()` and `keyData()` stays as written.
 */
declare class Key {
  #private;
  /** Starts an empty key record, or freezes the one it is given. */
  constructor(data?: KeyData);
  /**
   * Records the raw private key in hex, with an optional bit length.
   *
   * @param {string} value - Private key in hex.
   * @param {number} [bits] - Search space width in bits.
   * @returns {Key} A new builder with the value recorded.
   */
  hex(value: string, bits?: number): Key;
  /**
   * Records the search space width in bits.
   *
   * @param {number} value - Search space width in bits.
   * @returns {Key} A new builder with the value recorded.
   */
  bits(value: number): Key;
  /**
   * Records a decrypted Wallet Import Format key.
   *
   * @param {string} decrypted - Decrypted Wallet Import Format key.
   * @returns {Key} A new builder with the value recorded.
   */
  wif(decrypted: string): Key;
  /**
   * Records an encrypted BIP38 payload and, when known, its passphrase.
   *
   * @param {string} payload - Encrypted BIP38 payload.
   * @param {Readonly<{ passphrase?: string; salt?: string }>} [options] - Passphrase and salt, when known.
   * @returns {Key} A new builder with the value recorded.
   */
  encrypted(payload: string, options?: Readonly<{
    passphrase?: string;
    salt?: string;
  }>): Key;
  /**
   * Records the passphrase that produced the key.
   *
   * @param {string} value - Passphrase in clear text.
   * @returns {Key} A new builder with the value recorded.
   */
  passphrase(value: string): Key;
  /**
   * Records the salt the key derivation used, for example a WarpWallet email.
   *
   * @param {string} value - Salt string.
   * @returns {Key} A new builder with the value recorded.
   */
  salt(value: string): Key;
  /**
   * Records a BIP39 seed phrase and its derivation path.
   *
   * @param {string} phrase - BIP39 mnemonic phrase.
   * @param {string} [path] - BIP32 derivation path.
   * @returns {Key} A new builder with the value recorded.
   */
  seed(phrase: string, path?: string): Key;
  /**
   * Records a derivation path without a known phrase.
   *
   * @param {string} value - BIP32 derivation path.
   * @returns {Key} A new builder with the value recorded.
   */
  path(value: string): Key;
  /**
   * Records the extended public key of a seed.
   *
   * @param {string} value - Extended public key.
   * @returns {Key} A new builder with the value recorded.
   */
  xpub(value: string): Key;
  /**
   * Records external entropy that seeds the key.
   *
   * @param {string} hash - Hash of the entropy, in hex.
   * @param {EntropySource} [source] - Where the entropy came from.
   * @param {Passphrase} [passphrase] - BIP39 passphrase, known or marked required.
   * @returns {Key} A new builder with the value recorded.
   */
  entropy(hash: string, source?: EntropySource, passphrase?: Passphrase): Key;
  /**
   * Marks the secret as derived: no source printed it, and the record rebuilt it from a recipe
   * the author published or confirmed. The recipe itself stays in the entropy source or a hint.
   *
   * @returns {Key} A new builder with the mark recorded.
   */
  derived(): Key;
  /**
   * Records a mini private key.
   *
   * @param {string} value - Mini private key.
   * @returns {Key} A new builder with the value recorded.
   */
  mini(value: string): Key;
  /**
   * Records a secret sharing scheme and its published shares.
   *
   * @param {number} threshold - Shares needed to recover the key.
   * @param {number} total - Shares issued in total.
   * @param {readonly Share[]} published - Shares the author published.
   * @returns {Key} A new builder with the value recorded.
   */
  shares(threshold: number, total: number, published: readonly Share[]): Key;
  /**
   * Returns the serializable key record.
   *
   * @returns {KeyData} The serializable key record.
   */
  data(): KeyData;
}
/**
 * Starts key material from a raw hex private key.
 *
 * @param {string} value - Private key in hex.
 * @param {number} [bits] - Search space width in bits.
 * @returns {Key} The builder, for chaining.
 */
declare function hex(value: string, bits?: number): Key;
/**
 * Starts key material from a search space width.
 *
 * @param {number} value - Search space width in bits.
 * @returns {Key} The builder, for chaining.
 */
declare function bits(value: number): Key;
/**
 * Starts key material from a decrypted Wallet Import Format key.
 *
 * @param {string} decrypted - Decrypted Wallet Import Format key.
 * @returns {Key} The builder, for chaining.
 */
declare function wif(decrypted: string): Key;
/**
 * Starts key material from an encrypted BIP38 payload.
 *
 * @param {string} payload - Encrypted BIP38 payload.
 * @param {Readonly<{ passphrase?: string; salt?: string }>} [options] - Passphrase and salt, when known.
 * @returns {Key} The builder, for chaining.
 */
declare function encryptedWif(payload: string, options?: Readonly<{
  passphrase?: string;
  salt?: string;
}>): Key;
/**
 * Starts key material from a known passphrase, with the key itself still unpublished.
 *
 * @param {string} value - Passphrase in clear text.
 * @returns {Key} The builder, for chaining.
 */
declare function passphrase(value: string): Key;
/**
 * Starts key material from a BIP39 seed phrase.
 *
 * @param {string} phrase - BIP39 mnemonic phrase.
 * @param {string} [path] - BIP32 derivation path.
 * @returns {Key} The builder, for chaining.
 */
declare function seed(phrase: string, path?: string): Key;
/**
 * Starts key material from a derivation path alone.
 *
 * @param {string} path - BIP32 derivation path.
 * @returns {Key} The builder, for chaining.
 */
declare function derivation(path: string): Key;
/**
 * Starts key material from a mini private key.
 *
 * @param {string} value - Mini private key.
 * @returns {Key} The builder, for chaining.
 */
declare function mini(value: string): Key;
/**
 * Starts key material from a secret sharing scheme.
 *
 * @param {number} threshold - Shares needed to recover the key.
 * @param {number} total - Shares issued in total.
 * @param {readonly Share[]} published - Shares the author published.
 * @returns {Key} The builder, for chaining.
 */
declare function shares(threshold: number, total: number, published: readonly Share[]): Key;
/**
 * One published secret sharing share.
 *
 * @param {number} index - Share index.
 * @param {string} data - Share payload as published.
 * @returns {Share} The share.
 */
declare function share(index: number, data: string): Share;
/**
 * Builds an external entropy source.
 *
 * @param {string} url - Link target.
 * @param {string} [description] - Human-readable description.
 * @returns {EntropySource} The external entropy source.
 */
declare function source(url: string, description?: string): EntropySource;
/**
 * Records the transaction that funded the puzzle address.
 *
 * @param {string} txid - Transaction identifier.
 * @param {string} date - Transaction time as `YYYY-MM-DD HH:MM:SS`.
 * @param {number} amount - Amount moved, in whole native units.
 * @returns {Transaction} The funding transaction.
 */
declare function funding(txid: string, date: string, amount: number): Transaction;
/**
 * Records a top-up of the prize.
 *
 * @param {string} txid - Transaction identifier.
 * @param {string} date - Transaction time as `YYYY-MM-DD HH:MM:SS`.
 * @param {number} amount - Amount moved, in whole native units.
 * @returns {Transaction} The top-up transaction.
 */
declare function increase(txid: string, date: string, amount: number): Transaction;
/**
 * Records a partial withdrawal by the author.
 *
 * @param {string} txid - Transaction identifier.
 * @param {string} date - Transaction time as `YYYY-MM-DD HH:MM:SS`.
 * @param {number} amount - Amount moved, in whole native units.
 * @returns {Transaction} The withdrawal transaction.
 */
declare function decrease(txid: string, date: string, amount: number): Transaction;
/**
 * Records the transaction that exposed the public key.
 *
 * @param {string} txid - Transaction identifier.
 * @param {string} date - Transaction time as `YYYY-MM-DD HH:MM:SS`.
 * @param {number} amount - Amount moved, in whole native units.
 * @returns {Transaction} The public key reveal transaction.
 */
declare function pubkeyReveal(txid: string, date: string, amount: number): Transaction;
/**
 * Records the transaction that collected the prize.
 *
 * @param {string} txid - Transaction identifier.
 * @param {string} date - Transaction time as `YYYY-MM-DD HH:MM:SS`.
 * @param {number} amount - Amount moved, in whole native units.
 * @returns {Transaction} The claim transaction.
 */
declare function claim(txid: string, date: string, amount: number): Transaction;
/**
 * Records a sweep of the address by a third party.
 *
 * @param {string} txid - Transaction identifier.
 * @param {string} date - Transaction time as `YYYY-MM-DD HH:MM:SS`.
 * @param {number} amount - Amount moved, in whole native units.
 * @returns {Transaction} The sweep transaction.
 */
declare function sweep(txid: string, date: string, amount: number): Transaction;
/**
 * Builds a public profile link.
 *
 * @param {string} name - Profile label, such as `website` or `twitter`.
 * @param {string} url - Link target.
 * @returns {Profile} The public profile link.
 */
declare function profile(name: string, url: string): Profile;
/**
 * Records one thing a public source states about a party. It is the source's claim, not a verdict.
 *
 * @param {string} text - The statement, on one line.
 * @param {string} source - Where it was published.
 * @param {Readonly<{ date?: string }>} [options] - The publication date, when known.
 * @returns {Fact} The fact with absent metadata omitted.
 */
declare function fact(text: string, source: string, options?: Readonly<{
  date?: string;
}>): Fact;
/**
 * Builds an author or solver record. An author gets a `key` and a `kind`, and so does a named
 * solver; what research found goes in `facts`, each with the page that states it.
 *
 * @param {string} [name] - Display name, when known.
 * @param {PartyOptions} [options] - Key, kind, aliases, addresses, profile links and sourced facts.
 * @returns {Party} The author or solver record.
 */
declare function party(name?: string, options?: PartyOptions): Party;
/**
 * The asset record of a puzzle.
 *
 * @param {Readonly<{ hints?: readonly string[]; puzzle?: string; solution?: string; sourceUrl?: string }>} options - File names under the collection's asset directory and their source.
 * @returns {Assets} The asset record.
 */
declare function assets(options: Readonly<{
  hints?: readonly string[];
  puzzle?: string;
  solution?: string;
  sourceUrl?: string;
}>): Assets;
/**
 * Records one thing the author published for a stage.
 *
 * @param {string} name - What it is, as the stage shows it.
 * @param {string} url - Where the author published it.
 * @param {string} [file] - Its copy under the collection's asset directory, if the repo keeps one.
 * @returns {Artifact} The artifact.
 */
declare function artifact(name: string, url: string, file?: string): Artifact;
/**
 * Records one stage of a puzzle, in the order its author runs them.
 *
 * @param {string} name - The stage's name, in the author's words when the author gives one.
 * @param {string} about - What the stage puts in front of you, on one line, without its answer.
 * @param {readonly Artifact[]} artifacts - What the author published for it.
 * @param {Answer} [solution] - The published answer that gets you past it, with its own source.
 * @returns {Stage} The stage.
 */
declare function stage(name: string, about: string, artifacts: readonly Artifact[], solution?: Answer): Stage;
/**
 * What confirms where a hint came from.
 *
 * @param {string} url - An archive or another page where the author published the same hint.
 * @param {string} [description] - What the link shows.
 * @returns {Confirmation} The confirmation.
 */
declare function confirmation(url: string, description?: string): Confirmation;
/**
 * Records a published answer without changing the original hint.
 *
 * @param {string} text - The published answer, on one line.
 * @param {string} source - Where the answer was published.
 * @param {Readonly<{ date?: string }>} [options] - Its publication date, when known.
 * @returns {Answer} The answer with absent metadata omitted.
 */
declare function answer(text: string, source: string, options?: Readonly<{
  date?: string;
}>): Answer;
/**
 * Records a hint the puzzle's author published.
 *
 * @param {string} text - The hint as the source states it, on one line.
 * @param {string} source - Where the author published it.
 * @param {Confirmation} [confirmation] - An optional archive or republication of this hint.
 * @param {HintOptions} [options] - The hint's publication date and any separately published answer.
 * @returns {Hint} The hint.
 */
declare function official(text: string, source: string, confirmation?: Confirmation, options?: HintOptions): Hint;
/**
 * Records a hint someone other than the author gave, right or not.
 *
 * @param {string} text - The hint as the source states it, on one line.
 * @param {string} source - Where it was published.
 * @param {Confirmation} [confirmation] - An optional archive or republication of this hint.
 * @param {HintOptions} [options] - The hint's publication date and any separately published answer.
 * @returns {Hint} The hint.
 */
declare function community(text: string, source: string, confirmation?: Confirmation, options?: HintOptions): Hint;
//#endregion
//#region src/core/status.d.ts
/** Puzzle lifecycle states. */
declare const Status: {
  readonly Claimed: "claimed";
  readonly Expired: "expired";
  readonly Solved: "solved";
  readonly Swept: "swept";
  readonly Unsolved: "unsolved";
};
/** A puzzle lifecycle state. */
type Status = (typeof Status)[keyof typeof Status];
//#endregion
//#region src/core/puzzle.d.ts
/** Serialized puzzle record. Absent fields are omitted, never null. */
interface PuzzleData {
  readonly address: Address;
  readonly assets?: Assets;
  readonly chain: Chain;
  readonly currency?: string;
  readonly hints?: readonly Hint[];
  readonly id: string;
  readonly key?: KeyData;
  readonly pre_genesis?: boolean;
  readonly prize?: number;
  readonly pubkey?: Pubkey;
  readonly solve_date?: string;
  readonly solve_time?: number;
  readonly solver?: Party;
  readonly source_url: string;
  readonly stages?: readonly Stage[];
  readonly start_date: string;
  readonly status: Status;
  readonly transactions?: readonly Transaction[];
}
/** One file a puzzle ships: its role, its name under `assets/<collection>/`, and where it lives. */
interface AssetLink {
  readonly file: string;
  readonly kind: "puzzle" | "hint" | "solution" | "artifact";
  readonly path: string;
  readonly url: string;
}
/**
 * One crypto puzzle. Subclasses say what the target is, what's known about its key and what
 * happened on chain. Everything computable from those answers lives here.
 */
declare abstract class Puzzle {
  /** Universal identifier shaped as `collection/name`, or the bare collection key for singletons. */
  abstract id(): string;
  /** Chain the target address lives on. */
  abstract chain(): Chain;
  /** Target address record. */
  abstract address(): Address;
  /** Page that documents the puzzle. */
  abstract sourceUrl(): string;
  /** When the puzzle was funded or announced. */
  abstract startedAt(): string;
  /**
   * Lifecycle state. Override for anything that isn't still open.
   *
   * @returns {Status} Lifecycle state. Override for anything that isn't still open.
   */
  status(): Status;
  /**
   * Public key, once the address exposed one.
   *
   * @returns {Pubkey | undefined} Public key, once the address exposed one.
   */
  pubkey(): Pubkey | undefined;
  /**
   * Private key material, as far as it's public.
   *
   * @returns {Readonly<Key> | undefined} Private key material, as far as it's public.
   */
  key(): Readonly<Key> | undefined;
  /**
   * Prize in the chain's native token unless `currency()` says otherwise.
   *
   * @returns {number | undefined} Prize in the chain's native token unless `currency()` says otherwise.
   */
  prize(): number | undefined;
  /**
   * Prize currency when it isn't the native token.
   *
   * @returns {string | undefined} Prize currency when it isn't the native token.
   */
  currency(): string | undefined;
  /**
   * When the puzzle was solved.
   *
   * @returns {string | undefined} When the puzzle was solved.
   */
  solvedAt(): string | undefined;
  /**
   * How long the puzzle stood, in seconds.
   *
   * @returns {number | undefined} How long the puzzle stood, in seconds.
   */
  solveTime(): number | undefined;
  /**
   * Whether the address predates the Bitcoin genesis block conventions.
   *
   * @returns {boolean} Whether the address predates the Bitcoin genesis block conventions.
   */
  preGenesis(): boolean;
  /**
   * Transactions recorded for the address, in chronological order.
   *
   * @returns {readonly Transaction[]} Transactions recorded for the address, in chronological order.
   */
  transactions(): readonly Transaction[];
  /**
   * Who solved it, when that's known.
   *
   * @returns {Party | undefined} Who solved it, when that's known.
   */
  solver(): Party | undefined;
  /**
   * Images and hints shipped with the puzzle.
   *
   * @returns {Assets | undefined} Images and hints shipped with the puzzle.
   */
  assets(): Assets | undefined;
  /**
   * The stages of a puzzle that runs in several, in the author's order, each with what the author
   * published for it.
   *
   * @returns {readonly Stage[]} The stages, or an empty list for a puzzle that runs in one.
   */
  stages(): readonly Stage[];
  /**
   * Hints about this puzzle alone, in record order; the collection's sit on `Collection.hints`.
   *
   * @returns {readonly Hint[]} The hints, or an empty list when the record has none.
   */
  hints(): readonly Hint[];
  /**
   * Collection segment of the identifier.
   *
   * @returns {string} Collection segment of the identifier.
   */
  collection(): string;
  /**
   * Name segment of the identifier, empty for singletons.
   *
   * @returns {string} Name segment of the identifier, empty for singletons.
   */
  name(): string;
  /**
   * Serializable key material.
   *
   * @returns {KeyData | undefined} Serializable key material.
   */
  keyData(): KeyData | undefined;
  /**
   * Prize currency, falling back to the chain's native symbol.
   *
   * @returns {string} Prize currency, falling back to the chain's native symbol.
   */
  prizeCurrency(): string;
  /**
   * Whether the public key is known.
   *
   * @returns {boolean} Whether the public key is known.
   */
  hasPubkey(): boolean;
  /**
   * Whether any private key representation is known.
   *
   * @returns {boolean} Whether any private key representation is known.
   */
  hasPrivateKey(): boolean;
  /**
   * Whether the private key is known only because the record rebuilt it from a published recipe,
   * not because a source printed it.
   *
   * @returns {boolean} Whether the known private key is derived.
   */
  hasDerivedKey(): boolean;
  /**
   * Fetches the current native token balance of the target address.
   *
   * The `@agntn/explorers` provider for the chain loads on first use, so the
   * package imports without any network code. Monero has no provider and
   * rejects with `UnsupportedChainError`.
   *
   * @param {BalanceOptions} [options] - Lookup options.
   * @returns {Promise<Balance>} The current native token balance of the target address.
   */
  balance(options?: BalanceOptions): Promise<Balance>;
  /**
   * Inclusive key range implied by the declared bit length.
   *
   * @returns {readonly [bigint, bigint] | undefined} Inclusive key range implied by the declared bit length.
   */
  keyRange(): readonly [bigint, bigint] | undefined;
  /**
   * First transaction of a given role.
   *
   * @param {TransactionType} type - Transaction role.
   * @returns {Transaction | undefined} First transaction of a given role.
   */
  transaction(type: TransactionType): Transaction | undefined;
  /**
   * First funding transaction.
   *
   * @returns {Transaction | undefined} First funding transaction.
   */
  fundingTransaction(): Transaction | undefined;
  /**
   * First claim transaction.
   *
   * @returns {Transaction | undefined} First claim transaction.
   */
  claimTransaction(): Transaction | undefined;
  /**
   * Solve duration rendered with stable calendar approximations.
   *
   * @returns {string | undefined} Solve duration rendered with stable calendar approximations.
   */
  formattedSolveTime(): string | undefined;
  /**
   * Path from the repository root of the primary asset.
   *
   * @returns {string | undefined} Path from the repository root of the primary asset.
   */
  assetPath(): string | undefined;
  /**
   * Canonical remote URL of the primary asset.
   *
   * @returns {string | undefined} Canonical remote URL of the primary asset.
   */
  assetUrl(): string | undefined;
  /**
   * Every file the record ships, once each: the puzzle image as `assetPath()` and `assetUrl()`
   * answer it, then the hints, the solution and the stage artifacts, each with its path from the
   * repository root and its canonical remote URL.
   *
   * @returns {readonly AssetLink[]} The files, or an empty list when the record ships none.
   */
  assetLinks(): readonly AssetLink[];
  /**
   * Address explorer URL.
   *
   * @returns {string} Address explorer URL.
   */
  explorerUrl(): string;
  /**
   * Claim transaction explorer URL.
   *
   * @returns {string | undefined} Claim transaction explorer URL.
   */
  claimExplorerUrl(): string | undefined;
  /**
   * Serializes the puzzle, omitting everything it doesn't have. The record comes back frozen
   * through, so the dataset views built from it stay as written whatever a subclass hands over.
   *
   * @returns {PuzzleData} The serialized record without absent fields.
   */
  toJSON(): PuzzleData;
}
/** A puzzle whose target address lives on Bitcoin. */
declare abstract class BitcoinPuzzle extends Puzzle {
  chain(): Chain;
}
/** A puzzle whose target address lives on Bitcoin Cash. */
declare abstract class BitcoinCashPuzzle extends Puzzle {
  chain(): Chain;
}
/** A puzzle whose target address lives on Ethereum. */
declare abstract class EthereumPuzzle extends Puzzle {
  chain(): Chain;
}
/** A puzzle whose target address lives on Litecoin. */
declare abstract class LitecoinPuzzle extends Puzzle {
  chain(): Chain;
}
/** A puzzle whose target address lives on Decred. */
declare abstract class DecredPuzzle extends Puzzle {
  chain(): Chain;
}
/** A puzzle whose target address lives on Arweave. */
declare abstract class ArweavePuzzle extends Puzzle {
  chain(): Chain;
}
/** A puzzle whose target address lives on Monero. */
declare abstract class MoneroPuzzle extends Puzzle {
  chain(): Chain;
}
/**
 * Static data record behind a puzzle a factory builds. An absent field means the puzzle doesn't have
 * it, like a missing override on a handwritten subclass. The factory freezes the record through, so
 * every accessor hands back the data as written and no caller can rewrite it for everyone else.
 */
interface PuzzleSpec {
  readonly address: Address;
  readonly assets?: Assets;
  readonly currency?: string;
  readonly hints?: readonly Hint[];
  readonly id: string;
  readonly key?: Readonly<Key>;
  readonly preGenesis?: boolean;
  readonly prize?: number;
  readonly pubkey?: Pubkey;
  readonly solvedAt?: string;
  readonly solveTime?: number;
  readonly solver?: Party;
  readonly sourceUrl: string;
  readonly stages?: readonly Stage[];
  readonly startedAt: string;
  readonly status?: Status;
  readonly transactions?: readonly Transaction[];
}
/**
 * Builds a Bitcoin puzzle from its data record.
 *
 * @param {PuzzleSpec} spec - The puzzle's data record.
 * @returns {Puzzle} The Bitcoin puzzle.
 */
declare function bitcoinPuzzle(spec: PuzzleSpec): Puzzle;
/**
 * Builds a Bitcoin Cash puzzle from its data record.
 *
 * @param {PuzzleSpec} spec - The puzzle's data record.
 * @returns {Puzzle} The Bitcoin Cash puzzle.
 */
declare function bitcoinCashPuzzle(spec: PuzzleSpec): Puzzle;
/**
 * Builds an Ethereum puzzle from its data record.
 *
 * @param {PuzzleSpec} spec - The puzzle's data record.
 * @returns {Puzzle} The Ethereum puzzle.
 */
declare function ethereumPuzzle(spec: PuzzleSpec): Puzzle;
/**
 * Builds a Litecoin puzzle from its data record.
 *
 * @param {PuzzleSpec} spec - The puzzle's data record.
 * @returns {Puzzle} The Litecoin puzzle.
 */
declare function litecoinPuzzle(spec: PuzzleSpec): Puzzle;
/**
 * Builds a Decred puzzle from its data record.
 *
 * @param {PuzzleSpec} spec - The puzzle's data record.
 * @returns {Puzzle} The Decred puzzle.
 */
declare function decredPuzzle(spec: PuzzleSpec): Puzzle;
/**
 * Builds an Arweave puzzle from its data record.
 *
 * @param {PuzzleSpec} spec - The puzzle's data record.
 * @returns {Puzzle} The Arweave puzzle.
 */
declare function arweavePuzzle(spec: PuzzleSpec): Puzzle;
/**
 * Builds a Monero puzzle from its data record.
 *
 * @param {PuzzleSpec} spec - The puzzle's data record.
 * @returns {Puzzle} The Monero puzzle.
 */
declare function moneroPuzzle(spec: PuzzleSpec): Puzzle;
//#endregion
//#region src/core/verify.d.ts
/** Successful puzzle key verification. */
interface VerifySuccess {
  readonly derivedAddress: string;
  readonly error: null;
  readonly expectedAddress: string;
  readonly id: string;
  readonly privateKey: string;
  readonly verified: true;
}
/** Failed or unavailable puzzle key verification. */
interface VerifyFailure {
  readonly derivedAddress: string | null;
  readonly error: string;
  readonly expectedAddress: string;
  readonly id: string;
  readonly privateKey: null;
  /** True when the key material can't be checked at all, false when checkable material failed to match. */
  readonly unavailable: boolean;
  readonly verified: false;
}
/** Result of verifying a puzzle's known key material. */
type VerifyResult = VerifySuccess | VerifyFailure;
/**
 * Verifies that a puzzle's known key material derives its stored address. The first call loads
 * the keys wallets; later calls reuse them.
 *
 * @param {Puzzle} puzzle - The puzzle.
 * @returns {Promise<VerifyResult>} The outcome, with the derived address when a key was available.
 */
declare function verify(puzzle: Puzzle): Promise<VerifyResult>;
//#endregion
//#region src/core/collection.d.ts
/**
 * A named set of puzzles. The subclass supplies identity, author, the list and the hints every
 * puzzle in it inherits. Everything a caller does with them is implemented once, here.
 */
declare abstract class Collection<Query> {
  #private;
  /** Collection author. */
  readonly author: Party;
  /** Hints that hold for every puzzle in the collection, ahead of a puzzle's own. */
  readonly hints: readonly Hint[];
  /** Stable collection key used in puzzle identifiers. */
  readonly key: string;
  /** Freezes the author, the hints and the puzzle list, then indexes the list by identifier. */
  constructor(key: string, author: Party, puzzles: readonly Puzzle[], hints?: readonly Hint[]);
  /** Turns a collection-specific query into a universal puzzle identifier. */
  protected abstract idFor(query: Query): string | undefined;
  /**
   * Every puzzle, in list order.
   *
   * @returns {readonly Puzzle[]} Every puzzle, in list order.
   */
  all(): readonly Puzzle[];
  /**
   * Looks up a puzzle, returning `undefined` when a miss is expected.
   *
   * @param {Query} query - Query in the collection's own terms.
   * @returns {Puzzle | undefined} The puzzle, or `undefined` when the collection has no such query.
   */
  get(query: Query): Puzzle | undefined;
  /**
   * Looks up a puzzle or throws.
   *
   * @param {Query} query - Query in the collection's own terms.
   * @returns {Puzzle} The matching puzzle.
   */
  require(query: Query): Puzzle;
  /**
   * Looks up a puzzle by its universal identifier.
   *
   * @param {string} id - Universal puzzle identifier.
   * @returns {Puzzle} The matching puzzle.
   */
  requireId(id: string): Puzzle;
  /**
   * Fetches the selected puzzle's current native token balance.
   *
   * @param {Query} query - Query in the collection's own terms.
   * @param {BalanceOptions} [options] - Lookup options.
   * @returns {Promise<Balance>} The selected puzzle's current native token balance.
   */
  balance(query: Query, options?: BalanceOptions): Promise<Balance>;
  /**
   * Fetches a balance through the universal identifier.
   *
   * @param {string} id - Universal puzzle identifier.
   * @param {BalanceOptions} [options] - Lookup options.
   * @returns {Promise<Balance>} The on-chain balance of the puzzle address.
   */
  balanceById(id: string, options?: BalanceOptions): Promise<Balance>;
  /**
   * Checks the selected puzzle's known key material against its address.
   *
   * @param {Query} query - Query in the collection's own terms.
   * @returns {Promise<VerifyResult>} The verification outcome.
   */
  verify(query: Query): Promise<VerifyResult>;
  /**
   * Checks key material through the universal identifier.
   *
   * @param {string} id - Universal puzzle identifier.
   * @returns {Promise<VerifyResult>} The verification outcome.
   */
  verifyById(id: string): Promise<VerifyResult>;
  /**
   * Every hint that holds for the selected puzzle: the collection's, then the puzzle's own.
   *
   * @param {Query} query - Query in the collection's own terms.
   * @returns {readonly Hint[]} The hints, or an empty list when neither recorded any.
   */
  hintsFor(query: Query): readonly Hint[];
  /**
   * Every hint that holds for a puzzle, through the universal identifier.
   *
   * @param {string} id - Universal puzzle identifier.
   * @returns {readonly Hint[]} The collection's hints, then the puzzle's own.
   */
  hintsById(id: string): readonly Hint[];
  /**
   * Solved puzzles.
   *
   * @returns {readonly Puzzle[]} Solved puzzles.
   */
  solved(): readonly Puzzle[];
  /**
   * Puzzles still open.
   *
   * @returns {readonly Puzzle[]} Puzzles still open.
   */
  unsolved(): readonly Puzzle[];
  /**
   * Puzzles whose public key is known.
   *
   * @returns {readonly Puzzle[]} Puzzles whose public key is known.
   */
  withPubkey(): readonly Puzzle[];
  /**
   * How many puzzles the collection holds.
   *
   * @returns {number} How many puzzles the collection holds.
   */
  count(): number;
  /**
   * How many are solved.
   *
   * @returns {number} How many are solved.
   */
  solvedCount(): number;
  /**
   * How many are still open.
   *
   * @returns {number} How many are still open.
   */
  unsolvedCount(): number;
}
/**
 * A collection addressed by string names, `decred-janus` or `zden/decred-janus`. A query of
 * another type is a miss, not a `TypeError`.
 */
declare class NamedCollection extends Collection<string> {
  protected idFor(query: string): string | undefined;
}
/**
 * A collection addressed by puzzle numbers, `71`, `"71"` or `"b1000/71"`. Only that spelling
 * resolves: `Number()` would read `"0x47"`, `" 71 "` and `"71.0"` as 71 and `"7e1"` as 70.
 */
declare class NumericCollection extends Collection<number | string> {
  #private;
  protected idFor(query: number | string): string | undefined;
}
/** A collection holding one puzzle whose ID equals the collection key. */
declare class SingletonCollection extends Collection<void | string> {
  /** Builds a singleton collection and rejects anything that isn't one. */
  constructor(key: string, author: Party, puzzles: readonly Puzzle[], hints?: readonly Hint[]);
  protected idFor(query: void | string): string | undefined;
}
//#endregion
export { Shares as $, addressExplorerUrl as $t, Answer as A, secretOf as At, Key as B, Balance as Bt, decredPuzzle as C, p2wpkh as Ct, Status as D, profile as Dt, moneroPuzzle as E, passphrase as Et, EntropySource as F, stage as Ft, Passphrase as G, UnsupportedChainError as Gt, Party as H, BalanceOptions as Ht, Fact as I, standard as It, PubkeyFormat as J, PuzzlesError as Jt, Profile as K, InvalidArgumentError as Kt, Hint as L, sweep as Lt, Assets as M, share as Mt, Confirmation as N, shares as Nt, Address as O, pubkeyReveal as Ot, Entropy as P, source as Pt, Share as Q, Chain as Qt, HintKind as R, uncompressed as Rt, bitcoinPuzzle as S, p2sh as St, litecoinPuzzle as T, party as Tt, PartyKind as U, BalanceProviderError as Ut, KeyData as V, BalanceError as Vt, PartyOptions as W, InvalidAddressError as Wt, Secret as X, UnknownCollectionError as Xt, RedeemScript as Y, UnknownAuthorError as Yt, Seed as Z, UnknownSolverError as Zt, Puzzle as _, hex as _t, VerifyFailure as a, isValidTransactionId as an, artifact as at, arweavePuzzle as b, official as bt, verify as c, transactionExplorerUrl as cn, claim as ct, BitcoinCashPuzzle as d, confirmation as dt, chainDecimals as en, Stage as et, BitcoinPuzzle as f, decrease as ft, MoneroPuzzle as g, funding as gt, LitecoinPuzzle as h, fact as ht, SingletonCollection as i, isValidAddress as in, answer as it, Artifact as j, seed as jt, AddressKind as k, redeemScript as kt, ArweavePuzzle as l, community as lt, EthereumPuzzle as m, encryptedWif as mt, NamedCollection as n, chainSymbol as nn, TransactionType as nt, VerifyResult as o, parseChain as on, assets as ot, DecredPuzzle as p, derivation as pt, Pubkey as q, PuzzleNotFoundError as qt, NumericCollection as r, chains as rn, Wif as rt, VerifySuccess as s, sameAddress as sn, bits as st, Collection as t, chainName as tn, Transaction as tt, AssetLink as u, compressed as ut, PuzzleData as v, increase as vt, ethereumPuzzle as w, p2wsh as wt, bitcoinCashPuzzle as x, p2pkh as xt, PuzzleSpec as y, mini as yt, HintOptions as z, wif as zt };