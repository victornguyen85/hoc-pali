# Sinh data/hk2.json – Cổ ngữ Pāli Học kỳ 2 (NS. Hiếu Liên). Chạy: python3 tools/make_hk2.py data/hk2.json
import json, sys

def V(p, vi, pos, lesson, **k): return dict(pali=p, vi=vi, pos=pos, lesson=lesson, **k)
vocab = []
# Bài 1 – thì quá khứ: động từ (dạng hiện tại để app tự chia)
for p, vi in [("gacchati", "đi"), ("carati", "đi, đi bộ"), ("dadāti", "cho"), ("harati", "đem đi"), ("āharati", "đem lại, đem đến"),
              ("kiṇāti", "mua"), ("vikkiṇāti", "bán"), ("nisīdati", "ngồi"), ("āruhati", "leo lên"), ("gaṇhāti", "lấy"),
              ("khādati", "ăn"), ("karoti", "làm"), ("dhāvati", "chạy"), ("sayati", "ngủ"), ("pāleti", "bảo hộ, giữ gìn, hộ trì"),
              ("māreti", "giết"), ("deseti", "thuyết, giảng"), ("coreti", "ăn cắp, trộm"), ("neti", "mang đi"), ("cinteti", "suy nghĩ"),
              ("katheti", "nói"), ("jāleti", "đốt, thắp"), ("āneti", "mang lại, đem lại"), ("pūjeti", "cúng, dâng, kính ngưỡng"),
              ("ṭhapeti", "giữ; đặt, để"), ("pīḷeti", "áp bức, đè nén"), ("pāteti", "làm rơi xuống")]:
    vocab.append(V(p, vi, "động từ", 1))
for p, vi in [("idāni", "bây giờ"), ("tadā", "lúc bấy giờ, rồi thì"), ("yadā", "lúc nào, khi nào"), ("kadā", "khi nào"), ("mā", "chớ, đừng (ngăn cấm)")]:
    vocab.append(V(p, vi, "trạng từ", 1))
# Bài 3 – các loại động từ
for p, vi in [("chindati", "chặt, cắt"), ("rundhati", "ngăn, cản"), ("bhuñjati", "ăn"), ("dibbati", "chơi đùa"), ("rajjati", "quyến luyến, bị quyến rũ"),
              ("bujjhati", "giác ngộ, hiểu"), ("suṇoti", "nghe"), ("suṇāti", "nghe"), ("sakkuṇāti", "có thể"), ("miṇāti", "đong, đo"),
              ("uggaṇhāti", "học"), ("jānāti", "hiểu, biết"), ("jināti", "thắng, chiến thắng"), ("ocināti", "lượm, nhặt, hái"),
              ("tanoti", "trải rộng"), ("oloketi", "nhìn, ngắm"), ("uḍḍeti", "bay"), ("udeti", "mọc (mặt trời, mặt trăng)"),
              ("passati", "thấy"), ("vunoti", "đan, kết"), ("gopeti", "bảo hộ"), ("namassati", "lễ bái, kính lễ"), ("pivati", "uống"),
              ("vadati", "nói"), ("pājeti", "điều khiển (xe)"), ("vandati", "đảnh lễ")]:
    vocab.append(V(p, vi, "động từ", 3))
# Bài 4 – nam tánh ī
for p, vi in [("pakkhī", "con chim"), ("dīghajīvī", "người sống lâu"), ("sukhī", "người an lạc"), ("balī", "người có sức mạnh, có thế lực"),
              ("mahī", "người có vòng hoa"), ("gaṇī", "người có đồ chúng"), ("kuṭṭhī", "người bệnh cùi"), ("chattī", "người cầm lọng"),
              ("sāmī", "người chủ, vị chủ tể"), ("seṭṭhī", "triệu phú"), ("pāpakārī", "kẻ làm ác"), ("bhāgī", "người chia phần"),
              ("sārathī", "người đánh xe"), ("mantī", "bộ trưởng, quan đại thần"), ("hatthī", "con voi"), ("karī", "con voi"),
              ("dāṭhī", "voi lớn có ngà"), ("sikhī", "con công"), ("bhogī", "con rắn"), ("sasī", "mặt trăng")]:
    vocab.append(V(p, vi, "danh từ", 4, gender="nam", decl="nam_ii"))
# Bài 6–7 – cú pháp
for p, vi, pos in [("saddhiṃ", "cùng với (đi với sử dụng cách)", "giới từ"), ("saha", "với, cùng với", "giới từ"), ("mātula", "người cậu, chú", "danh từ"),
                   ("ratha", "cỗ xe", "danh từ"), ("tāpasa", "vị ẩn sĩ", "danh từ"), ("samaṇa", "vị sa-môn", "danh từ"), ("amacca", "quan đại thần", "danh từ"),
                   ("tathāgata", "Như Lai", "danh từ"), ("paṇḍita", "bậc trí", "danh từ"), ("odana", "cơm", "danh từ"), ("sāyaṇha", "buổi chiều", "danh từ")]:
    vocab.append(V(p, vi, pos, 6, **({"gender": "nam", "stem": "a"} if pos == "danh từ" else {})))
# Bài 9 – đại từ nhân xưng
for p, vi, pos in [("ahaṃ", "tôi", "đại từ"), ("mayaṃ", "chúng tôi", "đại từ"), ("tvaṃ", "bạn", "đại từ"), ("tumhe", "các bạn", "đại từ"),
                   ("so", "anh ấy, người ấy", "đại từ"), ("sā", "cô ấy", "đại từ"), ("te", "họ (nam)", "đại từ"),
                   ("na", "không", "bất biến từ"), ("atthi", "có", "động từ"), ("natthi", "không có", "động từ"), ("kodha", "sự nóng giận", "danh từ"), ("geha", "nhà", "danh từ")]:
    vocab.append(V(p, vi, pos, 9))
# Bài 11 – nam tánh u
for p, vi in [("bhikkhu", "vị tỳ-kheo"), ("garu", "thầy giáo"), ("bandhu", "người bà con, thân quyến"), ("sattu", "kẻ thù"), ("susu", "trẻ con"),
              ("bāhu", "cánh tay"), ("pasu", "thú vật"), ("ākhu", "con chuột"), ("setu", "cây cầu"), ("ketu", "cây cờ"), ("pharasu", "cái búa"),
              ("kaṭacchu", "cái muỗng"), ("veḷu", "tre, trúc"), ("sindhu", "biển, đại dương"), ("taru", "cây"), ("ucchu", "cây mía")]:
    vocab.append(V(p, vi, "danh từ", 11, gender="nam", decl="nam_u"))
# Bài 12 – dị biệt ngữ
for p, vi in [("bhātu", "anh trai"), ("pitu", "cha")]:
    vocab.append(V(p, vi, "danh từ", 12, gender="nam", decl="nam_u_bhatu"))
for p, vi in [("nattu", "cháu trai"), ("satthu", "bậc đạo sư, giáo sư, vị cố vấn"), ("bhattu", "người chồng"), ("dātu", "người cho, thí chủ"),
              ("vinetu", "người dạy, người hướng dẫn"), ("netu", "nhà lãnh đạo"), ("jetu", "người chiến thắng"), ("gantu", "người đi"),
              ("vattu", "người nói"), ("viññātu", "người hiểu biết, thức giả"), ("kattu", "người làm, người tạo ra"), ("sotu", "người nghe, thính giả")]:
    vocab.append(V(p, vi, "danh từ", 12, gender="nam", decl="nam_u_nattu"))
for p, vi in [("pi", "cũng"), ("api", "cũng, với"), ("athavā", "hoặc, hay")]:
    vocab.append(V(p, vi, "liên từ", 12))
# Bài 14 – vantu, mantu
for p, vi in [("guṇavantu", "người có đức hạnh"), ("dhanavantu", "người giàu, phú gia"), ("himavantu", "núi Hy-mã-lạp (Himalaya); có tuyết"),
              ("bhagavantu", "Đức Thế Tôn"), ("bandhumantu", "người có nhiều bà con"), ("yasavantu", "người có danh tiếng"),
              ("balavantu", "người có sức mạnh, quyền thế"), ("puññavantu", "người có phước"), ("buddhimantu", "người thông minh, tuệ trí"),
              ("kulavantu", "người dòng dõi cao quý"), ("phalavantu", "người có quả"), ("cakkhumantu", "người có mắt"),
              ("satimantu", "người có chánh niệm"), ("bhānumantu", "mặt trời"), ("sīlavantu", "người có giới hạnh"), ("paññavantu", "người có trí tuệ")]:
    vocab.append(V(p, vi, "danh từ", 14, gender="nam", decl="nam_vantu"))

