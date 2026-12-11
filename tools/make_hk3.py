# Sinh data/hk3.json – Cổ ngữ Pāli Học kỳ 3 (NS. Hiếu Liên). Đang cập nhật theo từng bài.
# Chạy: python3 tools/make_hk3.py data/hk3.json
import json, sys

def V(p, vi, pos, lesson, **k): return dict(pali=p, vi=vi, pos=pos, lesson=lesson, **k)
vocab = []
for p, vi in [("vidū", "người sáng suốt, người có trí"), ("pabhū", "vị chủ tể, vua"), ("vadaññū", "người có lòng bố thí"),
              ("sabbaññū", "Đấng Toàn Tri, Nhất Thiết Trí"), ("mattaññū", "người có tiết độ"), ("atthaññū", "người hiểu ý nghĩa"),
              ("viññū", "người trí, bậc trí thức")]:
    vocab.append(V(p, vi, "danh từ", 1, gender="nam", decl="nam_uu"))
for p, vi in [("kadā", "khi nào"), ("tadā", "lúc bấy giờ, lúc ấy"), ("sadā", "luôn luôn"), ("idāni", "nay, hiện nay"),
              ("ajja", "hôm nay"), ("suve", "ngày mai"), ("hīyo", "hôm qua"), ("yadā", "khi nào"), ("ekadā", "một ngày kia, một lần"),
              ("pacchā", "sau này"), ("purā", "lúc trước"), ("sāyaṃ", "chiều, buổi chiều"), ("pāto", "sáng, buổi sáng"),
              ("parasuve", "ngày mốt"), ("parahīyo", "bữa trước, hôm kia")]:
    vocab.append(V(p, vi, "trạng từ", 1))

C = [("Chủ cách", "Paṭhamā", "Nom", "Chủ từ trong câu", ""), ("Đối cách", "Dutiyā", "Acc", "Túc từ trực tiếp", ""),
     ("Sử dụng cách", "Tatiyā", "Ins", "Phương tiện; sự hợp tác", "bằng, bởi, với"),
     ("Chỉ định cách", "Catutthī", "Dat", "Túc từ gián tiếp; mục đích", "cho, đến, để"),
     ("Xuất xứ cách", "Pañcamī", "Abl", "Tách rời; nguyên nhân", "từ, ra khỏi, vì"),
     ("Sở hữu cách", "Chaṭṭhī", "Gen", "Quyền sở hữu", "của"),
     ("Định sở cách", "Sattamī", "Loc", "Thời gian, nơi chốn", "ở, trong, trên, tại"),
     ("Hô cách", "Ālapana", "Voc", "Gọi, xưng hô, cảm thán", "")]
E = [(["ū"], ["ū", "uno"]), (["uṃ"], ["ū", "uno"]), (["unā"], ["ūhi", "ūbhi"]), (["uno", "ussa"], ["ūnaṃ"]),
     (["unā"], ["ūhi", "ūbhi"]), (["uno", "ussa"], ["ūnaṃ"]), (["umhi", "usmiṃ"], ["ūsu"]), (["ū"], ["ū", "uno"])]
declensions = {"nam_uu": dict(title="Danh từ nam tánh vĩ ngữ “ū”", model="vidū", modelVi="người sáng suốt, người có trí", strip=1,
    rows=[dict(case=c, pali=p, en=en, use=u, mean=m, sg=s, pl=pl) for (c, p, en, u, m), (s, pl) in zip(C, E)],
    note="Vĩ ngữ ‘u’ và ‘ū’ chỉ khác nhau ở Chủ cách, Đối cách và Hô cách; các cách còn lại hoàn toàn giống nhau.",
    semester="hk3")}

