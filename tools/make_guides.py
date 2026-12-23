"""Sinh data/guides.json: lời giảng ngữ pháp dễ hiểu.

  python3 tools/make_guides.py data/guides.json

Soạn lại theo các PDF của NS. Hiếu Liên và lời giảng trong video (xem trường video của từng mục).
Cách ghi trong câu chữ: *từ Pāli* (chạm để nghe), **nhấn mạnh**, [c1], [n3 | si | ht] (ký hiệu rút gọn).
"""
import json
import sys

K11 = "Khóa XI"
K8 = "Khóa 8"
G = []


def T(s):
    """'1:05:39' -> số giây."""
    n = 0
    for p in s.split(":"):
        n = n * 60 + int(p)
    return n


def guide(id, sem, title, short, steps, quiz, video=(), decl=(), conj=(), lessons=()):
    G.append(dict(id=id, sem=sem, title=title, short=short, decl=list(decl), conj=list(conj), lessons=list(lessons),
                  video=[dict(id=v, t=T(t), title=n, khoa=k) for v, t, n, k in video], steps=steps,
                  quiz=[dict(q=q, options=o, answer=a, why=w) for q, o, a, w in quiz]))


def S(h, *p, ex=(), tip="", table=None, post=()):
    d = dict(h=h, p=list(p))
    if post:
        d["post"] = list(post)
    if ex:
        d["ex"] = [list(e) for e in ex]
    if tip:
        d["tip"] = tip
    if table:
        d["table"] = table
    return d


V_A = "ajbxEz69kXU"

# ==================== NỀN TẢNG ====================
guide("tu-loai", "hk1", "Từ loại: xếp các từ Pāli vào nhóm",
      "Chỉ cần hỏi: từ này có đổi hình không, và đổi theo kiểu nào?",
      [S("Ba nhóm chính",
         "Khi gặp một từ Pāli, trước hết hãy xem nó thuộc nhóm nào. Biết nhóm là biết phải tra bảng nào.",
         table=dict(head=["Nhóm", "Gồm có", "Có đổi hình không?"], rows=[
             ["Danh từ", "danh từ, đại từ, tính từ", "Đổi theo **tánh, số, cách**"],
             ["Động từ", "động từ", "Đổi theo **thì, ngôi, số**"],
             ["Bất biến từ", "trạng từ, giới từ, liên từ", "**Không đổi**, học một lần là xong"]])),
       S("Nhóm thứ tư: tiếp đầu ngữ",
         "Tiếp đầu ngữ là phần gắn vào đầu một từ và làm nghĩa thay đổi. Nó không đứng một mình.",
         ex=[("gacchati", "đi", "không có tiếp đầu ngữ"), ("āgacchati", "đến", "thêm *ā-* ở đầu, nghĩa đổi chiều"),
             ("harati", "mang đi", ""), ("āharati", "mang lại", "cũng thêm *ā-*")]),
       S("Áp dụng vào một câu",
         "*Buddho ajja dhammaṃ deseti.* (Hôm nay Đức Phật thuyết Pháp.)",
         "*Buddho* và *dhammaṃ* là danh từ, đã đổi đuôi. *Deseti* là động từ. *Ajja* (hôm nay) là bất biến từ, ở câu nào cũng viết y như vậy.",
         tip="Gặp *ca* (và), *vā* (hoặc), *na* (không), *ajja* (hôm nay): cứ dịch ngay, không cần tra bảng.")],
      [("Từ nào **không** đổi hình trong mọi câu?", ["*nara* (người đàn ông)", "*ajja* (hôm nay)", "*gacchati* (đi)"], 1, "*Ajja* là trạng từ, thuộc nhóm bất biến từ."),
       ("*Harati* là mang đi. Vậy *āharati* là:", ["mang lại", "không mang", "đã mang"], 0, "Tiếp đầu ngữ *ā-* làm hướng của hành động đổi về phía người nói.")],
      video=[("kLx2Jy2sInU", "18:38", "Từ loại tiếng Pāli", K11)], lessons=["hk1:4b"])

guide("nen-tang", "hk1", "Biến cách là gì? Bốn khái niệm phải nắm trước",
      "Tánh, số, vĩ ngữ, cách. Nắm bốn chữ này thì mọi bảng biến cách đều đọc được.",
      [S("Vì sao tiếng Pāli phải biến cách?",
         "Tiếng Việt thêm một từ để chỉ vai trò: **của** Đức Phật, **với** Đức Phật, **cho** Đức Phật. Tiếng Pāli không thêm từ, mà **đổi cái đuôi** của danh từ.",
         ex=[("buddho", "Đức Phật (làm chủ từ)", "đuôi *-o*"), ("buddhena", "với, bởi Đức Phật", "đuôi *-ena*"), ("buddhassa", "của Đức Phật", "đuôi *-assa*")],
         tip="Đuôi từ trong Pāli làm công việc của các chữ “của, với, cho, ở” trong tiếng Việt."),
       S("Vĩ ngữ: nguyên âm cuối của từ",
         "Vĩ ngữ là nguyên âm tận cùng của danh từ gốc. *Nara* tận cùng là *a*, nên gọi là danh từ vĩ ngữ “a”. *Aggi* tận cùng là *i*, nên gọi là danh từ vĩ ngữ “i”.",
         "Danh từ gốc có bảy loại vĩ ngữ: a, ā, i, ī, u, ū, o. Không có danh từ gốc nào tận cùng là *e*."),
       S("Tánh: phải nhớ cùng với từ",
         "Danh từ có ba tánh: nam, nữ, trung. Tánh ở đây là theo **ngữ pháp**, không hẳn theo tự nhiên. Ví dụ *manussa* (con người) chỉ cả nam lẫn nữ, nhưng về ngữ pháp là nam tánh.",
         "Mỗi tánh có bảng đuôi riêng. Vì vậy khi học từ mới, hãy học luôn tánh của nó. App ghi sẵn loại danh từ bên dưới mỗi từ.",
         tip="Từ nữ tánh không bao giờ tận cùng bằng *a* ngắn."),
       S("Số và cách",
         "Mỗi danh từ có hai số: số ít [si] và số nhiều [sn]. Mỗi số có tám cách, từ [c1] đến [c8]. Hai số nhân tám cách là **16 ô** trong bảng.",
         "Cách làm luôn giống nhau: **bỏ nguyên âm cuối của từ gốc, rồi gắn đuôi mới vào**.",
         ex=[("nara → nar- → naro", "người đàn ông, c1 số ít", "bỏ *a*, thêm *-o*"), ("nara → nar- → narānaṃ", "của những người đàn ông", "bỏ *a*, thêm *-ānaṃ*")])],
      [("“Vĩ ngữ” của danh từ *aggi* là gì?", ["a", "i", "gg"], 1, "Vĩ ngữ là nguyên âm cuối cùng của từ gốc."),
       ("Muốn biến cách một danh từ, việc đầu tiên là:", ["Thêm một giới từ", "Bỏ nguyên âm cuối của từ gốc", "Đổi chữ cái đầu"], 1, "Bỏ nguyên âm cuối rồi mới gắn đuôi mới."),
       ("Muốn biết một từ thuộc tánh nào, ta dựa vào:", ["Người hay vật mà từ đó chỉ", "Ngữ pháp: nhớ theo từ hoặc tra từ điển"], 1, "Tánh trong Pāli là tánh ngữ pháp, không phải tánh tự nhiên.")],
      video=[(V_A, "27:35", "Biến cách danh từ nam tánh vĩ ngữ “a”", K11)], lessons=["hk1:5"])

