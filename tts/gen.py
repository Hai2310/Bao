"""Tạo lời dẫn tiếng Việt cho web "Hai lăng kính" bằng Piper (github.com/rhasspy/piper).
Mỗi câu: (chữ hiện trên phụ đề, chữ đưa cho giọng đọc nếu khác)."""
import json, os, subprocess, wave
from piper import PiperVoice
try:
    from piper import SynthesisConfig
except ImportError:
    SynthesisConfig = None

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'audio')
VN = 'Vi En Ê-cô-nô-mi'

S = {
'bia': [
 ("Ngày 16 tháng 12 năm 2026, giá vàng thế giới rơi xuống mức thấp nhất hai tuần.",
  "Ngày mười sáu tháng mười hai năm hai nghìn không trăm hai mươi sáu, giá vàng thế giới rơi xuống mức thấp nhất hai tuần."),
 ("Cùng một phiên giao dịch ấy, hai tờ báo đã kể hai câu chuyện rất khác nhau.", None),
 ("Một bên cho bạn biết: hôm nay vàng bao nhiêu tiền.", None),
 ("Bên còn lại giải mã: vì sao vàng giảm, và điều đó báo hiệu gì cho cả nền kinh tế.", None),
 ("Đây là tiểu luận “Hai lăng kính”: đặt bài của Báo Lao Động cạnh bài của VnEconomy, để thấy ranh giới giữa tin kinh tế đại chúng và báo chí kinh tế chuyên ngành.",
  f"Đây là tiểu luận, Hai lăng kính. Đặt bài của Báo Lao Động cạnh bài của {VN}, để thấy ranh giới giữa tin kinh tế đại chúng, và báo chí kinh tế chuyên ngành."),
 ("Hãy vuốt sang, và cùng bắt đầu.", None),
],
'ly-do': [
 ("Vì sao lại là vàng?", None),
 ("Bởi giá vàng giống như một chiếc nhiệt kế, đo sức khỏe của đồng USD, lợi suất trái phiếu và tâm lý phòng thủ của dòng vốn toàn cầu.",
  "Bởi giá vàng giống như một chiếc nhiệt kế, đo sức khỏe của đồng đô la, lợi suất trái phiếu, và tâm lý phòng thủ của dòng vốn toàn cầu."),
 ("Còn ở Việt Nam, vàng ảnh hưởng sâu rộng đến đời sống dân sinh.", None),
 ("Hai bài báo được chọn chỉ cách nhau khoảng 20 giờ: Lao Động đăng lúc 11h37 ngày 16/12, VnEconomy lúc 07h37 sáng hôm sau.",
  f"Hai bài báo được chọn chỉ cách nhau khoảng hai mươi giờ. Lao Động đăng lúc mười một giờ ba mươi bảy phút ngày mười sáu, {VN} lúc bảy giờ ba mươi bảy phút sáng hôm sau."),
 ("Cả hai cùng bám theo phát biểu của Chủ tịch Fed New York John Williams, và đà leo thang của đồng bạc xanh lên đỉnh 20 đến 21 tháng.",
  "Cả hai cùng bám theo phát biểu của Chủ tịch Cục Dự trữ Liên bang chi nhánh Niu Yóoc, ông Giôn Uy-li-am, và đà leo thang của đồng bạc xanh lên đỉnh hai mươi đến hai mươi mốt tháng."),
 ("Một tờ viết cho đông đảo người lao động. Một tờ viết cho nhà đầu tư, doanh nghiệp và nhà hoạch định chính sách.", None),
 ("Cùng đề tài, khác định vị tòa soạn: đó là lý do phép so sánh này thuyết phục.", None),
],
'du-lieu': [
 ("Hãy bắt đầu bằng những con số.", None),
 ("Báo Lao Động đưa giá vàng lúc 11 giờ, giá bạc, bạch kim, palladium, và ước lượng đồng USD tăng “khoảng 0,2%”.",
  "Báo Lao Động đưa giá vàng lúc mười một giờ, giá bạc, bạch kim, pa-la-đi-um, và ước lượng đồng đô la tăng khoảng không phẩy hai phần trăm."),
 ("Gần một phần ba cuối bài là bảng giá vàng miếng, vàng nhẫn ở SJC, DOJI, Phú Quý, chia tới từng loại 0,3 chỉ.",
  "Gần một phần ba cuối bài là bảng giá vàng miếng, vàng nhẫn ở ét gi xê, đô gi, Phú Quý, chia tới từng loại không phẩy ba chỉ."),
 ("Rất hữu ích cho người đi mua vàng lẻ, nhưng chưa vẽ được bức tranh toàn cảnh.", None),
 ("VnEconomy thì khác: bài báo phủ tới bảy trên tám lớp dữ liệu mà tiểu luận thống kê.",
  f"{VN} thì khác. Bài báo phủ tới bảy trên tám lớp dữ liệu mà tiểu luận thống kê."),
 ("Dollar Index 106,59 điểm. Lợi suất trái phiếu kho bạc Mỹ kỳ hạn 10 năm 4,899%.",
  "Chỉ số đô la, một trăm linh sáu phẩy năm chín điểm. Lợi suất trái phiếu kho bạc Mỹ kỳ hạn mười năm, bốn phẩy tám chín chín phần trăm."),
 ("85% khả năng Fed tăng lãi suất đầu năm 2027, và quỹ SPDR Gold Trust nắm giữ 1.028,7 tấn vàng.",
  "Tám mươi lăm phần trăm khả năng Cục Dự trữ Liên bang tăng lãi suất vào đầu năm hai nghìn không trăm hai mươi bảy. Và quỹ vàng lớn nhất thế giới nắm giữ một nghìn không trăm hai mươi tám phẩy bảy tấn vàng."),
 ("Ngay cả giá trong nước cũng được quy đổi: khoảng 115,9 triệu đồng một lượng, theo tỷ giá Vietcombank.",
  "Ngay cả giá trong nước cũng được quy đổi: khoảng một trăm mười lăm phẩy chín triệu đồng một lượng, theo tỷ giá Việt com banh."),
 ("Một bên là bảng giá. Một bên là bản đồ liên thị trường.", None),
],
'thuat-ngu': [
 ("Thứ hai, là ngôn ngữ.", None),
 ("Lao Động chọn lối nói mềm: chi phí vay, lợi suất định kỳ, tài sản sinh lời. Ai đọc cũng hiểu.", None),
 ("Nhưng chính vì thiếu một lớp lọc chuyên môn, bài báo có một hạt sạn.", None),
 ("Bài viết nhắc tới các ngân hàng trung ương tại Anh, Đức và Nhật Bản điều chỉnh lãi suất trong tuần.", None),
 ("Thực tế, Đức thuộc Eurozone, và quyền quyết định lãi suất thuộc về Ngân hàng Trung ương châu Âu, ECB.",
  "Thực tế, Đức thuộc khu vực đồng ơ rô, và quyền quyết định lãi suất thuộc về Ngân hàng Trung ương châu Âu."),
 ("Ở chiều ngược lại, VnEconomy dày đặc thuật ngữ: lạm phát bán buôn toàn phần, thị trường lãi suất tương lai, mua bán ròng, quỹ ETF.",
  f"Ở chiều ngược lại, {VN} dày đặc thuật ngữ: lạm phát bán buôn toàn phần, thị trường lãi suất tương lai, mua bán ròng, quỹ hoán đổi danh mục."),
 ("Không phải để làm khó người đọc, mà để truyền tải nhiều thông tin hơn, chính xác hơn, trong dung lượng ngắn gọn hơn.", None),
],
'phan-tich': [
 ("Và đây là khoảng cách lớn nhất: chiều sâu phân tích.", None),
 ("Lao Động đi theo một đường thẳng: đồng USD tăng, Fed cứng rắn, vàng giảm.",
  "Lao Động đi theo một đường thẳng. Đồng đô la tăng, Cục Dự trữ Liên bang cứng rắn, vàng giảm."),
 ("Bài báo trả lời trọn vẹn câu hỏi “cái gì đang xảy ra”, nhưng dừng khá sớm trước câu hỏi “như thế nào” và “rồi sao”.",
  "Bài báo trả lời trọn vẹn câu hỏi, cái gì đang xảy ra. Nhưng dừng khá sớm trước câu hỏi, như thế nào, và rồi sao."),
 ("VnEconomy lần theo cả một chuỗi: cổ phiếu công nghệ bị bán tháo, dòng tiền tìm đến trái phiếu, rồi nỗi lo lạm phát quay lại khiến lợi suất đảo chiều, đẩy đồng USD tăng và tạo áp lực kép lên vàng.",
  f"{VN} lần theo cả một chuỗi. Cổ phiếu công nghệ bị bán tháo, dòng tiền tìm đến trái phiếu. Rồi nỗi lo lạm phát quay lại khiến lợi suất đảo chiều, đẩy đồng đô la tăng, và tạo áp lực kép lên vàng."),
 ("Với báo cáo PPI, bài báo không đọc con số bề nổi: lạm phát bán buôn dịu lại, nhưng giá dịch vụ tăng mới là bằng chứng lạm phát còn dai dẳng.",
  "Với chỉ số giá sản xuất, bài báo không đọc con số bề nổi. Lạm phát bán buôn dịu lại, nhưng giá dịch vụ tăng, mới là bằng chứng lạm phát còn dai dẳng."),
 ("John Williams lùi mốc dự báo lạm phát về 2% sang năm 2029: lãi suất cao sẽ còn kéo dài.",
  "Ông Giôn Uy-li-am lùi mốc dự báo lạm phát về hai phần trăm, sang năm hai nghìn không trăm hai mươi chín. Lãi suất cao, sẽ còn kéo dài."),
 ("Xa hơn nữa, bài báo dẫn báo cáo của Citi về nguy cơ an ninh mạng từ trí tuệ nhân tạo và công nghệ lượng tử, thúc đẩy nhu cầu nắm giữ vàng vật chất.",
  "Xa hơn nữa, bài báo dẫn báo cáo của ngân hàng Xi ti, về nguy cơ an ninh mạng từ trí tuệ nhân tạo và công nghệ lượng tử, thúc đẩy nhu cầu nắm giữ vàng vật chất."),
 ("Một bản tin thị trường, đã được nâng tầm thành một bài phân tích có giá trị dự báo.", None),
],
'hanh-trang': [
 ("Vậy, một phóng viên kinh tế cần mang theo những gì?", None),
 ("Trước hết là kiến thức: kinh tế vĩ mô, chính sách tiền tệ, các chỉ số CPI, PPI, GDP, và cấu trúc của Fed, ECB, BOJ, IMF, để không nhầm lẫn về thể chế.",
  "Trước hết là kiến thức. Kinh tế vĩ mô, chính sách tiền tệ, các chỉ số giá tiêu dùng, giá sản xuất, tổng sản phẩm quốc nội. Và cấu trúc của những định chế tài chính lớn, để không bao giờ nhầm lẫn về thể chế."),
 ("Rồi đến thị trường tài chính: hàng hóa phái sinh, chứng khoán, trái phiếu, quỹ đầu tư chỉ số; cùng tư duy liên ngành về trí tuệ nhân tạo, an ninh mạng, địa chính trị.", None),
 ("Về kỹ năng: khai thác và kiểm chứng dữ liệu từ nguồn sơ cấp, tư duy hệ thống, ngoại ngữ chuyên ngành, và “phiên dịch” ngôn ngữ học thuật sang văn phong báo chí.",
  "Về kỹ năng. Khai thác và kiểm chứng dữ liệu từ nguồn sơ cấp, tư duy hệ thống, ngoại ngữ chuyên ngành, và phiên dịch ngôn ngữ học thuật sang văn phong báo chí."),
 ("Cuối cùng, là mạng lưới chuyên gia uy tín và đạo đức nghề nghiệp nghiêm ngặt.", None),
 ("Bởi mỗi dòng tin kinh tế có thể tác động trực tiếp đến tâm lý thị trường, và tài sản của hàng triệu nhà đầu tư.", None),
],
'tai-lieu': [
 ("Một phiên vàng giảm. Hai bài báo. Hai lăng kính.", None),
 ("Tiểu luận dựa trên bài của tác giả Song Anh trên Báo Lao Động, và tác giả Điệp Vũ trên VnEconomy.",
  f"Tiểu luận dựa trên bài của tác giả Song Anh trên Báo Lao Động, và tác giả Điệp Vũ trên {VN}."),
 ("Cảm ơn bạn đã lắng nghe.", None),
],
}

