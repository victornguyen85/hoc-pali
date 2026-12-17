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

# ---------------- Bài 3: Mệnh lệnh cách (13/12/2026) ----------------
for p, vi in [("hoti", "là, có, trở thành"), ("pivati", "uống"), ("jayati", "chinh phục, thắng trận"), ("rakkhati", "hộ trì, bảo vệ"),
              ("ṭhapeti", "giữ, cầm, nắm; đặt, để"), ("bhavati", "là, trở thành"), ("gacchati", "đi"), ("bhāsati", "nói"),
              ("pakkhipati", "đặt vào trong"), ("pacati", "nấu"), ("suṇāti", "nghe"), ("kiṇāti", "mua"), ("karoti", "làm"), ("deseti", "thuyết giảng"),
              ("āmasati", "sờ, chạm"), ("ḍasati", "cắn"), ("labhati", "nhận được"), ("ussahati", "cố gắng")]:
    vocab.append(V(p, vi, "động từ", 3))
for p, vi in [("bhūpāla", "nhà vua"), ("sugata", "Đức Thiện Thệ"), ("sunakha", "con chó"), ("sāvaka", "đệ tử, thinh văn")]:
    vocab.append(V(p, vi, "danh từ", 3, gender="nam", stem="a"))
for p, vi in [("dāna", "vật bố thí, sự bố thí"), ("cīvara", "y (áo của chư Tăng)"), ("kusalakamma", "thiện nghiệp")]:
    vocab.append(V(p, vi, "danh từ", 3, gender="trung"))
vocab.append(V("katuṃ", "để làm (động từ nguyên mẫu)", "bất biến từ", 3))

conjugation = {"imperative": dict(
    title="Mệnh lệnh cách (Pañcamī)",
    endings={"sg": ["(ā)mi", "a, (ā)hi", "tu"], "pl": ["(ā)ma", "tha", "ntu"]},
    note="Diễn tả mệnh lệnh, sai bảo, cầu khẩn, khuyên bảo hay ước vọng. Dịch: Hãy, Để, Mong + nghĩa động từ (pacatu: hãy nấu; gacchatu: để nó đi). ‘Mā’ đứng trước động từ mệnh lệnh cách diễn tả sự ngăn cấm: Mā gaccha (đừng đi).",
    examples=[
        dict(base="paca", vi="nấu (√pac – gốc tận cùng ‘a’)", forms={"sg": ["pacāmi", "paca / pacāhi", "pacatu"], "pl": ["pacāma", "pacatha", "pacantu"]}),
        dict(base="suṇā, suṇo", vi="nghe (√su – đệ tứ: no, nu, uṇā)", forms={"sg": ["suṇāmi / suṇomi", "suṇa / suṇāhi / suṇohi", "suṇātu / suṇotu"], "pl": ["suṇāma / suṇoma", "suṇātha / suṇotha", "suṇantu / suṇontu"]}),
        dict(base="kiṇā", vi="mua (√kī – đệ ngũ: ṇā)", forms={"sg": ["kiṇāmi", "kiṇa / kiṇāhi", "kiṇātu"], "pl": ["kiṇāma", "kiṇatha / kiṇātha", "kiṇantu"]}),
        dict(base="karo", vi="làm (√kar – đệ lục: o, yira)", forms={"sg": ["karomi", "karohi", "karotu"], "pl": ["karoma", "karotha", "karontu"]}),
        dict(base="dese", vi="giảng (√dis > des – đệ thất: e, aya)", forms={"sg": ["desemi", "desehi", "desetu"], "pl": ["desema", "desetha", "desentu"]}),
    ],
    list=[["hotu", "để sự ấy như vậy"], ["pivatu", "để nó uống"], ["jayatu", "để nó chinh phục, thắng trận"], ["rakkhatu", "để nó hộ trì"],
          ["ṭhapetu", "để nó giữ, cầm, nắm; đặt, để"], ["bhavatu", "để nó là"], ["gacchantu", "để họ đi"], ["bhāsatu", "để nó nói"],
          ["pakkhipatu", "để nó đặt vào trong"]])}

lessons.append(dict(id=3, title="Mệnh lệnh cách & bài tập", kind="verb", tense="imperative",
    summary=["Mệnh lệnh cách diễn tả mệnh lệnh, yêu cầu, khuyên bảo, đề nghị, hướng dẫn hoặc nhắc nhở; sắc thái mạnh hay nhẹ tùy ngữ cảnh.",
             "Vĩ ngữ: -(ā)mi, -(ā)ma (ngôi 1); -a / -(ā)hi, -tha (ngôi 2); -tu, -ntu (ngôi 3). Ví dụ: Gaccha! (Hãy đi!), Suṇātha! (Hãy lắng nghe!), Mā karohi! (Chớ làm!), Dhammaṃ desetu! (Hãy thuyết giảng Chánh pháp!).",
             "Dịch: Hãy / Để / Mong + động từ. ‘Mā’ + mệnh lệnh cách = đừng, chớ."],
    tables=[dict(title="Ví dụ trong bài", head=["Pāli", "Nghĩa"], rows=[["Gaccha!", "Hãy đi!"], ["Suṇātha!", "Hãy lắng nghe!"], ["Mā karohi!", "Chớ làm!"], ["Dhammaṃ desetu!", "Hãy thuyết giảng Chánh pháp!"], ["Mā gaccha.", "Đừng đi."]])]))

