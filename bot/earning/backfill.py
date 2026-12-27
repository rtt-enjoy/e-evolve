"""
Put the receive path onto the articles that already have the readers.

``payout`` closed the structural zero for everything published *from now on*.
It did nothing for what was already out there, because the footer is attached
inside ``devto.publish`` and that is a POST -- it only ever runs on a new post.

At the time this was written that omission was most of the audience. The
account held 11 published articles carrying 1,949 lifetime views, and one of
them alone held 1,652 of them -- 85% of every reader this project has ever had
was looking at a post with no way to pay. New publishing adds roughly 177 views
per article, so it would take eleven consecutive perfect publishing days just to
match the reach that already exists and keeps accruing: those posts are
evergreen search traffic, which is why one of them is eight times the size of
anything published since.

Scored against Principle 2 of the doctrine this is the strongest channel left:

- **No new secret.** ``DEV_TO_API_KEY`` already publishes and already reads
  stats. ``PUT /api/articles/{id}`` takes the same key, and Forem scopes the
  lookup to the key's own articles.
- **No owner action**, per post or at all.
- **Within policy.** Editing our own article is publishing, which is the one
  outward action this project explicitly allows. Nothing is sent to anybody.
- **Verifiable on-chain**, like every other tip.
- **Reuses output already produced** -- no new writing, no new LLM call, no new
  maintenance surface.

Three rules hold it together.

**It never edits prose.** The only mutation is appending the same deterministic
footer ``payout`` already renders. There is no LLM call here, for the same
reason there is none in ``payout``: a model rewriting a post that earns real
traffic can silently degrade it, and no gate downstream would catch it, because
the gates run on drafts and these are live posts.

**A post whose body it cannot safely reproduce is skipped.** A dev.to body that
opens with YAML front matter has its title and tags re-read from that block on
save, and Forem's tag handling clears the existing list first. Nothing this bot
publishes uses front matter, but "probably not" is not a safe basis for
rewriting the account's best post, so those are detected and left alone.

**Editing does not re-surface a post.** Forem preserves ``published_at`` on
update, so this does not push old posts back into the feed and does not
counterfeit the follow-up path. It adds an ask to what people already read.
"""
from __future__ import annotations

import logging
import os
from datetime import datetime, timezone
from typing import Any

from . import _shared, devto, devto_stats, payout

log = logging.getLogger(__name__)

DEFAULTS: dict[str, Any] = {
	"enabled": True,
	# Per cycle, not total. The back catalogue is small and this is bounded
	# work, but a cap keeps one bad cycle from touching every post at once and
	# stays well clear of Forem's article-update rate limit.
	"max_per_cycle": 3,
	"history_limit": 200,
}


def config() -> dict[str, Any]:
	"""This module's slice of config/strategy.json, read at call time."""
	return _shared.load_config("backfill", DEFAULTS)


def _state(status: dict) -> dict:
	return status.setdefault("backfill", {
		"done_ids": [],
		"skipped": {},
		"updated_total": 0,
		"last_run": None,
		"last_reason": None,
	})


def needs_footer(post: dict, cfg: dict[str, Any] | None = None) -> bool:
	"""True when this post has no ask, or an ask naming the old address.

    ``has_footer`` is asked about the *live* body rather than trusting local
    history, so a post edited by hand on dev.to is read as it actually is. It
    requires the currently configured address, so a footer left over from the
    retired wallet is treated as stale and replaced (not appended to).
    """
	body = str(post.get("body_markdown") or "")
	if not body.strip():
		return False
	if devto.has_front_matter(body):
		return False
	return not payout.has_footer(body, cfg)


# --- Cross-link phase -------------------------------------------------------
# The footer backfill finished: every post carries the ask, and receipt_check
# confirms it. What the catalogue still lacks is *paths*: the view distribution
# is extremely top-heavy (one old post holds roughly 40% of all-time views), and
# a reader landing on it has no way to discover the newest footered posts. A
# deterministic 'More from this desk' section on the highest-traffic posts turns
# that dead end into a funnel. Same rules as the footer work: append-only, no
# prose rewritten, no LLM call, front-matter bodies skipped, capped per cycle.
_CROSSLINK_HEADING = "## More from this desk"
_CROSSLINKS_PER_POST = 3
_CROSSLINKS_PER_CYCLE = 2


