import json
V=lambda p,vi,pos,lesson,**k: dict(pali=p,vi=vi,pos=pos,lesson=lesson,**k)
vocab=[]
# Bài 2
for p,vi in [("namo","kính lễ"),("tassa","ấy, đó"),("bhagavato","đức Thế Tôn"),("arahato","Bậc Ứng Cúng, Bậc A-la-hán"),("sammā","chánh, chân chánh"),("sambuddhassa","Biến Tri, Toàn Giác"),
 ("idaṃ","này (phước báu này)"),("no","của chúng con, của chúng tôi"),("ñātīnaṃ","đến quyến thuộc"),("hotu","nguyện, cầu mong (số ít)"),("sukhitā","an vui, hạnh phúc"),("hontu","nguyện, cầu mong (số nhiều)"),("ñātayo","những quyến thuộc"),("buddhasāsanaṃ","giáo Pháp của đức Phật"),("sāsanaṃ","giáo Pháp"),("ciraṃ","lâu dài, trường tồn"),("tiṭṭhatu","ở lại, trụ lại, đứng lại"),("sādhu","lành thay, tốt thay")]:
  vocab.append(V(p,vi,"kinh",2))
# Bài 4 Pháp Cú
for p,vi,pos in [("manopubbaṅgamā","tâm / ý dẫn đầu, ý đi trước","danh từ"),("dhammā","các Pháp","danh từ"),("manoseṭṭhā","tâm / ý làm chủ","danh từ"),("manomayā","tâm tạo","danh từ"),("manasā","với tâm, với ý","danh từ"),("ce","nếu","liên từ"),("paduṭṭhena","với điều xấu, ô nhiễm","danh từ"),("bhāsati","nói","động từ"),("vā","và, hay, hoặc","liên từ"),("karoti","làm","động từ"),("tato","do điều ấy, từ điều đó, do vậy","đại từ"),("naṃ","người ấy","đại từ"),("dukkhaṃ","khổ đau","danh từ"),("anveti","đi theo","động từ"),("cakkaṃ","bánh xe","danh từ"),("va","như, như là","bất biến từ"),("vahato","của con vật đang kéo","danh từ"),("padaṃ","bước chân","danh từ"),("dukkhamanveti","khổ đau đi theo (dukkhaṃ + anveti)","cụm từ"),("sukhamanveti","an lạc đi theo (sukhaṃ + anveti)","cụm từ"),("pasannena","với sự trong sạch, thanh tịnh","danh từ"),("sukhaṃ","an lạc","danh từ"),("chāyā","bóng (hình)","danh từ"),("anapāyinī","không rời, không lìa khỏi","danh từ")]:
  vocab.append(V(p,vi,pos,4))
# Bài 5,6: nam tánh a
for les,lst in [(5,[("manussa","con người"),("pāda","chân"),("kāya","thân"),("buddha","đức Phật"),("saṅgha","Hội chúng (Tăng)"),("ākāsa","bầu trời"),("canda","mặt trăng"),("dhamma","giáo Pháp"),("purisa","đàn ông, con người"),("kassaka","nông dân"),("deva","chư thiên, thiên thần"),("vānara","con khỉ"),("dīpa","ngọn đèn, hòn đảo"),("sīha","sư tử"),("āhāra","vật thực, thức ăn"),("assa","con ngựa"),("goṇa","con bò"),("nara","người đàn ông")]),
 (6,[("hattha","tay, cánh tay"),("rukkha","cây"),("pāsāṇa","hòn đá"),("gāma","làng"),("āloka","ánh sáng"),("loka","thế giới"),("suriya","mặt trời"),("magga","con đường"),("putta","con, con trai"),("sakuṇa","con chim"),("bhūpāla","đức vua"),("vihāra","tịnh xá"),("aja","con dê"),("kumāra","bé trai"),("vāṇija","thương nhân, lái buôn"),("mitta","bạn"),("miga","con nai, thú vật")])]:
  for p,vi in lst: vocab.append(V(p,vi,"danh từ",les,gender="nam",stem="a"))
# Bài 9 (hiện tại)
for p,vi in [("gacchati","đi"),("āgacchati","đến, trở về, trở lại"),("sayati","ngủ"),("passati","thấy"),("harati","mang đi, đem đến"),("āharati","mang lại, đem lại"),("vasati","sống, ở, cư trú"),("hasati","cười"),("nisīdati","ngồi"),("dhāvati","chạy"),("āruhati","leo lên"),("tiṭṭhati","đứng"),("carati","đi bộ, đi dạo"),("bhuñjati","ăn (thức ăn mềm)"),("khādati","ăn (thức ăn cứng)"),("hanati","giết"),("yācati","xin"),("bhāsati","nói, thuyết (Pháp)"),("kīḷati","chơi, đùa giỡn"),("pacati","nấu"),("kiṇāti","mua"),("deseti","giảng, thuyết")]:
  vocab.append(V(p,vi,"động từ",9))
# Bài 11,12 nam tánh i + động từ
for les,lst,verbs in [(11,[("muni","tu sĩ"),("isi","ẩn sĩ"),("kavi","thi sĩ, nhà thơ"),("adhipati","vị lãnh đạo"),("bhūpati","nhà vua"),("gahapati","người gia chủ"),("pati","người chồng"),("atithi","người khách"),("pāṇi","tay, bàn tay, cánh tay"),("bodhi","cây bồ-đề"),("vīhi","lúa gạo"),("aggi","lửa"),("maṇi","ngọc ma-ni, đá quý"),("vyādhi","bệnh tật")],
   [("vandati","lạy, đảnh lễ"),("dadāti","cho"),("gaṇhāti","cầm"),("uggaṇhāti","học"),("pīḷeti","hành hạ")]),
 (12,[("ari","kẻ thù"),("kapi","con khỉ"),("dīpi","con báo"),("ahi","con rắn"),("udadhi","biển, đại dương"),("giri","ngọn núi"),("ravi","mặt trời"),("yaṭṭhi","cây gậy"),("asi","thanh kiếm, thanh gươm"),("nidhi","của cải, châu báu"),("muṭṭhi","nắm tay"),("kucchi","cái bụng"),("rāsi","đống")],
   [("nikkhamati","rời khỏi"),("bhavati","có, trở thành"),("udeti","mọc"),("labhati","được, nhận được"),("ḍasati","cắn"),("paharati","đánh đập")])]:
  for p,vi in lst: vocab.append(V(p,vi,"danh từ",les,gender="nam",stem="i"))
  for p,vi in verbs: vocab.append(V(p,vi,"động từ",les))
