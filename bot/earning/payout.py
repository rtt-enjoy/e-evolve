"""
The link from reach to the wallet.

This project had two working halves that were never connected. One publishes
articles that people actually read -- 1838 views across 10 posts at the time
this was written. The other polls a receive address and reports the balance.
Nothing in the published output ever mentioned that the address existed, so
lifetime earnings after 1754 cycles were $0.00 and the comment in
``devto.publish`` had settled for "publishing is reach, not revenue".

dev.to pays nothing, which is true. But dev.to *readers* can pay, and a receive
address printed in the article is the only channel that needs no payment
processor, no platform account, no new secret, and no owner action between the
reader deciding to give something and the money arriving. That makes it the one
monetization path this stack can actually run unattended, which is why it is
the first one built.

What this is not: it is not social posting, trading, minting, or a payout. It
adds text to an article, and article publishing is explicitly allowed policy.
The bot never sends funds, never asks for a specific amount, and never touches
a key -- ``SOLANA_WALLET_ADDRESS`` is a *receive* address and reading it is all
this module does.

Two rules hold this module together:

- **No LLM call, ever.** The footer is a template. A model asked to write a
  payment footer can transpose a character in an address, and money sent to a
  transposed address is gone. Determinism here is a correctness requirement,
  not a cost saving.
- **A malformed address is never published.** This is the only irreversible
  failure mode in the feature, so the address passes real validation before it
  reaches a reader: a Solana address must decode from base58 to exactly a
  32-byte public key. When validation fails the footer is omitted and the
  article publishes without it: a post with no footer earns nothing, but a
  post with a broken address costs a reader real money.
"""
from __future__ import annotations

import hashlib
import logging
import os
import re
from typing import Any, Optional

from . import _shared

log = logging.getLogger(__name__)

DEFAULTS: dict[str, Any] = {
	# Opt-in. An owner who has not read the footer text should not discover it
	# on their own byline, so this ships false and the owner turns it on.
	"enabled": False,
	"address_env": "SOLANA_WALLET_ADDRESS",
	# The heading readers see. Deliberately plain: "Support this work" asks,
	# where "Donate now" demands, and this audience scrolls past a demand.
	"heading": "Support this work",
	# Asset-neutral on purpose. The label line directly below the note states
	# the exact tokens accepted, derived from the balance reader, so naming one
	# here as well would be a second place to go stale -- and the version that
	# said "a small USDT tip" turned away readers holding USDC on the very same
	# address.
	"note": (
		"These write-ups are researched and published with no paywall, "
		"sponsor, or tracking. If one saved you an afternoon, a small tip "
		"keeps them coming."
	),
	# No suggested amount. Naming a figure reads as a price for something the
	# reader has already been given for free, and it caps what a generous
	# reader would otherwise send.
	"show_network": True,
}

_BASE58_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def config() -> dict[str, Any]:
	"""This module's slice of config/strategy.json, read at call time."""
	return _shared.load_config("payout", DEFAULTS)


