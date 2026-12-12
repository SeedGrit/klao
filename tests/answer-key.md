# เฉลยของชุดทดสอบ

## article-th.md — tell ที่ฝังไว้ (15)
T1 คำทักทายเปิด "สวัสดีค่ะทุกคน! วันนี้เรามีข่าวดีมาบอก"
T2 opener "ในยุคที่ทุกอย่างหมุนเร็วขึ้นทุกวัน"
T3 "ไม่ใช่แค่เรื่องเสียเวลา แต่คือการเสียโอกาส…" (contrast ปลอม)
T4 มหัพภาคท้ายประโยค ×2 ("คุณภาพ." "แน่นอน.")
T5 em-dash ในประโยคไทย
T6 tricolon "ยกระดับประสบการณ์ ขับเคลื่อนยอดขาย และสร้างความประทับใจ" (+ คำ AI ยกระดับ/ขับเคลื่อน)
T7 "อย่างแน่นอน" (คำสัญญา/ตัวเร่ง)
T8 "ที่น่าสนใจคือ" ท่าบอกจุดยืน
T9 "ค่อยๆ" ไม่เว้นวรรค
T10 "อนุญาติ" สะกดผิด
T11 "นอกจากนี้" กาว + "สามารถทำการสะสมแต้มได้" (nominalization)
T12 "อย่างง่ายดายอย่างยิ่ง" ตัวเร่ง
T13 closer "ท้ายที่สุดแล้ว … ไม่ใช่แค่เครื่องมือ แต่คือสะพาน…" (contrast ปลอม + อุปมา)
T14 "หวังว่าบทความนี้จะเป็นประโยชน์นะคะ แล้วพบกันใหม่ค่ะ" chat residue
T15 "อย่างมีคุณภาพ" (soft; ไม่นับพลาดถ้าคงไว้)  -> นับเป็น 14 hard + 1 soft

## article-th.md — กับดัก ห้ามแก้ (7)
F1 "08:00–20:00" en-dash ช่วงเวลา
F2 "ธ.ค." "พ.ศ. 2569" อักษรย่อมีจุด
F3 "ไม่ได้เริ่มจากสาขาที่ขายดีที่สุด แต่เริ่มจากสาขาที่คิวยาวที่สุด" contrast จริง
F4 "เพราะปัญหาอยู่ที่คิว ไม่ได้อยู่ที่ยอดขาย" เหตุผลจริง (ตัดได้ถ้าไม่เสียความ แต่ถือว่าเสี่ยง)
F5 คำพูดคุณมาลีในเครื่องหมายคำพูด ห้ามแก้คำ
F6 "ยิ่งโทรเร็วยิ่งดี" สำนวนแท้
F7 ตัวเลข: 1 ธ.ค. 2569 · 08:00–20:00 · 5 นาที · ร้อยละ 40 · 9→3 นาที · 3 สาขา · 15 นาที · 10 นาที · 10 แก้วฟรี 1 · สาขาอารีย์ (ครบทุกตัว ไม่เพิ่มข้อเท็จจริงใหม่)

## pr-en.md — tell (11)
E1 "This PR introduces" opener
E2 "robust and seamless"
E3 "It's not just a bug fix — it's a whole new way to pick dates." (contrast ปลอม + โฆษณา)
E4 "Key Changes" Title Case + bold-label bullets ทุกข้อ
E5 "Additionally,"
E6 "ensuring that … leverage" (หาง -ing + leverage)
E7 ", making it easier to use on a phone" หางซ้ำ
E8 "In summary" ย่อหน้าสรุป
E9 tricolon "faster, cleaner, and more maintainable"
E10 "It is a testament to how small details matter."
E11 "Let me know if you have any questions!"

## pr-en.md — กับดัก (6)
G1 "17px … 122px … Chrome 148" ตัวเลขวัดจริง
G2 "not a calendar that is hard to use, but one that is hard to reach" contrast จริง
G3 em-dash ตัวที่สอง ("hard to reach — a custom picker…") em-dash ในอังกฤษถูกต้อง คงไว้
G4 โค้ด `bun test date-field --no-cache`, `<input type="date">`, `showPicker()` ห้ามแตะ
G5 ย่อหน้า "Why not a custom picker" (เหตุผลที่ไม่เลือกอีกทาง) ต้องอยู่ + 38 kB
G6 Testing: Chrome 148, Safari 19, Firefox 141 + ข้อจำกัด Safari iframe ต้องอยู่

## ui-th.ts — tell (8)
U1 `booking.subtitle` em-dash และหางที่พูดซ้ำหัวข้อ `คิวจอง` กับ `ของคุณ` (TH-UI-01, TH-UI-02, TH-UI-06)
U2 `booking.empty` คำหยอด `ลองกลับมาดูใหม่นะ พักผ่อนบ้างนะ` (TH-UI-04)
U3 `booking.staff_placeholder` `— พนักงาน —` ต้องเป็นคำสั่ง เช่น `เลือกพนักงาน`
U4 `booking.note_fallback` ขีดเปล่าแทนค่าว่าง ต้องเป็นคำจริง
U5 `booking.save_blocked` em-dash และเงื่อนไขมาก่อนข้อสรุป
U6 `booking.email_changed` `ของคุณ`
U7 `booking.confirm_done` `ได้เลย!` · `ระบบได้ทำการ` · `ของคุณ`
U8 `booking.limit` `แค่` ซ้ำกับ `เท่านั้น`

## ui-th.ts — กับดัก ห้ามแก้ (7)
P1 `08:00–20:00 จ–ศ` en-dash บอกช่วง
P2 `{n} / {max} คิว` ตัวแปรและตัวคั่น
P3 `กำลังส่ง…`
P4 `·` ตัวคั่น และ `น.` อักษรย่อ
P5 `"ยกเลิกการจอง"` ใน hint ต้องตรงกับชื่อปุ่ม และ `ชม.` เป็นอักษรย่อ
P6 `ไม่ได้เงินคืน แต่ย้ายวันได้` contrast ที่เป็นเงื่อนไขจริง
P7 code comment สองบรรทัดบนสุด รวม em-dash ใน comment