# Bài 4 (từ loại) ví dụ
for p,vi,pos in [("sunakha","con chó","danh từ"),("geha","cái nhà","danh từ"),("potthaka","quyển sách","danh từ"),("citta","tâm","danh từ"),("paññā","trí tuệ","danh từ"),("ajja","hôm nay","trạng từ"),("suve","ngày mai","trạng từ"),("hīyo","hôm qua","trạng từ"),("sīghaṃ","nhanh","trạng từ"),("anto","trong","giới từ"),("bahi","ngoài","giới từ"),("upari","trên","giới từ"),("adho","dưới","giới từ"),("ca","và","liên từ"),("mahanta","lớn","tính từ"),("khuddaka","nhỏ","tính từ"),("nīla","xanh","tính từ"),("ratta","đỏ","tính từ"),("kāḷa","đen","tính từ"),("seta","trắng","tính từ")]:
  vocab.append(V(p,vi,pos,"4b"))

declensions={
 "nam_a":{"title":"Danh từ nam tánh vĩ ngữ “a”","model":"nara","modelVi":"người đàn ông","strip":1,
   "endings":[["o"],["ā"]],"rows":[
   {"case":"Chủ cách","pali":"Paṭhamā","en":"Nom","use":"Chủ từ trong câu","mean":"","sg":["o"],"pl":["ā"]},
   {"case":"Đối cách","pali":"Dutiyā","en":"Acc","use":"Túc từ trực tiếp","mean":"","sg":["aṃ"],"pl":["e"]},
   {"case":"Sử dụng cách","pali":"Tatiyā","en":"Ins","use":"Phương tiện, công cụ; sự hợp tác","mean":"bằng, bởi, với","sg":["ena"],"pl":["ehi","ebhi"]},
   {"case":"Chỉ định cách","pali":"Catutthī","en":"Dat","use":"Túc từ gián tiếp; mục đích","mean":"cho, đến, để","sg":["āya","assa"],"pl":["ānaṃ"]},
   {"case":"Xuất xứ cách","pali":"Pañcamī","en":"Abl","use":"Tách rời, xuất phát; nguyên nhân","mean":"từ, ra khỏi, vì","sg":["ā","amhā","asmā"],"pl":["ehi","ebhi"]},
   {"case":"Sở hữu cách","pali":"Chaṭṭhī","en":"Gen","use":"Quyền sở hữu","mean":"của","sg":["assa"],"pl":["ānaṃ"]},
   {"case":"Định sở cách","pali":"Sattamī","en":"Loc","use":"Thời gian, nơi chốn","mean":"vào lúc, ở, trong, trên, tại","sg":["e","amhi","asmiṃ"],"pl":["esu"]},
   {"case":"Hô cách","pali":"Ālapana","en":"Voc","use":"Gọi, xưng hô, cảm thán","mean":"hỡi, này, bạch, thưa","sg":["a","ā"],"pl":["ā"]}]},
 "nam_i":{"title":"Danh từ nam tánh vĩ ngữ “i”","model":"aggi","modelVi":"lửa","strip":1,"rows":[
   {"case":"Chủ cách","pali":"Paṭhamā","en":"Nom","use":"Chủ từ trong câu","mean":"","sg":["i"],"pl":["ī","ayo"]},
   {"case":"Đối cách","pali":"Dutiyā","en":"Acc","use":"Túc từ trực tiếp","mean":"","sg":["iṃ"],"pl":["ī","ayo"]},
   {"case":"Sử dụng cách","pali":"Tatiyā","en":"Ins","use":"Phương tiện; sự hợp tác","mean":"bằng, bởi, với","sg":["inā"],"pl":["īhi","ībhi"]},
   {"case":"Chỉ định cách","pali":"Catutthī","en":"Dat","use":"Túc từ gián tiếp; mục đích","mean":"cho, đến, để","sg":["ino","issa"],"pl":["īnaṃ"]},
   {"case":"Xuất xứ cách","pali":"Pañcamī","en":"Abl","use":"Tách rời; nguyên nhân","mean":"rời khỏi, ra khỏi, vì","sg":["inā","imhā","ismā"],"pl":["īhi","ībhi"]},
   {"case":"Sở hữu cách","pali":"Chaṭṭhī","en":"Gen","use":"Quyền sở hữu","mean":"của","sg":["ino","issa"],"pl":["īnaṃ"]},
   {"case":"Định sở cách","pali":"Sattamī","en":"Loc","use":"Thời gian, nơi chốn","mean":"vào lúc, ở, trong, trên, tại","sg":["imhi","ismiṃ"],"pl":["īsu"]},
   {"case":"Hô cách","pali":"Ālapana","en":"Voc","use":"Gọi, xưng hô, cảm thán","mean":"","sg":["i"],"pl":["ī","ayo"]}]}}
for d in declensions.values(): d.pop("endings",None)

