import re, sys, io, os

path = sys.argv[1]
s = io.open(path, encoding="utf-8").read()

marker = re.compile(r'<!-- =+ PAGE (\d+) =+ -->')
ms = list(marker.finditer(s))
head = s[:ms[0].start()]
sections = {}
for i, m in enumerate(ms):
    start = m.start()
    end = ms[i+1].start() if i+1 < len(ms) else s.index('</body>', start)
    sections[int(m.group(1))] = s[start:end]
tail = s[s.index('</body>', ms[-1].start()):]

# new reading order: build (4) moves below the three edge-case parts; grilling (8) removed
order = [1, 2, 3, 5, 6, 7, 4, 9]

def renum(block, n):
    return re.sub(r'(class="pgno">)\d+( / )', r'\g<1>%02d\2' % n, block, count=1)

body = "".join(renum(sections[p], idx+1) for idx, p in enumerate(order))
newdoc = head + body + tail
newdoc = newdoc.replace("December 2026<br>Nine parts", "December 2026<br>Eight parts")
io.open(path, "w", encoding="utf-8").write(newdoc)
print("main parts:", len(order), "-> pgno 01..%02d" % len(order))

# ---- build the separate design-review PDF source, reusing the same <head>/CSS ----
head_full = s[:s.index('</head>') + len('</head>')]
head_full = head_full.replace(
    "<title>Blinkit Tear-Down: The Silent Out-of-Stock</title>",
    "<title>Smart Swap: System-Design Review</title>")

def row(q, a, st):
    return (u'<div class="lrow">'
            u'<div class="lc" style="flex:0 0 27%"><div class="ship">' + q + u'</div></div>'
            u'<div class="lc" style="flex:1"><div class="txt">' + a + u'</div></div>'
            u'<div class="lc" style="flex:0 0 13%"><div class="txt" style="color:var(--green);font-weight:600">' + st + u'</div></div>'
            u'</div>')

grill = [
 ("Most misses may not be substitutable at all",
  "Converts only the substitutable share, staples and packaged goods. The rest still gets an <b>instant in&#8209;session refund</b>, not a silent 3 to 5 day one.", "Scoped"),
 ("Who eats the price delta, at festival scale?",
  "The ranker picks the <b>smallest delta that clears the bar</b>, capped per line and per user, and weighed against the real cost of a refund plus a support contact plus churn.", "Fixed"),
 ("A wrong swap can be unsafe, not just annoying",
  "<b>Hard gates above the rating rank:</b> veg or non&#8209;veg must match, allergens compatible, price per unit, exact category. Anything looser refunds instead of guessing.", "Fixed"),
 ("Auto&#8209;substitution without real consent",
  "Explicit <b>per&#8209;category opt&#8209;in</b> set once, every swap shown and reversible in&#8209;session, and returnable after delivery.", "Fixed"),
 ("Holding backups in a rush starves the pool",
  "Holds are last&#8209;resort, a <b>single candidate, short TTL, capped by a per&#8209;SKU budget</b>, so one order never cascades into stocking out the backup.", "Fixed"),
 ("Latency could make the app lag",
  "The substitution path is <b>non&#8209;blocking</b>: it resolves within a hard deadline or checkout proceeds and the swap settles asynchronously before the pick.", "Fixed"),
 ("A mid&#8209;pick detour adds delivery time",
  "The ranker is <b>pick&#8209;path aware</b> and resolves before the pick list is finalized, with the dispatch&#8209;lock refund past the cutoff.", "Fixed"),
 ("Proof it works, not just that people don't undo",
  "Guardrail metrics: <b>return rate on swaps, complaint rate, repeat purchase</b>, measured against a hold&#8209;out, with a kill&#8209;switch.", "Fixed"),
]

conc = [
 ("Two carts, one unit",
  "Atomic Redis decrement: one winner, the other gets the substitute; an idempotency key stops a double&#8209;decrement.", "Cleared"),
 ("A thousand to ten in seconds (festival)",
  "Sharded counters and per&#8209;node leases absorb the write storm. No oversell, and checkout stays fast.", "Cleared"),
 ("Reserved, then abandoned",
  "The short&#8209;TTL hold expires and the unit returns to the sellable pool.", "Cleared"),
 ("The backup also runs out",
  "A ranked B, C, D chain, then nearby&#8209;store reach, then an instant refund floor.", "Cleared"),
 ("Count says one, shelf is empty",
  "The pick emits a miss, a correction event fixes the counter, and the line falls to the chain.", "Cleared"),
 ("Checkout must stay a blink",
  "The hot path is a few in&#8209;memory ops, no DB joins or model inference; reserve under about 10 ms at p99.", "Cleared"),
 ("A checkout node crashes mid&#8209;order",
  "The event log and idempotency keys replay safely; leased&#8209;but&#8209;unused units time out back to the pool.", "Cleared"),
]

grill_rows = "".join(row(q,a,st) for q,a,st in grill)
conc_rows = "".join(row(q,a,st) for q,a,st in conc)

review_body = u'''
<body>
<section class="page">
  <div class="mast">
    <div>
      <div class="brandrow">
        <img src="assets/blinkit-logo.png" alt="Blinkit">
        <div class="k">System&#8209;design review<br>Smart Swap &middot; internal log</div>
      </div>
      <h1 class="title">Design Review Log</h1>
      <div class="subtitle">the system&#8209;design questions we grilled, cleared and fixed</div>
    </div>
    <div class="meta">
      <div class="nm">Tanishq Choudhury</div>
      Smart Swap &middot; Blinkit<br>December 2026<br>Stress&#8209;test record
    </div>
  </div>
  <div class="toprule"></div>

  <div class="fixlead" style="margin-top:12px">Smart Swap was put through a relentless design interview, the <b>grill&#8209;me</b> method, and the concurrency edge cases were worked separately. This is the record to keep beside the teardown: every hard question, where it landed, and the fix it forced. The teardown itself already reflects these fixes.</div>

  <div style="margin-top:15px">
    <div class="sec red"><span class="t">Grilled &middot; the eight that drew blood</span><span class="ln"></span></div>
    <div class="ledger">
      <div class="lhead">
        <div class="lc" style="flex:0 0 27%">The question</div>
        <div class="lc" style="flex:1">Where it landed, and what it changed</div>
        <div class="lc" style="flex:0 0 13%">Status</div>
      </div>
      ''' + grill_rows + u'''
    </div>
  </div>

  <div style="margin-top:15px">
    <div class="sec"><span class="t">Concurrency and edge cases &middot; cleared</span><span class="ln"></span></div>
    <div class="ledger">
      <div class="lhead">
        <div class="lc" style="flex:0 0 27%">The case</div>
        <div class="lc" style="flex:1">How it resolves</div>
        <div class="lc" style="flex:0 0 13%">Status</div>
      </div>
      ''' + conc_rows + u'''
    </div>
  </div>

  <div class="foot"><b>Method.</b> Stress&#8209;tested with the grill&#8209;me skill by Matt Pocock (github.com/mattpocock/skills, MIT), a relentless interview that maps a design as a decision tree and questions every open branch. Every fix above is reflected in the teardown. Figures are engineering design targets, not Blinkit&#8209;internal measurements.</div>
  <div class="pgno">Design review &middot; Smart Swap</div>
</section>
</body>
</html>
'''

review = head_full + review_body
rpath = os.path.join(os.path.dirname(path), "blinkit-design-review.html")
io.open(rpath, "w", encoding="utf-8").write(review)
print("review written:", rpath)
print("em-dashes main:", io.open(path, encoding="utf-8").read().count(u"\u2014"))
print("em-dashes review:", review.count(u"\u2014"))