guide("tam-cach", "hk1", "Tám cách: mỗi cách trả lời một câu hỏi",
      "Đừng học tám cái tên. Hãy học tám câu hỏi.",
      [S("Bảng tám câu hỏi",
         "Mỗi cách giữ một nhiệm vụ trong câu. Khi dịch, cứ đặt câu hỏi, câu trả lời sẽ cho biết cách.",
         table=dict(head=["Cách", "Trả lời câu hỏi", "Dịch là"], rows=[
             ["[c1] Chủ cách", "Ai làm? Cái gì?", "(chủ từ)"], ["[c2] Đối cách", "Làm **cái gì**?", "(túc từ trực tiếp)"],
             ["[c3] Sử dụng cách", "Bằng gì? Bởi ai? Với ai?", "bằng, bởi, với"], ["[c4] Chỉ định cách", "Cho ai? Để làm gì?", "cho, đến, để"],
             ["[c5] Xuất xứ cách", "Từ đâu? Vì đâu?", "từ, ra khỏi, vì"], ["[c6] Sở hữu cách", "Của ai?", "của"],
             ["[c7] Định sở cách", "Ở đâu? Lúc nào?", "ở, trong, trên, tại, vào lúc"], ["[c8] Hô cách", "Gọi ai?", "hỡi, này, thưa, bạch"]])),
       S("Cách 1 và cách 2: ai làm, làm cái gì",
         "Chủ từ là người thực hiện hành động. Túc từ trực tiếp là đối tượng chịu tác động của hành động.",
         ex=[("Buddho dhammaṃ deseti.", "Đức Phật thuyết Pháp.", "Ai thuyết? *Buddho* [c1]. Thuyết cái gì? *dhammaṃ* [c2]")]),
       S("Cách 2 và cách 4: rất hay nhầm",
         "Cả hai đều là túc từ. Hãy lấy động từ ra hỏi. Trả lời được “**cái gì**” là túc từ trực tiếp, dùng [c2]. Trả lời được “**cho ai**” là túc từ gián tiếp, dùng [c4].",
         ex=[("Putto mātulassa odanaṃ āharati.", "Đứa con trai đem cơm cho người chú.", "Đem cái gì? *odanaṃ* (cơm) [c2]. Cho ai? *mātulassa* (người chú) [c4]")]),
       S("Cách 3 và cách 5: bằng gì, từ đâu",
         ex=[("Kumāro hatthehi pattaṃ āharati.", "Đứa bé trai cầm cái bình bát bằng tay.", "Bằng gì? *hatthehi* [c3]"),
             ("Buddho sāvakena vihāraṃ gacchati.", "Đức Phật đi đến Tịnh xá với người đệ tử.", "Với ai? *sāvakena* [c3]"),
             ("Upāsakā vihārasmā nikkhamanti.", "Những người thiện nam rời khỏi Tịnh xá.", "Rời khỏi đâu? *vihārasmā* [c5]")]),
       S("Cách 6, 7 và 8: của ai, ở đâu, gọi ai",
         ex=[("Buddhassa sāvako.", "Đệ tử của Đức Phật.", "Của ai? *Buddhassa* [c6]"),
             ("Buddho vihāre vasati.", "Đức Phật trú tại Tịnh xá.", "Ở đâu? *vihāre* [c7]"),
             ("Nara, ehi!", "Này người kia, hãy đến đây!", "Gọi ai? *Nara* [c8]")],
         tip="Trong kinh, Đức Phật gọi *bhikkhave* (này các Tỳ-kheo) rất nhiều lần. Đó chính là cách 8.")],
      [("“Tôi tặng **bạn** quyển sách.” Từ “bạn” dùng cách mấy?", ["Cách 2", "Cách 4", "Cách 6"], 1, "Tặng cho ai? Cho bạn. Đó là túc từ gián tiếp, cách 4. “Quyển sách” mới là cách 2."),
       ("“Chặt cây **bằng con dao**.” Từ “con dao” dùng cách mấy?", ["Cách 3", "Cách 5", "Cách 7"], 0, "Bằng gì? Đó là phương tiện, dùng Sử dụng cách."),
       ("“Con khỉ sống **trên cây**.” Từ “cây” dùng cách mấy?", ["Cách 5", "Cách 6", "Cách 7"], 2, "Ở đâu? Trên cây. Nơi chốn dùng Định sở cách.")],
      video=[(V_A, "1:05:39", "Cách 1 đến cách 4", K11), (V_A, "2:08:39", "Cách 5 đến cách 8", K11)], lessons=["hk1:5", "hk1:6"])

# ==================== DANH TỪ ====================
guide("nam-a", "hk1", "Nam tánh vĩ ngữ “a”: bảng gốc phải thuộc",
      "Thuộc bảng này, các bảng sau chỉ cần so sánh chỗ khác.",
      [S("Vì sao nên học thật kỹ bảng này?",
         "Đây là bảng đầu tiên và cũng là bảng để so sánh. Các loại danh từ sau có nhiều chỗ giống nó, nên thuộc bảng này rồi thì về sau học rất nhẹ."),
       S("Học theo cặp, không học rời 16 ô",
         "Trong bảng có nhiều ô giống nhau. Gom lại thì số đuôi phải nhớ ít hẳn đi:",
         "[c4] và [c6] có chung đuôi *-assa* (số ít) và *-ānaṃ* (số nhiều). Riêng [c4] số ít có thêm *-āya*.",
         "[c3] và [c5] số nhiều giống nhau: *-ehi*, *-ebhi*.",
         "[c1] và [c8] số nhiều giống nhau: *-ā*.",
         tip="Đọc cả từ thành tiếng, đừng đọc đuôi rời: *naro, narā, naraṃ, nare, narena, narehi*… Lặp lại nhiều lần là thuộc."),
       S("Hai dạng dễ nhầm: *nare* và *narā*",
         "*Nare* có thể là [c2 | sn] (những người đàn ông, làm túc từ) hoặc [c7 | si] (ở nơi người đàn ông).",
         "*Narā* có thể là [c1 | sn], [c5 | si] hoặc [c8].",
         "Từ đứng một mình thì không phân biệt được. Phải đặt vào câu: xem động từ và nghĩa cả câu.",
         ex=[("Narā gacchanti.", "Những người đàn ông đi.", "động từ *gacchanti* là số nhiều, vậy *narā* là chủ từ [c1 | sn]")]),
       S("Làm thử với *buddha*",
         "Bỏ *a*, còn *buddh-*. Gắn đuôi vào:",
         ex=[("buddho", "Đức Phật (chủ từ)", "[c1 | si]"), ("buddhaṃ", "Đức Phật (túc từ)", "[c2 | si]"), ("buddhassa", "của, cho Đức Phật", "[c4], [c6 | si]"), ("buddhesu", "ở nơi các vị Phật", "[c7 | sn]")])],
      [("“Của những người nông dân” (*kassaka*) là:", ["kassakassa", "kassakānaṃ", "kassakehi"], 1, "Của: cách 6. Những: số nhiều. Đuôi *-ānaṃ*."),
       ("*Gāme* có thể là những cách nào?", ["c2 số nhiều hoặc c7 số ít", "c1 số nhiều hoặc c8", "c3 hoặc c5"], 0, "Đuôi *-e* của vĩ ngữ “a”: cách 2 số nhiều hoặc cách 7 số ít."),
       ("Đuôi *-ehi* cho biết từ đó là:", ["số ít", "số nhiều"], 1, "*-ehi* luôn là số nhiều, cách 3 hoặc cách 5.")],
      video=[(V_A, "53:49", "Cách ghép đuôi vào từ gốc", K11)], decl=["nam_a"], lessons=["hk1:5", "hk1:6"])