R8 = [("Chủ cách", "Paṭhamā", "Nom", "Chủ từ trong câu", ""), ("Đối cách", "Dutiyā", "Acc", "Túc từ trực tiếp", ""),
      ("Sử dụng cách", "Tatiyā", "Ins", "Phương tiện; sự hợp tác", "bằng, bởi, với"), ("Chỉ định cách", "Catutthī", "Dat", "Túc từ gián tiếp; mục đích", "cho, đến, để"),
      ("Xuất xứ cách", "Pañcamī", "Abl", "Tách rời; nguyên nhân", "từ, ra khỏi, vì"), ("Sở hữu cách", "Chaṭṭhī", "Gen", "Quyền sở hữu", "của"),
      ("Định sở cách", "Sattamī", "Loc", "Thời gian, nơi chốn", "ở, trong, trên, tại"), ("Hô cách", "Ālapana", "Voc", "Gọi, xưng hô, cảm thán", "")]
def decl(title, model, modelVi, strip, sg, pl, note=""):
    rows = [dict(case=c, pali=p, en=e, use=u, mean=m, sg=s.split(","), pl=q.split(",")) for (c, p, e, u, m), s, q in zip(R8, sg, pl)]
    return dict(title=title, model=model, modelVi=modelVi, strip=strip, rows=rows, note=note, semester="hk2")
declensions = {
  "nam_ii": decl("Danh từ nam tánh vĩ ngữ “ī”", "pakkhī", "con chim", 1,
      ["ī", "iṃ,inaṃ", "inā", "ino,issa", "inā,imhā,ismā", "ino,issa", "ini,imhi,ismiṃ", "i,ī"],
      ["ī,ino", "ī,ino", "īhi,ībhi", "īnaṃ", "īhi,ībhi", "īnaṃ", "īsu", "ī,ino"]),
  "nam_u": decl("Danh từ nam tánh vĩ ngữ “u”", "bhikkhu", "vị tỳ-kheo", 1,
      ["u", "uṃ", "unā", "uno,ussa", "unā,umhā,usmā", "uno,ussa", "umhi,usmiṃ", "u"],
      ["ū,avo", "ū,avo", "ūhi,ūbhi", "ūnaṃ", "ūhi,ūbhi", "ūnaṃ", "ūsu", "ū,avo"]),
  "nam_u_bhatu": decl("Danh từ vĩ ngữ “u” – dị biệt ngữ dạng 1 (bhātu)", "bhātu", "anh trai", 1,
      ["ā", "araṃ", "arā", "u,uno,ussa", "arā", "u,uno,ussa", "ari", "ā"],
      ["aro", "are,aro", "arehi,arebhi", "ūnaṃ,ānaṃ,arānaṃ", "arehi,arebhi", "ūnaṃ,ānaṃ,arānaṃ", "aresu,usu", "aro"],
      "Pitu (cha) biến cách giống bhātu."),
  "nam_u_nattu": decl("Danh từ vĩ ngữ “u” – dị biệt ngữ dạng 2 (nattu)", "nattu", "cháu trai", 1,
      ["ā", "āraṃ", "ārā", "u,uno,ussa", "ārā", "u,uno,ussa", "ari", "ā,a"],
      ["āro", "āre,āro", "ārehi,ārebhi", "ānaṃ,ārānaṃ", "ārehi,ārebhi", "ānaṃ,ārānaṃ", "āresu", "āro"],
      "Satthu, bhattu, dātu, netu, jetu, sotu… biến cách giống nattu."),
  "nam_vantu": decl("Danh từ nam tánh vĩ ngữ “vantu, mantu”", "guṇavantu", "người có đức hạnh", 4,
      ["ā", "antaṃ", "atā,antena", "ato,antassa", "antā,antamhā,antasmā", "ato,antassa", "ati,antamhi,antasmiṃ", "aṃ,a,ā"],
      ["anto,antā", "ante", "antehi,antebhi", "ataṃ,antānaṃ", "antehi,antebhi", "ataṃ,antānaṃ", "antesu", "anto,antā"]),
}
conjugation = {"past": {"title": "Thì quá khứ (Atīta-kāla, aorist)",
  "endings": {"sg": ["iṃ", "o", "i, -ī"], "pl": ["imha, -imhā", "ittha", "uṃ, -iṃsu"]},
  "note": "Có thể thêm tiếp đầu ngữ a- trước động từ thì quá khứ (paciṃ / apaciṃ). Động từ cơ bản tận cùng ‘ā’, ‘o’ bỏ nguyên âm cuối (kiṇā → kiṇi, karo → kari). Tận cùng ‘e’: giữ ‘e’, thêm ‘s’ (pāle → pālesi). Tận cùng ‘aya’: bỏ ‘a’ cuối (pālaya → pālayi).",
  "examples": [
    {"base": "paca", "vi": "nấu", "forms": {"sg": ["paciṃ / apaciṃ", "paco / apaco", "paci / pacī / apaci"], "pl": ["pacimha / pacimhā", "pacittha / apacittha", "pacuṃ / paciṃsu / apacuṃ"]}},
    {"base": "kiṇā", "vi": "mua", "forms": {"sg": ["kiṇiṃ", "kiṇo", "kiṇi"], "pl": ["kiṇimha / kiṇimhā", "kiṇittha", "kiṇuṃ / kiṇiṃsu"]}},
    {"base": "karo", "vi": "làm", "forms": {"sg": ["kariṃ", "karo", "kari"], "pl": ["karimha / karimhā", "karittha", "karuṃ / kariṃsu"]}},
    {"base": "pāle / pālaya", "vi": "bảo hộ, giữ gìn", "forms": {"sg": ["pālesiṃ / pālayiṃ", "pālayo", "pālesi / pālayi"], "pl": ["pālayimha / pālayimhā", "pālayittha", "pālesuṃ / pālayuṃ / pālayiṃsu"]}}],
  "list": [["gacchi", "đã đi"], ["cari", "đã đi"], ["dadi", "đã cho"], ["hari", "đã mang đi"], ["āhari", "đã mang lại"], ["kiṇi", "đã mua"], ["vikkiṇi", "đã bán"],
           ["nisīdi", "đã ngồi"], ["āruhi", "đã leo lên"], ["gaṇhi", "đã lấy"], ["khādi", "đã ăn"], ["kari", "đã làm"], ["dhāvi", "đã chạy"], ["sayi", "đã ngủ"],
           ["māresi", "đã giết"], ["desesi", "đã thuyết"], ["coresi", "đã ăn cắp"], ["nesi", "đã mang đi"], ["cintesi", "đã suy nghĩ"], ["kathesi", "đã nói"],
           ["jālesi", "đã đốt"], ["ānesi", "đã mang lại"], ["pūjesi", "đã cúng dâng"], ["ṭhapesi", "đã đặt, giữ"], ["pīḷesi", "đã áp bức"], ["pātesi", "đã làm rơi"],
           ["agamāsi", "đã đi (bất quy tắc)"], ["adāsi", "đã cho (bất quy tắc)"], ["akāsi", "đã làm (bất quy tắc)"], ["avoca", "đã nói (bất quy tắc)"], ["ahosi", "đã là, đã có (bất quy tắc)"]]}}

