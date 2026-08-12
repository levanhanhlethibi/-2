#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trích dữ liệu 読解・聴解の練習② -> data2.json cho web luyện tập.

Trích theo CẤU TRÚC (không dùng số dòng cố định), nên vẫn chạy được khi
file đề bị thêm/bớt đoạn — ví dụ khi đã điền 「答え：」 vào bản dạy.
Đáp án mẫu luôn lấy từ file Dap_an_Giai_thich_Dich_Doc_hieu_Renshu2.docx.
"""
import json, docx, re, os

BASE = "/sessions/laughing-lucid-meitner/mnt/HSGQG/Ams"
DE = os.path.join(BASE, "読解・聴解の練習2.docx")
DA = os.path.join(BASE, "Buổi 2/Dap_an_Giai_thich_Dich_Doc_hieu_Renshu2.docx")
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def para_text(p):
    out = []
    for r in p._p.iter(W + "r"):
        par = r.getparent()
        if par is not None and par.tag in (W + "rt", W + "rubyBase"):
            continue
        for ch in r:
            if ch.tag == W + "t":
                out.append(ch.text or "")
            elif ch.tag == W + "br":
                out.append("\n")
            elif ch.tag == W + "ruby":
                b = ch.find(W + "rubyBase")
                if b is not None:
                    out.append("".join(t.text or "" for t in b.iter(W + "t")))
    return "".join(out).strip()


# ---- sửa các lỗi còn sót trong đề (xem Ra_soat_de_Renshu2.docx) ----
FIX = [
    ("公図書館館", "公共図書館"),
    ("53歲", "53歳"),
    ("時間を持て余り気味", "時間を持て余し気味"),
    ("下線部（２）一般に", "下線部（２）「一般に"),
    ("傾向があるの理由として", "傾向がある」の理由として"),
]


def fix(s):
    for a, b in FIX:
        s = s.replace(a, b)
    return s


dp = [fix(para_text(p)) for p in docx.Document(DE).paragraphs]
ap = [para_text(p) for p in docx.Document(DA).paragraphs]

Z = "０１２３４５６７８９"
def z2h(s):
    return "".join(str(Z.index(c)) if c in Z else c for c in s)

RE_BLOCK = re.compile(r"^（[１-３]）")
RE_MON   = re.compile(r"^問(い)?\s*[１-５]\s*[　 ]")
RE_SHITSU= re.compile(r"^質問\s*([１-６])\s*[：:]")
RE_ANS   = re.compile(r"^(答え?\s*[：:]|・|答：)")
RE_SRC   = re.compile(r"(より、?一部|（提供[：:])")


def section(head_re, end_re=None):
    """Trả về danh sách chỉ số các đoạn thuộc một section của đề."""
    s = next(i for i, t in enumerate(dp) if head_re.match(t))
    e = len(dp)
    if end_re:
        e = next(i for i in range(s + 1, len(dp)) if end_re.match(dp[i]))
    return list(range(s + 1, e))


IDX_Q1 = section(re.compile(r"^問題１[：:]"), re.compile(r"^問題２[：:]"))
IDX_Q2 = section(re.compile(r"^問題２[：:]"), re.compile(r"^第２部"))


def split_blocks(idxs):
    """Tách 3 bài đọc. Chỉ coi （N） là mốc mở bài khi N đúng bằng số bài kế tiếp,
    nhờ vậy các ký hiệu gạch chân （１）（２）（３） nằm trong bài không bị nhận nhầm."""
    out, cur, expect = [], None, 1
    for i in idxs:
        if not dp[i]:
            continue
        m = RE_BLOCK.match(dp[i])
        if m and int(z2h(m.group(0)[1])) == expect:
            cur = [i]
            out.append(cur)
            expect += 1
        elif cur is not None:
            cur.append(i)
    return out


# ================= 第1部 問題1 : 3 bài × 5 câu trắc nghiệm =================
ANS_Q1 = [[3, 2, 1, 4, 3], [2, 3, 4, 4, 3], [2, 2, 3, 4, 1]]
TITLES_Q1 = ["アポトーシスと生命のプログラム", "数値・科学と主体性", "声の大きさとテンポ（多田道太郎）"]
NOTE_SOKO = ("Lưu ý của giáo viên: xét chặt chẽ về ngữ pháp, 「そこ」 trỏ 「生命のプログラム」 — "
             "phương án này không có trong đề. Đáp án 2 là theo ý ra đề: cái chết của tế bào được đặt "
             "vào quá trình sinh vật phát triển, với hai ví dụ ngay sau đó (đuôi nòng nọc, màng giữa các ngón tay).")

# giải thích: 15 dòng trong file đáp án, theo thứ tự
gi = [i for i, t in enumerate(ap) if re.match(r"^(問\d|問い\d)　Đáp án", t)]
assert len(gi) == 15, len(gi)
EXPL = [(ap[i + 1] if ap[i + 1].startswith("Giải thích") else "").replace("Giải thích: ", "").strip()
        for i in gi]

part1_q1, n = [], 0
for bi, blk in enumerate(split_blocks(IDX_Q1)):
    body, qs, cur = [], [], None
    for i in blk:
        t = dp[i]
        if RE_MON.match(t):
            cur = {"q": t, "options": []}
            qs.append(cur)
        elif cur is not None:
            if len(cur["options"]) < 4:
                cur["options"].append(t)
        else:
            body.append(RE_BLOCK.sub("", t, count=1).strip() if i == blk[0] else t)
    note = ""
    if body and RE_SRC.search(body[-1]):
        note = body.pop()
    body = [x for x in body if x]
    assert len(qs) == 5 and all(len(q["options"]) == 4 for q in qs), (bi, len(qs))
    for k, q in enumerate(qs):
        n += 1
        q["n"] = n
        q["ans"] = ANS_Q1[bi][k]
        q["exp"] = EXPL[bi * 5 + k]
        if bi == 0 and k == 1:
            q["exp"] += " " + NOTE_SOKO
    part1_q1.append({"id": f"r{bi+1}", "label": f"問題1（{bi+1}）", "title": TITLES_Q1[bi],
                     "head": "", "body": body, "note": note, "questions": qs})

# ================= 第1部 問題2 : 3 bài, câu viết =================
def models(block_label):
    """Lấy các cặp (đáp án mẫu, giải thích) của một khối 問題2（n） trong file đáp án."""
    s = next(i for i, t in enumerate(ap) if t.startswith(block_label))
    out = []
    for i in range(s + 1, len(ap)):
        t = ap[i]
        if t.startswith("問題") or t.startswith("第2部") or t.startswith("Bản dịch"):
            break
        m = re.match(r"^質問(\d)\s*　?Đáp án[：:]\s*(.+)$", t)
        if m:
            g = ap[i + 1] if i + 1 < len(ap) and ap[i + 1].startswith("Giải thích") else ""
            out.append((m.group(2).strip(), g.replace("Giải thích: ", "").strip()))
    return out


TITLES_Q2 = ["公共図書館の役割と現状", "防犯カメラ設置は安心安全に欠かせない", "ローソク島"]
part1_q2 = []
for bi, blk in enumerate(split_blocks(IDX_Q2)):
    mds = models(f"問題2（{bi+1}）")
    body, qs, in_q = [], [], False
    for i in blk[1:]:
        t = dp[i]
        m = RE_SHITSU.match(t)
        if m:
            in_q = True
            qs.append({"q": t})
            continue
        if in_q:
            continue                      # bỏ mọi dòng đáp án đã điền trong bản dạy
        body.append(t)
    head = body.pop(0) if body else ""
    note = body.pop() if body and RE_SRC.search(body[-1]) else ""
    assert len(qs) == len(mds), (bi, len(qs), len(mds))
    for k, q in enumerate(qs):
        n += 1
        q["n"] = n
        q["model"], q["exp"] = mds[k]
    part1_q2.append({"id": f"w{bi+1}", "label": f"問題2（{bi+1}）", "title": TITLES_Q2[bi],
                     "head": head, "body": body, "note": note, "questions": qs})

# ================= 第2部 問題1 : 5 câu nghe – trả lời viết =================
L1_SLIDE = {
    1: dict(sig="「これから」＝ hành động của người đàn ông NGAY SAU khi nói.",
            trap="14時の出迎え・11時までの印刷・明日のプロジェクター設置 đều là việc GIAO cho cấp dưới, không phải việc anh ta làm ngay."),
    2: dict(sig="井戸水・スーパーの天然水 → 味に納得できず。現在使用しているのは 山の湧き水。",
            trap="Nước giếng và nước khoáng mua ở siêu thị là những thứ đã THỬ rồi bỏ."),
    3: dict(sig="「お客様が減り続けている原因を知るために…行いました」＝ mục đích.",
            trap="売り切れ・商品の種類・店員の態度 là KẾT QUẢ khảo sát, không phải lý do tiến hành."),
    4: dict(sig="「容器が使いにくい」→「目薬がうまく目に入らない」＝ 不満.",
            trap="薬の効果は満足、価格も高すぎない — hai điểm tích cực phải loại vì câu hỏi hỏi 不満."),
    5: dict(sig="午前0時〜4時は受付にスタッフがいない →「お部屋のお電話からご連絡ください」.",
            trap="部屋の鍵はホテルの入り口を開けるためのもの, không phải cách liên lạc với nhân viên."),
}


def find(prefix, start=0):
    return next(i for i in range(start, len(ap)) if ap[i].startswith(prefix))


part2_q1 = []
for k in range(1, 6):
    i = find(f"Audio: Mondai 1 ({k}).mp3")
    n += 1
    part2_q1.append({
        "n": n, "audio": f"audio/mondai1-{k}.mp3",
        "setting": ap[i + 2], "script": [ap[i + 3]],
        "question": re.sub(r"^質問[　 ]*", "", ap[i + 4]).strip(),
        "model": ap[i + 5].split("Đáp án:", 1)[1].strip(),
        "exp": ap[i + 6].replace("Giải thích: ", "").strip(),
        "sig": L1_SLIDE[k]["sig"], "trap": L1_SLIDE[k]["trap"],
    })

# ================= 第2部 問題2 : 2 bài × 3 nhận định ○/× =================
part2_q2 = []
for k in (1, 2):
    i = find(f"Audio: Mondai 2 ({k}).mp3")
    j = find("Nhận định - Đáp án - Giải thích", i)
    script = [ap[x] for x in range(i + 2, j) if ap[x] and ap[x] != "スクリプト"]
    stmts, x = [], j + 1
    while len(stmts) < 3 and x < len(ap):
        m = re.match(r"^(\d)\.\s*(.+?)[　\s]+([○×])$", ap[x])
        if m:
            n += 1
            g = ap[x + 1].replace("Giải thích: ", "").strip() if ap[x + 1].startswith("Giải thích") else ""
            stmts.append({"n": n, "text": m.group(2).strip(), "ans": m.group(3), "exp": g})
        x += 1
    assert len(stmts) == 3, (k, stmts)
    part2_q2.append({"id": f"l2-{k}", "label": f"（{k}）", "audio": f"audio/mondai2-{k}.mp3",
                     "script": script, "statements": stmts})

data = {"title": "読解・聴解の練習②", "subtitle": "AMS｜Nhóm đội tuyển — Buổi 2",
        "part1_q1": part1_q1, "part1_q2": part1_q2, "part2_q1": part2_q1, "part2_q2": part2_q2}
out = "/sessions/laughing-lucid-meitner/mnt/outputs/data2.json"
json.dump(data, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print("OK ->", out)
print("MCQ:", sum(len(b["questions"]) for b in part1_q1),
      "| viết đọc:", sum(len(b["questions"]) for b in part1_q2),
      "| nghe viết:", len(part2_q1),
      "| ○×:", sum(len(b["statements"]) for b in part2_q2), "| tổng câu:", n)
for b in part1_q1:
    print(" ", b["label"], "câu", [q["n"] for q in b["questions"]], "đáp án", [q["ans"] for q in b["questions"]],
          "| đoạn bài đọc:", len(b["body"]), "| note:", b["note"][:30])
for b in part1_q2:
    print(" ", b["label"], "câu", [q["n"] for q in b["questions"]], "| đoạn:", len(b["body"]), "| head:", b["head"][:24])
    for q in b["questions"]:
        print("      ", q["n"], q["q"][:34], "=>", q["model"][:46])