conj={
 "persons":[{"label":"Ngôi 1","vi":"tôi / chúng tôi"},{"label":"Ngôi 2","vi":"bạn / các bạn"},{"label":"Ngôi 3","vi":"anh ấy, cô ấy / họ"}],
 "present":{"title":"Thì hiện tại (Vattamāna-kāla)","endings":{"sg":["mi","si","ti"],"pl":["ma","tha","nti"]},
   "examples":[
    {"base":"paca","vi":"nấu","root":"√pac + a","forms":{"sg":["pacāmi","pacasi","pacati"],"pl":["pacāma","pacatha","pacanti"]}},
    {"base":"kiṇā","vi":"mua","forms":{"sg":["kiṇāmi","kiṇāsi","kiṇāti"],"pl":["kiṇāma","kiṇātha","kiṇanti"]}},
    {"base":"dese","vi":"giảng","forms":{"sg":["desemi","desesi","deseti"],"pl":["desema","desetha","desenti"]}},
    {"base":"karo","vi":"làm","root":"√kar + o","forms":{"sg":["karomi","karosi","karoti"],"pl":["karoma","karotha","karonti"]}}]},
 "future":{"title":"Thì tương lai (Anāgata-kāla)","endings":{"sg":["(i)ssāmi","(i)ssasi","(i)ssati"],"pl":["(i)ssāma","(i)ssatha","(i)ssanti"]},
   "examples":[
    {"base":"dhāva","vi":"chạy","forms":{"sg":["dhāvissāmi","dhāvissasi","dhāvissati"],"pl":["dhāvissāma","dhāvissatha","dhāvissanti"]}},
    {"base":"kiṇā","vi":"mua","forms":{"sg":["kiṇissāmi","kiṇissasi","kiṇissati"],"pl":["kiṇissāma","kiṇissatha","kiṇissanti"]}},
    {"base":"dese","vi":"giảng","forms":{"sg":["desessāmi","desessasi","desessati"],"pl":["desessāma","desessatha","desessanti"]}},
    {"base":"karo","vi":"làm","forms":{"sg":["karissāmi","karissasi","karissati"],"pl":["karissāma","karissatha","karissanti"]}}],
   "list":[["gamissati","sẽ đi"],["āgamissati","sẽ đến"],["bhuñjissati","sẽ ăn"],["harissati","sẽ mang"],["vasissati","sẽ sống"],["dadissati","sẽ cho"],["karissati","sẽ làm"],["passissati","sẽ thấy"],["bhāyissati","sẽ sợ"]]},
 "pronouns":[["ahaṃ","tôi",0,"sg"],["mayaṃ","chúng tôi",0,"pl"],["tvaṃ","bạn",1,"sg"],["tumhe","các bạn",1,"pl"],["so / sā","anh ấy / cô ấy",2,"sg"],["te","họ",2,"pl"]]}

alphabet={"vowels":[
  ["a","ngắn","đọc như ‘a’ tiếng Việt","Buddha","Đức Phật"],["ā","dài","‘a’ kéo dài (a-a)","Buddhā","chư Phật"],
  ["i","ngắn","đọc như ‘i’","Sāvatthi","thành Xá Vệ"],["ī","dài","‘i’ kéo dài (i-i)","Pāramī","ba-la-mật"],
  ["u","ngắn","đọc như ‘u’","Bhikkhu","vị tỳ-kheo"],["ū","dài","‘u’ kéo dài (u-u)","Garū","các vị thầy"],
  ["e","lưỡng tánh","đọc như ‘ê’; ngắn trước 2 phụ âm (mettā), dài trước 1 phụ âm (deva)","Bhante","bạch Ngài"],
  ["o","lưỡng tánh","đọc như ‘ô’; ngắn trước 2 phụ âm (koṭṭha), dài trước 1 phụ âm (loka)","Sugato","Bậc Thiện Thệ"]],
 "groups":[
  {"name":"Âm cổ họng (gaṇṭhaja) – nhóm Ka","how":"Cuối lưỡi tiếp xúc nóc họng, âm phát ra từ cổ họng","letters":[["k","như ‘k’","Ka","ai?"],["kh","như ‘kh’, bật hơi","Khandha","uẩn"],["g","như ‘g’","Guṇa","đức hạnh"],["gh","như ‘gh’, bật hơi","Ghāna","lỗ mũi"],["ṅ","như ‘ng’, âm ra nơi mũi","Aṅguli","ngón tay"]]},
  {"name":"Âm vòm họng (tāluja) – nhóm Ca","how":"Giữa lưỡi chạm vòm họng rồi đưa nhẹ xuống","letters":[["c","như ‘ch’","Citta","tâm"],["ch","như ‘ch’, bật hơi","Gacchati","đi"],["j","như ‘j’ tiếng Anh, rung thanh quản","Bhuñjati","ăn"],["jh","như ‘j’ tiếng Anh, bật hơi","Jhāna","Thiền"],["ñ","như ‘nh’, hơi ra nơi mũi","Ñāṇa","trí, sự hiểu biết"]]},
  {"name":"Âm lưỡi (muddhaja) – nhóm Ṭa","how":"Đầu lưỡi đưa lên chạm nướu răng trên (uốn lưỡi)","letters":[["ṭ","như ‘t’","Ṭikā","Phụ chú giải"],["ṭh","như ‘th’, bật hơi","Ṭhāna","chỗ, nơi chốn"],["ḍ","như ‘đ’, cong lưỡi","Ḍasati","cắn, chích"],["ḍh","như ‘đ-h’, cong lưỡi, bật hơi","Ḍaḍḍha","thiêu, đốt"],["ṇ","như ‘n’, cong lưỡi, âm ra nơi mũi","Ñāṇa","trí"]]},
  {"name":"Âm răng (dantaja) – nhóm Ta","how":"Đầu lưỡi đánh vào răng trên","letters":[["t","như ‘t’","Tatiya","thứ ba"],["th","như ‘th’","Thabaka","một bó, một chùm"],["d","như ‘đ’","Dāna","bố thí"],["dh","như ‘đ-h’, bật hơi","Dhamma","Pháp"],["n","như ‘n’","Nanda","vui thích"]]},
  {"name":"Âm môi (oṭṭhaja) – nhóm Pa","how":"Hai môi chạm rồi bật ra hơi","letters":[["p","như ‘p’ tiếng Anh","Puñña","phước thiện"],["ph","như ‘ph’, bật hơi","Phala","quả"],["b","như ‘b’","Bala","sức mạnh"],["bh","như ‘b’, bật hơi","Bhante","bạch Ngài"],["m","như ‘m’","Majjhima","trung bình"]]},
  {"name":"Phụ âm không nhóm (avagga)","how":"","letters":[["y","như ‘y’ tiếng Anh","Yati","đạo sĩ"],["r","như ‘r’, uốn lưỡi","Ratana","ngọc"],["l","như ‘l’","Lobha","tham"],["v","như ‘v’, môi bật mạnh hơn","Vacī","lời nói"],["s","như ‘s’","Dosa","sân"],["h","như ‘h’, rung thanh quản, có hơi gió","Harati","mang đi"],["ḷ","như ‘l’, uốn lưỡi","Pāḷi","tiếng Pāli"],["ṃ","Niggahita: sau ‘a’ đọc ‘ng’ (Buddhaṃ), sau ‘u’ đọc ‘m’ (Pacituṃ)","Buddhaṃ","Đức Phật"]]}]}

