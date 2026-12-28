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

# ---------------- Bài 4: Khả năng cách (18/12/2026) ----------------
for p, vi in [("sace", "nếu"), ("yadi", "nếu"), ("ca", "và"), ("pi", "cũng"), ("na", "không"), ("viya", "giống như, tương tự"), ("vā", "hoặc, hay là"),
              ("bhavituṃ", "để trở thành (động từ nguyên mẫu)"), ("gāyituṃ", "để hát (động từ nguyên mẫu)"), ("vasituṃ", "để sống (động từ nguyên mẫu)")]:
    vocab.append(V(p, vi, "bất biến từ", 4))
for p, vi in [("katheti", "nói"), ("bhuñjati", "ăn"), ("sakkoti", "có thể"), ("parivajjeti", "tránh xa, từ bỏ"), ("icchati", "muốn"), ("ocināti", "hái, lượm"),
              ("pūjeti", "cúng dường, tôn kính"), ("uggaṇhāti", "học"), ("gāyati", "hát")]:
    vocab.append(V(p, vi, "động từ", 4))
for p, vi in [("pāpamitta", "bạn xấu, ác hữu"), ("sappurisa", "người tốt, bậc thiện nhân"), ("kumāra", "cậu bé, đứa bé trai"), ("putta", "con trai")]:
    vocab.append(V(p, vi, "danh từ", 4, gender="nam", stem="a"))
for p, vi in [("bhatta", "cơm"), ("pāpa", "điều ác"), ("paduma", "hoa sen"), ("gīta", "bài hát")]:
    vocab.append(V(p, vi, "danh từ", 4, gender="trung"))

def _opt(st): return {"sg": [st + "eyyāmi", st + "eyyāsi", st + "eyya"], "pl": [st + "eyyāma", st + "eyyātha", st + "eyyuṃ"]}
conjugation["optative"] = dict(
    title="Khả năng cách",
    endings={"sg": ["eyyāmi", "eyyāsi", "eyya"], "pl": ["eyyāma", "eyyātha", "eyyuṃ"]},
    note="Diễn tả khả năng (có thể); cũng dùng để sai bảo, ước mong, cầu nguyện, hy vọng, khuyên nhủ (tương đương May, Might, Can, Could, Should, Would). Gốc động từ bỏ nguyên âm cuối rồi thêm vĩ ngữ. Thường đi với Sace / Yadi (nếu), ca, pi, na, viya, vā.",
    examples=[dict(base="paca", vi="nấu – gốc tận cùng ‘a’", forms=_opt("pac")), dict(base="kiṇā", vi="mua – gốc tận cùng ‘ā’", forms=_opt("kiṇ")),
              dict(base="karo", vi="làm – gốc tận cùng ‘o’", forms=_opt("kar")), dict(base="dese", vi="giảng – gốc tận cùng ‘e’", forms=_opt("des"))])
EX4 = [("Yadi so katheyya, aham pi katheyyāmi.", "Nếu anh ấy có thể nói, tôi cũng có thể nói."),
       ("Sace so bhattaṃ paceyya, ahaṃ bhuñjeyyāmi.", "Nếu anh ta có thể nấu cơm, tôi có thể ăn."),
       ("Sace tvaṃ dhammaṃ suṇeyyāsi, dhammena vasituṃ sakkissasi.", "Nếu bạn có thể nghe giáo Pháp, bạn sẽ sống theo Pháp.")]
lessons.append(dict(id=4, title="Khả năng cách & bài tập", kind="verb", tense="optative",
    summary=["Khả năng cách diễn tả chủ từ có khả năng làm một việc: “có thể”, “có khả năng”. Cũng dùng để sai bảo, ước mong, cầu nguyện, hy vọng, khuyên nhủ.",
             "Vĩ ngữ: -eyyāmi, -eyyāma (ngôi 1); -eyyāsi, -eyyātha (ngôi 2); -eyya, -eyyuṃ (ngôi 3). Ví dụ: paca → paceyya, kiṇā → kiṇeyya, karo → kareyya, dese → deseyya."],
    tables=[dict(title="Bất biến từ dùng với khả năng cách", head=["Pāli", "Nghĩa"], rows=[["Sace / Yadi", "nếu"], ["Ca", "và"], ["Pi", "cũng"], ["Na", "không"], ["Viya", "giống nhau, tương tự"], ["Vā", "hoặc, hay là"]])]))