guide("nam-i", "hk1", "Nam tánh vĩ ngữ “i”: so với bảng “a”",
      "Nguyên âm *i* chạy suốt bảng. Nhìn đuôi thấy *i* là nhận ra ngay.",
      [S("Phần giống bảng “a”",
         "[c2] số ít vẫn là *-ṃ*: *naraṃ* → *aggiṃ*. Số nhiều cách 3 và 5 vẫn là *-hi, -bhi*, cách 4 và 6 vẫn là *-naṃ*, cách 7 vẫn là *-su*. Chỉ khác là nguyên âm đứng trước đổi thành *ī*.",
         ex=[("narehi → aggīhi", "bằng, từ những…", "[c3], [c5 | sn]"), ("narānaṃ → aggīnaṃ", "của, cho những…", "[c4], [c6 | sn]"), ("naresu → aggīsu", "ở nơi những…", "[c7 | sn]")]),
       S("Phần mới cần nhớ",
         "[c1] số ít giữ nguyên từ gốc: *aggi*. Không đổi thành *-o* như *naro*.",
         "[c1], [c2] và [c8] số nhiều giống nhau: *aggī* hoặc *aggayo*. Nhớ một ô là được ba ô.",
         "[c3] số ít là *-inā*: *agginā*. [c5] số ít cũng có *-inā*, thêm *-imhā, -ismā*.",
         "[c4] và [c6] số ít là *-ino, -issa*: *aggino, aggissa*.",
         tip="Thấy *-ayo* là số nhiều, cách 1, 2 hoặc 8. Thấy *-ino* là số ít, cách 4 hoặc 6."),
       S("Xem trong câu",
         ex=[("Gahapati pāṇinā maṇiṃ gaṇhāti.", "Người gia chủ cầm viên ngọc bằng tay.", "*pāṇinā*: bằng tay [c3]; *maṇiṃ*: viên ngọc [c2]"),
             ("Kavi atithino āhāraṃ dadāti.", "Nhà thơ cho người khách thức ăn.", "cho ai? *atithino* [c4]"),
             ("Dīpayo girimhi vasanti.", "Những con báo sống trên núi.", "*dīpayo* là số nhiều, nên động từ là *vasanti*; *girimhi* [c7]")])],
      [("“Những vị tu sĩ” làm chủ từ, từ *muni*, là:", ["munino", "munayo", "muninā"], 1, "Cách 1 số nhiều: *munī* hoặc *munayo*."),
       ("“Của nhà vua”, từ *bhūpati*, là:", ["bhūpatino", "bhūpatiṃ", "bhūpatayo"], 0, "Cách 6 số ít: *-ino* hoặc *-issa*.")],
      video=[("gWGUgCby8xI", "47:42", "Nam tánh vĩ ngữ “i”, cách 1 đến 4", K11), ("C_HvWjHzTPM", "0:00", "Nam tánh vĩ ngữ “i”, cách 5 đến 8", K11)],
      decl=["nam_i"], lessons=["hk1:11", "hk1:12"])

guide("nam-ii", "hk2", "Nam tánh vĩ ngữ “ī”: chỉ khác bảng “i” vài ô",
      "Đã thuộc *aggi* thì chỉ học thêm phần khác ở cách 1, 2, 7 và 8.",
      [S("Những ô khác với bảng “i”",
         "Cách 3, 4, 5, 6 và toàn bộ đuôi *-hi, -bhi, -naṃ, -su* đều giống *aggi*. Chỉ cần nhìn bốn cách này:",
         table=dict(head=["Cách", "aggi (i ngắn)", "pakkhī (ī dài)"], rows=[
             ["[c1 | si]", "*aggi*", "*pakkhī*"], ["[c1 | sn]", "*aggī, aggayo*", "*pakkhī, pakkhino*"],
             ["[c2 | si]", "*aggiṃ*", "*pakkhiṃ, pakkhinaṃ*"], ["[c7 | si]", "*aggimhi, aggismiṃ*", "thêm *pakkhini*"], ["[c8 | sn]", "*aggī, aggayo*", "*pakkhī, pakkhino*"]]),
         tip="Từ gốc *i* ngắn thì cách 1 số ít là *i* ngắn. Từ gốc *ī* dài thì cách 1 số ít là *ī* dài."),
       S("Cẩn thận với *-ino*",
         "Ở bảng “i”, *-ino* chỉ là cách 4 hoặc 6 số ít. Ở bảng “ī”, *-ino* còn là số nhiều của cách 1, 2 và 8.",
         "Vậy *hatthino* có thể là “của con voi” hoặc “những con voi”. Nhìn động từ và nghĩa câu để chọn."),
       S("Nghĩa thường gặp của đuôi *-ī*",
         "Nhiều từ loại này có nghĩa là “người có…”, “con vật có…”:",
         ex=[("sukhī", "người an lạc", "từ *sukha*: an lạc"), ("balī", "người có sức mạnh", "từ *bala*: sức mạnh"), ("hatthī", "con voi", "từ *hattha*: tay, chỉ cái vòi")])],
      [("“Những con chim” làm chủ từ, từ *pakkhī*, là:", ["pakkhayo", "pakkhino", "pakkhinā"], 1, "Bảng “ī” dùng *-ino*, không dùng *-ayo*."),
       ("Hai bảng “i” và “ī” giống nhau ở những cách nào?", ["Cách 3, 4, 5, 6", "Cách 1, 2, 8", "Không giống cách nào"], 0, "Vì vậy thuộc *aggi* rồi thì học *pakkhī* rất nhanh.")],
      video=[("c3wtSswbDiQ", "12:33", "Nam tánh vĩ ngữ “ī”", K11)], decl=["nam_ii"], lessons=["hk2:4"])

guide("nam-u", "hk2", "Nam tánh vĩ ngữ “u”: đi song song với “i”",
      "Lấy bảng *aggi*, đổi *i* thành *u*, gần như được cả bảng.",
      [S("Đổi i thành u",
         table=dict(head=["Cách", "aggi", "bhikkhu"], rows=[
             ["[c1 | si]", "*aggi*", "*bhikkhu*"], ["[c1], [c2] số nhiều", "*aggī, aggayo*", "*bhikkhū, bhikkhavo*"], ["[c2 | si]", "*aggiṃ*", "*bhikkhuṃ*"],
             ["[c3 | si]", "*agginā*", "*bhikkhunā*"], ["[c4], [c6] số ít", "*aggino, aggissa*", "*bhikkhuno, bhikkhussa*"], ["[c7 | si]", "*aggimhi, aggismiṃ*", "*bhikkhumhi, bhikkhusmiṃ*"]]),
         tip="Chỗ cần nhớ riêng: *-ayo* đổi thành *-avo*."),
       S("Học theo cặp",
         "Các bảng thường viết [c3] cùng [c5], [c4] cùng [c6], vì hình thức của chúng giống nhau. Hãy học theo cặp như vậy cho nhẹ."),
       S("Một từ *bhikkhu* qua các câu",
         ex=[("Bhikkhu gacchati.", "Vị Tỳ-kheo đi.", "[c1]"), ("Ahaṃ bhikkhuṃ passāmi.", "Tôi thấy vị Tỳ-kheo.", "[c2]"), ("Ahaṃ bhikkhuno dānaṃ demi.", "Tôi cúng dường đến vị Tỳ-kheo.", "[c4]"),
             ("Bhikkhuno cīvaraṃ.", "Y của vị Tỳ-kheo.", "[c6], cùng hình với [c4] nhưng nghĩa là “của”"), ("Devā bhikkhumhi pasīdanti.", "Chư Thiên hoan hỷ nơi vị Tỳ-kheo.", "[c7]")])],
      [("“Những vị thầy” làm chủ từ, từ *garu*, là:", ["garavo", "garayo", "garuno"], 0, "Bảng “u” có *-avo*; *-ayo* là của bảng “i”."),
       ("*Bhikkhuno cīvaraṃ* nghĩa là:", ["Cho vị Tỳ-kheo", "Y của vị Tỳ-kheo", "Vị Tỳ-kheo mang y"], 1, "Có danh từ “y” đứng ngay sau, nên *bhikkhuno* ở đây là “của”.")],
      video=[("825koF03mS4", "0:00", "Nam tánh vĩ ngữ “u”", K11)], decl=["nam_u"], lessons=["hk2:11"])