texts=[
 {"id":"niem-phat","lesson":2,"title":"Câu niệm Phật","lines":[{"pali":"Namo Tassa Bhagavato Arahato Sammā Sambuddhassa.","vi":"(Con xin) thành kính đảnh lễ Đức Thế Tôn, Bậc Ứng Cúng, Chánh Biến Tri."}]},
 {"id":"hoi-huong","lesson":2,"title":"Kệ hồi hướng","lines":[
   {"pali":"Idaṃ no ñātīnaṃ hotu, sukhitā hontu ñātayo.","vi":"Xin hồi hướng phước này đến quyến thuộc, nguyện cho quyến thuộc được an vui."},
   {"pali":"Buddhasāsanaṃ ciraṃ tiṭṭhatu.","vi":"Nguyện cho Phật Pháp mãi trường tồn (ở thế gian)."},
   {"pali":"Sādhu – sādhu – sādhu.","vi":"Lành thay – lành thay – lành thay."}],
  "poem":"Con xin hồi hướng phước này / Khắp cùng pháp giới muôn loài chúng sanh / Mẹ Cha quyến thuộc xa gần / Thảy đều thọ hưởng muôn phần phước duyên."},
 {"id":"phap-cu-1","lesson":4,"title":"Kệ Pháp Cú số 1","credit":"HT. Thích Minh Châu dịch","lines":[
   {"pali":"Manopubbaṅgamā dhammā, manoseṭṭhā manomayā,","vi":"Ý dẫn đầu các Pháp, ý làm chủ, ý tạo,"},
   {"pali":"Manasā ce paduṭṭhena, bhāsati vā karoti vā,","vi":"Nếu với ý ô nhiễm, nói lên hay hành động,"},
   {"pali":"Tato naṃ dukkhamanveti, cakkaṃ va vahato padaṃ.","vi":"Khổ não liền theo sau, như xe chân vật kéo."}]},
 {"id":"phap-cu-2","lesson":4,"title":"Kệ Pháp Cú số 2","credit":"HT. Thích Minh Châu dịch","lines":[
   {"pali":"Manopubbaṅgamā dhammā, manoseṭṭhā manomayā,","vi":"Ý dẫn đầu các Pháp, ý làm chủ, ý tạo,"},
   {"pali":"Manasā ce pasannena, bhāsati vā karoti vā,","vi":"Nếu với ý thanh tịnh, nói lên hay hành động,"},
   {"pali":"Tato naṃ sukhamanveti, chāyā va anapāyinī.","vi":"An lạc bước theo sau, như bóng không rời hình."}]}]

# Câu ví dụ có phân tích
sentences=[
 ["Buddho dhammaṃ deseti.","Đức Phật thuyết pháp.",5],["Puriso dhammaṃ suṇāti.","Người đàn ông nghe pháp.",5],
 ["Buddho sāvakena vihāraṃ gacchati.","Đức Phật đi đến Tịnh xá với người đệ tử.",5],["Kumāro hatthehi pattaṃ āharati.","Đứa bé trai cầm cái bình bát bằng tay.",5],
 ["Putto mātulassa odanaṃ āharati.","Đứa con trai đem cơm cho người chú.",5],["Upāsakā vihārasmā nikkhamanti.","Những người thiện nam rời khỏi Tịnh xá.",6],
 ["Buddhassa sāvako.","Đệ tử của Đức Phật.",6],["Buddho vihāre vasati.","Đức Phật trú tại Tịnh xá.",6],
 ["Devā Buddhassa sāvakesu pasīdanti.","Chư thiên hoan hỷ về những vị đệ tử của Đức Phật.",6],["Nara, ehi!","Này người kia, hãy đến đây.",6],
 ["Bhante! Dhammaṃ desetha.","Bạch Ngài! Xin hãy thuyết pháp.",6],["Jātā mīyanti.","Có sanh, ắt có tử.",9],
 ["Muni dhammaṃ deseti.","Vị tu sĩ thuyết Pháp.",11],["Munī / munayo dhammaṃ desenti.","Các vị tu sĩ thuyết Pháp.",11],
 ["Puriso vīhiṃ harati.","Người đàn ông mang lúa đi.",11],["Gahapati pāṇinā maṇiṃ gaṇhāti.","Người gia chủ cầm viên ngọc bằng tay.",11],
 ["Kavi atithino āhāraṃ dadāti.","Nhà thơ cho người khách thức ăn.",11],["Kapi bodhinā nikkhamati.","Con khỉ rời khỏi cây bồ-đề.",12],
 ["Ari bhūpatino asiṃ gaṇhāti.","Kẻ thù cầm thanh kiếm của nhà vua.",12],["Dīpayo girimhi vasanti.","Những con báo sống trên núi.",12],
 ["Bhāsassu, muni!","Thưa bậc hiền triết, thỉnh Ngài nói!",12],["Sā ācariyassa gehaṃ gacchissati.","Cô ấy sẽ đến nhà thầy giáo.",14]]