A4 = [("Yadi tvaṃ pāpamitte parivajjeyyāsi, tvaṃ sappuriso bhavissasi.", "Nếu bạn có thể tránh xa bạn xấu, bạn sẽ trở thành người tốt."),
      ("Yadi tumhe sappurisā bhavituṃ iccheyyātha, tumhe pāpaṃ parivajjeyyātha.", "Nếu các bạn muốn trở thành người tốt, các bạn nên tránh xa điều ác."),
      ("Sace tumhe padumāni ocineyyātha, kumārā tāni Buddhassa pūjeyyuṃ.", "Nếu các bạn hái những hoa sen, các cậu bé có thể cúng dường chúng đến Đức Phật."),
      ("Sace mayaṃ sappurisā bhaveyyāma, puttā pi sappurisā bhaveyyuṃ.", "Nếu chúng ta là người tốt, các con cũng có thể là người tốt."),
      ("Yadi te gītāni gāyituṃ uggaṇheyyuṃ, ahaṃ pi uggaṇheyyāmi.", "Nếu họ có thể học hát các bài hát, tôi cũng có thể học.")]
B4 = [("Nếu các bạn kính trọng những bậc thiện trí, các bạn sẽ học được Chánh pháp.", "Sace tumhe paṇḍite pūjeyyātha, tumhe saddhammaṃ uggaṇhissatha."),
      ("Nếu người con trai có thể học chăm chỉ, anh ấy có thể trở thành người thông thái.", "Sace putto ussāhena uggaṇheyya, so paṇḍito bhaveyya."),
      ("Nếu chúng ta bố thí thức ăn cho các vị Tỳ-kheo, các vị ấy có thể chúc phúc cho chúng ta.", "Sace mayaṃ bhikkhūnaṃ āhāraṃ dadeyyāma, te amhākaṃ maṅgalaṃ vadeyyuṃ."),
      ("Nếu những người đàn ông từ bỏ điều ác, họ có thể sống an vui.", "Sace purisā pāpaṃ parivajjeyyuṃ, te sukhena vaseyyuṃ."),
      ("Nếu tôi có thể học tiếng Pāli, tôi cũng có thể đọc những bài kinh của Đức Phật.", "Sace ahaṃ Pālibhāsaṃ uggaṇheyyāmi, ahaṃ pi Buddhassa suttāni paṭheyyāmi.")]
F4 = [("Paca (nấu) → n1 | si | kn", "paceyyāmi"), ("Paca (nấu) → n3 | sn | kn", "paceyyuṃ"), ("Kiṇā (mua) → n2 | si | kn", "kiṇeyyāsi"),
      ("Kiṇā (mua) → n1 | sn | kn", "kiṇeyyāma"), ("Karo (làm) → n3 | si | kn", "kareyya"), ("Karo (làm) → n2 | sn | kn", "kareyyātha"),
      ("Dese (giảng) → n1 | si | kn", "deseyyāmi"), ("Dese (giảng) → n3 | sn | kn", "deseyyuṃ"),
      ("Yadi so katheyya, aham pi ___. (katheti – nói, n1 | si | kn)", "katheyyāmi"), ("Sace so bhattaṃ ___, ahaṃ bhuñjeyyāmi. (pacati – nấu, n3 | si | kn)", "paceyya")]
ex4 = [dict(type="fill", q=q, hint="", answer=a, answerSource="tài liệu") for q, a in F4]
ex4 += [dict(type="translate", dir="pv", q=p, answer=v, answerSource=SRC3) for p, v in A4]
ex4 += [dict(type="translate", dir="vp", q=v, answer=p, answerSource=SRC3) for v, p in B4]
sentences += [dict(pali=p, vi=v, lesson=4) for p, v in EX4 + A4]

