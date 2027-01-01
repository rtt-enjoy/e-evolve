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
import re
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
	# Tag-reach lane: give pre-boost posts one high-traffic tag so they enter
	# dev.to's followed-tag feeds. Shares the write budget with the footer.
	"tag_refresh_enabled": True,
	"max_tag_updates_per_cycle": 2,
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


# Reuses the exact tag policy a fresh publish gets, so the back catalogue and
# the daily post cannot drift apart on distribution. Importing articles here is
# safe: articles never imports backfill.
def _refresh_tags(
	posts: list, state: dict, cfg: dict, payout_cfg: dict, api_key: str, skip: set
) -> int:
	"""Give old niche-tagged posts one high-traffic tag. Returns count updated.

    dev.to distributes almost entirely by tag. ``articles._boost_tags`` now
    guarantees every NEW post a high-traffic tag, but every post published
    before that merged carries only whatever the model chose -- most of the
    catalogue is invisible in the tag feeds readers follow. Tags are metadata,
    not prose, so the never-edit-prose rule is respected; the body sent back is
    exactly the live body just read, footer included. Front-matter posts are
    skipped for the same reason they are skipped in the footer lane.
    """
	from . import articles

	if not cfg.get("tag_refresh_enabled", True):
		return 0
	preferred = list((state.get("_winning_tags") or []))
	candidates = []
	for post in posts:
		pid = post.get("id")
		if pid is None or int(pid) in skip:
			continue
		body = str(post.get("body_markdown") or "")
		if not body.strip() or devto.has_front_matter(body):
			continue
		tags = [re.sub(r"[^a-z0-9]", "", str(t).lower()) for t in (post.get("tags") or [])]
		if any(t in articles._HIGH_TRAFFIC_TAGS for t in tags):
			continue
		if not payout.has_footer(body, payout_cfg):
			continue
		candidates.append((post, body, tags))
	if not candidates:
		return 0
	# Highest-traffic first, same reasoning as the footer lane.
	candidates.sort(key=lambda pc: int(pc[0].get("page_views") or 0), reverse=True)
	count = 0
	for post, body, tags in candidates[:max(0, int(cfg.get("max_tag_updates_per_cycle", 2)))]:
		boosted = articles._boost_tags(tags, preferred)
		if boosted == tags:
			continue
		result = devto.update_article(int(post["id"]), body, boosted, api_key)
		if result.get("success"):
			count += 1
			state["tags_updated_total"] = int(state.get("tags_updated_total", 0)) + 1
			log.info("[backfill] tags refreshed on %s (%s views): %s",
					 str(post.get("title", ""))[:60], post.get("page_views"), boosted)
		else:
			state.setdefault("skipped", {})[str(post["id"])] = result.get("error", "")
			break
	return count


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
			action["success"] = True
			action["_quiet"] = True
			state["last_reason"] = "nothing_to_do"
			state["last_run"] = datetime.now(timezone.utc).isoformat()
			state["remaining"] = 0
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

		tagged = _refresh_tags(posts, state, cfg, payout_cfg, key,
							   skip={int(p["id"]) for p in candidates[:int(cfg.get("max_per_cycle", 3))]})
		if tagged:
			state["last_reason"] = "tags_updated" if not updated else "updated_and_tags"
		action["success"] = updated > 0 or tagged > 0
		action["updated"] = updated
		action["tags_updated"] = tagged
		action["remaining"] = state["remaining"]
		if not updated and not tagged:
			action["error"] = "no post could be updated"
		return action
	except Exception as exc:                       # pragma: no cover - defensive
		log.warning("[backfill] skipped: %s", exc)
		action["error"] = str(exc)[:200]
		return action