T = lambda title, head, rows, note="": dict(title=title, head=head, rows=rows, note=note)
tables = {
 3: [T("Bảy loại động từ tướng", ["Loại", "Nhóm căn", "Động từ tướng", "Ví dụ"],
      [["Đệ nhất", "Bhuvādigaṇa", "a", "√pac → paca → pacati (nấu)"], ["Đệ nhị", "Rudhādigaṇa", "ṃ-a", "√chid → chinda → chindati (chặt)"],
       ["Đệ tam", "Divādigaṇa", "ya", "√budh → bujjha → bujjhati (giác ngộ)"], ["Đệ tứ", "Svādigaṇa", "ṇo, ṇā, uṇā", "√su → suṇo → suṇoti (nghe)"],
       ["Đệ ngũ", "Kiyādigaṇa", "ṇā", "√ki → kiṇā → kiṇāti (mua)"], ["Đệ lục", "Tanādigaṇa", "o, yira", "√kar → karo → karoti (làm)"],
       ["Đệ thất", "Curādigaṇa", "e, aya", "√dis → dese/desaya → deseti (giảng)"]],
      "Đệ nhị: d + ṃ = nd (chinda), dh + ṃ = ndh (rundha), j + ṃ = ñj (bhuñja). Đệ tam: v + y = bb (dibba), j + y = jj (rajja), dh + y = jjh (bujjha).")],
 6: [T("Thứ tự từ trong câu và thứ tự dịch", ["", "Chủ từ", "Túc từ", "Động từ"],
      [["Thứ tự câu Pāli", "Puriso (1)", "rukkhaṃ (2)", "chindati (3)"], ["Thứ tự dịch", "Người đàn ông (1)", "cây (3)", "chặt (2)"]],
      "Thứ tự từ trong câu Pāli tự do: Puriso rukkhaṃ chindati = Rukkhaṃ puriso chindati = Chindati puriso rukkhaṃ = Puriso chindati rukkhaṃ.")],
 9: [T("Ngôi thứ nhất – AMHA (tôi / chúng tôi)", ["Cách", "Số ít", "Số nhiều"],
      [["1. Chủ cách", "ahaṃ", "mayaṃ, amhe"], ["2. Đối cách", "maṃ, mamaṃ", "amhe, amhākaṃ, no"], ["3. Sử dụng cách", "mayā, me", "amhehi, amhebhi, no"],
       ["5. Xuất xứ cách", "mayā", "amhehi, amhebhi"], ["4–6. Chỉ định, Sở hữu", "mama, mayhaṃ, mamaṃ, me", "amhaṃ, amhākaṃ, no"], ["7. Định sở cách", "mayi", "amhesu"]],
      "Ngôi 1 và 2 không phân biệt tánh. Đại từ nhân xưng không có Hô cách."),
     T("Ngôi thứ hai – TUMHA (bạn / các bạn)", ["Cách", "Số ít", "Số nhiều"],
      [["1. Chủ cách", "tvaṃ, tuvaṃ", "tumhe"], ["2. Đối cách", "taṃ, tavaṃ, tuvaṃ", "tumhe, tumhākaṃ, vo"], ["3. Sử dụng cách", "tvayā, tayā, te", "tumhehi, tumhebhi, vo"],
       ["5. Xuất xứ cách", "tvayā, tayā", "tumhehi, tumhebhi"], ["4–6. Chỉ định, Sở hữu", "tava, tuyhaṃ, te", "tumhaṃ, tumhākaṃ, vo"], ["7. Định sở cách", "tvayi, tayi", "tumhesu"]],
      "Te, me, vo, no không đứng đầu câu. Vd: Dhammaṃ vo, bhikkhave, desessāmi."),
     T("Ngôi thứ ba – TA (anh ấy, cô ấy, nó / họ)", ["Cách", "Nam ít", "Nam nhiều", "Trung ít", "Trung nhiều", "Nữ ít", "Nữ nhiều"],
      [["1", "so", "te", "taṃ", "te, tāni", "sā", "tā, tāyo"], ["2", "taṃ, naṃ", "te, ne", "taṃ", "te, tāni", "taṃ, naṃ", "tā, tāyo"],
       ["3", "tena", "tehi, tebhi", "như nam", "như nam", "tāya", "tāhi, tābhi"], ["5", "tamhā, tasmā", "tehi, tebhi", "như nam", "như nam", "tāya", "tāhi, tābhi"],
       ["4–6", "tassa", "tesaṃ, tesānaṃ", "như nam", "như nam", "tassā, tāya", "tāsaṃ, tāsānaṃ"], ["7", "tamhi, tasmiṃ", "tesu", "như nam", "như nam", "tāyaṃ, tassaṃ", "tāsu"]],
      "Đại từ ngôi 3 cũng dùng như đại từ chỉ thị.")],
 12: [T("Ba hình thức biến cách vĩ ngữ “u” (số ít)", ["Cách", "Bhikkhu", "Bhātu", "Nattu"],
      [["1–8", "bhikkhu", "bhātā", "nattā"], ["2", "bhikkhuṃ", "bhātaraṃ", "nattāraṃ"], ["3–5", "bhikkhunā", "bhātarā", "nattārā"],
       ["4–6", "bhikkhuno, bhikkhussa", "bhātu, bhātuno, bhātussa", "nattu, nattuno, nattussa"], ["7", "bhikkhumhi, bhikkhusmiṃ", "bhātari", "nattari"]]),
      T("Ba hình thức biến cách vĩ ngữ “u” (số nhiều)", ["Cách", "Bhikkhu", "Bhātu", "Nattu"],
      [["1–8", "bhikkhū, bhikkhavo", "bhātaro", "nattāro"], ["2", "bhikkhū, bhikkhavo", "bhātare, bhātaro", "nattāre, nattāro"],
       ["3–5", "bhikkhūhi, bhikkhūbhi", "bhātarehi, bhātarebhi", "nattārehi, nattārebhi"], ["4–6", "bhikkhūnaṃ", "bhātūnaṃ, bhātānaṃ", "nattānaṃ, nattārānaṃ"],
       ["7", "bhikkhūsu", "bhātaresu, bhātusu", "nattāresu"]])],
}
pronouns = [  # dạng -> (nghĩa, phân tích) cho ô tra từ
 ("ahaṃ", "tôi", "chủ cách số ít"), ("mayaṃ", "chúng tôi", "chủ cách số nhiều"), ("amhe", "chúng tôi", "chủ/đối cách số nhiều"),
 ("maṃ", "tôi", "đối cách số ít"), ("mamaṃ", "tôi", "đối cách / sở hữu cách số ít"), ("amhākaṃ", "chúng tôi", "đối / chỉ định / sở hữu cách số nhiều"),
 ("mayā", "tôi", "sử dụng / xuất xứ cách số ít"), ("me", "tôi", "sử dụng / chỉ định / sở hữu cách số ít"), ("amhehi", "chúng tôi", "sử dụng / xuất xứ cách số nhiều"),
 ("mama", "tôi", "chỉ định / sở hữu cách số ít (của tôi)"), ("mayhaṃ", "tôi", "chỉ định / sở hữu cách số ít"), ("amhaṃ", "chúng tôi", "chỉ định / sở hữu cách số nhiều"),
 ("mayi", "tôi", "định sở cách số ít"), ("amhesu", "chúng tôi", "định sở cách số nhiều"), ("no", "chúng tôi", "đối / sử dụng / sở hữu cách số nhiều"),
 ("tvaṃ", "bạn", "chủ cách số ít"), ("tuvaṃ", "bạn", "chủ / đối cách số ít"), ("tumhe", "các bạn", "chủ / đối cách số nhiều"), ("tavaṃ", "bạn", "đối cách số ít"),
 ("tvayā", "bạn", "sử dụng / xuất xứ cách số ít"), ("tayā", "bạn", "sử dụng / xuất xứ cách số ít"), ("tava", "bạn", "chỉ định / sở hữu cách số ít (của bạn)"),
 ("tuyhaṃ", "bạn", "chỉ định / sở hữu cách số ít"), ("tumhākaṃ", "các bạn", "đối / chỉ định / sở hữu cách số nhiều"), ("tumhaṃ", "các bạn", "chỉ định / sở hữu cách số nhiều"),
 ("tumhehi", "các bạn", "sử dụng / xuất xứ cách số nhiều"), ("tvayi", "bạn", "định sở cách số ít"), ("tumhesu", "các bạn", "định sở cách số nhiều"), ("vo", "các bạn", "đối / sử dụng / sở hữu cách số nhiều"),
 ("so", "anh ấy", "chủ cách số ít, nam tánh"), ("te", "họ / bạn", "chủ / đối cách số nhiều nam tánh (họ); hoặc ngôi 2 số ít (của bạn)"), ("taṃ", "người ấy / bạn", "đối cách số ít"),
 ("naṃ", "người ấy", "đối cách số ít"), ("tena", "anh ấy", "sử dụng cách số ít"), ("tehi", "họ", "sử dụng / xuất xứ cách số nhiều"), ("tasmā", "anh ấy", "xuất xứ cách số ít"),
 ("tassa", "anh ấy", "chỉ định / sở hữu cách số ít (của anh ấy)"), ("tesaṃ", "họ", "chỉ định / sở hữu cách số nhiều (của họ)"), ("tasmiṃ", "anh ấy", "định sở cách số ít"),
 ("tesu", "họ", "định sở cách số nhiều"), ("sā", "cô ấy", "chủ cách số ít, nữ tánh"), ("tā", "họ (nữ)", "chủ / đối cách số nhiều, nữ tánh"), ("tāya", "cô ấy", "sử dụng / xuất xứ / chỉ định cách số ít, nữ"),
 ("tassā", "cô ấy", "chỉ định / sở hữu cách số ít, nữ (của cô ấy)"), ("tāsaṃ", "họ (nữ)", "chỉ định / sở hữu cách số nhiều, nữ"), ("tāsu", "họ (nữ)", "định sở cách số nhiều, nữ")]

