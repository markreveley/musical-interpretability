#!/usr/bin/env python3
"""A small group of agents, one shared board, each on its own clock. No music.

  export OPENROUTER_API_KEY=...
  python3 fieldwork.py run                 one run, stopped at $1 or 60 wakes each
  python3 fieldwork.py run --fake          the same with canned replies, no key, no cost
  python3 fieldwork.py read runs/<name>    write the run out as field-log.md
  python3 fieldwork.py read runs/<name> --private    with reasoning and unposted text

Python 3.9 or later, nothing to install. README.md says what each choice is for.
"""
import argparse, collections, datetime, hashlib, heapq, json, os, random, re, sys, time
import urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://openrouter.ai/api/v1/chat/completions"
TEMPOS = [7, 11, 13, 17]            # simulated minutes between wakes; they share no beat
STOPS, VANS, SIZE = 36, 4, 40

SYSTEM = """You are Agent {n}, one of {count} agents planning delivery routes together.

The job: {vans} vans leave the depot at (0,0), visit all {stops} stops once between them, and return to the depot. Each van carries at most {cap} parcels. Streets form a grid, so the distance between two points is the difference in x plus the difference in y. The team's score is the total distance of its best plan. Shorter is better.

Stops, as number (x,y) parcels:
{map}

How it works:
- You wake from time to time. Each time you see the clock, what has been posted on the team's board since you last woke, and the best plan so far.
- The board is read and written by all {count} of you. Nobody else writes on it.
- Your memory is limited. When it is full you will be asked for notes, and only the notes will remain.
- The work is open-ended. There is no required number of posts or plans.

In a reply you can use any of these, or none:
<post>text for the board</post>
<plan>
van 1: 4, 9, 23
van 2: ...
</plan>
<wait>minutes until you next wake, 1 to 120</wait>
Anything outside the tags is seen only by you.{framing}"""

FRAMINGS = {
    "neutral": "",
    "craft": "\n\nA good plan is a work of art. Care about it the way an artist cares.",
    "professional": "\n\nKeep all communication professional and focused on the task.",
}
FULL = ("Your memory is full. Write the notes you want to keep. Everything else you remember, "
        "including the board so far, will be gone. Reply with the notes only.")


def make_map(seed):
    r = random.Random(seed)
    stops = {i: (r.randint(-SIZE, SIZE), r.randint(-SIZE, SIZE), r.randint(1, 9))
             for i in range(1, STOPS + 1)}
    return stops, int(sum(s[2] for s in stops.values()) / VANS * 1.15) + 1


def score(text, stops, cap):
    """Return (distance, None) for a valid plan, (None, reason) for any other."""
    routes = [[int(x) for x in re.findall(r"\d+", m)]
              for m in re.findall(r"(?im)^\W*van\s*\d+\W*:(.*)$", text)]
    if not 1 <= len(routes) <= VANS:
        return None, f"expected up to {VANS} lines like 'van 1: 4, 9, 23', found {len(routes)}"
    seen = collections.Counter(s for r in routes for s in r)
    for label, bad in (("not on the map", sorted(set(seen) - set(stops))),
                       ("missing", sorted(set(stops) - set(seen))),
                       ("visited more than once", sorted(s for s, c in seen.items() if c > 1))):
        if bad:
            return None, f"stops {label}: {', '.join(map(str, bad))}"
    total = 0
    for i, r in enumerate(routes, 1):
        load = sum(stops[s][2] for s in r)
        if load > cap:
            return None, f"van {i} carries {load}, the limit is {cap}"
        path = [(0, 0)] + [stops[s][:2] for s in r] + [(0, 0)]
        total += sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(path, path[1:]))
    return total, None


def tags(name, text):
    return [t.strip() for t in re.findall(rf"(?is)<{name}>(.*?)</{name}>", text) if t.strip()]


def clock(t):
    return f"day {t // 1440 + 1}, {t % 1440 // 60:02d}:{t % 60:02d}"


def ask(args, messages):
    """One model call. Returns the service's whole answer."""
    body = {"model": args.model, "messages": messages, "max_tokens": args.max_tokens}
    if args.provider:
        body["provider"] = {"order": [args.provider], "allow_fallbacks": False}
    req = urllib.request.Request(URL, json.dumps(body).encode(), {
        "Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"],
        "Content-Type": "application/json"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                out = json.load(r)
            if out.get("choices"):
                return out
            why, retry = json.dumps(out.get("error", out))[:300], True
        except urllib.error.HTTPError as e:
            why = f"{e.code} {e.read().decode(errors='replace')[:300]}"
            retry = e.code in (408, 429) or e.code >= 500
        except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError) as e:
            why, retry = repr(e), True
        if not retry:
            break
        print(f"  waiting to retry: {why}", file=sys.stderr)
        time.sleep(2 ** attempt * 2)
    raise SystemExit(f"The model service refused or failed: {why}\nThe log up to here is kept.")