# ---------------- Bài 5: Điều kiện cách (20/12/2026) ----------------
for p, vi, pos in [("tatra", "ở đó, đến đó", "bất biến từ"), ("ce", "nếu", "bất biến từ"), ("labhati", "được, có được", "động từ"),
                   ("āgacchati", "đến, trở về", "động từ")]:
    vocab.append(V(p, vi, pos, 5))
vocab.append(V("sevaka", "người giúp việc", "danh từ", 5, gender="nam", stem="a"))
vocab.append(V("yāna", "xe, phương tiện", "danh từ", 5, gender="trung"))
def _cond(c): # c: phần trước -ssaṃ
    f = lambda *e: " / ".join(x for k in e for x in (c + k, "a" + c + k))
    return {"sg": [f("ssaṃ"), f("sse"), f("ssā", "ssa")], "pl": [f("ssamhā"), f("ssatha"), f("ssaṃsu")]}
conjugation["conditional"] = dict(
    title="Điều kiện cách",
    endings={"sg": ["(i)ssaṃ", "(i)sse", "(i)ssā, -(i)ssa"], "pl": ["(i)ssamhā", "(i)ssatha", "(i)ssaṃsu"]},
    note="Diễn tả một sự việc xảy ra với điều kiện một sự việc khác xảy ra (Nếu có cái này thì sẽ có cái kia). Đôi khi thêm ‘a’ trước động từ: pacissā / apacissā. Câu điều kiện có 2 mệnh đề: mệnh đề điều kiện đứng trước (động từ ở điều kiện cách), mệnh đề kết quả đứng sau (điều kiện cách, khả năng cách hoặc tương lai).",
    examples=[dict(base="paca", vi="nấu – gốc tận cùng ‘a’", forms=_cond("paci")), dict(base="bhava", vi="thì, là, ở (√bhū)", forms=_cond("bhavi")),
              dict(base="kiṇā", vi="mua – gốc tận cùng ‘ā’", forms=_cond("kiṇi")), dict(base="karo", vi="làm – gốc tận cùng ‘o’", forms=_cond("kari")),
              dict(base="dese", vi="giảng – gốc tận cùng ‘e’", forms=_cond("dese"))])
lessons.append(dict(id=5, title="Điều kiện cách & bài tập", kind="verb", tense="conditional", tables=[],
    summary=["Điều kiện cách (câu điều kiện) diễn tả một sự việc xảy ra với điều kiện một sự việc khác xảy ra: “Nếu có cái này thì sẽ có cái kia”.",
             "Vĩ ngữ: -(i)ssaṃ, -(i)ssamhā (ngôi 1); -(i)sse, -(i)ssatha (ngôi 2); -(i)ssā / -(i)ssa, -(i)ssaṃsu (ngôi 3). Đôi khi thêm ‘a’ ở trước: apacissā.",
             "Mệnh đề điều kiện (thường mở đầu bằng Sace) đứng trước, dùng điều kiện cách; mệnh đề kết quả đứng sau, dùng điều kiện cách, khả năng cách hoặc tương lai."]))
EX5 = [("Sace so agamissā, aham pi tatra agamissaṃ.", "Nếu anh ta đi đến đó, thì tôi cũng muốn đi."),
       ("So ce yānaṃ labhissā, āgacchissā.", "Nếu anh ta có xe, thì (anh ta) đến rồi."),
       ("Sace te bhattaṃ apacissaṃsu, amhākaṃ sevakā bhuñjissanti.", "Nếu họ nấu cơm, thì những người giúp việc của chúng tôi sẽ ăn.")]
