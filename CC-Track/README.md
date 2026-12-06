# CC-Track — เตรียมสอบ ISC2 Certified in Cybersecurity (CC)

> เส้นทางอ่านสอบ **ISC2 CC** โดยใช้บทเรียน L1–100 ใน repo นี้ + เนื้อหาเสริมที่ยังไม่มีในบทเรียน (physical security, คำศัพท์, ข้อสอบฝึก) · สรุปจากสไลด์คอร์ส CC ทั้ง 5 Domain ที่ได้รับมา และเทียบกับ exam outline ของ ISC2

## ข้อมูลการสอบ (ตามสไลด์คอร์ส)

| หัวข้อ | รายละเอียด |
|---|---|
| จำนวนข้อ / เวลา | 100 ข้อ / 2 ชั่วโมง (เฉลี่ย ~72 วินาทีต่อข้อ) |
| รูปแบบ | ปรนัย (multiple choice) สอบที่ศูนย์ Pearson VUE |
| เกณฑ์ผ่าน | 700 จาก 1000 คะแนน |
| ก่อนสอบ | ต้องยอมรับ **ISC2 Code of Ethics** |

> ⚠️ ISC2 ปรับรูปแบบ/outline ข้อสอบเป็นระยะ — **ตรวจ isc2.org ก่อนสมัครสอบเสมอ** (จำนวนข้อ เวลา ภาษา และ outline อาจเปลี่ยน)

## น้ำหนัก 5 Domain และบทที่ต้องอ่าน

| Domain | น้ำหนัก | อ่านที่ไหน |
|---|---|---|
| **1. Security Principles** | **26%** | [L61](../lessons/L61-security-fundamentals.md) หัวข้อ 2–4 และ 10–12 (CIA, IAAANR, ปัจจัยยืนยันตัวตน, Access Control Model, Risk, Controls, GRC, Policy, Privacy, **Code of Ethics**) |
| **2. BC, DR & Incident Response** | 10% | [L70](../lessons/L70-incident-response-ddos.md) หัวข้อ 2, 7 และ "ISC2 CC — ศัพท์ Incident" · [L93](../lessons/L93-ha-dr.md) หัวข้อ RPO/RTO, DR Site และ "ISC2 CC — BCP Lifecycle" |
| **3. Access Controls** | **22%** | [physical-security.md](physical-security.md) (Physical) · [L56](../lessons/L56-aaa-radius-tacacs.md) "ISC2 CC — ประเภทบัญชี" · [L61](../lessons/L61-security-fundamentals.md) หัวข้อ 10 · [L66](../lessons/L66-8021x-nac-zero-trust.md) (NAC) |
| **4. Network Security** | **24%** | [L02](../lessons/L02-osi-model.md) OSI · [L03](../lessons/L03-tcp-ip-model.md) · [L08](../lessons/L08-ipv4-addressing.md) · [L18](../lessons/L18-ipv6-basics.md) · [L14](../lessons/L14-udp-ports.md) Ports · [L51](../lessons/L51-wireless-basics.md)–[L52](../lessons/L52-wlan-enterprise.md) Wi-Fi · [L63](../lessons/L63-layer2-security.md) · [L64](../lessons/L64-ids-ips.md) ภัยคุกคาม + IDS/IPS · [L62](../lessons/L62-firewall-ngfw.md) · [L67](../lessons/L67-segmentation-dmz.md) DMZ/VLAN/Micro-seg · [L58](../lessons/L58-ipsec-site-to-site.md)–[L59](../lessons/L59-remote-access-vpn.md) VPN · [L73](../lessons/L73-dc-spine-leaf.md) ไฟฟ้า/ดับเพลิง/HVAC · [L78](../lessons/L78-cloud-aws-vpc.md) Cloud models · [L94](../lessons/L94-capacity-cost-vendor.md) MOU/MOA |
| **5. Security Operations** | 18% | [L65](../lessons/L65-crypto-pki.md) Crypto + Data Security · [L68](../lessons/L68-siem-logging.md) Logging/SIEM/DLP · [L95](../lessons/L95-change-itil-documentation.md) Config Mgmt + Policies + Awareness |

ไฟล์ใน CC-Track:
- 📖 [physical-security.md](physical-security.md) — Domain 3 ส่วน Physical Access Controls (ไม่มีในบทเรียนเดิม)
- 🗝️ [vocabulary.md](vocabulary.md) — **คำศัพท์ต้องจำแยกตาม Domain** (อังกฤษ → ไทย → จุดที่ข้อสอบหลอก)
- 📝 [practice-questions.md](practice-questions.md) — ข้อสอบฝึก 40 ข้อ พร้อมเฉลยและเหตุผล

## แผนอ่าน 3 สัปดาห์ (วันธรรมดา 3–4 ชม. · เสาร์–อาทิตย์ทั้งวัน)

| ช่วง | วันธรรมดา | เสาร์–อาทิตย์ |
|---|---|---|
| **สัปดาห์ 1 — Domain 1 + 2** | L61 ทีละหัวข้อ (วันละ 2 หัวข้อ) + ท่อง vocabulary Domain 1 · L70 / L93 ส่วน CC | ทบทวน D1–D2 ทั้งหมด · ทำข้อสอบฝึกข้อ 1–16 · จดคำที่ตอบผิด |
| **สัปดาห์ 2 — Domain 3 + 4** | physical-security.md · L56 · L02/L03/L14 (OSI, ports) · L64 ภัยคุกคาม | L73/L78/L94 ส่วน CC · Wi-Fi · DMZ/VPN · ทำข้อ 17–32 |
| **สัปดาห์ 3 — Domain 5 + ทบทวน** | L65/L68/L95 ส่วน CC · ท่อง vocabulary ทุก Domain | ทำข้อสอบฝึกครบ 40 ข้อ + ข้อสอบฝึกทางการของ ISC2 · ทบทวนเฉพาะจุดอ่อน |

> 🎯 เกณฑ์พร้อมสอบ: ทำข้อสอบฝึกได้ **≥ 80% สองรอบติดกัน** และอธิบายศัพท์ใน vocabulary.md ได้ทุกคำโดยไม่เปิดดู

## เทคนิคทำข้อสอบ (จากสไลด์คอร์ส)

1. อ่านโจทย์หาคำสำคัญ **MOST / BEST / LEAST / FIRST / PRIMARY** — หลายตัวเลือกอาจ "ถูก" แต่ต้องเลือกที่ **ดีที่สุด**
2. ตัดตัวเลือกที่ผิดชัดเจนก่อน แล้วเลือกจากที่เหลือตามบริบท
3. คิดแบบ **ผู้บริหาร/ผู้จัดการความเสี่ยง** ไม่ใช่แบบช่างเทคนิค — คนมาก่อนทรัพย์สิน นโยบายมาก่อนเครื่องมือ
4. ข้อง่ายใช้ ~60–70 วินาที ข้อยาก ~90–120 วินาที · ตัดสินใจแล้วไปต่อ อย่าย้อนกลับบ่อย
5. ถ้าเจอข้อจรรยาบรรณ ให้ยึดลำดับ Canon 1 → 4