def _crosslink_section(body: str, links: list[tuple[str, str]]) -> str:
	"""Body with the cross-link section appended, or '' when nothing new to add.

    A post that already links every candidate is left untouched, so this can
    never spend a write to produce an unchanged body.
    """
	usable = [(t, u) for t, u in links if u and u not in body]
	if not usable:
		return ""
	lines = "\n".join(f"- [{t}]({u})" for t, u in usable[:_CROSSLINKS_PER_POST])
	return body.rstrip() + (
		f"\n\n{_CROSSLINK_HEADING}\n\n"
		"Other write-ups from this desk you might want next:\n\n"
		f"{lines}\n"
	)


def _crosslink(status: dict, posts: list, api_key: str) -> int:
	"""Append related-post links to the highest-traffic posts that lack them.

    Returns how many posts were updated. Runs only after the footer queue is
    empty, so it never competes with the ask for the per-cycle write budget.
    Never raises into the caller: these posts are live and earning, so a
    failure costs this phase and nothing else.
    """
	try:
		if not api_key:
			return 0
		cfg = config()
		state = _state(status)
		done = {i for i in (state.get("crosslinked_ids") or []) if i is not None}

		def eligible(p: dict) -> bool:
			body = str(p.get("body_markdown") or "")
			return (
				p.get("id") is not None
				and p["id"] not in done
				and body.strip()
				and not devto.has_front_matter(body)
				and _CROSSLINK_HEADING not in body
				and str(p.get("url") or "").strip()
			)

		targets = sorted(
			(p for p in posts if eligible(p)),
			key=lambda p: int(p.get("page_views") or 0),
			reverse=True,
		)
		if not targets:
			return 0

		# Link targets: the newest other posts, so old-traffic readers meet the
		# newest work rather than each other's back catalogue.
		others = sorted(
			posts,
			key=lambda p: str(p.get("published_at") or p.get("published_timestamp") or ""),
			reverse=True,
		)

		updated = 0
		for target in targets:
			if updated >= _CROSSLINKS_PER_CYCLE:
				break
			links = [
				(str(p.get("title") or "another post"), str(p.get("url") or ""))
				for p in others
				if p.get("id") != target["id"]
			]
			new_body = _crosslink_section(str(target.get("body_markdown") or ""), links)
			if not new_body:
				continue
			result = devto.update_body(int(target["id"]), new_body, api_key)
			if not result.get("success"):
				state.setdefault("skipped", {})[str(target["id"])] = result.get("error", "")
				# Same discipline as the footer loop: stop at the first failure.
				break
			updated += 1
			bounded_append(
				state.setdefault("crosslinked_ids", []),
				target["id"],
				int(cfg.get("history_limit", 200)),
			)
			log.info("[backfill] cross-linked %s (%s views)",
					 str(target.get("title", ""))[:60], target.get("page_views"))
		state["crosslinked_total"] = int(state.get("crosslinked_total", 0)) + updated
		return updated
	except Exception as exc:                    # pragma: no cover - defensive
		log.warning("[backfill] crosslink phase skipped: %s", exc)
		return 0


def run(llm: Any = None, status: dict | None = None) -> list[dict]:
	"""Product entry point: ``run(llm, status)``, like every other product.

    ``llm`` is accepted and deliberately unused. This module must never make a
    model call -- the footer is a template, and a model rewriting a post that
    already earns real traffic can degrade it with nothing downstream to catch
    it. The parameter exists only so the orchestrator can call this module the
    same way it calls the others.

    Returns a list of action dicts, or ``[]`` when there was nothing to do, so
    an idle cycle does not pad ``last_earning`` with noise.
    """
	status = status if isinstance(status, dict) else {}
	action = _run(status, os.getenv("DEV_TO_API_KEY", ""))
	# Nothing to report when the path is simply already complete or switched
	# off; those are states, not actions.
	if action.get("_quiet"):
		return []
	action.pop("_quiet", None)
	return [action]