lessons = [
    dict(id=1, title="Biến cách danh từ nam tánh vĩ ngữ “ū” & trạng từ chỉ thời gian", kind="declension", decl="nam_uu",
         summary=["Mẫu: vidū (người sáng suốt). Số ít: vidū, viduṃ, vidunā, viduno/vidussa, vidumhi/vidusmiṃ.",
                  "Vĩ ngữ ‘u’ và ‘ū’ chỉ khác nhau ở Chủ cách, Đối cách và Hô cách.",
                  "Học thêm 15 trạng từ chỉ thời gian (bất biến từ): kadā, tadā, sadā, idāni, ajja, suve, hīyo…"],
         tables=[dict(title="So sánh vĩ ngữ “u” (bhikkhu) và “ū” (vidū)", head=["Cách", "u – số ít", "ū – số ít", "u – số nhiều", "ū – số nhiều"],
                      rows=[["Chủ cách", "bhikkhu", "vidū", "bhikkhū, bhikkhavo", "vidū, viduno"],
                            ["Đối cách", "bhikkhuṃ", "viduṃ", "bhikkhū, bhikkhavo", "vidū, viduno"],
                            ["Hô cách", "bhikkhu", "vidū", "bhikkhū, bhikkhavo", "vidū, viduno"],
                            ["Các cách khác", "giống nhau", "giống nhau", "giống nhau", "giống nhau"]]),
                 dict(title="Trạng từ chỉ thời gian", head=["Pāli", "Nghĩa"], rows=[[v["pali"], v["vi"]] for v in vocab if v["pos"] == "trạng từ"])]),
    dict(id=2, title="Bài tập danh từ nam tánh vĩ ngữ “ū”", kind="exercise", tables=[],
         summary=["Dịch câu Việt ⇄ Pāli dùng danh từ vĩ ngữ ‘ū’, thì tương lai, quá khứ và trạng từ thời gian."]),
]

# 20 câu trắc nghiệm Bài 1 (đáp án Claude giải – cần duyệt)
Q = [("Chủ cách số ít của pabhū là:", ["Pabhuṃ", "Pabhū", "Pabhuno", "Pabhunā"], 1),
     ("Đối cách số ít của vadaññū là:", ["Vadaññū", "Vadaññuṃ", "Vadaññuno", "Vadaññunā"], 1),
     ("Sở hữu cách số ít của sabbaññū là:", ["Sabbaññunā", "Sabbaññuno", "Sabbaññuṃ", "Sabbaññū"], 1),
     ("Sử dụng cách số ít của mattaññū là:", ["Mattaññuno", "Mattaññū", "Mattaññunā", "Mattaññuṃ"], 2),
     ("Chủ cách số nhiều của atthaññū là:", ["Atthaññū", "Atthaññuno", "Atthaññūhi", "A và b đều đúng"], 3),
     ("Đối cách số nhiều của viññū là:", ["Viññū", "Viññuṃ", "Viññu", "Viññūno"], 0),
     ("Chỉ định cách số ít của pabhū là:", ["Pabhunā", "Pabhuno", "Pabhuṃ", "Pabhū"], 1),
     ("Xuất xứ cách số ít của vadaññū là:", ["Vadaññū", "Vadaññunā", "Vadaññūhi", "Vadaññuṃ"], 1),
     ("Định sở cách số ít của sabbaññū là:", ["Sabbaññumhi", "Sabbaññunā", "Sabbaññūsu", "Sabbaññū"], 0),
     ("Sở hữu cách số nhiều của mattaññū là:", ["Mattaññū", "Mattaññūhi", "Mattaññuno", "Mattaññūnaṃ"], 3),
     ("Chủ cách số ít của viññū là:", ["Viññuṃ", "Viññuno", "Viññū", "Viññunā"], 2),
     ("Sử dụng cách số nhiều của atthaññū là:", ["Atthaññūnaṃ", "Atthaññūhi", "Atthaññuno", "A và c đều đúng"], 1),
     ("Đối cách số ít của pabhū là:", ["Pabhū", "Pabhuṃ", "Pabhuno", "Pabhunā"], 1),
     ("Định sở cách số nhiều của sabbaññū là:", ["Sabbaññūnaṃ", "Sabbaññūsu", "Sabbaññūhi", "Sabbaññusu"], 1),
     ("Xuất xứ cách số ít của viññū là:", ["Viññuno", "Viññunā", "Viññūnā", "Viññuṃ"], 1),
     ("Chủ cách số nhiều của vadaññū là:", ["Vadaññū", "Vadaññūnaṃ", "A và d đều đúng", "Vadaññūno"], 2),
     ("Sở hữu cách số ít của atthaññū là:", ["Atthaññū", "Atthaññuno", "Atthaññunā", "Atthaññūno"], 1),
     ("Đối cách số nhiều của mattaññū là:", ["Mattaññū", "Mattaññūnaṃ", "Mattaññūno", "Mattaññuṃ"], 0),
     ("Chỉ định cách số nhiều của viññū là:", ["Viññūnaṃ", "Viññūhi", "Viññūsu", "Viññuno"], 0),
     ("Định sở cách số ít của pabhū là:", ["Pabhumhi", "Pabhuno", "Pabhūsu", "Pabhuṃ"], 0)]