guide("nam-u-di-biet", "hk2", "Vĩ ngữ “u” đặc biệt: cha, anh, thầy, cháu",
      "Một ít từ tận cùng *u* nhưng không theo *bhikkhu*. Dấu hiệu là có chữ *r*.",
      [S("Nhận ra nhóm này",
         "Nhóm này chủ yếu chỉ **người thân** hoặc **người làm việc gì đó**: *pitu* (cha), *bhātu* (anh trai), *nattu* (cháu trai), *satthu* (bậc Đạo sư), *dātu* (người cho).",
         "Khi làm chủ từ, chúng có đuôi *-ā*, không phải *-u*: *pitā, bhātā, nattā, satthā*. Vì thế trong từ điển có khi thấy *pitu*, có khi thấy *pitā*."),
       S("Hai dạng, khác nhau ở *ar* và *ār*",
         table=dict(head=["Cách", "Dạng 1: bhātu, pitu", "Dạng 2: nattu, satthu, dātu…"], rows=[
             ["[c1 | si]", "*bhātā*", "*nattā*"], ["[c2 | si]", "*bhātaraṃ*", "*nattāraṃ*"], ["[c1 | sn]", "*bhātaro*", "*nattāro*"],
             ["[c3], [c5] số ít", "*bhātarā*", "*nattārā*"], ["[c7 | si]", "*bhātari*", "*nattari*"]]),
         tip="Cha và anh: *a* ngắn (*pitaraṃ, bhātaraṃ*). Cháu, thầy và những người làm việc gì đó: *ā* dài (*nattāraṃ, satthāraṃ*)."),
       S("Chỗ giống *bhikkhu*",
         "[c4] và [c6] số ít vẫn có *-uno, -ussa* như *bhikkhu*, thêm dạng ngắn *-u*: *pitu, pituno, pitussa* (của cha, cho cha).")],
      [("“Tôi thấy cha”. Từ “cha” là:", ["pituṃ", "pitaraṃ", "pitāraṃ"], 1, "Cách 2 số ít, dạng 1, *a* ngắn: *pitaraṃ*."),
       ("*Satthā* là hình thức của:", ["*satthu*, cách 1 số ít", "*satthu*, cách 2 số ít", "một từ vĩ ngữ “a”"], 0, "Nhóm này có cách 1 số ít tận cùng là *-ā*.")],
      video=[("Y-piiIjQXk0", "8:34", "Danh từ vĩ ngữ “u” dị biệt", K11)], decl=["nam_u_bhatu", "nam_u_nattu"], lessons=["hk2:12"])

guide("vantu", "hk2", "Vĩ ngữ “vantu, mantu”: người có…",
      "Gắn vào danh từ để nói “có điều đó” hoặc “người có điều đó”.",
      [S("Nghĩa: chỉ sự sở hữu",
         "Lấy một danh từ, gắn *-vantu* hoặc *-mantu*, ta được “người có…”.",
         ex=[("guṇa + vantu = guṇavantu", "người có đức hạnh", "*guṇa*: đức hạnh"), ("dhana + vantu = dhanavantu", "người giàu", "*dhana*: tài sản"), ("buddhi + mantu = buddhimantu", "người có trí", "*buddhi*: trí")]),
       S("Khi nào *vantu*, khi nào *mantu*?",
         "Nhìn nguyên âm cuối của danh từ đứng trước. Tận cùng *a* thì dùng *-vantu*. Tận cùng *i* hoặc *u* thì dùng *-mantu*.",
         "Đây là quy tắc thường gặp để dễ đoán. Hai vĩ ngữ cùng nghĩa, nên đôi khi được dùng thay cho nhau.",
         tip="*a* đi với *vantu*; *i, u* đi với *mantu*: *bhānu + mantu* = *bhānumantu* (mặt trời, có ánh sáng)."),
       S("Đừng nhầm với bảng *bhikkhu*",
         "Từ này nhìn thấy *u* ở cuối, nhưng thuộc bảng riêng. Khi biến cách, giữ phần gốc đến chữ *v* (hoặc *m*), bỏ *-antu*, rồi gắn đuôi mới:",
         ex=[("guṇavā", "[c1 | si]", ""), ("guṇavantaṃ", "[c2 | si]", ""), ("guṇavato, guṇavantassa", "[c4], [c6 | si]", ""), ("guṇavanto", "[c1 | sn]", "")]),
       S("Dùng như tính từ",
         "Khi đứng trước một danh từ khác, nó bổ nghĩa cho danh từ đó, giống tính từ.",
         ex=[("dhanavā puriso", "người đàn ông giàu", "cả hai cùng [c1 | si]")])],
      [("*Sati* (niệm) thường gắn với:", ["-vantu", "-mantu"], 1, "*Sati* tận cùng là *i*, nên thường dùng *-mantu*: *satimantu*, người có chánh niệm."),
       ("“Người có đức hạnh” làm chủ từ, số ít:", ["guṇavantu", "guṇavā", "guṇavanto"], 1, "Cách 1 số ít là *guṇavā*. *Guṇavanto* là số nhiều.")],
      video=[("-xzrfY0lMWs", "8:36", "Nam tánh vĩ ngữ “vantu, mantu”", K11)], decl=["nam_vantu"], lessons=["hk2:14"])

guide("nam-uu", "hk3", "Nam tánh vĩ ngữ “ū”: chỉ học thêm ba cách",
      "Khác *bhikkhu* ở cách 1, 2 và 8. Còn lại giống.",
      [S("Ba chỗ khác",
         table=dict(head=["Cách", "bhikkhu (u ngắn)", "vidū (ū dài)"], rows=[
             ["[c1], [c8] số ít", "*bhikkhu*", "*vidū*"], ["[c1], [c2], [c8] số nhiều", "*bhikkhū, bhikkhavo*", "*vidū, viduno*"], ["[c2 | si]", "*bhikkhuṃ*", "*viduṃ* (giống nhau)"]]),
         post=["Ở cách 2, chỉ số nhiều là khác. Các cách 3, 4, 5, 6, 7 học theo *bhikkhu*."],
         tip="Bảng “i” và “ī” khác nhau thế nào thì “u” và “ū” cũng khác nhau như thế: từ gốc âm dài thì số nhiều có *-no* (*pakkhino, viduno*)."),
       S("Cẩn thận với *viduno*",
         "*Viduno* có thể là “của, cho người trí” ([c4], [c6 | si]) hoặc “những người trí” ([c1], [c2], [c8 | sn]). Nhìn động từ để biết.",
         ex=[("Viññuno pacchā pabhuno gehe vasissanti.", "Sau này những bậc trí sẽ sống trong nhà của vị chủ tể.", "*vasissanti* là số nhiều, nên *viññuno* là chủ từ số nhiều; *pabhuno* đứng trước *gehe* nên là “của”")]),
       S("Trạng từ thời gian đi kèm",
         "*Ajja* (hôm nay), *suve* (ngày mai), *hīyo* (hôm qua) không đổi hình. Chúng giúp đoán thì của động từ: *suve* đi với tương lai, *hīyo* đi với quá khứ.")],
      [("“Những người trí” làm chủ từ, từ *vidū*, là:", ["vidavo", "viduno", "vidunā"], 1, "Bảng “ū” dùng *-uno*, không dùng *-avo*."),
       ("“u” và “ū” khác nhau ở những cách nào?", ["1, 2, 8", "3, 5, 7", "4, 6"], 0, "Các cách 3 đến 7 học theo *bhikkhu*.")],
      video=[("xxea5pO2it8", "39:08", "Nam tánh vĩ ngữ “ū”", K11)], decl=["nam_uu"], lessons=["hk3:1"])