voice = PiperVoice.load(os.path.join(HERE, 'voice', 'vi_VN-vais1000-medium.onnx'))
cfg = SynthesisConfig(length_scale=1.08, noise_scale=0.6, noise_w_scale=0.8) if SynthesisConfig else None
os.makedirs(OUT, exist_ok=True)
tmp = os.path.join(HERE, 'tmp'); os.makedirs(tmp, exist_ok=True)
GAP, LEAD = 0.42, 0.35
cues = {}
for cid, lines in S.items():
    frames, rate, t, cl = [], None, LEAD, []
    for i, (disp, spoken) in enumerate(lines):
        p = os.path.join(tmp, f'{cid}-{i}.wav')
        with wave.open(p, 'wb') as wf:
            if cfg: voice.synthesize_wav(spoken or disp, wf, syn_config=cfg)
            else: voice.synthesize_wav(spoken or disp, wf)
        with wave.open(p, 'rb') as rf:
            rate = rf.getframerate(); data = rf.readframes(rf.getnframes()); n = rf.getnframes()
        if not frames: frames.append(b'\x00\x00' * int(rate * LEAD))
        frames.append(data)
        d = n / rate
        cl.append([round(t, 2), round(t + d, 2), disp])
        t += d
        gap = GAP * (1.6 if disp.endswith('?') or i == len(lines) - 1 else 1)
        frames.append(b'\x00\x00' * int(rate * gap)); t += gap
    raw = os.path.join(tmp, f'{cid}.wav')
    with wave.open(raw, 'wb') as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(rate); wf.writeframes(b''.join(frames))
    mp3 = os.path.join(OUT, f'{cid}.mp3')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af',
                    'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=120,loudnorm=I=-16:TP=-1.5:LRA=7',
                    '-ar', '44100', '-ac', '1', '-b:a', '80k', mp3], check=True)
    cues[cid] = {'dur': round(t, 2), 'cues': cl}
    print(cid, round(t, 1), 's')
json.dump(cues, open(os.path.join(OUT, 'cues.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('total', round(sum(c['dur'] for c in cues.values()) / 60, 2), 'min')