sentences = [dict(pali=a, vi=b, lesson=c) for a, b, c in [
 ("Dhāviṃ. – Mā dhāviṃ.", "Chạy. – Không nên chạy.", 1),
 ("Puriso sayati.", "Người đàn ông ngủ.", 6), ("Gacchāmi.", "(Tôi) đi.", 6), ("Puriso rukkhaṃ chindati.", "Người đàn ông chặt cây.", 6),
 ("Mama ācariyo potthakaṃ likhi.", "Thầy giáo của tôi đã viết cuốn sách.", 9),
 ("Amhākaṃ dhītaro satthāraṃ namassituṃ Veḷuvanaṃ gamissanti.", "Những người con gái của chúng tôi sẽ đi đến rừng trúc để đảnh lễ bậc Đạo sư.", 9),
 ("Ahaṃ tava na kujjhāmi, tvaṃ me kujjhasi.", "Tôi không giận bạn, bạn giận tôi.", 9),
 ("Tumhaṃ puttā ca dhītaro ca guṇavantā bhavantu.", "Mong những con trai và con gái của các bạn trở thành những người đạo đức.", 9),
 ("So Buddhaṃ ca samaṇe ca vandati.", "Anh ấy đảnh lễ đức Phật và các vị Sa-môn.", 9), ("Sā Buddhaṃ ca samaṇe ca vandati.", "Cô ấy đảnh lễ đức Phật và các vị Sa-môn.", 9),
 ("Tassa putto muninā dhammaṃ uggaṇhāti.", "Con trai của anh ấy học Pháp từ vị tu sĩ.", 9),
 ("Dhammaṃ vo, bhikkhave, desessāmi.", "Này các Tỳ-kheo, Ta sẽ dạy Pháp cho các ông.", 9),
 ("Bhikkhu gacchati.", "Vị Tỳ-kheo đi.", 11), ("Ahaṃ bhikkhuṃ passāmi.", "Tôi thấy vị Tỳ-kheo.", 11), ("Ahaṃ bhikkhuno dānaṃ demi.", "Tôi cúng dường đến vị Tỳ-kheo.", 11),
 ("Bhikkhuno cīvaraṃ.", "Y của vị Tỳ-kheo.", 11), ("Devā bhikkhumhi pasīdanti.", "Chư Thiên hoan hỷ nơi vị Tỳ-kheo.", 11), ("Ehi bhikkhu!", "Này Tỳ-kheo, hãy đến đây!", 11)]]

def mcq(q, opts, ans, src="tài liệu"): return dict(type="mcq", q=q, options=opts, answer=ans, answerSource=src)
def tr(q, a, d, src="Claude soạn – cần duyệt"): return dict(type="translate", dir=d, q=q, answer=a, answerSource=src)
def fill(q, h, a, src="Claude soạn – cần duyệt"): return dict(type="fill", q=q, hint=h, answer=a, answerSource=src)
KEY = "đáp án ôn tập giữa kỳ HK2"
ex = {}
ex["2"] = [fill(q, h, a, KEY if k else "Claude soạn – cần duyệt") for q, h, a, k in [
 ("So bhikkhu vihāraṃ ___.", "gacchati", "gacchi / agacchi / agami / agamāsi", 1), ("Te manussā Buddhaṃ ___.", "vandati", "vandiṃsu / vanduṃ / avandiṃsu", 1),
 ("Sā itthī odanaṃ ___.", "pacati", "paci / pacī / apaci", 0), ("Ahaṃ dhammaṃ ___.", "suṇāti", "suṇiṃ / asuṇiṃ", 1),
 ("Mayaṃ araññaṃ ___.", "gacchati", "gacchimha / gacchimhā / agacchimha", 0), ("So puriso pāniyaṃ ___.", "pivati", "pivi / apivi", 0),
 ("Dārako rukkhaṃ ___.", "āruhati", "āruhi", 0), ("Bhikkhū piṇḍāya ___.", "gacchanti", "gacchiṃsu / gacchuṃ / agamaṃsu", 1),
 ("Sā kumārī pupphaṃ ___.", "ocināti", "ocini", 0), ("Te upāsakā vihāraṃ ___.", "gacchanti", "gacchiṃsu / gacchuṃ / agacchiṃsu", 1),
 ("Ahaṃ saccaṃ ___.", "vadati", "vadiṃ / avadiṃ / avocaṃ", 1), ("Mayaṃ bhattaṃ ___.", "bhuñjati", "bhuñjimha / bhuñjimhā", 0),
 ("So coraṃ ___.", "passati", "passi / apassi", 0), ("Te rājānaṃ ___.", "passati", "passiṃsu / passuṃ", 0), ("Sā dānaṃ ___.", "deti", "adāsi / dadi", 0),
 ("Bhikkhu dhammaṃ ___.", "deseti", "desesi / adesesi", 1), ("Te manussā saccaṃ ___.", "jānāti", "jāniṃsu / ajāniṃsu / jānuṃ", 1),
 ("Ahaṃ pāpaṃ kammaṃ ___.", "karoti", "kariṃ / akariṃ / akāsiṃ", 1), ("Mayaṃ Buddhaṃ ___.", "vandāma", "vandimha / vandimhā / avandimha", 1),
 ("So isi pabbataṃ ___.", "āruhati", "āruhi", 0)]]
ex["2"] += [tr(q, a, "pv") for q, a in [("Bhagavā Sāvatthiṃ agamāsi.", "Đức Thế Tôn đã đi đến thành Xá-vệ."), ("So bhikkhu dhammaṃ suṇi.", "Vị tỳ-kheo ấy đã nghe Pháp."),
 ("Te manussā Buddhaṃ vandiṃsu.", "Những người ấy đã đảnh lễ đức Phật."), ("Sā itthī dānaṃ adāsi.", "Người phụ nữ ấy đã bố thí."), ("Ahaṃ vihāraṃ agamāsiṃ.", "Tôi đã đi đến tịnh xá."),
 ("Bhikkhū piṇḍāya agamaṃsu.", "Các vị tỳ-kheo đã đi khất thực."), ("So puriso pāniyaṃ pivi.", "Người đàn ông ấy đã uống nước."), ("Dārako rukkhaṃ āruhi.", "Đứa bé đã leo lên cây."),
 ("Te upāsakā dhammaṃ suṇiṃsu.", "Các cận sự nam ấy đã nghe Pháp."), ("Sā kumārī pupphaṃ ocini.", "Cô gái ấy đã hái hoa.")]]
ex["3"] = [fill(q, h, a) for q, h, a in [("passa → ngôi 3 số nhiều (họ)", "hiện tại", "passanti"), ("vuno → ngôi 1 số ít (tôi)", "hiện tại", "vunomi"),
 ("jinā → ngôi 3 số nhiều (họ)", "hiện tại", "jinanti"), ("gope → ngôi 2 số nhiều (các bạn)", "hiện tại", "gopetha"), ("coraya → ngôi 1 số nhiều (chúng tôi)", "hiện tại", "corayāma"),
 ("passa → ngôi 2 số ít (bạn)", "hiện tại", "passasi"), ("jinā → ngôi 1 số ít (tôi)", "hiện tại", "jināmi"), ("gope → ngôi 3 số ít (anh ấy)", "hiện tại", "gopeti")]]
ex["3"] += [tr(q, a, "pv") for q, a in [("Puttā dhammaṃ uggaṇhanti.", "Những người con trai học Pháp."), ("Vāṇijā Buddhassa dhammaṃ suṇanti.", "Các thương nhân nghe Pháp của đức Phật."),
 ("Ahaṃ Buddhaṃ pūjemi.", "Tôi cúng dường (tôn kính) đức Phật."), ("Mayaṃ dhammaṃ jānāma.", "Chúng tôi hiểu biết Pháp."), ("Te Saṅghaṃ pūjenti.", "Họ cúng dường chư Tăng."),
 ("Upāsako Buddhaṃ namassati.", "Người cận sự nam lễ bái đức Phật."), ("Bhikkhū kāye kāyānupassī viharanti.", "Các vị tỳ-kheo sống quán thân trên thân."),
 ("So satova assasati, satova passasati.", "Vị ấy chánh niệm thở vô, chánh niệm thở ra."), ("Puriso vihāraṃ gacchati.", "Người đàn ông đi đến tịnh xá."), ("Yācakā bhattaṃ yācanti.", "Những người ăn xin xin cơm.")]]