sentences += [dict(pali=p, vi=v, lesson=5) for p, v in EX5]
Q5 = [("Điều kiện cách chủ yếu diễn tả điều gì?", ["Một mệnh lệnh cần được thực hiện", "Một sự việc xảy ra với điều kiện một sự việc khác xảy ra", "Một hành động đang diễn ra ở hiện tại", "Một hành động đã hoàn tất trong quá khứ"], "b"),
      ("Trong câu điều kiện thường có những thành phần nào?", ["Một mệnh đề nguyên nhân và một mệnh đề nhượng bộ", "Một mệnh đề hỏi và một mệnh đề đáp", "Một mệnh đề điều kiện và một mệnh đề kết quả", "Một mệnh đề chính và một lời cảm thán"], "c"),
      ("Từ nào thường được dùng để mở đầu mệnh đề điều kiện trong bài học?", ["Sace", "Atha", "Eva", "Ca"], "a"),
      ("Theo bài học, động từ trong mệnh đề điều kiện thường được chia ở cách nào?", ["Chỉ hiện tại", "Chỉ mệnh lệnh cách", "Điều kiện cách", "Chỉ quá khứ"], "c"),
      ("Mệnh đề kết quả trong câu điều kiện có thể sử dụng hình thức động từ nào?", ["Điều kiện cách", "Điều kiện cách, khả năng cách hoặc tương lai", "Mệnh lệnh cách", "Thì hiện tại"], "b"),
      ("Vĩ ngữ điều kiện cách ngôi thứ nhất số ít là hình thức nào?", ["-issaṃ", "-isse", "-issā", "-issaṃsu"], "a"),
      ("Vĩ ngữ điều kiện cách ngôi thứ nhất số nhiều là hình thức nào?", ["-issatha", "-issamhā", "-issaṃsu", "-isse"], "b"),
      ("Vĩ ngữ điều kiện cách ngôi thứ hai số ít là hình thức nào?", ["-issaṃ", "-issā", "-isse", "-issamhā"], "c"),
      ("Vĩ ngữ điều kiện cách ngôi thứ hai số nhiều là hình thức nào?", ["-issatha", "-issamhā", "-issaṃsu", "-issaṃ"], "a"),
      ("Hình thức nào sau đây có thể là vĩ ngữ điều kiện cách ngôi thứ ba số ít?", ["-issamhā", "-issatha", "-issā", "-issaṃsu"], "c"),
      ("Vĩ ngữ điều kiện cách ngôi thứ ba số nhiều là hình thức nào?", ["-issaṃsu", "-issaṃ", "-isse", "-issamhā"], "a"),
      ("Động từ căn √Pac có nghĩa là gì?", ["Đi", "Nấu", "Mua", "Giảng"], "b"),
      ("Hình thức điều kiện cách ngôi thứ nhất số ít của động từ paca?", ["Pacisse", "Pacissaṃ", "Pacissatha", "Pacissaṃsu"], "b"),
      ("Hình thức điều kiện cách ngôi thứ hai số nhiều của động từ paca?", ["Pacissamhā", "Pacissā", "Pacissatha", "Pacissaṃsu"], "c"),
      ("Hình thức điều kiện cách ngôi thứ ba số nhiều của động từ paca?", ["Pacissaṃsu", "Pacissaṃ", "Pacisse", "Pacissamhā"], "a"),
      ("Động từ căn √Bhū có nghĩa là gì?", ["Thì, là, ở", "Mua", "Làm", "Thấy"], "a"),
      ("Hình thức điều kiện cách ngôi thứ nhất số nhiều của bhava?", ["Bhavisse", "Bhavissamhā", "Bhavissatha", "Bhavissaṃsu"], "b"),
      ("Hình thức điều kiện cách ngôi thứ ba số ít của bhava?", ["Bhavissatha", "Bhavissamhā", "Bhavissa hoặc bhavissā", "Bhavissaṃsu"], "c"),
      ("Động từ cơ bản kiṇā được hình thành từ căn √Kī, có nghĩa là gì?", ["Nấu", "Mua", "Giảng", "Làm"], "b"),
      ("Hình thức điều kiện cách ngôi thứ nhất số ít của kiṇā?", ["Akiṇisse", "Akiṇissaṃ", "Akiṇissatha", "Akiṇissaṃsu"], "b"),
      ("Hình thức điều kiện cách ngôi thứ hai số nhiều của kiṇā?", ["Akiṇissamhā", "Akiṇissā", "Akiṇissatha", "Akiṇissaṃsu"], "c"),
      ("Động từ cơ bản karo thuộc nhóm gốc động từ tận cùng bằng âm nào?", ["A", "Ā", "O", "E"], "c"),
      ("Hình thức điều kiện cách ngôi thứ nhất số ít của karo?", ["Akarissaṃ", "Akarisse", "Akarissatha", "Akarissaṃsu"], "a"),
      ("Hình thức điều kiện cách ngôi thứ ba số nhiều của karo?", ["Akarissā", "Akarisse", "Akarissaṃsu", "Akarissamhā"], "c"),
      ("Động từ dese có nghĩa là gì?", ["Mua", "Giảng", "Nấu", "Ở"], "b"),
      ("Hình thức điều kiện cách ngôi thứ nhất số ít của dese?", ["Adesesse", "Adesessaṃ", "Adesessatha", "Adesessaṃsu"], "b"),
      ("Hình thức điều kiện cách ngôi thứ hai số ít của dese?", ["Adesessaṃ", "Adesessamhā", "Adesesse", "Adesessā"], "c"),
      ("Trong ví dụ “Sace so agamissā, ahampi tatra agamissaṃ”, từ agamissā được xác định là hình thức nào?", ["Điều kiện cách, ngôi thứ ba số ít", "Điều kiện cách, ngôi thứ nhất số ít", "Khả năng cách, ngôi thứ ba số ít", "Tương lai, ngôi thứ ba số ít"], "a"),
      ("Trong câu “Sace te bhattaṃ apacissaṃsu, amhākaṃ sevakā bhuñjissanti”, động từ apacissaṃsu có chủ ngữ là ai?", ["Tôi", "Bạn", "Họ", "Những người giúp việc"], "c"),
      ("Theo ví dụ trong bài, “Sace so yānaṃ labhissā, āgacchissā” diễn tả ý nghĩa nào?", ["Nếu anh ta có xe thì anh ta sẽ/đã đến", "Anh ta có xe và đang đi", "Vì anh ta có xe nên anh ta đã nấu cơm", "Anh ta hãy mua xe rồi đi"], "a")]
