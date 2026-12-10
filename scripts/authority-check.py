#!/usr/bin/env python3
"""Count the wording that makes a NEXUS article read like a fact aggregator.

Usage: authority-check.py <article.md> [--limit N] [--ymyl]

Reads the article body only: YAML front matter, fenced code blocks (CTA HTML,
JSON-LD) and the schema section are skipped. Prints one line per check and the
matching lines, then exits 1 when any check FAILs.

Checks (rules in skills/authority-voice/SKILL.md):
  attribution  named in-sentence attributions; FAIL above the limit (3, or 5 with --ymyl)
  process      research-process notes ("sources differ"); FAIL at 1 or more
  weasel       vague crowd attribution ("experts say"); FAIL at 1 or more
  borrowed     a third party's practice or sending the reader elsewhere; WARN
  experience   first-person expertise markers; WARN at 0
  tone         hedge words per 1,000 words and stance lines ("kami sarankan");
               WARN above 5 hedges per 1,000 words or at 0 stance lines

It counts words; it does not judge. A reviewer still reads each first-person
claim against its intake or expertise ID.
"""
import argparse
import re
import sys

ATTRIBUTION = [
    # "menurut" plus a named source; the brand's own judgement or reports are not attributions.
    r"\bmenurut\s+(?!kami\b|saya\b|(?:pengalaman|catatan|data|penilaian|perkiraan|hitungan|pengamatan|laporan|uji)\s+(?:awal\s+)?(?:kami|saya|tim|klien|pelanggan|nasabah|internal|awal)\b)\S+",
    # "menyebut" as citing a source, not "menyebut nama/merek Anda" (naming something).
    r"\bmenyebut(?:kan)?\b(?!\s+(?:nama|merek|merk|brand|kata|istilah|produk|perusahaan|situs)\b)",
    r"\b(?:mengutip|dikutip|melaporkan|dilaporkan)\b",
    r"\b(?:penelitian|studi|riset|kajian|survei)\s+(?:di|dalam|dari|oleh|menunjukkan|menemukan|membuktikan)\b",
    r"\baccording\s+to\s+(?!our\b|us\b|we\b|(?:demand|needs?|plan|schedule|size|budget|usage|load|type)\b)\S+",
    r"\b(?:a|the|one)\s+(?:study|survey|report|review|trial)\s+(?:by|from|in|published|found|shows|showed|reports)\b",
    r"\b(?:states|notes|reports|writes|wrote)\s+that\b",
    r"\b(?:menulis(?:kan)?|menegaskan|menjelaskan|menyatakan)\s+bahwa\b",
]
PROCESS = [
    r"berbeda[- ]beda\s+antar\s+sumber",
    r"sumber\s+(?:yang\s+kami\s+baca|lain\s+menyebut)",
    r"\bdi\s+beberapa\s+sumber\b",
    r"\bkami\s+(?:belum|tidak)\s+menemukan\s+(?:data|sumber|angka)",
    r"\btidak\s+ada\s+sumber\s+(?:terbuka\s+|resmi\s+|publik\s+)?yang\b",
    r"\bno\s+(?:public|open|official)\s+source\b",
    r"\bsources?\s+(?:differ|vary|disagree)",
    r"\bthe\s+sources\s+we\s+(?:read|reviewed|checked)",
    r"\bwe\s+(?:could\s+not|couldn't|did\s+not|didn't)\s+find\s+(?:data|a\s+source|any\s+source|figures)",
    r"\bsome\s+sources\s+(?:say|state|suggest)",
]
WEASEL = [
    r"\bpara\s+ahli\b",
    r"\bmenurut\s+berbagai\s+sumber\b",
    r"\bdisebutkan\s+bahwa\b",
    r"\bbanyak\s+(?:orang|pihak|yang)\s+(?:mengatakan|bilang|menyebut)\b",
    r"\bexperts?\s+(?:say|believe|agree|recommend)\b",
    r"\b(?:studies|research)\s+(?:shows?|suggests?|proves?)\b",
    r"\bit\s+is\s+(?:said|believed|widely\s+known)\b",
]
BORROWED = [
    r"\b(?:produsen|penjual|pembuat)\s+(?:yang\s+)?dikutip",
    r"\btanyakan\s+(?:ke|kepada)\s+(?:penjual|produsen|distributor)",
    r"\bikuti\s+anjuran\s+penjual\b",
    r"\b(?:ask|check\s+with)\s+your\s+(?:seller|supplier|manufacturer|distributor)\b",
]
HEDGE = [
    r"\bmungkin\b", r"\bbisa\s+jadi\b", r"\bbisa\s+saja\b", r"\bcenderung\b", r"\bbiasanya\b",
    r"\btergantung\b", r"\bberpotensi\b", r"\bkemungkinan\b",
    r"\bmight\b", r"\bperhaps\b", r"\bpossibly\b", r"\btends?\s+to\b", r"\bit\s+depends\b",
]
STANCE = [
    r"\bkami\s+(?:sarankan|menyarankan|rekomendasikan|merekomendasikan)\b",
    r"\bsaran\s+kami\b", r"\brekomendasi\s+kami\b", r"\bpilihan\s+kami\b",
    r"\bwe\s+recommend\b", r"\bour\s+(?:advice|recommendation|pick)\b",
]
HEDGE_LIMIT = 5  # per 1,000 words; recent production drafts sit at 0.9 to 2.2
EXPERIENCE = [
    r"\bkami\s+(?:pakai|gunakan|memakai|menggunakan|sarankan|menyarankan|rekomendasikan|merekomendasikan|biasa|selalu|sering|uji|menguji|temukan|menemukan|lihat|melihat|tangani|menangani|produksi|memproduksi|racik|fermentasi|kirim|pasang|memasang)\b",
    r"\bdi\s+(?:produksi|dapur|gudang|lapangan|bengkel|klinik|proyek)\s+kami\b",
    r"\b(?:pelanggan|klien|nasabah|pasien|tim|teknisi|insinyur)\s+kami\b",
    r"\b(?:pengalaman|data|catatan|uji)\s+kami\b",
    r"\bwe\s+(?:use|recommend|usually|always|often|tested|test|found|see|saw|handle|ship|install|commission|fit|stock)\b",
    r"\bour\s+(?:customers|clients|team|engineers|technicians|data|tests?|kitchen|warehouse|workshop)\b",
    r"\bin\s+our\s+experience\b",
]