guide("nu-aa", "hk3", "Nữ tánh vĩ ngữ “ā”: một đuôi dùng cho năm cách",
      "Đây là bảng nữ tánh đầu tiên và cũng là bảng nhẹ nhất ở số ít.",
      [S("Số ít: nhớ *-āya* là được một nửa",
         "Từ [c3] đến [c7] số ít đều là *-āya*. *Vanitāya* có thể là “bằng, cho, từ, của, ở nơi người đàn bà”.",
         "Chỉ còn ba ô khác: [c1] *vanitā*, [c2] *vanitaṃ*, [c8] *vanite*. Riêng [c7] có thêm *vanitāyaṃ*.",
         tip="Thấy *-āyaṃ* thì chắc chắn là cách 7: ở, trong, tại."),
       S("Số nhiều: gom thành bốn nhóm",
         "[c1], [c2], [c8]: *vanitā, vanitāyo*. [c3], [c5]: *vanitāhi, vanitābhi*. [c4], [c6]: *vanitānaṃ*. [c7]: *vanitāsu*."),
       S("So với nam tánh “a” để khỏi lẫn",
         table=dict(head=["Dạng", "Nam tánh nara", "Nữ tánh vanitā"], rows=[
             ["Đuôi *-ā*, chủ từ", "*narā*: **số nhiều**", "*vanitā*: số ít hoặc số nhiều"], ["Đuôi *-e*", "*nare*: c2 số nhiều, c7 số ít", "*vanite*: **c8 số ít**"], ["Đuôi *-āya*", "*narāya*: chỉ c4 số ít", "*vanitāya*: c3 đến c7 số ít"], ["c3, c5 số nhiều", "*narehi*", "*vanitāhi*"]]),
         post=["Vì vậy phải biết từ đó là nam hay nữ trước khi tra bảng."]),
       S("Dựa vào câu để chọn nghĩa của *-āya*",
         "Hãy đặt câu hỏi như bài Tám cách: bằng gì, cho ai, từ đâu, của ai, ở đâu. Câu hỏi nào hợp với động từ và các từ bên cạnh thì chọn cách đó.")],
      [("*Sālāyaṃ* nghĩa là:", ["của giảng đường", "ở trong giảng đường", "từ giảng đường"], 1, "Đuôi *-āyaṃ* chỉ có ở cách 7."),
       ("“Hỡi cô gái!”, từ *kaññā*, là:", ["kaññe", "kaññaṃ", "kaññāya"], 0, "Hô cách số ít của nữ tánh “ā” là *-e*."),
       ("*Bhariyānaṃ* là cách nào?", ["Cách 1 hoặc 2 số nhiều", "Cách 4 hoặc 6 số nhiều", "Cách 7 số nhiều"], 1, "Đuôi *-ānaṃ*: cho, của những người vợ.")],
      video=[("yQ2DMEtn4ao", "0:00", "Danh từ nữ tánh vĩ ngữ “ā”", K11), ("T_ZEH9LIVkI", "8:40", "Nữ tánh vĩ ngữ “ā”", K8)], decl=["nu_aa"], lessons=["hk3:6"])

# ==================== ĐỘNG TỪ ====================
guide("dong-tu", "hk1", "Động từ Pāli được ghép từ những phần nào?",
      "Căn cho biết nghĩa. Vĩ ngữ cho biết ai làm và làm lúc nào.",
      [S("Ba phần chính",
         "**Ngữ căn** (√) là phần mang nghĩa. **Động từ tướng** là phần nối ở giữa. **Vĩ ngữ** là phần cuối.",
         ex=[("√pac + a + ti = pacati", "(anh ấy) nấu", "căn *pac*: nấu"), ("√kar + o + ti = karoti", "(anh ấy) làm", "căn *kar*: làm")],
         tip="Ngữ căn cộng động từ tướng gọi là **động từ cơ bản**: *paca, karo*. Mọi bảng chia đều bắt đầu từ đây."),
       S("Đọc vĩ ngữ là biết ba điều",
         "Nhìn vào vĩ ngữ, ta biết: **thì** (hiện tại, quá khứ, tương lai), **ngôi** (tôi, bạn, anh ấy) và **số** (ít, nhiều).",
         "[n1] là người nói: tôi, chúng tôi. [n2] là người đang nghe: bạn, các bạn. [n3] là người được nói đến: anh ấy, cô ấy, họ.",
         ex=[("pacāmi", "tôi nấu", "[n1 | si | ht]"), ("pacatha", "các bạn nấu", "[n2 | sn | ht]"), ("pacanti", "họ nấu", "[n3 | sn | ht]")]),
       S("Vì sao có câu không thấy chủ từ?",
         "Vĩ ngữ đã cho biết ai làm, nên chủ từ có thể bỏ. *Gacchāmi* một mình đã là “tôi đi”.",
         tip="Từ điển ghi động từ ở dạng [n3 | si | ht], ví dụ *gacchati*. Muốn chia thì bỏ *-ti* để lấy động từ cơ bản *gaccha*.")],
      [("Trong *pacati*, phần nào cho biết “anh ấy, cô ấy”?", ["pac", "a", "ti"], 2, "*-ti* là vĩ ngữ ngôi 3 số ít thì hiện tại."),
       ("Động từ cơ bản của *karoti* là:", ["kar", "karo", "karoti"], 1, "Căn *kar* cộng động từ tướng *o*.")],
      video=[("sOJakf5WEXA", "21:57", "Các thành phần của động từ", K11)], lessons=["hk1:9"])

guide("hien-tai", "hk1", "Thì hiện tại: sáu đuôi mi, ma, si, tha, ti, nti",
      "Sáu đuôi này là nền cho các thì sau.",
      [S("Đọc thuộc như một câu vè",
         "mi, ma – si, tha – ti, nti. Mỗi cặp là một ngôi: số ít trước, số nhiều sau.",
         table=dict(head=["Ngôi", "Số ít", "Số nhiều"], rows=[["[n1] tôi, chúng tôi", "*-mi*", "*-ma*"], ["[n2] bạn, các bạn", "*-si*", "*-tha*"], ["[n3] anh ấy, họ", "*-ti*", "*-nti*"]])),
       S("Chủ từ và động từ phải đi đôi",
         "Chủ từ ngôi nào, số nào thì động từ ngôi đó, số đó. Danh từ như “Đức Phật”, “con khỉ” luôn là ngôi 3.",
         ex=[("Ahaṃ pacāmi.", "Tôi nấu.", ""), ("Puriso pacati.", "Người đàn ông nấu.", "một người: *-ti*"), ("Purisā pacanti.", "Những người đàn ông nấu.", "nhiều người: *-nti*")],
         tip="Chỉ chủ từ quyết định đuôi động từ. *Kavi atithīnaṃ āhāraṃ dadāti*: khách có nhiều người, nhưng nhà thơ chỉ có một, nên động từ vẫn là *-ti*."),
       S("Hai chỗ đổi nguyên âm",
         "Động từ cơ bản tận cùng *a* ngắn: trước *-mi* và *-ma* thì *a* kéo dài thành *ā*. *Paca* → *pacāmi, pacāma*.",
         "Động từ cơ bản tận cùng *ā* dài: trước *-nti* thì *ā* rút ngắn thành *a*. *Kiṇā* → *kiṇanti*.",
         "Tận cùng *e* hoặc *o* thì cứ ghép thẳng: *desemi, desenti*; *karomi, karonti*.")],
      [("“Chúng tôi thấy” (*passati*) là:", ["passama", "passāma", "passanti"], 1, "Ngôi 1 số nhiều *-ma*, và *a* trước *-ma* kéo dài thành *ā*."),
       ("“Họ mua” (*kiṇāti*) là:", ["kiṇānti", "kiṇanti", "kiṇātha"], 1, "Trước *-nti*, *ā* dài rút ngắn thành *a*."),
       ("*Kapayo* (những con khỉ) … Chọn động từ:", ["sayati", "sayanti", "sayāmi"], 1, "Chủ từ số nhiều, ngôi 3, nên dùng *-nti*.")],
      video=[("sOJakf5WEXA", "35:23", "Chia động từ thì hiện tại", K11)], conj=["present"], lessons=["hk1:9"])