ex5 = [dict(type="mcq", q=q, options=o, answer="abcd".index(a), answerSource="Claude giải theo bài giảng – cần duyệt") for q, o, a in Q5]

# ---------------- Bài 6: Danh từ nữ tánh vĩ ngữ ‘ā’ (23/12/2026) ----------------
# Tài liệu in “Sabbā – hội, đoàn thể” và “Niddhā – giấc ngủ”: sửa thành sabhā, niddā (cần duyệt)
for p, vi in [("vanitā", "đàn bà, thiếu phụ"),
              ("kaññā", "cô gái, thiếu nữ"), ("nāvā", "chiếc tàu"), ("gīvā", "cái cổ"), ("disā", "phương, phương hướng"),
              ("jivhā", "cái lưỡi"), ("jaṅghā", "ống chân"), ("senā", "bộ đội, quân đội"), ("nāsā", "cái mũi"),
              ("guhā", "cái hang, hang động"), ("pabhā", "ánh sáng"), ("dolā", "chiếc kiệu"), ("sākhā", "cành cây"),
              ("ammā", "người mẹ"), ("khudā", "sự đói"), ("sālā", "phòng lớn, giảng đường"), ("tulā", "cái cân"),
              ("vācā", "lời nói"), ("mañjūsā", "cái hộp"), ("pūjā", "sự cúng dường"), ("bhariyā", "người vợ"),
              ("godhā", "con tắc kè"), ("chāyā", "bóng, bóng mát"), ("parisā", "người hầu, tùy tùng"), ("vālukā", "cát"),
              ("kathā", "lời nói, bài giảng"), ("sabhā", "hội, đoàn thể"), ("surā", "rượu"), ("silā", "hòn sỏi"),
              ("laṅkā", "Tích Lan"), ("latā", "dây leo"), ("sakkharā", "hòn sỏi"), ("mālā", "vòng hoa"),
              ("niddā", "giấc ngủ, sự ngủ"), ("vaḷavā", "ngựa cái"), ("vasudhā", "đất, mặt đất"), ("visikhā", "con đường, phố"),
              ("dārikā", "bé gái"), ("devatā", "thiên nữ"), ("paññā", "trí tuệ"), ("soṇḍā", "cái vòi (voi)"),
              ("pipāsā", "sự khát"), ("dāṭhā", "ngà voi")]:
    vocab.append(V(p, vi, "danh từ", 6, gender="nữ", decl="nu_aa"))