def body_lines(text):
    """Article body as (line number, text), without front matter, code fences, or schema."""
    lines = text.splitlines()
    out, i = [], 0
    if lines and lines[0].strip() == "---":
        i = 1
        while i < len(lines) and lines[i].strip() != "---":
            i += 1
        i += 1
    fence = False
    for n in range(i, len(lines)):
        line = lines[n]
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if re.match(r"#\s+Schema Markup", line):
            break
        out.append((n + 1, line))
    return out


SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z\[\"(])")


def hits(lines, patterns):
    """One hit per sentence that matches any pattern, so a sentence with two cues counts once."""
    found = []
    for n, line in lines:
        for sentence in SENTENCE.split(line):
            for p in patterns:
                m = re.search(p, sentence, re.IGNORECASE)
                if m:
                    found.append((n, m.group(0), sentence.strip()))
                    break
    return found


def count_all(lines, patterns):
    """Every match, not one per sentence: hedging piles up inside sentences."""
    return sum(len(re.findall(p, line, re.IGNORECASE)) for _, line in lines for p in patterns)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file")
    ap.add_argument("--limit", type=int, default=None, help="max named attributions (default 3, 5 with --ymyl)")
    ap.add_argument("--ymyl", action="store_true", help="Atribusi: ymyl in facts.md")
    args = ap.parse_args(argv)
    limit = args.limit if args.limit is not None else (5 if args.ymyl else 3)

    with open(args.file, encoding="utf-8") as f:
        lines = body_lines(f.read())

    results = []
    att = hits(lines, ATTRIBUTION)
    results.append(("attribution", "FAIL" if len(att) > limit else "PASS", f"{len(att)} named (limit {limit})", att))
    pro = hits(lines, PROCESS)
    results.append(("process", "FAIL" if pro else "PASS", f"{len(pro)} research-process notes", pro))
    wea = hits(lines, WEASEL)
    results.append(("weasel", "FAIL" if wea else "PASS", f"{len(wea)} vague attributions", wea))
    bor = hits(lines, BORROWED)
    results.append(("borrowed", "WARN" if bor else "PASS", f"{len(bor)} borrowed-experience phrases", bor))
    exp = hits(lines, EXPERIENCE)
    results.append(("experience", "PASS" if exp else "WARN", f"{len(exp)} first-person expertise markers", []))
    words = sum(len(re.findall(r"\w+", line)) for _, line in lines)
    hedges = count_all(lines, HEDGE)
    rate = hedges * 1000 / words if words else 0.0
    stance = hits(lines, STANCE)
    tone_ok = rate <= HEDGE_LIMIT and stance
    results.append(("tone", "PASS" if tone_ok else "WARN",
                    f"{rate:.1f} hedges per 1,000 words (limit {HEDGE_LIMIT}), {len(stance)} stance lines", []))

    failed = False
    for name, status, summary, found in results:
        print(f"{status} {name}: {summary}")
        for n, match, line in found:
            print(f"  L{n} [{match}] {line[:160]}")
        failed |= status == "FAIL"
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
