"""Slop meter: counts AI tells in English text. For fun; this is not an AI detector.

Usage: python slop_meter.py FILE [FILE ...]   or pipe text to stdin
"""
import re
import sys

# (name, weight, regex). Matching ignores case.
TELLS = [
    ("Not just X, but Y", 9, r"\bnot (?:just|only|merely|simply)\b|\b(?:isn['’]t|aren['’]t|doesn['’]t|don['’]t|didn['’]t|wasn['’]t) (?:just|only|about)\b|\bnot because\b|\bnot an? [^.\n]{1,40}\. (?:not )?an? "),
    ("Fast-paced world opener", 10, r"in today['’]s|fast-paced|ever-(?:evolving|changing)|in a world where|no longer optional"),
    ("Assistant left in", 12, r"certainly!|great question|as an ai|let me know if|would you like me to|here['’]s a more|per your request|rest of your code|i hope this helps|\[(?:your |insert )[^\]\n]*\]"),
    ("Unlock vocabulary", 5, r"\b(?:delv(?:e|ing)|tapestry|seamless(?:ly)?|leverag(?:e|ing)|robust|comprehensive|game-chang(?:er|ing)|testament|unlock(?:ing)?|elevat(?:e|ing)|empower(?:ing)?|streamlined?|ecosystem|reimagin(?:e|ed|ing)|blazingly|enterprise-grade|production-ready|ai-powered|next-gen(?:eration)?)\b"),
    ("Quietly tasteful vocabulary", 5, r"\b(?:load-bearing|quietly|honest(?:ly)?|intention(?:al)?|thoughtful(?:ly)?|here['’]s the thing|what actually matters)\b"),
    ("Summary of itself", 7, r"tl;dr|in conclusion|in summary|key takeaways?|ultimately,"),
    ("Asks, then answers", 6, r"the (?:result|best part|catch|lesson)\?|have you ever"),
    ("LinkedIn", 7, r"\bagree\?|thoughts\?|\blessons?\b|#\w*(?:leadership|mindset|growth)\w*"),
    ("Pillars and roadmaps", 5, r"\bpillars?\b|\broadmap\b|\bframework\b|\bphilosophy\b"),
    ("Em dash", 3, r"—|&mdash;"),
    ("Emoji", 2, "[\U0001F300-\U0001FAFF\u2600-\u27BF\u26A1]"),
    ("Bold-colon bullets", 4, r"(?m)^\s*(?:[-*]|\d+\.)\s*\*\*[^*\n]+?(?::\*\*|\*\*\s*:)"),
    ("Bold for no reason", 2, r"\*\*[^*\n]+\*\*|<(?:strong|b)>"),
    ("Purple gradient", 9, r"#667eea|#764ba2|#8b5cf6|#7c3aed|#6366f1|#a855f7|(?:from|via|to)-(?:purple|violet|indigo)-\d+"),
    ("Cream and terracotta", 9, r"#faf7f2|#faf9f5|#f5f0e8|#c15f3c|#d97757|#cc785c"),
    ("Landing page furniture", 6, r"trusted by|loved by|most popular|get started|watch (?:the )?demo|join the waitlist|start free|no credit card"),
    ("Now with AI", 8, r"\bAI[- ](?:powered|driven|native|first)\b|powered by AI|\b\w+GPT\b|how can i help you today|introducing\b"),
    ("Five stars", 4, r"(?:⭐|★){5}"),
    ("Float, pulse and glow", 4, r"@keyframes\s+\w*(?:float|pulse|glow|shimmer|blob|bounce)\w*"),
    ("Glass, blur, floating cards", 4, r"backdrop-filter|backdrop-blur|translateY\(-\d|background-clip:\s*text"),
    ("Numbered eyebrows", 4, r"N°|letter-spacing:\s*0?\.\d+em|(?<![\d:.#])0[1-4](?=\s*(?:<|—|/|·))"),
    ("Comment banners", 5, r"(?:#|//)\s*[=─-]{5,}"),
    ("Enterprise class names", 6, r"(?-i:\b\w*(?:Enhanced|Robust|Advanced)[A-Z]\w+|\b\w+(?:Factory|Orchestrator|Manager)\b)"),
    ("Narrating comments", 3, r"(?:#|//)\s*(?:initialize|import|define|return|increment|loop through|check if|create|set) "),
]
RANKS = [(200, "Visible from space"), (100, "Reeks"), (50, "Definitely pasted"), (20, "Suspicious"), (0, "Suspiciously human")]


def measure(text):
    hits = []
    for name, weight, pattern in TELLS:
        n = sum(1 for _ in re.finditer(pattern, text, re.IGNORECASE))
        if n:
            # Repeating one tell pays less each time, so variety wins.
            hits.append((weight * n ** 0.6, name, n))
    hits.sort(reverse=True)
    return round(sum(h[0] for h in hits)), hits


def report(label, text):
    score, hits = measure(text)
    rank = next(name for floor, name in RANKS if score >= floor)
    filled = min(20, score // 10)
    print(f"{label}\n  [{'█' * filled}{'░' * (20 - filled)}] {score} ({rank})")
    for points, name, n in hits[:6]:
        print(f"  +{points:.0f}  {name} x{n}")
    if not hits:
        print("  No tells found. Deeply concerning.")


def main():
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2:
        report("stdin", sys.stdin.read())
        return
    for path in sys.argv[1:]:
        with open(path, encoding="utf-8-sig", errors="replace") as f:
            report(path, f.read())


if __name__ == "__main__":
    main()