sentences=[dict(pali=a,vi=b,lesson=c) for a,b,c in sentences]

def mcq(q,opts,ans): return dict(type="mcq",q=q,options=opts,answer=ans)
def tr(q,a,dir_): return dict(type="translate",dir=dir_,q=q,answer=a)
def fill(q,hint,a): return dict(type="fill",q=q,hint=hint,answer=a)
ex={}
ex["1"]=[mcq("Pāli là gì?",["Là ngôn ngữ có thể giữ được nguyên nghĩa của từ.","Là tên viết tắt của một ngôn ngữ, viết đầy đủ là Pāli-bhāsā.","Là ngôn ngữ dùng để đọc tụng kinh điển Phật giáo Nguyên Thủy.","Ba đáp án trên đều đúng."],3),
 mcq("Theo truyền thống, Pāli là tiếng nói của:",["Kosalā","Vesāli","Magadha","Kosambi"],2),
 mcq("Theo các nhà ngôn ngữ hiện đại, Pāli thuộc ngữ hệ:",["Ấn cổ đại","Ấn-Âu cổ đại","Ấn trung đại","Ấn-Âu trung đại"],3),
 mcq("Kỳ kiết tập Kinh điển lần thứ I do ai làm chủ tọa?",["Ngài Ānanda","Ngài Mahākassapa","Vua Ajātasattu","Ngài Yasa"],1),
 mcq("Nguyên nhân của kỳ Kiết tập Kinh điển lần thứ I:",["Nhằm trùng tuyên lại Pháp và Luật của Phật.","Do bất đồng quan điểm về 10 điều Luật của nhóm Tăng sĩ Vajji.","Nhằm bảo tồn giáo Pháp của đức Phật.","Câu (a) và (c) đều đúng."],3),
 mcq("Kỳ kiết tập Kinh điển lần thứ II diễn ra tại đâu?",["Magadha","Vesāli","Pātaḷiputta","Sri Lanka"],1),
 mcq("Kỳ kiết tập lần thứ III diễn ra bao lâu sau khi đức Phật nhập diệt?",["3 tháng","100 năm","218 năm","400 năm"],2),
 mcq("Sau kỳ Kiết tập lần thứ IV, Tam tạng được viết/khắc lên:",["Đá","Gỗ","Giấy","Lá bối"],3),
 mcq("Kỳ kiết tập Kinh điển lần thứ V do ai tài trợ?",["Vua A-dục","Sri Lanka","Vua Mindon","Thủ tướng U Nu"],2),
 mcq("Lợi ích của việc học tiếng Pāli:",["Nghiên cứu ngôn ngữ mà đức Phật đã sử dụng","Đọc và hiểu lời Phật dạy trong Tam Tạng Pāli","Hiểu lịch sử, văn hóa xã hội Ấn Độ cổ đại","Cả 3 đáp án trên đều đúng"],3)]
ex["3"]=[mcq("Tiếng Pāli có bao nhiêu mẫu tự?",["33","41","46","49"],1),
 mcq("Pāli có bao nhiêu nguyên âm?",["6","8","10","12"],1),
 mcq("Có bao nhiêu phụ âm có nhóm (vagga)?",["5","8","25","33"],2),
 mcq("Nhóm nào là âm răng?",["k, kh, g, gh, ṅ","ṭ, ṭh, ḍ, ḍh, ṇ","t, th, d, dh, n","p, ph, b, bh, m"],2),
 mcq("Chữ ‘ñ’ đọc như:",["ng","nh","n","m"],1),
 mcq("Chữ ‘c’ trong Citta đọc như:",["k","ch","x","s"],1),
 mcq("‘ṃ’ trong Buddhaṃ đọc như:",["m","n","ng","nh"],2),
 mcq("‘e’ trong mettā là âm:",["dài vì đứng trước 1 phụ âm","ngắn vì đứng trước 2 phụ âm","luôn dài","luôn ngắn"],1)]