guide("tuong-lai", "hk1", "Thì tương lai: thêm “ssa” vào hiện tại",
      "Đã thuộc mi, ma, si, tha, ti, nti thì chỉ cần chèn thêm một chút.",
      [S("Công thức",
         "Lấy đuôi hiện tại, đặt *-ssa-* vào trước:",
         table=dict(head=["Ngôi", "Hiện tại", "Tương lai"], rows=[["[n1]", "*-mi, -ma*", "*-ssāmi, -ssāma*"], ["[n2]", "*-si, -tha*", "*-ssasi, -ssatha*"], ["[n3]", "*-ti, -nti*", "*-ssati, -ssanti*"]]),
         tip="Thấy *-ssa-* trước *mi, si, ti, ma, tha, nti* thì dịch là “sẽ”."),
       S("Khi nào có chữ *i* ở trước?",
         "Động từ cơ bản tận cùng *a, ā, o*: bỏ nguyên âm cuối, rồi thêm *i* trước *-ssa-*.",
         "Tận cùng *e*: giữ nguyên *e*, không thêm *i*.",
         ex=[("dhāva → dhāvissati", "sẽ chạy", "bỏ *a*, thêm *i*"), ("kiṇā → kiṇissati", "sẽ mua", "bỏ *ā*, thêm *i*"), ("karo → karissati", "sẽ làm", "bỏ *o*, thêm *i*"), ("dese → desessati", "sẽ giảng", "giữ *e*")]),
       S("Từ hay gặp cần nhớ riêng",
         "*Gacchati* (đi) có hai dạng: *gacchissati* và *gamissati*. Cả hai đều là “sẽ đi”.",
         ex=[("Sā ācariyassa gehaṃ gacchissati.", "Cô ấy sẽ đến nhà thầy giáo.", "")])],
      [("“Tôi sẽ nấu” là:", ["pacāmi", "pacissāmi", "pacessāmi"], 1, "Bỏ *a* của *paca*, thêm *-issāmi*."),
       ("*Desessanti* nghĩa là:", ["họ đang giảng", "họ sẽ giảng", "bạn sẽ giảng"], 1, "*-ssanti*: ngôi 3 số nhiều, tương lai.")],
      video=[("h9Ut2Rm3AsA", "52:36", "Chia động từ thì tương lai", K11)], conj=["future"], lessons=["hk1:14"])

guide("qua-khu", "hk2", "Thì quá khứ: bỏ nguyên âm cuối, gắn đuôi mới",
      "Đuôi quá khứ khác hẳn hiện tại, nhưng cách ghép thì đơn giản.",
      [S("Sáu đuôi của quá khứ",
         table=dict(head=["Ngôi", "Số ít", "Số nhiều"], rows=[["[n1]", "*-iṃ*", "*-imha, -imhā*"], ["[n2]", "*-o*", "*-ittha*"], ["[n3]", "*-i*", "*-uṃ, -iṃsu*"]]),
         tip="Dạng gặp nhiều nhất là ngôi 3: *-i* (anh ấy đã) và *-iṃsu* (họ đã)."),
       S("Cách ghép",
         "Động từ cơ bản tận cùng *a, ā, o*: bỏ nguyên âm cuối rồi gắn đuôi.",
         ex=[("paca → paciṃ", "tôi đã nấu", ""), ("kiṇā → kiṇi", "anh ấy đã mua", ""), ("karo → kariṃsu", "họ đã làm", "")]),
       S("Có thể có *a-* ở đầu",
         "Thì quá khứ đôi khi thêm *a-* vào trước động từ. Có hay không có *a-* thì **nghĩa vẫn như nhau**.",
         ex=[("paciṃ = apaciṃ", "tôi đã nấu", "")]),
       S("Trường hợp tận cùng *e*",
         "Không bỏ *e*, mà chèn thêm *s*: *pāle* → *pālesi* (đã bảo hộ). Nếu dùng dạng *aya* thì bỏ *a* cuối: *pālaya* → *pālayi*. Hai dạng cùng nghĩa."),
       S("Một điểm riêng với *mā*",
         "*Mā* (chớ, đừng) có thể đi với động từ thì quá khứ để ngăn cấm. Khi đó không dịch là “đã”.",
         ex=[("Mā dhāviṃ.", "Không nên chạy.", "")])],
      [("“Họ đã nấu” là:", ["pacanti", "paciṃsu", "pacissanti"], 1, "*-iṃsu* là ngôi 3 số nhiều, quá khứ."),
       ("*Apaci* và *paci* khác nhau thế nào về nghĩa?", ["*apaci* là “không nấu”", "Không khác", "*apaci* là “sẽ nấu”"], 1, "*a-* ở đây chỉ là phần thêm của thì quá khứ, không có nghĩa phủ định.")],
      video=[("PmcNItiepWo", "55:05", "Động từ thì quá khứ", K11)], conj=["past"], lessons=["hk2:1"])

guide("bay-nhom", "hk2", "Bảy nhóm động từ: để tìm đúng động từ cơ bản",
      "Mỗi nhóm có một cách nối giữa căn và vĩ ngữ.",
      [S("Học bảng này để làm gì?",
         "Muốn chia động từ thì phải có động từ cơ bản. Từ căn đến động từ cơ bản, mỗi nhóm nối một kiểu. Bảng này cho biết kiểu nối của từng nhóm."),
       S("Mỗi nhóm nhớ một từ quen",
         table=dict(head=["Nhóm", "Phần nối", "Từ để nhớ"], rows=[["1", "a", "*pacati* (nấu)"], ["2", "*ṃ-a*", "*chindati* (chặt)"], ["3", "ya", "*bujjhati* (giác ngộ)"], ["4", "*ṇo, ṇā, uṇā*", "*suṇoti* (nghe)"], ["5", "*ṇā*", "*kiṇāti* (mua)"], ["6", "o, yira", "*karoti* (làm)"], ["7", "e, aya", "*deseti* (giảng)"]]),
         tip="Không cần thuộc tên từng nhóm ngay. Thuộc bảy từ mẫu là đủ để làm bài."),
       S("Vì sao có từ nhìn khác hẳn căn?",
         "Khi căn gặp phần nối, các phụ âm có thể biến đổi cho dễ đọc.",
         ex=[("√chid + ṃ-a → chinda", "chặt", "có thêm *n* ở giữa"), ("√budh + ya → bujjha", "giác ngộ", "*dh* và *y* thành *jjh*")]),
       S("Cách đoán nhanh",
         "Bỏ *-ti* rồi nhìn nguyên âm cuối. Tận cùng *e* là nhóm 7. Tận cùng *ā* thường là nhóm 5, đôi khi là nhóm 4. Tận cùng *o* là nhóm 6 hoặc nhóm 4. Tận cùng *a* là nhóm 1, 2 hoặc 3.")],
      [("*Pūjeti* (cúng dường) thuộc nhóm nào?", ["Nhóm 1", "Nhóm 5", "Nhóm 7"], 2, "Động từ cơ bản *pūje* tận cùng là *e*."),
       ("Động từ cơ bản của *kiṇāti* là:", ["kiṇa", "kiṇā", "ki"], 1, "Bỏ *-ti* còn *kiṇā*, giữ *ā* dài.")],
      video=[("KcLgfHAfLUQ", "16:22", "Các loại động từ Pāli", K11)], lessons=["hk2:3"])