def _b58decode(value: str) -> Optional[bytes]:
	"""Decode base58 to raw bytes. None when a character is outside the alphabet.

    Written out rather than pulled from a dependency: ``requirements.txt`` is
    installed on every Actions run, and a base58 library is not worth a wheel
    download for twenty lines that cannot change.
    """
	num = 0
	for char in value:
		index = _BASE58_ALPHABET.find(char)
		if index < 0:
			return None
		num = num * 58 + index
	raw = num.to_bytes((num.bit_length() + 7) // 8, "big")
	# Leading '1's are leading zero bytes and are lost by the integer maths.
	pad = len(value) - len(value.lstrip("1"))
	return b"\x00" * pad + raw


def valid_solana_address(address: str) -> bool:
	"""True for a base58-encoded 32-byte Solana public key.

    Solana addresses have no embedded checksum, so the check is structural:
    the base58 alphabet must decode to exactly 32 bytes. That still rejects
    truncated keys, Tron/EVM addresses, and anything with the ambiguous
    characters (0, O, I, l) that base58 excludes.
    """
	if not isinstance(address, str) or not 32 <= len(address) <= 44:
		return False
	raw = _b58decode(address)
	return raw is not None and len(raw) == 32


def valid_tron_address(address: str) -> bool:
	"""Legacy helper: True for a checksum-valid TRC-20 (Tron) address.

    No longer accepted as the configured payout address after the Solana move;
    kept so old footer fixtures and legacy wallet reads can still recognise a
    Tron address during migration.

    The checksum is the point. A regex on ``^T[1-9A-HJ-NP-Za-km-z]{33}$`` also
    accepts an address with two characters swapped, and that address belongs to
    nobody -- USDT sent to it is burned. Tron encodes a double-SHA256 checksum
    in the last four bytes precisely so a typo is detectable, so we check it.
    """
	if not address.startswith("T") or len(address) != 34:
		return False
	raw = _b58decode(address)
	if raw is None or len(raw) != 25:
		return False
	body, checksum = raw[:21], raw[21:]
	if body[0] != 0x41:          # Tron mainnet version byte
		return False
	digest = hashlib.sha256(hashlib.sha256(body).digest()).digest()[:4]
	return digest == checksum


_KECCAK_ROUND_CONSTANTS = (
	0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
	0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
	0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
	0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
	0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
	0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
)
_KECCAK_ROTATIONS = (
	(0, 36, 3, 41, 18), (1, 44, 10, 45, 2), (62, 6, 43, 15, 61),
	(28, 55, 25, 21, 56), (27, 20, 39, 8, 14),
)


def keccak256(data: bytes) -> bytes:
	"""Keccak-256 as Ethereum uses it, in the standard library only.

    ``hashlib.sha3_256`` is *not* this. NIST changed the padding byte between
    Keccak's submission and the final SHA-3 standard, so the two produce
    different digests for the same input. EIP-55 predates the standard and
    specifies original Keccak with the 0x01 pad, which is why an EIP-55 check
    built on ``sha3_256`` silently rejects every valid checksummed address --
    it did here, caught by testing against a known-good address from the EIP
    itself before this shipped.

    Implemented rather than pulled in as a dependency: ``pycryptodome`` or
    ``eth-utils`` is a wheel on every Actions run to verify one address format
    the owner does not currently use. The permutation is frozen by the spec, so
    this code has no upgrade path to track.
    """
	rate = 136                                  # 1088-bit rate for 256-bit output
	state = [[0] * 5 for _ in range(5)]

	padded = bytearray(data)
	padded.append(0x01)                         # Keccak pad, not SHA-3's 0x06
	while len(padded) % rate != 0:
		padded.append(0x00)
	padded[-1] |= 0x80

	def absorb(block: bytes) -> None:
		for i in range(rate // 8):
			word = int.from_bytes(block[i * 8:i * 8 + 8], "little")
			state[i % 5][i // 5] ^= word
		permute()

	def permute() -> None:
		mask = (1 << 64) - 1
		for rc in _KECCAK_ROUND_CONSTANTS:
			# theta
			c = [state[x][0] ^ state[x][1] ^ state[x][2] ^ state[x][3] ^ state[x][4]
				 for x in range(5)]
			d = [c[(x - 1) % 5] ^ (((c[(x + 1) % 5] << 1) | (c[(x + 1) % 5] >> 63)) & mask)
				 for x in range(5)]
			for x in range(5):
				for y in range(5):
					state[x][y] ^= d[x]
			# rho + pi
			b = [[0] * 5 for _ in range(5)]
			for x in range(5):
				for y in range(5):
					r = _KECCAK_ROTATIONS[x][y]
					v = state[x][y]
					b[y][(2 * x + 3 * y) % 5] = ((v << r) | (v >> (64 - r))) & mask if r else v
			# chi
			for x in range(5):
				for y in range(5):
					state[x][y] = b[x][y] ^ ((~b[(x + 1) % 5][y] & mask) & b[(x + 2) % 5][y])
			# iota
			state[0][0] ^= rc

	for offset in range(0, len(padded), rate):
		absorb(bytes(padded[offset:offset + rate]))

	out = bytearray()
	for i in range(4):                          # 4 lanes = 32 bytes
		out += state[i % 5][i // 5].to_bytes(8, "little")
	return bytes(out)


def valid_eth_address(address: str) -> bool:
	"""Legacy helper: True for a well-formed ERC-20 address, checksum-verified.

    An all-lower or all-upper address carries no checksum to verify, so shape
    is all there is. A mixed-case one is EIP-55 encoded and the capitalisation
    *is* the checksum, so it gets verified -- which is the case that catches a
    hand-copied address with a dropped or swapped character.
    """
	if not re.fullmatch(r"0x[0-9a-fA-F]{40}", address):
		return False
	body = address[2:]
	if body == body.lower() or body == body.upper():
		return True
	digest = keccak256(body.lower().encode()).hex()
	for char, nibble in zip(body, digest):
		if char.isdigit():
			continue
		if char.isupper() != (int(nibble, 16) >= 8):
			return False
	return True


def resolve_address(cfg: dict[str, Any] | None = None) -> tuple[str, str]:
	"""Return ``(address, network)`` for the configured receive address.

    ``("", "")`` when the footer must be omitted: not set, or not
    checksum-valid. Every rejection is logged with a *masked* address -- a
    receive address is not a secret, but the logs are public build output and
    there is no reason to hand a scraper a clean copy.
    """
	cfg = cfg or config()
	env_name = str(cfg.get("address_env") or "SOLANA_WALLET_ADDRESS").strip()
	address = os.getenv(env_name, "").strip() if env_name else ""
	if not address:
		return "", ""

	if valid_solana_address(address):
		return address, "Solana (SPL)"

	# Reaching here means the owner set something that is not a spendable
	# address. Publishing it would send a reader's money nowhere, so the footer
	# is dropped and the article goes out without it.
	log.warning(
		"[payout] %s failed address validation (%s) -- footer omitted",
		env_name, mask(address),
	)
	return "", ""


def mask(address: str) -> str:
	"""``JBMxGR...aEYD``-style short form for logs and status."""
	if len(address) <= 10:
		return "…"
	return f"{address[:6]}…{address[-4:]}"


# The stock heading and the "donate" wording older posts may carry. Matched
# when an existing footer has to be replaced after the receive address changes.
_FOOTER_HEADING_RE = re.compile(
	r"^#{2,3}\s*(?:support this work|donate(?:\s+[^\n]*)?)\s*$",
	re.IGNORECASE | re.MULTILINE)
_DEFAULT_HEADING_RE = re.compile(
	r"^#{2,3}\s*support this work\s*$", re.IGNORECASE | re.MULTILINE)
# A fenced address at the very end of the body: the footer format. Base58
# covers Solana and Tron; the 0x form covers the legacy EVM format.
_FENCED_ADDRESS_END_RE = re.compile(
	r"```[^\n]*\n\s*(?:[1-9A-HJ-NP-Za-km-z]{32,44}|0x[0-9a-fA-F]{40})\s*\n```\s*\Z")


def _strip_support_footer(text: str) -> str | None:
	"""Return the body without its trailing support/donate footer, or None.

    Only a block that ends in a fenced address is considered a footer, so
    ordinary prose mentioning donations is left alone. Used to replace an old
    address's footer rather than stacking a second ask beneath it.
    """
	matches = list(_FOOTER_HEADING_RE.finditer(text))
	for match in reversed(matches):
		tail = text[match.start():]
		if not _FENCED_ADDRESS_END_RE.search(tail):
			continue
		# The footer must be the last section: another heading after it means
		# this was just a heading in the article, not a trailing ask.
		if len(re.findall(r"^#{1,3}\s", tail, re.MULTILINE)) != 1:
			continue
		return text[:match.start()].rstrip()
	return None


def has_footer(body: str, cfg: dict[str, Any] | None = None) -> bool:
	"""True when a footer carrying the *configured* address is present.

    Guards against a double footer on the paths that revise a body after the
    footer was added, and against the model spontaneously writing one.

    When an address is configured the address itself is required, not just a
    heading: after an address rotation the old footer is stale and must be
    replaced, so a heading match alone would make backfill and receipt_check
    blind to every post still asking readers to pay the old wallet. The heading
    remains the fallback when no valid address is configured (for example in
    unit tests of the markdown shape).
    """
	text = body or ""
	cfg = cfg or config()
	address, _ = resolve_address(cfg)
	if address:
		return address in text

	if _DEFAULT_HEADING_RE.search(text):
		return True

	heading = str(cfg.get("heading") or DEFAULTS["heading"]).strip()
	if heading and re.search(
			rf"^#{{2,3}}\s*{re.escape(heading)}\s*$", text,
			re.IGNORECASE | re.MULTILINE):
		return True
	return False


def accepted_assets(network: str) -> str:
	"""The tokens the ask should name, e.g. ``"USDC or USDT"``.

    The list is derived from the balance reader's stablecoin table for the
    configured chain rather than written out here, so the ask can never name
    an asset the balance reader does not count. Naming an uncounted token
    would be worse than naming too few: the tip would arrive and be reported
    as $0.00, which is the exact silent loss this whole change exists to close.

    ERC-20 keeps the plain "USDT" label, because ``_fetch_erc20_usdt`` still
    reads only the USDT contract on that chain. The ask matches the meter.
    """
	from . import wallet_assets
	if network.startswith("Solana"):
		table = wallet_assets.SOLANA_STABLECOINS
	elif network.startswith("TRC-20"):
		table = wallet_assets.STABLECOINS
	else:
		return "USDT"
	symbols = sorted({t["symbol"] for t in table.values()})
	# Keep USDT first where it exists: it is what the address was published
	# as for months on Tron.
	symbols.sort(key=lambda s: (s != "USDT", s))
	if len(symbols) == 1:
		return symbols[0]
	return f"{', '.join(symbols[:-1])} or {symbols[-1]}"


def footer(cfg: dict[str, Any] | None = None) -> str:
	"""The markdown footer, or '' when it must not be published."""
	cfg = cfg or config()
	if not cfg.get("enabled"):
		return ""
	address, network = resolve_address(cfg)
	if not address:
		return ""

	heading = str(cfg.get("heading") or DEFAULTS["heading"]).strip()
	note = str(cfg.get("note") or DEFAULTS["note"]).strip()
	assets = accepted_assets(network)
	label = f"{assets} · {network}" if cfg.get("show_network", True) else assets

	# The address goes in a fenced block, not inline prose. dev.to leaves a
	# fence untouched, while inline text can be line-wrapped or smart-quoted by
	# a renderer, and a wrapped address is a mistyped address. A fence also
	# gives the reader a copy button.
	return (
		f"\n\n## {heading}\n\n"
		f"{note}\n\n"
		f"{label}\n\n"
		"```\n"
		f"{address}\n"
		"```\n"
	)


def add_footer(article: dict, cfg: dict[str, Any] | None = None) -> dict:
	"""Append the support footer to ``article['body_markdown']``.

    Returns the article unchanged when the footer is disabled, unconfigured,
    invalid, or already present. Never raises: a footer is an enhancement, and
    losing the day's article over it would trade real reach for nothing.
    """
	try:
		block = footer(cfg)
		if not block:
			return article
		body = str(article.get("body_markdown", ""))
		if has_footer(body, cfg):
			return article
		# Replacing an older footer (e.g. the retired Tron wallet) keeps the
		# article from carrying two conflicting payment asks.
		base = _strip_support_footer(body)
		article["body_markdown"] = (base if base is not None else body).rstrip() + block
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[payout] footer skipped: %s", exc)
	return article


def status_snapshot(cfg: dict[str, Any] | None = None) -> dict[str, Any]:
	"""What the owner needs to see to know whether the earning path is live.

    ``$0.00`` lifetime earnings looks identical whether the footer is running
    and nobody has tipped yet, or the footer was never published at all. Those
    need different responses from the owner, so the difference is recorded
    rather than left to be inferred from a zero.
    """
	cfg = cfg or config()
	enabled = bool(cfg.get("enabled"))
	env_name = str(cfg.get("address_env") or "SOLANA_WALLET_ADDRESS").strip()
	raw = os.getenv(env_name, "").strip() if env_name else ""
	address, network = resolve_address(cfg) if enabled else ("", "")
	if not enabled:
		reason = "disabled in config/strategy.json (payout.enabled)"
	elif not raw:
		reason = f"{env_name} is not set"
	elif not address:
		reason = f"{env_name} is not a valid Solana address"
	else:
		reason = None
	return {
		"enabled":        enabled,
		"live":           bool(address),
		"network":        network or None,
		"address_masked": mask(address) if address else None,
		"blocked_reason": reason,
	}


def public_snapshot(cfg: dict[str, Any] | None = None) -> dict[str, Any]:
	"""The receive address in the form the public dashboard can actually use.

    This is the one place the *full* address is deliberately published, and it
    is separate from ``status_snapshot`` on purpose. That one is a diagnostic
    and stays masked, because a masked address is all the owner needs to
    recognise which wallet is configured. A dashboard tip box is not a
    diagnostic: a reader cannot pay a masked address, so publishing
    ``JBMxGR…aEYD`` there would rebuild the exact structural zero this module
    exists to close -- a receive path that looks present and cannot receive.

    The address is only exposed when ``footer()`` would already publish that
    same address to dev.to readers. So this never widens exposure: it puts the
    address where the project's own audience already sees it, on a page the
    owner already serves. It returns ``{}`` when the footer is not shipping,
    which keeps the two surfaces from disagreeing about whether the path is
    live.
    """
	cfg = cfg or config()
	if not cfg.get("enabled"):
		return {}
	address, network = resolve_address(cfg)
	if not address:
		return {}
	return {
		"address": address,
		"network": network,
		"heading": str(cfg.get("heading") or DEFAULTS["heading"]).strip(),
		"note": str(cfg.get("note") or DEFAULTS["note"]).strip(),
		# Same derived list the article footer prints, so the dashboard tip box
		# and the published ask can never disagree about what is accepted.
		"asset": accepted_assets(network),
	}