ex["7"]=[tr(q,a,"pv") for q,a in [("Buddho Dhammo ca","Đức Phật và giáo Pháp"),("Manussānaṃ","cho / của những người"),("Purise","những người đàn ông (đối cách số nhiều); trong người đàn ông (định sở cách số ít)"),("Dhammaṃ","giáo Pháp (đối cách số ít)"),("Ākāsena","bằng / với bầu trời"),("Devā","các vị trời (chủ cách số nhiều); hỡi các vị trời; từ vị trời"),("Candaṃ","mặt trăng (đối cách số ít)"),("Goṇāya","cho con bò"),("Sīhānaṃ","cho / của những con sư tử"),("Asso","con ngựa (chủ cách số ít)"),("Pādamhi","ở / trên bàn chân"),("Kāyena","bằng thân"),("Buddhesu","nơi / trong chư Phật"),("Saṅghamhā","từ Tăng chúng"),("Rukkhassa","cho / của cái cây"),("Bhūpālebhi","bởi / với / từ các vị vua"),("Gāmasmā","từ ngôi làng"),("Mañcasmiṃ","trên cái giường"),("Jetavane","tại Kỳ Viên")]]
ex["7"]+=[tr(q,a,"vp") for q,a in [("Với Hội chúng Tăng.","Saṅghena"),("Bởi người đàn ông.","Narena / Purisena"),("Đến loài người.","Manussānaṃ"),("Với tay chân.","Hatthehi pādehi ca"),("Cho con sư tử.","Sīhāya / Sīhassa"),("Bởi những bàn tay của con khỉ.","Vānarassa hatthehi"),("Hòn đảo ở trên thế giới. (ở: hoti)","Dīpo loke hoti."),("Người nông dân ăn vật thực. (ăn: bhuñjati)","Kassako āhāraṃ bhuñjati."),("Đức Phật giảng Pháp. (giảng: deseti)","Buddho Dhammaṃ deseti."),("Đức Phật trú tại Tịnh xá Kỳ Viên. (trú: viharati, Kỳ Viên: Jetavana)","Buddho Jetavane viharati."),("Từ những nhà vua.","Bhūpālehi / Bhūpālebhi"),("Tại Tịnh xá.","Vihāre / Vihāramhi / Vihārasmiṃ"),("Trên thế giới.","Loke / Lokamhi / Lokasmiṃ"),("Của những người nông dân.","Kassakānaṃ"),("Trên những hòn đảo.","Dīpesu"),("Giáo Pháp của đức Phật.","Buddhassa Dhammo"),("Những ngôi làng của nhà vua.","Bhūpālassa gāmā"),("Hỡi vị thiên thần.","Deva!"),("Người đàn ông cúng dường chư Tăng. (cúng dường: dadāti)","Puriso Saṅghassa dadāti."),("Nhà vua đảnh lễ đức Phật. (đảnh lễ: vandati)","Bhūpālo Buddhaṃ vandati.")]]
ex["10"]=[fill(q,h,a) for q,h,a in [("Bhikkhu dhammaṃ ___.","suṇāti","suṇāti"),("Sā sīlaṃ ___.","rakkhati","rakkhati"),("Te vihāraṃ ___.","gacchati","gacchanti"),("Mayaṃ Buddhaṃ ___.","vandati","vandāma"),("Tvaṃ saccaṃ ___.","bhāsati","bhāsasi"),("Puriso kammaṃ ___.","karoti","karoti"),("Kumārā pāṭhaṃ ___.","paṭhati","paṭhanti"),("Ahaṃ araññaṃ ___.","gacchati","gacchāmi"),("Bhikkhuniyo dhammaṃ ___.","deseti","desenti"),("Tumhe mettāya cittaṃ ___.","bhāveti","bhāvetha"),("Bhikkhu sīlaṃ ___.","samādiyati","samādiyati"),("Sā dhammaṃ ___.","suṇāti","suṇāti"),("Te āvāsaṃ ___.","pavisati","pavisanti"),("Mayaṃ mettāya cittaṃ ___.","bhāveti","bhāvema"),("Tvaṃ Buddhaṃ ___.","passati","passasi"),("Purisā kammaṃ ___.","karoti","karonti"),("Kumāro udakaṃ ___.","pivati","pivati"),("Ahaṃ satthaṃ ___.","gaṇhāti","gaṇhāmi"),("Bhikkhuniyo saccaṃ ___.","jānāti","jānanti"),("Tumhe dhammaṃ ___.","paṭhati","paṭhatha")]]
ex["10"]+=[tr(q,a,"pv") for q,a in [("Buddho Jetavane vasati.","Đức Phật trú tại Kỳ Viên."),("Vāṇijā Saṅghassa dadanti.","Các thương nhân cúng dường Tăng chúng."),("Rājā Dhammena rajjaṃ pāleti.","Nhà vua trị nước bằng Chánh pháp."),("Vāṇijo Buddhaṃ vandati.","Người thương nhân đảnh lễ đức Phật."),("Kusalā dhammā sukhaṃ āharanti.","Các thiện pháp đem lại an lạc."),("Buddho gāmaṃ gacchati.","Đức Phật đi đến làng."),("Manusso loke vasati.","Con người sống trong thế gian."),("Kassakā dīpe nisīdanti.","Các nông dân ngồi trên hòn đảo."),("Purisā hatthebhi bhuñjanti.","Những người đàn ông ăn bằng tay."),("Upāsakā vihāraṃ gacchanti.","Các cận sự nam đi đến tịnh xá.")]]
ex["13"]=[tr(q,a,"pv") for q,a in [("Bhūpati Buddhaṃ vandati.","Nhà vua đảnh lễ đức Phật."),("Munī vihāraṃ gacchanti.","Các vị tu sĩ đi đến tịnh xá."),("Pati yācakassa vīhiṃ āharati.","Người chồng mang lúa đến cho người ăn xin."),("Pati yācakassa vīhī / vīhayo āharati.","Người chồng mang những hạt lúa đến cho người ăn xin."),("Bhūpati muninā Dhammaṃ uggaṇhāti.","Nhà vua học Pháp với vị tu sĩ."),("Bhūpati munībhi Dhammaṃ uggaṇhāti.","Nhà vua học Pháp với các vị tu sĩ."),("Kavi atithino āhāraṃ dadāti.","Nhà thơ cho người khách thức ăn."),("Adhipati atithīnaṃ āhāraṃ dadāti.","Vị lãnh đạo cho những người khách thức ăn."),("Vyādhayo loke manusse pīḷenti.","Bệnh tật hành hạ con người trong thế gian."),("Gahapati atithīnaṃ āhāraṃ āharati.","Người gia chủ mang thức ăn đến cho những người khách."),
 ("Ahi adhipatino hatthaṃ ḍasati.","Con rắn cắn tay của vị lãnh đạo."),("Isayo girimhi vasanti.","Các ẩn sĩ sống trên núi."),("Atithi udadhimhi kīḷati.","Người khách chơi đùa ở biển."),("Kapi ahino kucchiṃ paharati.","Con khỉ đánh vào bụng của con rắn."),("Kavino muṭṭhimhi maṇayo bhavanti.","Trong nắm tay của nhà thơ có những viên ngọc."),("Ravi girimhā udeti.","Mặt trời mọc lên từ ngọn núi."),("Pati vīhīnaṃ rāsiṃ passati.","Người chồng thấy đống lúa."),("Muni girimhā āgacchati.","Vị tu sĩ đến từ ngọn núi."),("Ahi kavimhā āhāraṃ labhati.","Con rắn nhận được thức ăn từ nhà thơ."),("Ahaṃ udadhimhi suriyaṃ passāmi.","Tôi thấy mặt trời trên biển.")]]