guide("menh-lenh", "hk3", "Mệnh lệnh cách: hãy, để, mong, chớ",
      "Không chỉ ra lệnh, mà còn để khuyên, nhắc, mời và cầu mong.",
      [S("Dùng khi nào?",
         "Khi muốn ai đó làm, hoặc đừng làm, một việc. Mạnh hay nhẹ tùy ngữ cảnh: cùng một từ *gaccha* có thể là lời bạn bè bảo nhau “đi đi”, cũng có thể là lời rầy la.",
         ex=[("Gaccha!", "Hãy đi!", ""), ("Suṇātha!", "Hãy lắng nghe!", "nói với nhiều người"), ("Sugato dhammaṃ desetu.", "Mong Đức Thiện Thệ thuyết giảng Chánh pháp.", "lời thỉnh cầu, không phải ra lệnh")]),
       S("So với thì hiện tại",
         table=dict(head=["Ngôi", "Hiện tại", "Mệnh lệnh"], rows=[["[n1]", "*-mi, -ma*", "*-mi, -ma* (giống)"], ["[n2 | si]", "*-si*", "*-a* hoặc *-hi*"], ["[n2 | sn]", "*-tha*", "*-tha* (giống)"], ["[n3]", "*-ti, -nti*", "*-tu, -ntu*"]]),
         tip="Ngôi 3: chỉ cần đổi *i* thành *u*. *Pacati* → *pacatu*, *pacanti* → *pacantu*."),
       S("Trước *-hi* thì *a* kéo dài",
         "*Paca* → *pacāhi*. Cũng có thể nói ngắn là *paca*. Hai dạng đều là “hãy nấu”.",
         "Tận cùng *e*, *o* thì ghép thẳng: *desehi*, *karohi*."),
       S("Ngăn cấm với *mā*",
         "*Mā* + mệnh lệnh cách = đừng, chớ.",
         ex=[("Mā karohi!", "Chớ làm!", ""), ("Mā tvaṃ sunakhaṃ āmasāhi, so taṃ ḍasissati.", "Bạn chớ sờ con chó, nó sẽ cắn bạn.", "")])],
      [("“Mong nhà vua hộ trì” (*rakkhati*). Động từ là:", ["rakkhatu", "rakkhāhi", "rakkhissati"], 0, "Nhà vua là ngôi 3 số ít: *-tu*."),
       ("Nói với một người bạn: “Đừng đi!”", ["Mā gaccha!", "Na gacchati!", "Mā gacchatu!"], 0, "Ngôi 2 số ít: *gaccha* hoặc *gacchāhi*, có *mā* đứng trước.")],
      video=[("7-Q-GCGqOiY", "4:57", "Mệnh lệnh cách", K11)], conj=["imperative"], lessons=["hk3:3"])

guide("kha-nang", "hk3", "Khả năng cách: có thể, nên",
      "Dấu hiệu là *-eyy-*. Thấy *-eyy-* thì nghĩ ngay đến “có thể”.",
      [S("Dùng khi nào?",
         "Ý chính là chủ từ **có khả năng** làm việc đó: tôi có thể nấu, bạn có thể nghe. Ngoài ra còn dùng để khuyên (“nên”), ước mong, hy vọng."),
       S("Nhận ra đuôi",
         "Bỏ nguyên âm cuối của động từ cơ bản, gắn đuôi có *-eyy-*. Ngôi 1 và ngôi 2 có phần cuối giống hiện tại: *mi, ma, si, tha*. Chỉ ngôi 3 là khác.",
         table=dict(head=["Ngôi", "Số ít", "Số nhiều"], rows=[["[n1]", "*-eyyāmi*", "*-eyyāma*"], ["[n2]", "*-eyyāsi*", "*-eyyātha*"], ["[n3]", "*-eyya*", "*-eyyuṃ*"]]),
         ex=[("paca → paceyya", "anh ấy có thể nấu", ""), ("kiṇā → kiṇeyya", "anh ấy có thể mua", ""), ("karo → kareyya", "anh ấy có thể làm", "")],
         tip="Đọc tách hai chữ *y*: *pa-cey-ya*. Một *y* đi với âm trước, một *y* đi với âm sau."),
       S("Hay đi với *sace*, *yadi* (nếu)",
         ex=[("Sace so bhattaṃ paceyya, ahaṃ bhuñjeyyāmi.", "Nếu anh ta có thể nấu cơm, tôi có thể ăn.", ""),
             ("Yadi so katheyya, aham pi katheyyāmi.", "Nếu anh ấy có thể nói, tôi cũng có thể nói.", "")])],
      [("“Bạn có thể nghe” (*suṇāti*) là:", ["suṇāsi", "suṇeyyāsi", "suṇeyya"], 1, "Ngôi 2 số ít: *-eyyāsi*."),
       ("*Bhaveyyuṃ* là ngôi nào?", ["Ngôi 1 số nhiều", "Ngôi 3 số nhiều", "Ngôi 3 số ít"], 1, "*-eyyuṃ*: họ có thể trở thành.")],
      video=[("DD8OxmF5xNQ", "1:05:28", "Khả năng cách", K11)], conj=["optative"], lessons=["hk3:4"])

guide("dieu-kien", "hk3", "Điều kiện cách: nếu có cái này thì có cái kia",
      "Một câu, hai vế: vế điều kiện và vế kết quả.",
      [S("Hiểu ý trước",
         "“Nếu trời mưa thì tôi ở nhà.” Trời mưa là điều kiện, ở nhà là kết quả. Hai vế liên hệ với nhau như nhân với quả."),
       S("Vĩ ngữ",
         table=dict(head=["Ngôi", "Số ít", "Số nhiều"], rows=[["[n1]", "*-issaṃ*", "*-issamhā*"], ["[n2]", "*-isse*", "*-issatha*"], ["[n3]", "*-issā, -issa*", "*-issaṃsu*"]]),
         post=["Bỏ nguyên âm cuối của động từ cơ bản rồi gắn đuôi. Tận cùng *e* thì giữ *e* và không có *i*.", "Giống thì quá khứ, có thể thêm *a-* ở đầu mà nghĩa không đổi: *pacissā* = *apacissā*."]),
       S("Phân biệt với tương lai",
         "Cả hai đều có *-ss-*. Hãy nhìn phần cuối cùng: tương lai kết thúc bằng *-mi, -si, -ti, -ma, -tha, -nti*; điều kiện cách kết thúc bằng *-ssaṃ, -sse, -ssā, -ssaṃsu*…",
         ex=[("pacissati", "sẽ nấu", "tương lai"), ("pacissā", "nếu nấu, thì đã nấu", "điều kiện cách")],
         tip="Riêng ngôi 2 số nhiều *-ssatha* giống nhau ở cả hai, phải nhìn chữ *sace* (nếu) và cả câu."),
       S("Xem câu trọn vẹn",
         ex=[("Sace so agamissā, aham pi tatra agamissaṃ.", "Nếu anh ta đi đến đó, thì tôi cũng muốn đi.", "hai vế đều dùng điều kiện cách"),
             ("Sace te bhattaṃ apacissaṃsu, amhākaṃ sevakā bhuñjissanti.", "Nếu họ nấu cơm, thì những người giúp việc của chúng tôi sẽ ăn.", "vế sau dùng tương lai")]),
       S("Ba cách của động từ, nhớ bằng một chữ",
         "Mệnh lệnh cách: **hãy**. Khả năng cách: **có thể**. Điều kiện cách: **nếu… thì**.")],
      [("Trong câu điều kiện, *sace* thường đứng ở:", ["vế điều kiện", "vế kết quả"], 0, "*Sace* là “nếu”, mở đầu vế điều kiện."),
       ("*Apacissaṃsu* là:", ["tương lai, ngôi 3 số nhiều", "điều kiện cách, ngôi 3 số nhiều", "không nấu"], 1, "Đuôi *-issaṃsu* là điều kiện cách. *a-* ở đầu không phải phủ định.")],
      video=[("uWL2lXuq2xw", "10:56", "Điều kiện cách", K11)], conj=["conditional"], lessons=["hk3:5"])