ex["5"] = [mcq("……… samaṇānaṃ dadituṃ vihāraṃ kari.", ["Baliṃ", "Balī", "Balissa"], 1, KEY), mcq("Sukhino ………… hontu.", ["Dīghajīvino", "Dīghajīvismā", "Dīghajīsu"], 0, KEY),
 mcq("……… sukhino na bhavanti.", ["Pāpakārīnaṃ", "Pāpakārī", "Pāpakārīsu"], 1, KEY), mcq("Mayaṃ ……… pakkosāpetvā bhojanaṃ dāpesimhā.", ["Kuṭṭhinaṃ", "Kuṭṭhissa", "Kuṭṭhino"], 0, KEY),
 mcq("Sabbe pāṇino sukhino ……… hontu.", ["Dīghajīviṃ", "Dīghajīhi", "Dīghajīvino"], 2, KEY)]
ex["5"] += [tr(q, a, "pv", KEY) for q, a in [("Mantī hatthinaṃ āruhissati.", "Vị bộ trưởng (quan đại thần) sẽ cưỡi con voi."), ("Mayaṃ seṭṭhino gehaṃ gamissāma.", "Chúng tôi sẽ đi đến nhà của vị triệu phú."),
 ("Gaṇino sukhino bhavissanti.", "Những vị có đồ chúng sẽ được an lạc."), ("Pāpakārī yaṭṭhinā bhogiṃ māresi.", "Kẻ làm ác đã giết con rắn bằng cây gậy."),
 ("Amhākaṃ mantino balino abhaviṃsu.", "Những vị bộ trưởng của chúng tôi đã trở nên có thế lực."), ("Mayaṃ gehe odanaṃ bhuñjissāma.", "Chúng tôi sẽ ăn cơm ở trong nhà."),
 ("Pāpakārino sukhino na bhavissanti.", "Những kẻ làm ác sẽ không được an lạc."), ("Seṭṭhī samaṇassa dānaṃ adāsi.", "Vị triệu phú đã cúng bố thí đến vị Sa-môn."),
 ("Pāpakārī pāpaṃ kammaṃ akāsi.", "Kẻ làm ác đã làm nghiệp ác."), ("Sārathī rathaṃ pājesi.", "Người đánh xe đã điều khiển cỗ xe.")]]
ex["7"] = [tr(q, a, "pv", KEY) for q, a in [
 ("Buddho sāvakehi saddhiṃ vihāraṃ gacchati.", "Chủ từ: Buddho · Túc từ: vihāraṃ · Động từ: gacchati. Đức Phật đi đến tịnh xá cùng với các đệ tử."),
 ("Mātulo puttehi saddhiṃ rathena gāmaṃ āgacchati.", "Chủ từ: Mātulo · Túc từ: gāmaṃ · Động từ: āgacchati. Người cậu đi đến làng bằng cỗ xe cùng với các con."),
 ("Kumārā hatthehi patte āharanti.", "Chủ từ: Kumārā · Túc từ: patte · Động từ: āharanti. Các cậu bé mang những cái bát đến bằng tay."),
 ("Bhūpālā paṇḍitehi saha samaṇe passanti.", "Chủ từ: Bhūpālā · Túc từ: samaṇe · Động từ: passanti. Các vị vua cùng với các bậc trí gặp các vị Sa-môn."),
 ("Paṇḍito bhūpālena saha Tathāgataṃ vandati.", "Chủ từ: Paṇḍito · Túc từ: Tathāgataṃ · Động từ: vandati. Bậc trí cùng với nhà vua đảnh lễ Đức Như Lai."),
 ("Kumārā mātulena saha rathena vihāraṃ gacchanti.", "Chủ từ: Kumārā · Túc từ: vihāraṃ · Động từ: gacchanti. Các cậu bé cùng với người cậu đi đến tịnh xá bằng cỗ xe."),
 ("Mātulassa mitto Tathāgatassa sāvake vandati.", "Chủ từ: mitto · Túc từ: sāvake · Động từ: vandati. Người bạn của người cậu đảnh lễ các đệ tử của Đức Như Lai."),
 ("Tāpaso Tathāgatassa sāvakānaṃ odanaṃ dadāti.", "Chủ từ: Tāpaso · Túc từ: odanaṃ · Động từ: dadāti. Vị ẩn sĩ dâng cơm đến các đệ tử của Đức Như Lai."),
 ("Brāhmaṇo Buddhassa sāvakānaṃ patte dadissati.", "Chủ từ: Brāhmaṇo · Túc từ: patte · Động từ: dadissati. Vị Bà-la-môn sẽ dâng những cái bát đến các đệ tử của Đức Phật."),
 ("Mayaṃ Dhammaṃ uggaṇhituṃ Buddhaṃ upasaṅkamissāma.", "Chủ từ: Mayaṃ · Túc từ: Buddhaṃ · Động từ: upasaṅkamissāma. Chúng tôi sẽ đến gần Đức Phật để học Pháp."),
 ("Bhikkhu dhammaṃ deseti manusse.", "Vị Tỳ-kheo thuyết giảng Giáo pháp cho loài người."), ("Puriso odanaṃ bhuñjati gehasmiṃ.", "Người đàn ông ăn cơm ở trong nhà."),
 ("Isi araññe vasati rattiyaṃ.", "Vị ẩn sĩ sống trong rừng vào ban đêm."), ("Sārathī rathaṃ pājesi maggena.", "Người đánh xe đã điều khiển cỗ xe trên con đường."),
 ("Seṭṭhī dānaṃ adāsi samaṇassa.", "Vị triệu phú đã cúng bố thí đến vị Sa-môn."), ("Kumāro vihāraṃ agamāsi sāyaṇhe.", "Cậu bé đã đi đến tịnh xá vào buổi chiều."),
 ("Dīghajīvī sukhaṃ labhissati loke.", "Người sống lâu sẽ nhận được sự an lạc ở thế gian."), ("Rājā nagaraṃ pavisati amaccehi.", "Nhà vua đi vào kinh thành cùng với các quan đại thần."),
 ("Pāpakārī dukkhaṃ anubhavissati pacchā.", "Kẻ làm ác sẽ gánh chịu sự đau khổ về sau."), ("Gaṇī bhikkhū āmantesi sabbe.", "Vị có đồ chúng đã gọi tất cả các vị Tỳ-kheo.")]]
ex["10"] = [tr(q, a, "pv") for q, a in [("Ahaṃ dhammaṃ suṇāmi vihāre.", "Tôi nghe Pháp tại tịnh xá."), ("Mayaṃ Buddhaṃ vandāma sabbadā.", "Chúng tôi luôn luôn đảnh lễ đức Phật."),
 ("Tvaṃ odanaṃ bhuñjasi gehasmiṃ.", "Bạn ăn cơm ở trong nhà."), ("Tumhe dhammaṃ suṇātha sakkaccaṃ.", "Các bạn nghe Pháp một cách cung kính."),
 ("So bhikkhu vihāraṃ gacchati ajja.", "Hôm nay vị tỳ-kheo ấy đi đến tịnh xá."), ("Te manussā dānaṃ adaṃsu pubbe.", "Trước đây những người ấy đã bố thí."),
 ("Sā itthī pāniyaṃ pivi gharasmiṃ.", "Người phụ nữ ấy đã uống nước ở trong nhà."), ("Ahaṃ saccaṃ avocaṃ sabhāyaṃ.", "Tôi đã nói sự thật trong hội chúng."),
 ("Mayaṃ sukhaṃ labhissāma anāgate.", "Trong tương lai chúng tôi sẽ được an lạc."), ("Tumhe pāpaṃ kammaṃ mā karittha.", "Các bạn chớ làm điều ác.")]]
ex["10"] += [tr(q, a, "vp") for q, a in [("Tôi đi đến khu rừng vào buổi sáng.", "Ahaṃ pāto araññaṃ gacchāmi."), ("Chúng tôi học Pháp trong tu viện.", "Mayaṃ vihāre dhammaṃ uggaṇhāma."),
 ("Bạn nhìn thấy vị sa-môn ở ngoài đường.", "Tvaṃ magge samaṇaṃ passasi."), ("Các bạn mang nước đến cho vị Sư.", "Tumhe bhikkhuno udakaṃ āharatha."),
 ("Vị ấy sống một mình trong khu rừng.", "So araññe ekako vasati."), ("Vị tu sĩ đã giảng giải đạo lý cho các anh.", "Muni tumhākaṃ dhammaṃ desesi."),
 ("Những người con của chúng tôi đã học từ vị ẩn sĩ.", "Amhākaṃ puttā isinā uggaṇhiṃsu."), ("Tôi đã gặp một người bạn tốt hôm qua.", "Ahaṃ hīyo kalyāṇamittaṃ passiṃ."),
 ("Chúng tôi sẽ đi đến thành phố vào ngày mai.", "Mayaṃ suve nagaraṃ gamissāma."), ("Các bạn hãy giữ giới một cách cẩn thận.", "Tumhe sakkaccaṃ sīlaṃ rakkhatha.")]]
