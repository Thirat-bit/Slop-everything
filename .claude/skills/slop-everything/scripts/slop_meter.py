"""Slop meter: นับลายเซ็น AI ในข้อความ (เพื่อความบันเทิง ไม่ใช่เครื่องตรวจจับ AI)

ใช้: python slop_meter.py FILE [FILE ...]   หรือส่งข้อความทาง stdin
"""
import re
import sys

# (ชื่อ, น้ำหนัก, regex)
TELLS = [
    ("ไม่ใช่แค่ X แต่คือ Y", 9, r"(?:ไม่ใช่|ไม่ได้)(?:แค่|เพียง|เรื่อง|เพราะ)?[^\n]{1,80}?แต่(?:คือ|เป็น|เพราะ)?|\bnot (?:just|only|merely)\b|\bisn't (?:just|about)\b"),
    ("เปิดเรื่องยุคดิจิทัล", 10, r"ในยุค(?:ที่|ดิจิทัล|ปัจจุบัน)|ในโลกที่|in today's|fast-paced|ever-(?:evolving|changing)"),
    ("ผู้ช่วยหลุดฉาก", 12, r"แน่นอน(?:ครับ|ค่ะ)|นี่คือเวอร์ชัน|หากต้องการ|บอกได้เลย|คำถามที่ดี|great question|certainly!|as an ai|let me know if|per your request|rest of your code|\[(?:ใส่|your |insert )[^\]\n]*\]"),
    ("ศัพท์ปลดล็อก", 5, r"ปลดล็อก|ยกระดับ|ไร้รอยต่อ|ขับเคลื่อน|ตอบโจทย์|ครบวงจร|ระบบนิเวศ|หัวใจสำคัญ|ศักยภาพ|ยั่งยืน|\b(?:delve|tapestry|seamless(?:ly)?|leverag(?:e|ing)|robust|comprehensive|game-changer|testament|unlock|elevate|streamline[sd]?|blazingly|enterprise-grade|production-ready)\b"),
    ("ศัพท์ขรึมมินิมอล", 5, r"เงียบงัน|อย่างตั้งใจ|ด้วยความตั้งใจ|พูดตรงๆ|จริงๆ คือ|\b(?:load-bearing|quietly|honest(?:ly)?|intentional|thoughtful(?:ly)?)\b"),
    ("ปิดด้วยบทสรุป", 7, r"โดยสรุป|บทสรุป|กล่าวโดยสรุป|tl;dr|in conclusion|key takeaways?|ultimately"),
    ("ถามเองตอบเอง", 6, r"เคยไหม|ผลลัพธ์\?|ทำไมน่ะหรือ|the result\?|the best part\?"),
    ("สาย LinkedIn", 7, r"เห็นด้วยไหม|คุณล่ะ|บทเรียน|thoughts\?|agree\?|#\w*(?:leadership|mindset|growth)\w*"),
    ("เสาหลักและ roadmap", 5, r"เสาหลัก|roadmap|framework|กรอบแนวคิด|ปรัชญา"),
    ("ขีดยาว", 3, r"—"),
    ("อิโมจิ", 2, "[\U0001F300-\U0001FAFF\u2600-\u27BF\u26A1]"),
    ("bullet ตัวหนาโคลอน", 4, r"(?m)^\s*(?:[-*]|\d+\.)\s*\*\*[^*\n]+?(?::\*\*|\*\*\s*:)"),
    ("ตัวหนาพร่ำเพรื่อ", 2, r"\*\*[^*\n]+\*\*|<(?:strong|b)>"),
    ("gradient ม่วง", 9, r"(?i)#667eea|#764ba2|#8b5cf6|#7c3aed|#6366f1|#a855f7|(?:from|via|to)-(?:purple|violet|indigo)-\d+"),
    ("ครีมกับดินเผา", 9, r"(?i)#faf7f2|#faf9f5|#f5f0e8|#c15f3c|#d97757|#cc785c"),
    ("แก้ว เบลอ การ์ดลอย", 4, r"backdrop-filter|backdrop-blur|translateY\(-\d|background-clip:\s*text"),
    ("eyebrow เลขศูนย์นำ", 4, r"N°|letter-spacing:\s*0?\.\d+em|(?<![\d:.#])0[1-4](?=\s*(?:<|—|/|·))"),
    ("แถบคอมเมนต์อลังการ", 5, r"(?:#|//)\s*[=─-]{5,}"),
    ("ชื่อคลาสองค์กร", 6, r"\b\w*(?:Enhanced|Robust|Advanced)\w+|\b\w+(?:Factory|Orchestrator|Manager)\b"),
    ("คอมเมนต์อธิบายสิ่งที่เห็น", 3, r"(?im)(?:#|//)\s*(?:initialize|import|define|return|increment|loop through|check if|create|set) "),
]
RANKS = [(200, "กลิ่นทะลุจอ"), (100, "กลิ่นแรงมาก"), (50, "ได้กลิ่นชัด"), (20, "มนุษย์น่าสงสัย"), (0, "มนุษย์แท้")]


def measure(text):
    hits = []
    for name, weight, pattern in TELLS:
        n = len(re.findall(pattern, text, re.IGNORECASE))
        if n:
            # ซ้ำมุกเดิมได้คะแนนน้อยลงเรื่อยๆ เพื่อให้ความหลากหลายคุ้มกว่า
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
        print("  ไม่พบลายเซ็น AI เลย น่าเป็นห่วงมาก")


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