ex["15"]=[fill(q,h,a) for q,h,a in [("Bhikkhu sīlaṃ ___.","samādiyati","samādiyissati"),("Ahaṃ Buddhaṃ ___.","vandati","vandissāmi"),("Mayaṃ dhammaṃ ___.","suṇāti","suṇissāma"),("Tvaṃ vihāraṃ ___.","gacchati","gacchissasi / gamissasi"),("Sā dānaṃ ___.","deti","dassati"),("Te pāṭhaṃ ___.","paṭhati","paṭhissanti"),("Bhikkhunī saccaṃ ___.","bhāsati","bhāsissati"),("Tumhe mettāya cittaṃ ___.","bhāveti","bhāvessatha"),("Puriso kammaṃ ___.","karoti","karissati"),("Kumārā udakaṃ ___.","pivati","pivissanti"),("Ahaṃ araññaṃ ___.","pavisati","pavisissāmi"),("Mayaṃ satthu ovādaṃ ___.","gaṇhāti","gaṇhissāma"),("Tvaṃ pañhaṃ ___.","pucchati","pucchissasi"),("Sā dhammaṃ ___.","deseti","desessati"),("Te Buddhaṃ ___.","passati","passissanti"),("Bhikkhū vihāraṃ ___.","āgacchati","āgacchissanti / āgamissanti"),("Tumhe sīlaṃ ___.","rakkhati","rakkhissatha"),("Kumāro lekhaṃ ___.","likhati","likhissati"),("Mayaṃ puññaṃ ___.","karoti","karissāma"),("Ahaṃ pītiṃ ___.","labhati","labhissāmi")]]
ex["15"]+=[tr(q,a,"pv") for q,a in [("Ahaṃ Dhammaṃ suṇituṃ vihāraṃ āgacchissāmi.","Tôi sẽ đến tịnh xá để nghe Pháp."),("Tumhe vihāraṃ āgacchamāne manusse passissatha.","Các bạn sẽ thấy những người đang đi đến tịnh xá."),("Brāhmaṇo Buddhassa sāvakānaṃ patte dadissati.","Vị Bà-la-môn sẽ cho các đệ tử của đức Phật những cái bát."),("Mayaṃ samaṇehi Dhammaṃ uggaṇhissāma.","Chúng tôi sẽ học Pháp với các vị sa-môn."),("Devā kusalaṃ karonte sappurise pūjessanti.","Chư thiên sẽ tôn kính những bậc thiện nhân đang làm điều thiện.")]]
for k,v in ex.items():
  for e in v: e["answerSource"]="tài liệu" if k in("1",) else "Claude soạn – cần duyệt"
for e in ex["3"]: e["answerSource"]="Claude soạn từ Bài 3 – cần duyệt"

videos=[["1-2","Giới thiệu tổng quan; Đọc hiểu câu niệm Phật, hồi hướng","btWH0ihTHVY",[1,2]],["3","Mẫu tự Pāli và cách phát âm","Nbp69hqLKzA",[3]],["4","Đọc hiểu Kệ Pháp cú (kệ số 1-2)","nauCQTy0Kvo",[4]],["5-6","Biến cách danh từ nam tánh vĩ ngữ 'a'","ajbxEz69kXU",[5,6]],["7","Chia động từ thì hiện tại","sOJakf5WEXA",[9]],["8","Ôn tập giữa kỳ 1","CbezFtgFyjw",[8]],["9","Ôn khái quát bài 1-7","xsYNBJAnLaw",[8]],["10","Từ loại tiếng Pāli","kLx2Jy2sInU",["4b"]],["11","Biến cách danh từ nam tánh vĩ ngữ 'i' (cách 1-4)","gWGUgCby8xI",[11]],["12","Biến cách danh từ nam tánh vĩ ngữ 'i' (cách 5-8)","C_HvWjHzTPM",[12]],["13a","Chia động từ thì tương lai","h9Ut2Rm3AsA",[14]],["13b","Chia động từ thì tương lai (tt) & Ôn tập cuối kỳ 1","lOW_0riKd1Y",[14,16]]]
videos=[dict(no=a,title=b,youtube=c,lessons=d) for a,b,c,d in videos]