# ==================== CÂU ====================
guide("cu-phap", "hk2", "Dịch câu Pāli theo ba bước",
      "Tìm động từ, tìm chủ từ, rồi mới đến phần còn lại.",
      [S("Trật tự câu khác tiếng Việt",
         "Tiếng Việt: chủ từ, động từ, túc từ. Pāli thường là: chủ từ, túc từ, **động từ ở cuối câu**.",
         ex=[("Puriso rukkhaṃ chindati.", "Người đàn ông chặt cây.", "từng chữ: người đàn ông – cây – chặt")]),
       S("Vì sao đảo chữ mà nghĩa không đổi?",
         "Vai trò của từ nằm ở cái đuôi, không nằm ở vị trí. *Puriso* có *-o* nên ở đâu cũng là chủ từ. *Rukkhaṃ* có *-aṃ* nên ở đâu cũng là túc từ.",
         ex=[("Rukkhaṃ puriso chindati.", "Vẫn là: Người đàn ông chặt cây.", "")]),
       S("Ba bước dịch",
         "**Bước 1.** Tìm động từ, thường ở cuối câu. Nhìn đuôi để biết ngôi, số và thì.",
         "**Bước 2.** Tìm chủ từ: danh từ ở cách 1, cùng số với động từ. Không thấy thì chủ từ nằm trong đuôi động từ: *Gacchāmi* là “tôi đi”.",
         "**Bước 3.** Với mỗi từ còn lại, đặt câu hỏi: cái gì, bằng gì, cho ai, từ đâu, của ai, ở đâu.",
         tip="Dịch ngược từ Việt sang Pāli: viết chủ từ ở đầu, động từ ở cuối, rồi điền các từ khác vào giữa."),
       S("Trường hợp “là, trở thành”",
         "Với *hoti, bhavati* (là, trở thành), từ đứng sau không phải túc từ, nên dùng [c1], không dùng [c2].",
         ex=[("Tesaṃ pitaro mattaññuno honti.", "Những người cha của họ là những người có tiết độ.", "*mattaññuno* cùng [c1 | sn] với *pitaro*")])],
      [("*Dhammaṃ Buddho deseti.* Ai là chủ từ?", ["dhammaṃ", "Buddho", "deseti"], 1, "*Buddho* có đuôi *-o*, cách 1. Vị trí trong câu không quan trọng."),
       ("Khi dịch, nên tìm từ nào trước?", ["Động từ", "Túc từ", "Từ đầu câu"], 0, "Động từ cho biết ngôi, số, thì, nhờ đó tìm ra chủ từ.")],
      video=[("SKPnhC5J1uE", "1:47", "Cú pháp và cách dịch nghĩa câu", K11)], lessons=["hk2:6"])

guide("dai-tu", "hk2", "Đại từ nhân xưng: tôi, bạn, anh ấy",
      "Cũng có cách như danh từ, nhưng chỉ bảy cách, vì không có hô cách.",
      [S("Bắt đầu từ sáu từ làm chủ từ",
         table=dict(head=["Ngôi", "Số ít", "Số nhiều"], rows=[["[n1]", "*ahaṃ* (tôi)", "*mayaṃ* (chúng tôi)"], ["[n2]", "*tvaṃ* (bạn)", "*tumhe* (các bạn)"], ["[n3]", "*so* (anh ấy), *sā* (cô ấy)", "*te* (họ, nam), *tā* (họ, nữ)"]]),
         post=["Ngôi 1 và ngôi 2 không phân biệt nam nữ. Chỉ ngôi 3 mới phân biệt."]),
       S("Rồi học “của tôi, của bạn, của anh ấy”",
         ex=[("mama", "của tôi, cho tôi", ""), ("tava", "của bạn, cho bạn", ""), ("tassa", "của anh ấy, cho anh ấy", ""), ("amhākaṃ", "của chúng tôi", ""), ("tumhākaṃ", "của các bạn", "")],
         tip="Gốc của “chúng tôi” là *amh-*, của “các bạn” là *tumh-*. Thấy hai gốc này là biết ngay ngôi và số nhiều."),
       S("Dạng ngắn: *me, te, no, vo*",
         "Đây là dạng rút gọn, dùng được cho vài cách: *me* (tôi), *te* (bạn), *no* (chúng tôi), *vo* (các bạn). Chúng **không bao giờ đứng đầu câu**.",
         ex=[("Dhammaṃ vo, bhikkhave, desessāmi.", "Này các Tỳ-kheo, Ta sẽ dạy Pháp cho các ông.", "*vo*: cho các ông")]),
       S("*So* đứng trước danh từ thì nghĩa đổi",
         "Khi đứng một mình, đại từ ngôi 3 là “anh ấy, cô ấy, họ”. Khi đứng ngay trước một danh từ, nó chỉ rõ danh từ đó: “… ấy, … đó”.",
         ex=[("So gacchati.", "Anh ấy đi.", "đứng một mình"), ("So puriso gacchati.", "Người đàn ông ấy đi.", "đứng trước *puriso*")]),
       S("Cẩn thận với *te*",
         "*Te* có thể là “họ” (ngôi 3 số nhiều) hoặc dạng ngắn của “bạn”. Nếu *te* đứng đầu câu và động từ có *-nti* thì là “họ”.",
         ex=[("Te gacchanti.", "Họ đi.", "")])],
      [("*Mama ācariyo* nghĩa là:", ["thầy giáo của tôi", "thầy giáo của bạn", "tôi là thầy giáo"], 0, "*Mama*: của tôi."),
       ("Từ nào không thể đứng đầu câu?", ["mayaṃ", "vo", "amhākaṃ"], 1, "*Me, te* (bạn), *no, vo* là dạng ngắn, không đứng đầu câu.")],
      video=[("yT-FmolNItc", "3:08", "Đại từ nhân xưng", K11)], lessons=["hk2:9"])

ORDER = ["tu-loai", "nen-tang", "tam-cach", "nam-a", "dong-tu", "hien-tai", "nam-i", "tuong-lai", "qua-khu", "bay-nhom", "nam-ii", "cu-phap", "dai-tu", "nam-u", "nam-u-di-biet", "vantu", "nam-uu", "menh-lenh", "kha-nang", "dieu-kien", "nu-aa"]
G.sort(key=lambda g: ORDER.index(g["id"]))
json.dump(dict(source="Soạn lại theo tài liệu PDF và video bài giảng của NS. Hiếu Liên; mẹo nhớ và câu hỏi thử do người soạn app viết, cần duyệt.", guides=G),
          open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(G), "mục;", sum(len(g["steps"]) for g in G), "phần;", sum(len(g["quiz"]) for g in G), "câu hỏi thử")