E6 = [(["ā"], ["ā", "āyo"]), (["aṃ"], ["ā", "āyo"]), (["āya"], ["āhi", "ābhi"]), (["āya"], ["ānaṃ"]),
      (["āya"], ["āhi", "ābhi"]), (["āya"], ["ānaṃ"]), (["āya", "āyaṃ"], ["āsu"]), (["e"], ["ā", "āyo"])]
declensions["nu_aa"] = dict(title="Danh từ nữ tánh vĩ ngữ “ā”", model="vanitā", modelVi="đàn bà, thiếu phụ", strip=1,
    rows=[dict(case=c, pali=p, en=en, use=u, mean=m, sg=s, pl=pl) for (c, p, en, u, m), (s, pl) in zip(C, E6)],
    note="Số ít: năm cách 3, 4, 5, 6, 7 đều có chung dạng -āya, phải dựa vào câu để phân biệt. Số nhiều: cách 1, 2, 8 giống nhau (-ā, -āyo).",
    semester="hk3")
lessons.append(dict(id=6, title="Biến cách danh từ nữ tánh vĩ ngữ “ā” & bài tập", kind="declension", decl="nu_aa", tables=[],
    summary=["Mẫu: vanitā (đàn bà, thiếu phụ). Số ít: vanitā, vanitaṃ, vanitāya, vanitāyaṃ, vanite. Số nhiều: vanitā / vanitāyo, vanitāhi / vanitābhi, vanitānaṃ, vanitāsu.",
             "Số ít: cách 3, 4, 5, 6, 7 cùng dạng -āya; riêng cách 7 có thêm -āyaṃ, cách 8 là -e.",
             "Số nhiều: cách 1, 2, 8 cùng dạng -ā, -āyo; cách 3 và 5 là -āhi, -ābhi; cách 4 và 6 là -ānaṃ."]))