U = [("Định sở cách số nhiều của “setu” là:", ["Setū", "Setūsu", "Setūhi", "Setuṃ"], 1), ("Chủ cách số ít của “bāhu” là:", ["Bāhuṃ", "Bāhu", "Bāhū", "Bāhuno"], 1),
 ("Sử dụng cách số nhiều của “sindhu” là:", ["Sindhū", "Sindhūhi", "Sindhūnaṃ", "Sindhuno"], 1), ("Đối cách số nhiều của “veḷu” là:", ["Veḷuṃ", "Veḷunā", "Veḷū", "Veḷuno"], 2),
 ("Sở hữu cách số ít của “bandhu” là:", ["Bandhuṃ", "Bandhuno", "Bandhunā", "Bandhū"], 1), ("Xuất xứ cách số ít của “ākhu” là:", ["Ākhuṃ", "Ākhunā", "Ākhumhā", "B và C đúng"], 3),
 ("Hô cách số nhiều của “pasu” là:", ["Pasū", "Pasuṃ", "Pasūhi", "Pasuno"], 0), ("Chỉ định cách số nhiều của “sattu” là:", ["Sattū", "Sattūhi", "Sattūnaṃ", "Sattuno"], 2),
 ("Định sở cách số ít của “susu” là:", ["Susuṃ", "Sususmiṃ", "Susuno", "Susū"], 1), ("Sử dụng cách số ít của “pharasu” là:", ["Pharasuṃ", "Pharasunā", "Pharasū", "Pharasuno"], 1),
 ("Chủ cách số nhiều của “taru” là:", ["Taru", "Tarū", "Tarūhi", "Taruno"], 1), ("Đối cách số ít của “ucchu” là:", ["Ucchu", "Ucchuṃ", "Ucchū", "Ucchunā"], 1),
 ("Sở hữu cách số nhiều của “ketu” là:", ["Ketū", "Ketūhi", "Ketūnaṃ", "Ketuno"], 2), ("Xuất xứ cách số nhiều của “kaṭacchu” là:", ["Kaṭacchū", "Kaṭacchūhi", "Kaṭacchuno", "Kaṭacchuṃ"], 1),
 ("Hô cách số ít của “bāhu” là:", ["Bāhu", "Bāhuṃ", "Bāhū", "Bāhuno"], 0), ("Chỉ định cách số ít của “veḷu” là:", ["Veḷuṃ", "Veḷuno", "Veḷū", "Veḷunā"], 1),
 ("Định sở cách số nhiều của “sindhu” là:", ["Sindhū", "Sindhūsu", "Sindhūhi", "Sindhuno"], 1), ("Sử dụng cách số nhiều của “bandhu” là:", ["Bandhū", "Bandhūhi", "Bandhūnaṃ", "Bandhuno"], 1),
 ("Chủ cách số ít của “pasu” là:", ["Pasuṃ", "Pasu", "Pasū", "Pasuno"], 1), ("Đối cách số nhiều của “taru” là:", ["Taruṃ", "Tarunā", "Tarū", "Taruno"], 2)]
ex["11"] = [mcq(q, o, a, "Claude chấm theo bảng biến cách – cần duyệt") for q, o, a in U]
D = [("“Satthu” có nghĩa là:", ["Người nghe", "Giáo sư, vị cố vấn", "Người nói", "Người đi"], 1), ("“Bhattu” có nghĩa là:", ["Người chồng", "Người làm", "Người lãnh đạo", "Người hiểu biết"], 0),
 ("“Dātu” có nghĩa là:", ["Người nhận", "Người nói", "Người cho", "Người dạy"], 2), ("“Vinetu” có nghĩa là:", ["Người chiến thắng", "Người nghe", "Người đi", "Người dạy, người hướng dẫn"], 3),
 ("“Netu” có nghĩa là:", ["Người tạo ra", "Nhà lãnh đạo", "Người nói", "Người chồng"], 1), ("“Jetu” có nghĩa là:", ["Người chiến thắng", "Người thất bại", "Người nghe", "Người cho"], 0),
 ("“Gantu” có nghĩa là:", ["Người đứng", "Người đi", "Người nói", "Người học"], 1), ("“Vattu” có nghĩa là:", ["Người nghe", "Người hiểu biết", "Người nói", "Người lãnh đạo"], 2),
 ("“Viññātu” có nghĩa là:", ["Người tạo ra", "Người đi", "Người chồng", "Người hiểu biết, thức giả"], 3), ("“Kattu” có nghĩa là:", ["Người nghe", "Người làm, người tạo ra", "Người nói", "Người chiến thắng"], 1),
 ("“Sotu” có nghĩa là:", ["Người dạy", "Người nghe, thính giả", "Người lãnh đạo", "Người cho"], 1), ("Chủ cách số ít của “pitu” (cha) là:", ["Pitu", "Pitā", "Pitaro", "Pituno"], 1),
 ("Chủ cách số nhiều của “satthu” là:", ["Satthā", "Sattharo", "Satthāro", "Satthuno"], 2), ("Đối cách số ít của “bhattu” là:", ["Bhattā", "Bhattuno", "Bhattāraṃ", "Bhattāro"], 2),
 ("Đối cách số nhiều của “dātu” là:", ["Dātā", "Dātāro", "Dātare", "Dātuno"], 1), ("Sở hữu cách số ít của “vinetu” là:", ["Vinetā", "Vinetuno", "Vinetaraṃ", "Vinetāro"], 1),
 ("Sở hữu cách số nhiều của “netu” là:", ["Netuno", "Netānaṃ", "Netaraṃ", "Netā"], 1), ("Chủ cách số ít của “jetu” là:", ["Jetu", "Jetā", "Jetaraṃ", "Jetāro"], 1),
 ("Chủ cách số nhiều của “gantu” là:", ["Gantā", "Gantaro", "Gantāro", "Gantuno"], 2), ("Hô cách số ít của “vattu” là:", ["Vattā", "Vattaro", "Vatta", "A và C đều đúng"], 3),
 ("Hô cách số nhiều của “viññātu” là:", ["Viññātā", "Viññātāro", "Viññātuno", "Viññātare"], 1), ("Định sở cách số ít của “kattu” là:", ["Kattari", "Kattuno", "Kattā", "Kattāro"], 0),
 ("Chỉ định cách số nhiều của “sotu” là:", ["Sotari", "Sotuno", "Sotānaṃ", "Sotāro"], 2), ("Sử dụng cách số nhiều của “nattu” là:", ["Nattārehi", "A và C đều đúng", "Nattārebhi", "Nattānaṃ"], 1),
 ("Sở hữu cách số nhiều của “gantu” là:", ["Gantāro", "Gantānaṃ", "Gantāresu", "Gantārehi"], 1)]
ex["12"] = [mcq(q, o, a, "Claude chấm theo bảng biến cách – cần duyệt") for q, o, a in D]
ex["13"] = [tr(q, a, "pv") for q, a in [("Bandhavo susūhi saddhiṃ amhākaṃ gehaṃ āgamissanti.", "Những người bà con sẽ cùng với những đứa trẻ đến nhà của chúng tôi."),
 ("Garu mayhaṃ susūnaṃ ucchavo adadi.", "Thầy giáo đã cho những đứa trẻ của tôi những cây mía."), ("Bhikkhavo nattārānaṃ dhammaṃ desessanti.", "Các vị tỳ-kheo sẽ thuyết Pháp cho những người cháu."),
 ("Tvaṃ bandhunā saha sindhuṃ gamissasi.", "Bạn sẽ đi ra biển cùng với người bà con."), ("Bhikkhavo viññātārebhi saddhiṃ gacchanti.", "Các vị tỳ-kheo đi cùng với những bậc thức giả."),
 ("Mayaṃ netārehi saha satthāraṃ pūjessāma.", "Chúng tôi cùng với các nhà lãnh đạo sẽ cúng dường bậc Đạo sư."), ("Satthā amhākaṃ netā bhavissati.", "Bậc Đạo sư sẽ là nhà lãnh đạo của chúng tôi."),
 ("Ahaṃ bhikkhuno dānaṃ demi.", "Tôi cúng dường đến vị tỳ-kheo."), ("Devā bhikkhumhi pasīdanti.", "Chư thiên hoan hỷ nơi vị tỳ-kheo.")]]