def _run(status: dict, api_key: str = "", published: list | None = None) -> dict:
	"""Append the support footer to already-published posts that lack one.

    ``published`` is the article list ``articles._refresh_stats`` already
    fetched this cycle; passing it in avoids a second identical API call. When
    omitted the list is fetched here, so the module also works standalone.

    Returns an action dict. Never raises: these posts are already live and
    already earning their reach, so a failure here must cost nothing but itself.
    """
	action: dict[str, Any] = {
		"platform": "dev.to-backfill",
		"success": False,
		"updated": 0,
		# Money is on-chain only. A footer added to an old post is an ask, not
		# a receipt, exactly as it is on a fresh publish.
		"estimated_usd": 0.0,
	}
	try:
		cfg = config()
		state = _state(status)

		if not cfg.get("enabled"):
			action["error"] = "disabled in config"
			action["_quiet"] = True
			state["last_reason"] = "disabled"
			return action

		# The footer decides whether there is an ask to add at all. If payout is
		# off, unconfigured, or holding an invalid address, there is nothing to
		# backfill and this must not invent one.
		if not payout.footer():
			action["error"] = "payout footer not live"
			action["_quiet"] = True
			state["last_reason"] = "payout_not_live"
			return action

		key = (api_key or "").strip()
		if not key:
			action["error"] = "no dev.to api key"
			action["_quiet"] = True
			state["last_reason"] = "no_key"
			return action

		posts = published if published is not None else devto_stats.fetch_published(key)
		if not posts:
			action["error"] = "no published posts available"
			action["_quiet"] = True
			state["last_reason"] = "no_posts"
			return action

		payout_cfg = payout.config()
		# done_ids only records history; it must not exclude a post that was
		# footered before an address rotation. needs_footer reads the live
		# body_markdown, so a post already carrying the configured address is
		# skipped while a stale-address footer is refreshed in place.
		# When body_markdown was dropped from the stats fetch every post looked
		# bodyless and this reported "nothing to do" forever.
		candidates = [
			p for p in posts
			if p.get("id") is not None
			and needs_footer(p, payout_cfg)
		]

		if not candidates:
			state["last_run"] = datetime.now(timezone.utc).isoformat()
			state["remaining"] = 0
			# The footer queue is empty, so this cycle's write budget is free.
			# Spend it on the cross-link pass before reporting idle.
			crossed = _crosslink(status, posts, key)
			if crossed:
				action["success"] = True
				action["crosslinked"] = crossed
				state["last_reason"] = "crosslinked"
				return action
			action["success"] = True
			action["_quiet"] = True
			state["last_reason"] = "nothing_to_do"
			log.info("[backfill] every published post already carries the footer")
			return action

		# Highest-traffic first: the whole point is the readers who are already
		# there, and the view distribution is extremely top-heavy.
		candidates.sort(key=lambda p: int(p.get("page_views") or 0), reverse=True)

		updated = 0
		for post in candidates[:int(cfg.get("max_per_cycle", 3))]:
			body = str(post.get("body_markdown") or "")
			footered = payout.add_footer({"body_markdown": body}, payout_cfg)
			new_body = str(footered.get("body_markdown") or "")
			# add_footer is a no-op when it decides the footer must be omitted.
			# Sending an unchanged body would spend a write for nothing.
			if new_body == body or not payout.has_footer(new_body, payout_cfg):
				continue

			result = devto.update_body(int(post["id"]), new_body, key)
			if result.get("success"):
				updated += 1
				state.setdefault("done_ids", []).append(post["id"])
				log.info("[backfill] footer synced on %s (%s views)",
						 str(post.get("title", ""))[:60], post.get("page_views"))
			else:
				state.setdefault("skipped", {})[str(post["id"])] = result.get("error", "")
				# Stop on the first failure rather than hammering a failing API.
				break

		limit = int(cfg.get("history_limit", 200))
		# done_ids is a set in spirit; dedupe before trimming so a post cannot
		# consume several slots of the bounded history.
		seen: set = set()
		deduped = []
		for i in state.get("done_ids", []):
			if i is not None and i not in seen:
				seen.add(i)
				deduped.append(i)
		state["done_ids"] = deduped[-limit:]
		state["updated_total"] = int(state.get("updated_total", 0)) + updated
		state["last_run"] = datetime.now(timezone.utc).isoformat()

		# `remaining` is the count the owner is told to read: posts that still
		# show readers no way to pay. It is only as honest as `candidates`,
		# which is why the body_markdown regression above mattered so much --
		# it drove this to 0 while every post lacked a footer.
		state["remaining"] = max(len(candidates) - updated, 0)
		state["last_reason"] = "updated" if updated else "update_failed"

		action["success"] = updated > 0
		action["updated"] = updated
		action["remaining"] = state["remaining"]
		if not updated:
			action["error"] = "no post could be updated"
		return action
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[backfill] skipped: %s", exc)
		action["error"] = str(exc)[:200]
		return action