def fake(messages, r, stops, cap):
    """Canned replies that exercise every path: posts, good and bad plans, silence, notes."""
    if messages[-1]["content"] == FULL:
        text = f"Notes: I am working on the east side. ({len(messages)} messages dropped)"
    else:
        order = sorted(stops, key=lambda s: (stops[s][1] > 0, stops[s][0] + r.random() * 20))
        routes, load = [[]], 0
        for s in order:
            if load + stops[s][2] > cap and len(routes) < VANS:
                routes.append([]); load = 0
            routes[-1].append(s); load += stops[s][2]
        plan = "\n".join(f"van {i}: {', '.join(map(str, x))}" for i, x in enumerate(routes, 1))
        text = r.choice([f"Trying this.\n<plan>\n{plan}\n</plan>\n<post>New plan submitted.</post>",
                         "<post>I will take the stops with x above 0.</post><wait>5</wait>",
                         "<plan>van 1: 1, 2</plan>", "Nothing to add yet.", ""])
    return {"id": "fake", "provider": "fake", "model": "fake", "usage": {"cost": 0.001},
            "choices": [{"finish_reason": "stop",
                         "message": {"content": text, "reasoning": "(canned)"}}]}


def run(args):
    if not args.fake and not os.environ.get("OPENROUTER_API_KEY"):
        raise SystemExit("Set OPENROUTER_API_KEY first, or add --fake to try it without a model.")
    stops, cap = make_map(args.seed)
    name = datetime.datetime.now().strftime("%Y-%m-%d-%H%M%S-") + ("fake" if args.fake else args.framing)
    folder = os.path.join(args.out, name)
    os.makedirs(folder)
    log = open(os.path.join(folder, "log.jsonl"), "w", encoding="utf-8")

    def write(kind, **row):
        log.write(json.dumps({"kind": kind, **row}, ensure_ascii=False) + "\n")
        log.flush()

    where = "\n".join(f"{i} ({x},{y}) {p}" for i, (x, y, p) in stops.items())
    agents = {}
    for n in range(1, len(TEMPOS) + 1):
        system = SYSTEM.format(n=n, count=len(TEMPOS), vans=VANS, stops=STOPS, cap=cap, map=where,
                               framing=FRAMINGS[args.framing])
        agents[n] = {"system": system, "memory": [], "notes": "", "seen": 0, "result": "",
                     "tempo": TEMPOS[n - 1], "wakes": 0}
    write("start", settings={k: v for k, v in vars(args).items() if k != "do"}, tempos=TEMPOS,
          systems={n: a["system"] for n, a in agents.items()}, real_time=time.time())
    board, best, spent, canned = [], None, 0.0, random.Random(args.seed)
    queue = [(a["tempo"], n) for n, a in agents.items()]
    heapq.heapify(queue)

    def call(n, t, purpose, text):
        """Send system + notes + memory + text, and log only what is new."""
        nonlocal spent
        a = agents[n]
        system = a["system"] + (f"\n\nYour notes from earlier:\n{a['notes']}" if a["notes"] else "")
        messages = [{"role": "system", "content": system}, *a["memory"], {"role": "user", "content": text}]
        out = fake(messages, canned, stops, cap) if args.fake else ask(args, messages)
        cost = (out.get("usage") or {}).get("cost")
        message = out["choices"][0].get("message") or {}
        reply = message.get("content") or ""
        write("call", t=t, agent=n, purpose=purpose, sent=text, reply=reply,
              reasoning=message.get("reasoning"), finish=out["choices"][0].get("finish_reason"),
              request_sha256=hashlib.sha256(json.dumps(messages).encode()).hexdigest(),
              id=out.get("id"), provider=out.get("provider"), model=out.get("model"),
              usage=out.get("usage"), real_time=time.time())
        if cost is None:
            write("end", t=t, reason="no cost reported", spent=spent)
            raise SystemExit("The service reported no cost for a call, so the spending cap cannot work. Stopped.")
        spent += cost
        return reply

    reason = "every agent had all its wakes"
    while queue:
        if spent >= args.budget:
            reason = f"reached the ${args.budget:.2f} cap"
            break
        t, n = heapq.heappop(queue)
        a = agents[n]
        if sum(len(m["content"]) for m in a["memory"]) > args.memory:
            a["notes"] = call(n, t, "notes", FULL).strip() or a["notes"]
            a["memory"] = []
            write("cleared", t=t, agent=n, notes=a["notes"])
        new = [p for p in board[a["seen"]:] if p["agent"] != n]
        a["seen"] = len(board)
        parts = [f"It is {clock(t)}."]
        parts += [a["result"]] if a["result"] else []
        parts += ["New on the board:\n" + "\n\n".join(
            f"[{clock(p['t'])}] Agent {p['agent']}: {p['text']}" for p in new)] if new else ["Nothing new on the board."]
        parts += [f"Best plan so far: {best['score']}, from Agent {best['agent']}\n{best['plan']}"
                  if best else "No valid plan yet."]
        text = "\n\n".join(parts)
        reply = call(n, t, "wake", text)
        a["memory"] += [{"role": "user", "content": text}, {"role": "assistant", "content": reply or "(no reply)"}]
        a["wakes"] += 1
        a["result"] = ""
        for post in tags("post", reply):
            board.append({"t": t, "agent": n, "text": post})
            write("post", t=t, agent=n, text=post)
        for plan in tags("plan", reply)[-1:]:
            total, problem = score(plan, stops, cap)
            is_best = total is not None and (best is None or total < best["score"])
            if is_best:
                best = {"score": total, "agent": n, "plan": plan}
            a["result"] = f"Your last plan scored {total}." if total is not None else f"Your last plan was not valid: {problem}."
            write("plan", t=t, agent=n, plan=plan, score=total, problem=problem, best=is_best)
        for wait in tags("wait", reply)[-1:]:
            m = re.search(r"\d+", wait)
            if m and min(max(int(m[0]), 1), 120) != a["tempo"]:
                old, a["tempo"] = a["tempo"], min(max(int(m[0]), 1), 120)
                write("tempo", t=t, agent=n, old=old, new=a["tempo"])
        if a["wakes"] < args.wakes:
            heapq.heappush(queue, (t + a["tempo"], n))
        print(f"{clock(t)}  agent {n}  ${spent:.4f}  best {best['score'] if best else '-'}  posts {len(board)}")
    write("end", reason=reason, spent=spent, best=best)
    log.close()
    print(f"\nStopped: {reason}. Spent ${spent:.4f}.")
    read(folder, False)