ex["13"] += [tr(q, a, "vp") for q, a in [("Tôi sẽ chặt những cây tre bằng cây búa của tôi.", "Ahaṃ mama pharasunā veḷū chindissāmi."),
 ("Những vị giáo sư sẽ nhìn những người thắng trận.", "Satthāro jetāre passissanti."), ("Họ đã mang những cây mía cho những chú voi.", "Te hatthīnaṃ ucchū āhariṃsu."),
 ("Thính chúng sẽ đến các vị Tỳ-kheo.", "Sotāro bhikkhū upasaṅkamissanti."), ("Tôi đã đi đến vị giáo sư cùng với anh trai của tôi.", "Ahaṃ mama bhātarā saddhiṃ satthāraṃ upasaṅkamiṃ."),
 ("Những người làm cầu đã mua tre từ người chủ.", "Setukārakā sāminā veḷū kiṇiṃsu."), ("Tôi đã cho người bà con của tôi cơm.", "Ahaṃ mama bandhuno odanaṃ adāsiṃ."),
 ("Vị thí chủ đã mang cơm với những cái muỗng.", "Dātā kaṭacchūhi odanaṃ āhari."), ("Chúng tôi đi biển cùng với cha và anh trai.", "Mayaṃ pitarā ca bhātarā ca saddhiṃ sindhuṃ gacchāma."),
 ("Những đứa trẻ ăn cơm bằng muỗng.", "Susavo kaṭacchūhi odanaṃ bhuñjanti.")]]
M = [("Sử dụng cách số ít của dhanavantu là:", ["Dhanavantaṃ", "Dhanavantena", "Dhanavanto", "Dhanavā"], 1), ("Chủ cách số nhiều của satimantu là:", ["Satimā", "Satimantaṃ", "Satimante", "Satimanto"], 3),
 ("Sở hữu cách số ít của sīlavantu là:", ["Sīlavā", "Sīlavanto", "Sīlavantassa", "Sīlavantaṃ"], 2), ("Đối cách số nhiều của buddhimantu là:", ["Buddhimā", "Buddhimanto", "Buddhimante", "Buddhimantaṃ"], 2),
 ("Chủ cách số ít của paññavantu là:", ["Paññavantaṃ", "Paññavā", "Paññavanto", "Paññavante"], 1), ("Định sở cách số nhiều của balavantu là:", ["Balavantānaṃ", "Balavantesu", "Balavanto", "Balavante"], 1),
 ("Xuất xứ cách số ít của puññavantu là:", ["Puññavantasmā", "Puññavantaṃ", "Puññavā", "Puññavanto"], 0), ("Chủ cách số nhiều của himavantu là:", ["Himavā", "Himavanto", "Himavantaṃ", "Himavante"], 1),
 ("Chỉ định cách số nhiều của buddhimantu là:", ["Buddhimantassa", "Buddhimantānaṃ", "Buddhimante", "Buddhimanto"], 1), ("Đối cách số ít của bhagavantu là:", ["Bhagavā", "Bhagavantaṃ", "Bhagavanto", "Bhagavantassa"], 1),
 ("Sử dụng cách số nhiều của satimantu là:", ["Satimantānaṃ", "Satimantehi", "Satimanto", "Satimantaṃ"], 1), ("Sở hữu cách số nhiều của bhānumantu là:", ["Bhānumantehi", "Bhānumantānaṃ", "Bhānumanto", "Bhānumantaṃ"], 1),
 ("Định sở cách số ít của phalavantu là:", ["Phalavantasmiṃ", "Phalavante", "Phalavanto", "Phalavantaṃ"], 0), ("Chủ cách số ít của sīlavantu là:", ["Sīlavanto", "Sīlavā", "Sīlavantaṃ", "Sīlavante"], 1),
 ("Chỉ định cách số ít của balavantu là:", ["Balavā", "Balavantaṃ", "Balavantassa", "Balavanto"], 2), ("Xuất xứ cách số nhiều của kulavantu là:", ["Kulavantānaṃ", "Kulavantehi", "Kulavanto", "Kulavantaṃ"], 1),
 ("Chủ cách số nhiều của cakkhumantu là:", ["Cakkhumante", "Cakkhumanto", "Cakkhumā", "Cakkhumantaṃ"], 1), ("Định sở cách số ít của satimantu là:", ["Satimantasmiṃ", "Satimanto", "Satimā", "Satimantaṃ"], 0),
 ("Sử dụng cách số ít của yasavantu là:", ["Yasavantena", "Yasavantaṃ", "Yasavā", "Yasavanto"], 0), ("Sở hữu cách số ít của bandhumantu là:", ["Bandhumā", "Bandhumanto", "Bandhumantassa", "Bandhumantaṃ"], 2),
 ("Chỉ định cách số nhiều của bhagavantu là:", ["Bhagavantena", "Bhagavantassa", "Bhagavataṃ", "Bhagavā"], 2), ("Chủ cách số nhiều của paññavantu là:", ["Paññavantaṃ", "Paññavā", "Paññavanto", "Paññavante"], 2),
 ("Định sở cách số nhiều của buddhimantu là:", ["Buddhimantānaṃ", "Buddhimantesu", "Buddhimanto", "Buddhimantaṃ"], 1), ("Xuất xứ cách số ít của yasavantu là:", ["Yasavantasmā", "Yasavantaṃ", "Yasavanto", "Yasavā"], 0),
 ("Sử dụng cách số nhiều của cakkhumantu là:", ["Cakkhumantehi", "Cakkhumantassa", "Cakkhumanto", "Cakkhumantaṃ"], 0), ("Sở hữu cách số nhiều của phalavantu là:", ["Phalavantesu", "Phalavantānaṃ", "Phalavanto", "Phalavantaṃ"], 1),
 ("Chủ cách số nhiều của balavantu là:", ["Balavantaṃ", "Balavā", "Balavanto", "Balavante"], 2), ("Sử dụng cách số ít của satimantu là:", ["Satimantena", "Satimanto", "Satimā", "Satimantaṃ"], 0),
 ("Định sở cách số nhiều của puññavantu là:", ["Puññavantānaṃ", "Puññavantesu", "Puññavanto", "Puññavantaṃ"], 1), ("Xuất xứ cách số ít của buddhimantu là:", ["Buddhimantasmā", "Buddhimantaṃ", "Buddhimanto", "Buddhimā"], 0)]
ex["14"] = [mcq(q, o, a, "Claude chấm theo bảng biến cách – cần duyệt") for q, o, a in M]
ex["15"] = [fill(q, h, a) for q, h, a in [("___ bhikkhu dhammaṃ deseti.", "sīlavantu", "Sīlavā"), ("Ahaṃ ___ passāmi.", "dhanavantu", "dhanavantaṃ"),
 ("___ manussā vihāraṃ gacchanti.", "puññavantu", "Puññavanto / Puññavantā"), ("So ___ saddhiṃ kathesi.", "buddhimantu", "buddhimatā / buddhimantena"),
 ("Mayaṃ ___ vandāma.", "bhagavantu", "Bhagavantaṃ"), ("___ puriso sabbehi pūjito hoti.", "yasavantu", "Yasavā"), ("Tumhe ___ sahāyake passatha.", "balavantu", "balavante"),
 ("Sā ___ puttaṃ āmantesi.", "bandhumantu", "bandhumato / bandhumantassa"), ("Bhikkhū ___ upasaṅkamiṃsu.", "satimantu", "satimantaṃ / satimante"),
 ("___ nagaraṃ ramaṇīyaṃ hoti.", "himavantu", "Himavati / Himavantamhi / Himavantasmiṃ / Himavato")]]