Q6 = {
    "A": [
        ("Hình thức Chủ cách số nhiều của nāvā (chiếc tàu) là:", ["nāvaṃ", "nāvāyo", "nāvāya", "nāvāsu"], "b"),
        ("Hình thức Đối cách số ít của mālā (vòng hoa) là:", ["mālā", "mālāya", "mālaṃ", "mālāhi"], "c"),
        ("Hình thức Sử dụng cách số ít của paññā (trí tuệ) là:", ["paññāya", "paññaṃ", "paññāyo", "paññāsu"], "a"),
        ("Hình thức Chỉ định cách số nhiều của bhariyā (người vợ) là:", ["bhariyāhi", "bhariyāsu", "bhariyāyo", "bhariyānaṃ"], "d"),
        ("Hình thức Xuất xứ cách số nhiều của latā (dây leo) là:", ["latānaṃ", "latāhi", "latāsu", "latāyo"], "b"),
        ("Hình thức Sở hữu cách số ít của ammā (người mẹ) là:", ["ammaṃ", "ammāyo", "ammāya", "ammāsu"], "c"),
        ("Hình thức Định sở cách số nhiều của guhā (cái hang) là:", ["guhānaṃ", "guhāhi", "guhāyo", "guhāsu"], "d"),
        ("Hình thức Hô cách số ít của kaññā (cô gái) là:", ["kaññaṃ", "kaññe", "kaññāya", "kaññāyo"], "b"),
        ("Hình thức Chủ cách số ít của pabhā (ánh sáng) là:", ["pabhaṃ", "pabhāya", "pabhā", "pabhāyo"], "c"),
        ("Hình thức Đối cách số nhiều của dārikā (bé gái) là:", ["dārikāhi", "dārikānaṃ", "dārikāyo", "dārikāsu"], "c"),
        ("Hình thức Sử dụng cách số nhiều của gīvā (cái cổ) là:", ["gīvāya", "gīvāhi", "gīvānaṃ", "gīvāsu"], "b"),
        ("Hình thức Sở hữu cách số nhiều của devatā (thiên nữ) là:", ["devatāyo", "devatāhi", "devatānaṃ", "devatāsu"], "c"),
        ("Hình thức Định sở cách số ít của sālā (giảng đường) là:", ["sālāyaṃ", "sālaṃ", "sālāhi", "sālāyo"], "a"),
        ("Hình thức Hô cách số nhiều của bhariyā (người vợ) là:", ["bhariyāya", "bhariyānaṃ", "bhariyāyo", "bhariyāsu"], "c"),
        ("Hình thức Đối cách số ít của jivhā (cái lưỡi) là:", ["jivhāya", "jivhaṃ", "jivhāyo", "jivhāsu"], "b")],
    "B": [
        ("Pūjāya có thể là hình thức của những cách nào ở số ít?", ["Chủ cách và Đối cách", "Sử dụng, Chỉ định, Xuất xứ, Sở hữu và Định sở cách", "Chủ cách và Hô cách", "Đối cách và Sử dụng cách"], "b"),
        ("Sakkharāyo là hình thức:", ["Chủ cách số ít", "Đối cách số ít", "Chủ cách, Đối cách, Hô cách số nhiều", "Sở hữu cách số nhiều"], "c"),
        ("Vācāhi là hình thức của:", ["Sử dụng hoặc Xuất xứ cách số nhiều", "Chủ cách số nhiều", "Đối cách số nhiều", "Định sở cách số nhiều"], "a"),
        ("Chāyānaṃ là hình thức:", ["Sử dụng cách số nhiều", "Sở hữu hoặc Chỉ định cách số nhiều", "Đối cách số ít", "Chủ cách số nhiều"], "b"),
        ("Vasudhāya có thể mang ý nghĩa ngữ pháp nào?", ["Chủ cách số ít", "Đối cách số ít", "Hô cách số ít", "Sử dụng, Chỉ định, Xuất xứ, Sở hữu hoặc Định sở cách số ít"], "d")],
    "C": [
        ("Jaṅghā có nghĩa là gì?", ["Cái cổ", "Ống chân", "Cái mũi", "Cái lưỡi"], "b"),
        ("Soṇḍā có nghĩa là gì?", ["Ngà voi", "Cái vòi voi", "Cái cân", "Cái hộp"], "b"),
        ("Khudā có nghĩa là gì?", ["Sự khát", "Sự ngủ", "Sự đói", "Ánh sáng"], "c"),
        ("Mañjūsā có nghĩa là gì?", ["Chiếc kiệu", "Cái hộp", "Chiếc tàu", "Cái hang"], "b"),
        ("Visikhā có nghĩa là gì?", ["Con đường, phố", "Cành cây", "Dây leo", "Phương hướng"], "a"),
        ("Vaḷavā có nghĩa là gì?", ["Con ngựa đực", "Con ngựa cái", "Con tắc kè", "Thiên nữ"], "b"),
        ("Pipāsā có nghĩa là gì?", ["Sự đói", "Sự ngủ", "Sự khát", "Sự cúng dường"], "c"),
        ("Godhā có nghĩa là gì?", ["Con tắc kè", "Con rắn", "Con voi", "Con ngựa cái"], "a"),
        ("Vālukā có nghĩa là gì?", ["Hòn sỏi", "Cát", "Đất", "Bóng mát"], "b"),
        ("Dāṭhā có nghĩa là gì?", ["Cái mũi", "Cái lưỡi", "Ngà voi", "Ống chân"], "c")]}
ex6 = [dict(type="mcq", q=q, options=o, answer="abcd".index(a), answerSource="tài liệu" if part == "C" else "Claude giải theo bài giảng – cần duyệt")
       for part, qs in Q6.items() for q, o, a in qs]