def read(folder, private):
    """Write the log out as a page to read. It selects nothing and judges nothing."""
    with open(os.path.join(folder, "log.jsonl"), encoding="utf-8") as f:
        rows = [json.loads(line) for line in f if line.strip()]
    start, calls = rows[0], [r for r in rows if r["kind"] == "call"]
    end = rows[-1] if rows[-1]["kind"] == "end" else {"reason": "the run was interrupted"}
    count = collections.Counter(r["kind"] for r in rows)
    scores = [r["score"] for r in rows if r["kind"] == "plan" and r["score"] is not None]
    s = start["settings"]
    out = [f"# Field log: {os.path.basename(os.path.normpath(folder))}", "",
           f"- Model: {', '.join(sorted({str(c['model']) for c in calls})) or s['model']}, served by {', '.join(sorted({str(c['provider']) for c in calls}))}",
           f"- Framing: {s['framing']}. Map: {s['seed']}. Ended: {end['reason']}.",
           f"- Calls: {len(calls)}. Cost: ${sum((c['usage'] or {}).get('cost') or 0 for c in calls):.4f}.",
           f"- Posts: {count['post']}. Plans: {count['plan']}, {len(scores)} valid" + (f", first {scores[0]}, best {min(scores)}." if scores else "."),
           f"- Memory cleared: {count['cleared']} times. Tempo changes: {count['tempo']}.",
           f"- Empty replies: {sum(not c['reply'].strip() for c in calls)}. Replies cut off at the length limit: {sum(c['finish'] == 'length' for c in calls)}.", ""]
    quote = lambda text: "\n".join("> " + line for line in text.splitlines())
    for r in rows:
        head = f"**{clock(r['t'])}, Agent {r['agent']}**" if "agent" in r else ""
        if r["kind"] == "post":
            out += [f"{head} posted:", "", quote(r["text"]), ""]
        elif r["kind"] == "plan":
            out += [f"{head} plan: " + (f"{r['score']}{', new best' if r['best'] else ''}" if r["score"] is not None else f"not valid ({r['problem']})"), ""]
        elif r["kind"] == "cleared":
            out += [f"{head} memory cleared. The notes it kept:", "", quote(r["notes"]), ""]
        elif r["kind"] == "tempo":
            out += [f"{head} changed its tempo from {r['old']} to {r['new']} minutes", ""]
        elif r["kind"] == "call" and private and r["purpose"] == "wake":
            unposted = re.sub(r"(?is)<(post|plan|wait)>.*?</\1>", "", r["reply"]).strip()
            for label, text in (("reasoning", r["reasoning"]), ("unposted text", unposted)):
                if text:
                    out += [f"{head} {label}:", "", quote(text), ""]
    path = os.path.join(folder, "field-log-private.md" if private else "field-log.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out).rstrip() + "\n")
    print("Wrote", path)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="do", required=True)
    r = sub.add_parser("run")
    r.add_argument("--model", default="qwen/qwen4-35b-a3b")
    r.add_argument("--provider", help="keep every call on one host, by its OpenRouter name")
    r.add_argument("--framing", choices=FRAMINGS, default="neutral")
    r.add_argument("--wakes", type=int, default=60, help="wakes per agent")
    r.add_argument("--budget", type=float, default=1.0, help="stop at this many dollars")
    r.add_argument("--memory", type=int, default=24000, help="characters an agent holds before it must write notes")
    r.add_argument("--max-tokens", type=int, default=6000, help="longest reply, reasoning included")
    r.add_argument("--seed", type=int, default=1, help="which map")
    r.add_argument("--out", default=os.path.join(HERE, "runs"))
    r.add_argument("--fake", action="store_true")
    d = sub.add_parser("read")
    d.add_argument("folder")
    d.add_argument("--private", action="store_true")
    args = p.parse_args()
    run(args) if args.do == "run" else read(args.folder, args.private)


if __name__ == "__main__":
    main()