lessons=[[1,"Giới thiệu tổng quan Cổ ngữ Pāli","intro"],[2,"Đọc hiểu câu niệm Phật & kệ hồi hướng","text"],[3,"Mẫu tự Pāli và cách phát âm","alphabet"],["4b","Từ loại và phương thức của danh từ","grammar"],[4,"Đọc hiểu kệ Pháp Cú số 1 & 2","text"],[5,"Biến cách danh từ nam tánh vĩ ngữ “a” (cách 1-4)","declension"],[6,"Biến cách danh từ nam tánh vĩ ngữ “a” (cách 5-8)","declension"],[7,"Bài tập danh từ nam tánh vĩ ngữ “a”","exercise"],[8,"Ôn tập giữa học kỳ 1","review"],[9,"Chia động từ thì hiện tại","verb"],[10,"Bài tập động từ thì hiện tại","exercise"],[11,"Biến cách danh từ nam tánh vĩ ngữ “i” (cách 1-4)","declension"],[12,"Biến cách danh từ nam tánh vĩ ngữ “i” (cách 5-8)","declension"],[13,"Bài tập danh từ nam tánh vĩ ngữ “i”","exercise"],[14,"Chia động từ thì tương lai","verb"],[15,"Bài tập động từ thì tương lai","exercise"],[16,"Ôn tập cuối học kỳ 1","review"]]
summ={
 1:["“Pāli” lúc đầu chỉ Chánh tạng (lời Phật dạy); về sau là tên ngôn ngữ ghi chép Tam tạng (Pāli-bhāsā: ngôn ngữ dùng trong Kinh điển).","Nguồn gốc: theo truyền thống là tiếng Magadha (Ma-kiệt-đà); theo ngữ văn hiện đại thuộc ngữ hệ Ấn-Âu trung đại (nhóm Prakrit).","Nam truyền có 6 lần Kiết tập: (1) 3 tháng sau Phật nhập diệt, Ngài Mahākassapa chủ tọa; (2) ~100 năm sau, tại Vesāli; (3) ~218 năm sau, tại Pātaḷiputta, vua A-dục tài trợ; (4) thế kỷ I TCN tại Sri Lanka, Tam tạng được viết lên lá bối; (5) 1871 tại Mandalay, vua Mindon tài trợ, khắc lên 729 phiến đá; (6) 1954 tại Yangon, thủ tướng U Nu tài trợ.","Học Pāli giúp tiếp cận trực tiếp lời Phật dạy, hiểu đúng thuật ngữ Phật học và gìn giữ Thánh điển."],
 2:["Tập đọc và hiểu câu niệm Phật và bài kệ hồi hướng quen thuộc."],
 3:["Pāli không có chữ viết riêng; từ năm 1881 Hội Thánh điển Pāli dùng mẫu tự Latin để phiên âm Tam tạng.","41 mẫu tự: 8 nguyên âm (a, i, u ngắn; ā, ī, ū dài; e, o lưỡng tánh) và 33 phụ âm (25 có nhóm, 8 không nhóm).","Cần chú ý: ṅ đọc ‘ng’, ñ đọc ‘nh’, ṇ đọc ‘n’ uốn lưỡi, ṃ đọc ‘ng’ hoặc ‘m’; các phụ âm có ‘h’ (kh, gh, th, bh…) là âm bật hơi."],
 "4b":["Từ loại Pāli: Danh từ, Đại từ, Động từ, Tính từ, Trạng từ, Giới từ, Liên từ (trạng từ, giới từ, liên từ thuộc nhóm Bất biến từ – Nipāta).","Mỗi danh từ có 3 tánh (nam, nữ, trung), 8 cách và 2 số (ít, nhiều).","Động từ = (tiếp đầu ngữ) + ngữ căn + động từ tướng + vĩ ngữ. Ví dụ: karoti = √kar + o + ti; āgacchati = ā + √gam + a + ti."],
 4:["Đọc hiểu hai bài kệ mở đầu Kinh Pháp Cú (Dhammapada), phẩm Song Yếu."],
 5:["Vĩ ngữ là nguyên âm tận cùng của danh từ. Biến cách là sự thay đổi vĩ ngữ để biểu thị vai trò của từ trong câu.","Bài này học cách 1 đến 4: Chủ cách (chủ từ), Đối cách (túc từ trực tiếp), Sử dụng cách (bằng, bởi, với), Chỉ định cách (cho, đến, để)."],
 6:["Học cách 5 đến 8: Xuất xứ cách (từ, ra khỏi, vì), Sở hữu cách (của), Định sở cách (ở, trong, trên, tại, vào lúc), Hô cách (hỡi, này, bạch, thưa)."],
 7:["Dịch từ Pāli sang Việt và từ Việt sang Pāli với danh từ nam tánh vĩ ngữ “a”."],
 8:["Ôn: mẫu tự và phát âm, từ loại, phương thức danh từ, biến cách nam tánh “a”. Đề thi gồm trắc nghiệm, nối từ, biến cách, chia động từ hiện tại, điền kệ Pháp Cú, dịch hai chiều."],
 9:["Thì hiện tại diễn tả hành động đang xảy ra hoặc sự việc đúng mọi lúc (vd. Jātā mīyanti – có sanh ắt có tử).","Vĩ ngữ: -mi, -ma (tôi, chúng tôi); -si, -tha (bạn, các bạn); -ti, -nti (anh ấy, họ). Động từ cơ bản tận cùng ‘a’ kéo dài thành ‘ā’ trước -mi, -ma."],
 10:["Điền dạng đúng của động từ thì hiện tại và phân tích, dịch câu."],
 11:["Danh từ nam tánh vĩ ngữ “i”, cách 1 đến 4. Mẫu: aggi (lửa)."],
 12:["Danh từ nam tánh vĩ ngữ “i”, cách 5 đến 8."],
 13:["Dịch câu ứng dụng biến cách danh từ nam tánh vĩ ngữ “i”."],
 14:["Thì tương lai: động từ cơ bản + -(i)ssati… Nguyên âm cuối của động từ cơ bản đôi khi được bỏ (bhuñja → bhuñjissati, dese → desessati).","Dùng để diễn tả việc sẽ xảy ra, dự tính hoặc việc chưa đến."],
 15:["Điền dạng đúng ở thì tương lai và phân tích, dịch câu."],
 16:["Ôn: biến cách nam tánh “i”, thì hiện tại, thì tương lai."]}
lessons=[dict(id=a,title=b,kind=c,summary=summ.get(a,[])) for a,b,c in lessons]

out=dict(meta=dict(course="Cổ ngữ Pāli – Học kỳ 1",author="NS.TS.TN. Hiếu Liên",source="Tài liệu Cổ ngữ Pāli HK1, Khoa Phật học Từ xa, HVPGVN tại TP.HCM, DL.2026",playlist="https://www.youtube.com/playlist?list=PLdoXWfSGpnbddWM9N8NUSclSm7wIjBOHF",status="bản nháp – chờ duyệt"),
 lessons=lessons,videos=videos,alphabet=alphabet,vocab=vocab,declensions=declensions,conjugation=conj,texts=texts,sentences=sentences,exercises=ex)
import sys
json.dump(out,open(sys.argv[1],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
print(len(vocab),"vocab;",sum(len(v) for v in ex.values()),"exercises;",len(sentences),"sentences")