# ---------------- Bài 7: Bài tập nữ tánh ‘ā’ (video 28/12/2026) ----------------
# Chưa có PDF. Trên lớp Ni Sư nói sẽ gửi lại phần A đã chỉnh, nên chờ tài liệu rồi mới thêm câu hỏi.
lessons.append(dict(id=7, title="Bài tập danh từ nữ tánh vĩ ngữ “ā”", kind="exercise", decl="nu_aa", tables=[],
    summary=["Bài tập có ba phần: điền vào chỗ trống, dịch Pāli sang Việt, dịch Việt sang Pāli. Ni Sư chữa đủ cả ba phần trong video bên dưới.",
             "Điền vào chỗ trống: dịch phần đã có trước, xem câu còn thiếu gì (chủ từ, túc từ hay phương tiện) để biết cần cách nào, rồi so số ít, số nhiều với động từ.",
             "Dịch Việt sang Pāli theo ba bước: ngắt câu thành từng từ, tìm từ Pāli rồi biến cách hoặc chia động từ, sau đó ghép lại thành câu.",
             "Từ nối “ca” (và): đặt sau mỗi danh từ (kaññā ca dārikā ca), hoặc chỉ đặt một lần sau danh từ cuối (kaññā dārikā ca). Hai chủ từ thì động từ ở số nhiều.",
             "Phần câu hỏi để tự làm trong app sẽ được thêm khi có tài liệu của bài này."]))

# Dạng trung tánh và dạng nối âm có trong câu mẫu (chưa học bảng trung tánh) – để chạm vào từ là tra được
N, S, P = "danh từ", "trung tánh, đối cách số ít", "trung tánh, chủ / đối cách số nhiều"
extra = [["bhattaṃ", "bhatta", "cơm", N, S, 4], ["pāpaṃ", "pāpa", "điều ác", N, S, 4], ["yānaṃ", "yāna", "xe, phương tiện", N, S, 5],
         ["padumāni", "paduma", "hoa sen", N, P, 4], ["gītāni", "gīta", "bài hát", N, P, 4], ["dānāni", "dāna", "vật bố thí, sự bố thí", N, P, 3],
         ["cīvarāni", "cīvara", "y (áo của chư Tăng)", N, P, 3], ["kusalakammāni", "kusalakamma", "thiện nghiệp", N, P, 3],
         ["tāni", "ta", "chúng, những cái ấy", "đại từ", "trung tánh, chủ / đối cách số nhiều", 4],
         ["aham", "ahaṃ", "tôi", "đại từ", "ahaṃ đứng trước pi: aham pi (tôi cũng)", 4]]

VIDEOS = [
    dict(no='1', title="Danh từ nam tánh vĩ ngữ 'ū'", youtube='xxea5pO2it8', lessons=[1]),
    dict(no='2', title="Bài tập danh từ nam tánh vĩ ngữ 'ū'", youtube='MzBTzwY-Mpo', lessons=[2]),
    dict(no='3', title='Mệnh lệnh cách', youtube='7-Q-GCGqOiY', lessons=[3]),
    dict(no='4', title='Khả năng cách', youtube='DD8OxmF5xNQ', lessons=[4]),
    dict(no='5', title='Điều kiện cách', youtube='uWL2lXuq2xw', lessons=[5]),
    dict(no='6', title="Danh từ nữ tánh vĩ ngữ 'ā'", youtube='yQ2DMEtn4ao', lessons=[6]),
    dict(no='7', title="Bài tập danh từ nữ tánh vĩ ngữ 'ā'", youtube='iWAyDT_JDxQ', lessons=[7]),
]
out = dict(meta=dict(id="hk3", course="Cổ ngữ Pāli – Học kỳ 3", author="NS. Hiếu Liên",
                     source="Bài 1–7 HK3 (06/12 – 28/12/2026), Khoa PHTX, HVPGVN tại TP.HCM",
                     status="đang cập nhật – các bài tiếp theo sẽ được bổ sung"),
           lessons=lessons, videos=VIDEOS, vocab=vocab, declensions=declensions, conjugation=conjugation, pronounForms=[], extraForms=extra,
           texts=[], sentences=sentences, exercises={"1": ex1, "2": ex2, "3": ex3, "4": ex4, "5": ex5, "6": ex6})
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(vocab), "vocab;", len(ex1) + len(ex2) + len(ex3) + len(ex4) + len(ex5) + len(ex6), "exercises")