SRC3 = "Claude soạn – cần duyệt"
A3 = [("Bhūpālo dhammena purise rakkhatu.", "Mong nhà vua hộ trì dân chúng bằng Chánh pháp."),
      ("Sugato dhammaṃ desetu.", "Mong Đức Thiện Thệ thuyết giảng Chánh pháp."),
      ("Mā tvaṃ sunakhaṃ āmasāhi, so taṃ ḍasissati.", "Bạn chớ sờ con chó, nó sẽ cắn bạn."),
      ("Buddhassa sāvakā dānāni ca cīvarāni ca labhantu.", "Mong các đệ tử của Đức Phật nhận được các vật bố thí và các y."),
      ("Tumhe kusalakammāni katuṃ ussahatha.", "Các bạn hãy cố gắng làm các thiện nghiệp.")]
B3 = [("Mong tôi được nghe bài nói chuyện của người con gái tại cuộc họp.", "Ahaṃ sabhāyaṃ dhītuyā kathaṃ suṇāmi."),
      ("Chúng ta hãy nói những lời nói bằng lưỡi của chúng ta.", "Mayaṃ amhākaṃ jivhāya vācā bhāsāma."),
      ("Mong rằng những vật cúng dường của chúng tôi được dâng đến những bậc hiền trí.", "Amhākaṃ pūjā paṇḍitānaṃ dīyantu."),
      ("Bạn hãy nấu cơm, tôi sẽ cho người đàn bà thức ăn.", "Tvaṃ odanaṃ paca, ahaṃ itthiyā āhāraṃ dassāmi."),
      ("Cầu mong chư thiên che chở cho con và cháu của chúng tôi.", "Devā amhākaṃ puttaṃ ca nattāraṃ ca rakkhantu.")]
F3 = [("Paca (nấu) → n1 | si | ml", "pacāmi"), ("Paca (nấu) → n2 | si | ml", "paca / pacāhi"), ("Paca (nấu) → n3 | sn | ml", "pacantu"),
      ("Suṇā (nghe) → n2 | sn | ml", "suṇātha / suṇotha"), ("Kiṇā (mua) → n3 | si | ml", "kiṇātu"), ("Kiṇā (mua) → n2 | sn | ml", "kiṇatha / kiṇātha"),
      ("Karo (làm) → n2 | si | ml", "karohi"), ("Karo (làm) → n3 | sn | ml", "karontu"), ("Dese (giảng) → n3 | si | ml", "desetu"),
      ("Dese (giảng) → n1 | sn | ml", "desema"), ("Gaccha (đi) → n3 | sn | ml (để họ đi)", "gacchantu"), ("Rakkha (hộ trì) → n3 | si | ml", "rakkhatu")]
M3 = [("Vĩ ngữ mệnh lệnh cách ngôi 3 số ít là:", ["-ti", "-tu", "-ntu", "-hi"], 1),
      ("“Mā gaccha” nghĩa là:", ["Hãy đi", "Đừng đi", "Sẽ đi", "Đã đi"], 1),
      ("“Pacatu” dịch là:", ["nó nấu", "nó đã nấu", "hãy nấu / để nó nấu", "nó sẽ nấu"], 2),
      ("Ngôi 2 số ít mệnh lệnh cách của karo là:", ["karosi", "karohi", "karotu", "karotha"], 1),
      ("Ngôi 2 số nhiều mệnh lệnh cách có vĩ ngữ:", ["-tha", "-ma", "-ntu", "-hi"], 0)]
ex3 = [dict(type="mcq", q=q, options=o, answer=a, answerSource="theo bài giảng") for q, o, a in M3]
ex3 += [dict(type="fill", q=q, hint="", answer=a, answerSource="tài liệu") for q, a in F3]
ex3 += [dict(type="translate", dir="pv", q=p, answer=v, answerSource=SRC3) for p, v in A3]
ex3 += [dict(type="translate", dir="vp", q=v, answer=p, answerSource=SRC3) for v, p in B3]
sentences += [dict(pali=p, vi=v, lesson=3) for p, v in [("Gaccha!", "Hãy đi!"), ("Suṇātha!", "Hãy lắng nghe!"), ("Mā karohi!", "Chớ làm!"), ("Dhammaṃ desetu!", "Hãy thuyết giảng Chánh pháp!")] + A3]

out = dict(meta=dict(id="hk3", course="Cổ ngữ Pāli – Học kỳ 3", author="NS. Hiếu Liên",
                     source="Bài 1–3 HK3 (06/12 – 13/12/2026), Khoa PHTX, HVPGVN tại TP.HCM",
                     status="đang cập nhật – các bài tiếp theo sẽ được bổ sung"),
           lessons=lessons, videos=[], vocab=vocab, declensions=declensions, conjugation=conjugation, pronounForms=[],
           texts=[], sentences=sentences, exercises={"1": ex1, "2": ex2, "3": ex3})
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(vocab), "vocab;", len(ex1) + len(ex2) + len(ex3), "exercises")