SRC = "Claude soạn – cần duyệt"
ex1 = [dict(type="mcq", q=q, options=o, answer=a, answerSource=SRC) for q, o, a in Q]
ex1 += [dict(type="mcq", q=f"“{v['pali'].capitalize()}” nghĩa là gì?", options=None, answer=v["vi"], answerSource="tài liệu") for v in vocab if v["pos"] == "trạng từ"]
# câu hỏi trắc nghiệm từ vựng: lấy 3 nghĩa nhiễu từ các trạng từ khác
adv = [v for v in vocab if v["pos"] == "trạng từ"]
for i, e in enumerate([e for e in ex1 if e["options"] is None]):
    right = e["answer"]; others = [a["vi"] for a in adv if a["vi"] != right]
    opts = [right] + [others[(i * 3 + k * 5) % len(others)] for k in range(3)]
    opts = list(dict.fromkeys(opts))
    while len(opts) < 4: opts.append(others[(len(opts) * 7 + i) % len(others)]); opts = list(dict.fromkeys(opts))
    rot = i % 4; opts = opts[rot:] + opts[:rot]
    e["options"] = opts; e["answer"] = opts.index(right)

A = [("Sabbaññū ajja sotārānaṃ dhammaṃ desessati.", "Hôm nay Đấng Toàn Tri sẽ thuyết Pháp cho các thính chúng."),
     ("Vidū Bhagavantaṃ vandiṃsu.", "Những người trí đã đảnh lễ Đức Thế Tôn."),
     ("Suve mayaṃ viññuno vandissāma.", "Ngày mai chúng tôi sẽ đảnh lễ những bậc trí."),
     ("Purā mayaṃ vadaññuṃ passimhā.", "Trước đây chúng tôi đã gặp người có lòng bố thí."),
     ("Viññuno pacchā pabhuno gehe vasissanti.", "Sau này những bậc trí sẽ sống trong nhà của vị chủ tể.")]
B = [("Những người anh của người có lòng bố thí sẽ đảnh lễ Đức Thế Tôn.", "Vadaññuno bhātaro Bhagavantaṃ vandissanti."),
     ("Những người cháu trai của các anh không được thông minh.", "Tumhākaṃ nattāro buddhimanto na honti."),
     ("Ngày mai, người trí sẽ thuyết giảng cho những người có giai cấp cao.", "Suve viññū kulavantānaṃ dhammaṃ desessati."),
     ("Khi nào Đấng Toàn Trí sẽ đến làng chúng ta?", "Kadā sabbaññū amhākaṃ gāmaṃ āgamissati?"),
     ("Những người cha của họ là những người có tiết độ.", "Tesaṃ pitaro mattaññuno honti.")]
ex2 = [dict(type="translate", dir="pv", q=p, answer=v, answerSource=SRC) for p, v in A]
ex2 += [dict(type="translate", dir="vp", q=v, answer=p, answerSource=SRC) for v, p in B]
sentences = [dict(pali=p, vi=v, lesson=2) for p, v in A] + [dict(pali=p, vi=v, lesson=2) for v, p in B]
for p, vi in [("sotar", "người nghe, thính chúng"), ("vasati", "sống, cư ngụ")]:
    vocab.append(V(p, vi, "danh từ" if p == "sotar" else "động từ", 2))

out = dict(meta=dict(id="hk3", course="Cổ ngữ Pāli – Học kỳ 3", author="NS. Hiếu Liên",
                     source="Bài 1–2 HK3 (06/12 và 11/12/2026), Khoa PHTX, HVPGVN tại TP.HCM",
                     status="đang cập nhật – các bài tiếp theo sẽ được bổ sung"),
           lessons=lessons, videos=[], vocab=vocab, declensions=declensions, conjugation={}, pronounForms=[],
           texts=[], sentences=sentences, exercises={"1": ex1, "2": ex2})
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(vocab), "vocab;", len(ex1) + len(ex2), "exercises")