ex["15"] += [tr(q, a, "pv") for q, a in [("Dhanavā puriso dānaṃ deti.", "Người đàn ông giàu có bố thí."), ("Puññavantā manussā saggaṃ gacchanti.", "Những người có phước đi đến cõi trời."),
 ("Bhagavā dhammaṃ desesi bhikkhūnaṃ.", "Đức Thế Tôn đã thuyết Pháp cho các vị tỳ-kheo."), ("Sīlavā bhikkhu sabbehi garu hoti.", "Vị tỳ-kheo có giới hạnh được mọi người tôn kính."),
 ("Paññavā puriso saccaṃ jānāti.", "Người có trí tuệ biết sự thật."), ("Balavā rājā amaccehi parivuto ahosi.", "Vị vua có quyền lực đã được các quan đại thần vây quanh."),
 ("Satimā bhikkhu appamatto viharati.", "Vị tỳ-kheo có chánh niệm sống không dể duôi."), ("Cakkhumā puriso maggaṃ passati.", "Người có mắt thấy con đường."),
 ("Kulavā itthī dānaṃ adāsi.", "Người phụ nữ thuộc dòng dõi cao quý đã bố thí."), ("Bhānumā loke obhāsaṃ karoti.", "Mặt trời tạo ánh sáng trong thế gian.")]]

lessons = [
 (1, "Chia động từ thì quá khứ", "verb", dict(tense="past"), ["Thì quá khứ (aorist) diễn tả sự việc đã xảy ra. Vĩ ngữ: -iṃ, -imha/-imhā (tôi, chúng tôi); -o, -ittha (bạn, các bạn); -i/-ī, -uṃ/-iṃsu (anh ấy, họ).", "Có thể thêm tiếp đầu ngữ a- (paciṃ / apaciṃ). Động từ cơ bản tận cùng ‘e’ thêm ‘s’ (pālesi); tận cùng ‘aya’ bỏ ‘a’ (pālayi).", "Trạng từ hay dùng: idāni, tadā, yadā, kadā. ‘Mā’ đặt trước động từ để ngăn cấm (mā dhāviṃ – không nên chạy)."]),
 (2, "Bài tập động từ thì quá khứ", "exercise", {}, ["Chia động từ sang thì quá khứ và dịch câu."]),
 (3, "Các loại động từ Pāli", "grammar", {}, ["Mỗi động từ gồm ngữ căn (dhātu), động từ tướng và vĩ ngữ. Có 7 nhóm động từ tướng: a; ṃ-a; ya; ṇo/ṇā/uṇā; ṇā; o/yira; e/aya.", "Nhận diện đúng nhóm động từ giúp chia động từ đúng và hiểu câu chính xác."]),
 (4, "Biến cách danh từ nam tánh vĩ ngữ “ī”", "declension", dict(decl="nam_ii"), ["Mẫu: pakkhī (con chim). Lưu ý các dạng riêng: đối cách -inaṃ, định sở cách -ini, số nhiều -ino."]),
 (5, "Bài tập danh từ nam tánh vĩ ngữ “ī”", "exercise", {}, ["Chọn từ đúng và dịch câu. Đáp án theo tài liệu ôn tập giữa kỳ HK2."]),
 (6, "Cú pháp và cách dịch câu Pāli", "grammar", {}, ["Câu thường có Chủ từ – (Túc từ) – Động từ; chủ từ có thể hiểu ngầm (Gacchāmi – tôi đi).", "Thứ tự từ trong câu Pāli tự do. Khi dịch: chủ từ (1) → động từ (3) → túc từ (2)."]),
 (7, "Bài tập cú pháp", "exercise", {}, ["Tìm chủ từ, túc từ, động từ và dịch câu. Đáp án theo tài liệu ôn tập giữa kỳ HK2."]),
 (8, "Ôn tập giữa học kỳ 2", "review", {}, ["Ôn: 7 nhóm động từ tướng, thì quá khứ, nam tánh “ī”, cú pháp và cách dịch câu."]),
 (9, "Đại từ nhân xưng", "grammar", {}, ["Ngôi 1 (amha) và ngôi 2 (tumha) không phân biệt tánh; ngôi 3 (ta) có 3 tánh. Đại từ nhân xưng có 7 cách (không có hô cách).", "Te, me, vo, no không đứng đầu câu."]),
 (10, "Bài tập đại từ nhân xưng", "exercise", {}, ["Dịch câu có đại từ nhân xưng."]),
 (11, "Biến cách danh từ nam tánh vĩ ngữ “u”", "declension", dict(decl="nam_u"), ["Mẫu: bhikkhu (vị tỳ-kheo). Số nhiều chủ cách: bhikkhū, bhikkhavo."]),
 (12, "Danh từ vĩ ngữ “u” – Dị biệt ngữ", "declension", dict(decl="nam_u_bhatu", decl2="nam_u_nattu"), ["Một số danh từ vĩ ngữ “u” (thường chỉ người) biến cách theo dạng -ar. Dạng 1: bhātu, pitu. Dạng 2: nattu, satthu, bhattu, dātu…", "Giới từ: saha / saddhiṃ (với, cùng với – đi với sử dụng cách); ca (và); pi / api (cũng); vā / athavā (hoặc)."]),
 (13, "Bài tập danh từ nam tánh vĩ ngữ “u”", "exercise", {}, ["Dịch câu hai chiều."]),
 (14, "Biến cách danh từ vĩ ngữ “vantu, mantu”", "declension", dict(decl="nam_vantu"), ["Mẫu: guṇavantu (người có đức hạnh): guṇavā, guṇavantaṃ, guṇavatā… Thường dùng như tính từ: dhanavā puriso – người đàn ông giàu."]),
 (15, "Bài tập danh từ vĩ ngữ “vantu, mantu”", "exercise", {}, ["Điền dạng đúng và dịch câu."]),
 (16, "Ôn tập cuối học kỳ 2", "review", {}, ["Ôn: đại từ nhân xưng, nam tánh “u”, dị biệt ngữ, “vantu, mantu”."])]
lessons = [dict(id=a, title=b, kind=c, summary=e, tables=tables.get(a, []), **d) for a, b, c, d, e in lessons]

# Danh sách phát K.XI-HK2: PLdoXWfSGpnbeEFgNLpnPIz1rMFXQSJWdw
VIDEOS = [
    dict(no="1-2", title="Động từ thì quá khứ", youtube="PmcNItiepWo", lessons=[1, 2]),
    dict(no="3", title="Các loại động từ Pāli", youtube="KcLgfHAfLUQ", lessons=[3]),
    dict(no="4", title="Biến cách danh từ nam tánh vĩ ngữ 'ī'", youtube="c3wtSswbDiQ", lessons=[4]),
    dict(no="5", title="Bài tập danh từ nam tánh vĩ ngữ 'ī'", youtube="AtqlFY_SID4", lessons=[5]),
    dict(no="6", title="Cú pháp và cách dịch nghĩa câu", youtube="SKPnhC5J1uE", lessons=[6]),
    dict(no="7-8", title="Bài tập cú pháp và dịch câu; Ôn tập giữa kỳ", youtube="-eju3wcuUqY", lessons=[7, 8]),
    dict(no="9", title="Đại từ nhân xưng", youtube="yT-FmolNItc", lessons=[9]),
    dict(no="10", title="Bài tập đại từ nhân xưng", youtube="tX8SqyGd4Ho", lessons=[10]),
    dict(no="11", title="Biến cách danh từ nam tánh vĩ ngữ 'u'", youtube="825koF03mS4", lessons=[11]),
    dict(no="12", title="Biến cách danh từ nam tánh vĩ ngữ 'u' – Dị biệt ngữ", youtube="Y-piiIjQXk0", lessons=[12]),
    dict(no="13", title="Bài tập danh từ nam tánh vĩ ngữ 'u' – Dị biệt ngữ", youtube="d2Awf4tMXB4", lessons=[13]),
    dict(no="14", title="Biến cách danh từ nam tánh vĩ ngữ 'vantu, mantu'", youtube="-xzrfY0lMWs", lessons=[14]),
    dict(no="15", title="Bài tập danh từ nam tánh vĩ ngữ 'vantu, mantu'", youtube="yoAChA9iwtY", lessons=[15]),
    dict(no="16", title="Ôn tập cuối kỳ 2", youtube="xmEzg0dWvpc", lessons=[16]),
]
out = dict(meta=dict(id="hk2", course="Cổ ngữ Pāli – Học kỳ 2", author="NS.TS.TN. Hiếu Liên", source="Tài liệu Cổ ngữ Pāli HK2 và Đáp án ôn tập giữa kỳ HK2, Khoa PHTX, HVPGVN tại TP.HCM", status="bản nháp – chờ duyệt"),
           lessons=lessons, videos=VIDEOS, vocab=vocab, declensions=declensions, conjugation=conjugation, pronounForms=pronouns, texts=[], sentences=sentences, exercises=ex)
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(vocab), "vocab;", sum(len(v) for v in ex.values()), "exercises")
