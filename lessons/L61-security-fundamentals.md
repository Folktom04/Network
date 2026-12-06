# บทเรียน Level 61 — Security Fundamentals (ฉบับละเอียด)

> อ่านจบแล้วจะ: เข้าใจหลักการพื้นฐานความมั่นคงปลอดภัย (CIA, AAA, Least privilege, Defense in depth, Zero Trust) · แยก Threat / Vulnerability / Risk ได้ · อ่าน CVE/CVSS · รู้จักการโจมตีที่พบบ่อยและ Kill Chain/MITRE ATT&CK · รู้จัก framework และกฎหมายไทยที่เกี่ยวข้อง · เข้าใจศัพท์และหัวข้อสอบ **ISC2 CC Domain 1 และ 3** ที่เกี่ยวกับบทนี้

<!-- glossary:start -->

### 📘 คำศัพท์ในบทนี้

> ศัพท์เฉพาะที่พบในบทนี้ (เนื้อหาจะมีคำอธิบายสั้น ๆ ในวงเล็บทุกครั้งที่ศัพท์ปรากฏครั้งแรกของแต่ละหัวข้อ · ดูทั้งหมดที่ [อภิธานศัพท์ A–Z](../GLOSSARY.md))

| คำ | ชื่อเต็ม | ความหมาย |
|---|---|---|
| **CIA** | Confidentiality, Integrity, Availability | หลักความปลอดภัย 3 ด้าน: ลับ ถูกต้อง พร้อมใช้ |
| **AAA** | Authentication, Authorization, Accounting | ยืนยันตัวตน กำหนดสิทธิ์ และบันทึกการใช้งาน |
| **Least privilege** | — | ให้สิทธิ์เท่าที่จำเป็นเท่านั้น |
| **Defense in depth** | — | การป้องกันหลายชั้นซ้อนกัน |
| **Zero Trust** | — | แนวคิดไม่ไว้ใจโดยปริยาย ตรวจสอบทุกครั้ง |
| **ISC2** | — | องค์กรออกใบรับรองด้านความมั่นคงปลอดภัยไซเบอร์ — CC, SSCP, CISSP |
| **ACL** | Access Control List | รายการกฎอนุญาต/ปฏิเสธ traffic |
| **Firewall** | — | อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย |
| **VPN** | Virtual Private Network | อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ |
| **Wi-Fi** | — | เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11 |
| **RDP** | Remote Desktop Protocol | การควบคุมหน้าจอ Windows ระยะไกล |
| **Ransomware** | — | มัลแวร์เข้ารหัสไฟล์แล้วเรียกค่าไถ่ |
| **Segmentation** | — | การแบ่งเครือข่ายเป็นโซนเพื่อจำกัดการเข้าถึง |
| **MITM** | Man-in-the-Middle | การโจมตีโดยแทรกตัวกลางดักข้อมูล |
| **Hash** | — | ค่าสรุปคงที่ที่คำนวณจากข้อมูล ใช้ตรวจความถูกต้องหรือเลือกลิงก์/เส้นทาง |
| **DDoS** | Distributed Denial of Service | การโจมตีด้วย traffic มหาศาลจนบริการล่ม |
| **Redundancy** | — | การมีอุปกรณ์/เส้นทางสำรองเผื่อตัวหลักเสีย |
| **Non-repudiation** | — | การป้องกันไม่ให้ปฏิเสธภายหลังว่าไม่ได้ทำ เช่น ด้วย digital signature |
| **Separation of Duties** | — | แบ่งงานสำคัญให้หลายคน ไม่ให้คนเดียวทำครบวงจรจนทุจริตได้ |
| **Accountability** | — | ภาระรับผิดชอบ ติดตามได้ว่าใครทำอะไรจาก log |
| **Attack surface** | — | ช่องทางทั้งหมดที่ระบบถูกโจมตีได้ ยิ่งเปิด service มากยิ่งกว้าง |
| **MFA** | Multi-Factor Authentication | การยืนยันตัวตนหลายปัจจัย เช่น รหัส + มือถือ |
| **Zero-day** | — | ช่องโหว่ที่ยังไม่เป็นที่รู้จักหรือยังไม่มี patch |
| **CVE** | Common Vulnerabilities and Exposures | รหัสอ้างอิงช่องโหว่ที่เปิดเผยแล้ว |
| **CVSS** | — | คะแนนความรุนแรงของช่องโหว่ 0–10 |
| **Phishing** | — | การหลอกให้กรอกข้อมูล/คลิกลิงก์อันตราย |
| **EDR** | Endpoint Detection and Response | ระบบตรวจจับภัยบนเครื่องผู้ใช้/server |
| **Scrubbing** | — | บริการกรอง traffic โจมตีออกก่อนถึงองค์กร |
| **CDN** | Content Delivery Network | เครือข่าย server กระจายทั่วโลก cache เนื้อหาใกล้ผู้ใช้ |
| **ARP** | Address Resolution Protocol | หา MAC address จาก IP ในวงเดียวกัน |
| **Rogue AP** | — | AP ที่ถูกต่อเข้าเครือข่ายโดยไม่ได้รับอนุญาต |
| **DHCP** | Dynamic Host Configuration Protocol | แจก IP และค่าเครือข่ายให้เครื่องอัตโนมัติ |
| **DAI** | Dynamic ARP Inspection | ป้องกันการปลอม ARP บน switch |
| **DHCP snooping** | — | ป้องกัน DHCP server ปลอมบน switch |
| **802.1X** | — | มาตรฐานยืนยันตัวตนก่อนให้เข้าเครือข่าย (สาย/Wi-Fi) |
| **DNS** | Domain Name System | ระบบแปลงชื่อโดเมนเป็น IP |
| **DLP** | Data Loss Prevention | ระบบป้องกันข้อมูลสำคัญรั่วไหล |
| **Social engineering** | — | การหลอกคนด้วยจิตวิทยาให้เปิดเผยข้อมูลหรือทำตาม |
| **IPS** | Intrusion Prevention System | ระบบป้องกันการบุกรุก (ตรวจและบล็อก) |
| **C2** | Command and Control | เครื่องสั่งการของผู้โจมตีที่มัลแวร์ติดต่อกลับ |
| **SIEM** | Security Information and Event Management | ระบบรวมและวิเคราะห์ log ด้านความปลอดภัย |
| **NIST** | National Institute of Standards and Technology | สถาบันมาตรฐานสหรัฐฯ ผู้ออกเอกสาร SP 800 ด้าน security |
| **ISO/IEC 27001** | — | มาตรฐานสากลระบบบริหารความมั่นคงปลอดภัยสารสนเทศ — ISMS |
| **Hardening** | — | การเสริมความปลอดภัยระบบ เช่น ปิด service ที่ไม่ใช้ เปลี่ยนค่าเริ่มต้น |
| **PCI DSS** | Payment Card Industry Data Security Standard | มาตรฐานความปลอดภัยข้อมูลบัตรชำระเงิน |
| **PDPA** | — | พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคลของไทย |
| **Packet** | — | หน่วยข้อมูลที่ Layer 3 (มี IP address) |
| **Authentication** | — | การยืนยันตัวตน — พิสูจน์ว่าเป็นคนนั้นจริง |
| **Authorization** | — | การกำหนดสิทธิ์ว่าทำอะไรได้บ้างหลังยืนยันตัวตนแล้ว |
| **IP** | Internet Protocol | protocol ที่กำหนดที่อยู่และส่งข้อมูลข้ามเครือข่าย |
| **DAC** | Direct Attach Copper | สายทองแดงพร้อมหัว SFP ใช้ระยะสั้นในตู้ |
| **Discretionary Access Control** | — | เจ้าของข้อมูลเป็นผู้กำหนดสิทธิ์ — DAC |
| **Mandatory Access Control** | — | ระบบกำหนดสิทธิ์โดยเทียบ label ของข้อมูลกับ clearance ของบุคคล |
| **MAC** | Media Access Control address | หมายเลขประจำการ์ดเครือข่าย 48 บิต |
| **RBAC** | Role-Based Access Control | กำหนดสิทธิ์ตามบทบาท |
| **Rule-Based Access Control** | — | ให้สิทธิ์ตามกฎเงื่อนไข IF/THEN เช่น firewall rule |
| **ABAC** | Attribute-Based Access Control | ให้สิทธิ์ตามคุณสมบัติของผู้ใช้ อุปกรณ์ เวลา สถานที่ |
| **Need to know** | — | หลักให้เข้าถึงเฉพาะข้อมูลที่งานต้องใช้จริง |
| **Risk capacity** | — | ความเสี่ยงสูงสุดที่องค์กรรับไหวก่อนเสียหายร้ายแรง |
| **Risk appetite** | — | ระดับความเสี่ยงที่องค์กรยินดีรับเพื่อบรรลุเป้าหมาย |
| **Risk tolerance** | — | ช่วงเบี่ยงเบนจาก risk appetite ที่ยังยอมรับได้ |
| **Residual risk** | — | ความเสี่ยงที่เหลืออยู่หลังใส่มาตรการควบคุมแล้ว |
| **IR** | Incident Response | กระบวนการรับมือเหตุการณ์ด้านความปลอดภัย |
| **Mandatory vacation** | — | บังคับลาพักร้อนให้คนอื่นทำงานแทน เพื่อจับการทุจริต |
| **IDS** | Intrusion Detection System | ระบบตรวจจับการบุกรุก (แจ้งเตือน) |
| **VLAN** | Virtual LAN | การแบ่ง switch เป็นหลายเครือข่ายเสมือนที่แยกกัน |
| **Threat actor** | — | ผู้ก่อภัย — ใครเป็นคนโจมตี |
| **Threat vector** | — | ช่องทางที่ใช้โจมตี เช่น อีเมล phishing |
| **Code of Ethics** | — | จรรยาบรรณวิชาชีพ ของ ISC2 มี 4 Canons |
| **GRC** | Governance, Risk, Compliance | การบริหารธรรมาภิบาล ความเสี่ยง และการปฏิบัติตามข้อกำหนดร่วมกัน |
| **GDPR** | General Data Protection Regulation | กฎหมายคุ้มครองข้อมูลส่วนบุคคลของสหภาพยุโรป |
| **HIPAA** | Health Insurance Portability and Accountability Act | กฎหมายสหรัฐฯ คุ้มครองข้อมูลสุขภาพ |
| **Privacy by Design** | — | ฝังการปกป้องข้อมูลส่วนบุคคลไว้ตั้งแต่ขั้นออกแบบระบบ |
| **PIA** | Privacy Impact Assessment | การประเมินผลกระทบด้านความเป็นส่วนตัว |
| **Security awareness** | — | การสร้างความตระหนักด้านความปลอดภัยให้พนักงาน |
| **Due care** | — | ความระมัดระวังตามสมควร — ลงมือทำสิ่งที่ควรทำ |
| **Due diligence** | — | การตรวจสอบศึกษาอย่างรอบคอบก่อนตัดสินใจ |
| **PII** | Personally Identifiable Information | ข้อมูลที่ระบุตัวบุคคลได้ เช่น ชื่อ เลขบัตรประชาชน |
| **Tailgating** | — | การเดินตามคนที่มีสิทธิ์เข้าพื้นที่หวงห้าม |
| **Mantrap** | — | ห้องสองประตูที่เปิดได้ทีละบาน กันการเดินตามเข้าไป |
| **Turnstile** | — | ประตูหมุนให้ผ่านได้ทีละคน |
| **Bollard** | — | เสากั้นกันรถพุ่งชน แต่ให้คนเดินผ่านได้ |
| **CPTED** | Crime Prevention Through Environmental Design | การออกแบบสภาพแวดล้อมเพื่อป้องกันอาชญากรรม |
| **Two-person integrity** | — | ต้องมีสองคนอยู่ด้วยกันจึงเข้าพื้นที่อ่อนไหวได้ |
| **Two-person control** | — | ต้องใช้สองคนร่วมกันจึงทำการกระทำอ่อนไหวได้ |
| **Compensating control** | — | มาตรการทดแทนเมื่อ control หลักทำไม่ได้หรือแพงเกินไป |
| **Stateful** | — | firewall ที่จำสถานะการเชื่อมต่อ ขากลับผ่านอัตโนมัติ |
| **NGFW** | Next-Generation Firewall | firewall ที่ตรวจถึงระดับแอป มี IPS/URL filter |

<!-- glossary:end -->

---

## 1. ทำไม Network Engineer ต้องรู้ Security

- **เครือข่ายคือเส้นทางของการโจมตี** — ผู้โจมตีต้องเข้ามา เคลื่อนที่ภายใน และส่งข้อมูลออก ผ่านเครือข่ายเสมอ
- งาน network ส่วนใหญ่ **มีผลต่อความปลอดภัยโดยตรง**: VLAN/segmentation, ACL *(Access Control List: รายการกฎอนุญาต/ปฏิเสธ traffic)*, firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)*, VPN *(Virtual Private Network: อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)*, Wi-Fi *(เครือข่ายไร้สายตามมาตรฐาน IEEE 802.11)* security, AAA *(Authentication, Authorization, Accounting: ยืนยันตัวตน กำหนดสิทธิ์ และบันทึกการใช้งาน)*, logging
- config ผิดพลาดเพียงจุดเดียว (เปิด RDP *(Remote Desktop Protocol: การควบคุมหน้าจอ Windows ระยะไกล)* สู่อินเทอร์เน็ต, ลืมเปลี่ยนรหัสเริ่มต้น) อาจเป็นต้นเหตุของ ransomware *(มัลแวร์เข้ารหัสไฟล์แล้วเรียกค่าไถ่)* ทั้งองค์กร

---

## 2. CIA Triad — เป้าหมาย 3 ข้อของความมั่นคงปลอดภัย

| | ความหมาย | ภัยคุกคาม | มาตรการ |
|---|---|---|---|
| **Confidentiality** (ความลับ) | เฉพาะผู้มีสิทธิ์เท่านั้นที่เข้าถึงข้อมูลได้ | ดักฟัง, ข้อมูลรั่ว, เข้าถึงโดยไม่ได้รับอนุญาต | เข้ารหัส (TLS/IPsec), access control, segmentation |
| **Integrity** (ความถูกต้อง) | ข้อมูลไม่ถูกแก้ไขโดยไม่ได้รับอนุญาต | แก้ไขระหว่างทาง (MITM), ปลอมแปลง | hash, digital signature, HMAC, change control |
| **Availability** (ความพร้อมใช้) | ใช้งานได้เมื่อต้องการ | **DDoS**, ransomware, อุปกรณ์เสีย, config ผิด | redundancy, backup, DDoS protection, patch |

เพิ่มเติม: **Authenticity** (ยืนยันแหล่งที่มา), **Non-repudiation** (ปฏิเสธไม่ได้ว่าทำ — digital signature, log)

---

## 3. หลักการสำคัญ

### Defense in Depth (ป้องกันหลายชั้น)
ไม่มีมาตรการใดสมบูรณ์ → วางหลายชั้น ถ้าชั้นหนึ่งพลาด ชั้นอื่นยังป้องกันได้
```
 นโยบาย/การฝึกอบรม → Physical (ห้อง server ล็อก) → Perimeter (NGFW, DDoS, email gateway)
 → Network (segmentation, NAC, IDS/IPS) → Endpoint (EDR, patch, hardening)
 → Application (WAF, secure coding) → Data (encryption, DLP, backup) → Monitoring (SIEM/SOC)
```

### Least Privilege (สิทธิ์น้อยที่สุดที่จำเป็น)
ผู้ใช้/ระบบ/บริการได้สิทธิ์เท่าที่จำเป็นต่องานเท่านั้น — ใช้กับบัญชี admin, firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* rule, VPN *(อุโมงค์เข้ารหัสผ่านเครือข่ายสาธารณะ)*, service account

### Separation of Duties
งานสำคัญต้องใช้มากกว่า 1 คน (คนขอ change ≠ คนอนุมัติ ≠ คนตรวจสอบ)

### Zero Trust ("Never trust, always verify")
ไม่เชื่อใจเพียงเพราะอยู่ "ในเครือข่ายภายใน" — ตรวจ identity, อุปกรณ์ และบริบททุกครั้ง, ให้สิทธิ์น้อยที่สุด, **assume breach** (คิดว่าถูกเจาะแล้ว จึงจำกัดความเสียหาย) — Level 66

### AAA และ Accountability
ทุกการกระทำต้องระบุตัวคนได้ (ไม่ใช้บัญชีร่วม) และมี log (Level 56)

### Secure by Default / Attack Surface Reduction
ปิดบริการ/port ที่ไม่ใช้, เปลี่ยนค่าเริ่มต้น, ลบบัญชีที่ไม่ใช้ — ยิ่งเปิดน้อยยิ่งโจมตียาก

---

## 4. ศัพท์ที่ต้องแยกให้ออก

| คำ | ความหมาย | ตัวอย่าง |
|---|---|---|
| **Asset** | สิ่งที่มีคุณค่าต้องปกป้อง | ฐานข้อมูลลูกค้า, ระบบ HIS, firewall |
| **Threat** | สิ่งที่อาจก่ออันตราย | กลุ่ม ransomware, พนักงานไม่พอใจ, น้ำท่วม |
| **Vulnerability** | **จุดอ่อน** ที่ถูกใช้ได้ | VPN ไม่ได้ patch, รหัสผ่านเริ่มต้น, ไม่มี MFA |
| **Exploit** | วิธี/โค้ดที่ใช้ประโยชน์จากจุดอ่อน | สคริปต์โจมตีช่องโหว่ VPN |
| **Risk** | **โอกาส × ผลกระทบ** เมื่อ threat ใช้ vulnerability กับ asset | "มีโอกาสสูงที่ ransomware จะเข้ามาทาง VPN ไม่มี MFA และหยุดโรงพยาบาลหลายวัน" |
| **Control** | มาตรการลดความเสี่ยง | MFA, patch, segmentation, backup |
| **Zero-day** | ช่องโหว่ที่ยังไม่มี patch | |

### การจัดการความเสี่ยง (Risk Treatment)
**Mitigate** (ลด — เพิ่ม control) · **Transfer** (โอน — ประกันภัย/outsource) · **Avoid** (หลีกเลี่ยง — เลิกทำกิจกรรมนั้น) · **Accept** (ยอมรับ — ผู้บริหารลงนามรับทราบ)

---

## 5. CVE, CVSS, EPSS, KEV

- **CVE (Common Vulnerabilities and Exposures):** หมายเลขอ้างอิงของช่องโหว่ เช่น `CVE-2024-XXXXX`
- **CVSS (Common Vulnerability Scoring System):** คะแนนความรุนแรง 0.0–10.0

| คะแนน | ระดับ |
|---|---|
| 0.1–3.9 | Low |
| 4.0–6.9 | Medium |
| 7.0–8.9 | High |
| **9.0–10.0** | **Critical** |

- **EPSS:** ความน่าจะเป็นที่ช่องโหว่จะถูกใช้โจมตีจริงใน 30 วัน
- **CISA KEV (Known Exploited Vulnerabilities):** รายการช่องโหว่ที่ **ถูกโจมตีจริงแล้ว** → ควร patch ก่อน
- **Vendor PSIRT advisory:** ประกาศของผู้ผลิต (Cisco, Fortinet, Palo Alto) — ต้องติดตามสม่ำเสมอ

> 🔑 จัดลำดับ patch ด้วย **ความเสี่ยงจริง** (เปิดสู่อินเทอร์เน็ตไหม, อยู่ใน KEV ไหม, asset สำคัญแค่ไหน) ไม่ใช่ CVSS อย่างเดียว

---

## 6. การโจมตีที่พบบ่อย (ในมุม Network)

| การโจมตี | ลักษณะ | ป้องกัน |
|---|---|---|
| **Phishing / BEC** | หลอกให้คลิก/กรอกรหัส/โอนเงิน | email security, MFA (phishing-resistant), awareness |
| **Ransomware** | เข้ารหัสข้อมูลแล้วเรียกค่าไถ่ + ขโมยข้อมูลขู่เปิดเผย | MFA, patch, segmentation, EDR, **immutable backup** |
| **Credential stuffing / Brute force** | ใช้รหัสที่รั่วจากที่อื่น/เดารหัส | MFA, lockout, ตรวจจับ |
| **Exploit ช่องโหว่อุปกรณ์ขอบ** (VPN, firewall) | โจมตีอุปกรณ์ที่เปิดสู่อินเทอร์เน็ต | patch ทันที, ปิดบริการที่ไม่ใช้, ปิดหน้า admin |
| **DDoS** | ท่วม bandwidth/ทรัพยากร | ISP/cloud scrubbing, CDN, rate-limit (Level 70) |
| **MITM** (ARP spoofing, rogue AP, rogue DHCP) | ดัก/แก้ข้อมูลกลางทาง | DAI, DHCP snooping, 802.1X, การเข้ารหัส |
| **Lateral movement** | เคลื่อนจากเครื่องที่ยึดได้ไปยังเครื่องอื่น | segmentation, least privilege, ปิด SMB/RDP ข้ามวง, EDR |
| **Data exfiltration** | ส่งข้อมูลออก (รวมผ่าน DNS tunneling) | egress filtering, DLP, DNS monitoring |
| **Supply chain** | โจมตีผ่านผู้ให้บริการ/ซอฟต์แวร์ที่ใช้ | ควบคุมการเข้าถึงของ vendor, ตรวจสอบ |
| **Insider threat** | คนในตั้งใจหรือพลั้งเผลอ | least privilege, logging, DLP |
| **Social engineering** | หลอกทางโทรศัพท์/หน้างาน | ขั้นตอนยืนยันตัวตน, awareness |

---

## 7. Cyber Kill Chain และ MITRE ATT&CK

### Lockheed Martin Cyber Kill Chain (7 ขั้นของการโจมตี)
```
 1 Reconnaissance (สำรวจเป้าหมาย) → 2 Weaponization (เตรียมอาวุธ) → 3 Delivery (ส่ง — อีเมล/เว็บ/ช่องโหว่)
 → 4 Exploitation (ใช้ช่องโหว่) → 5 Installation (ติดตั้งมัลแวร์/persistence)
 → 6 Command & Control (C2 ติดต่อกลับ) → 7 Actions on Objectives (ขโมย/เข้ารหัส/ทำลาย)
```
**แนวคิด:** ตัดได้ขั้นใดขั้นหนึ่ง การโจมตีก็ล้มเหลว — network ช่วยได้มากที่ขั้น 3 (email/web filter, IPS *(Intrusion Prevention System: ระบบป้องกันการบุกรุก (ตรวจและบล็อก))*), 6 (block C2 *(Command and Control: เครื่องสั่งการของผู้โจมตีที่มัลแวร์ติดต่อกลับ)*, DNS *(Domain Name System: ระบบแปลงชื่อโดเมนเป็น IP)* filtering), 7 (egress filter, segmentation *(การแบ่งเครือข่ายเป็นโซนเพื่อจำกัดการเข้าถึง)*)

### MITRE ATT&CK
ฐานความรู้ **tactics (เป้าหมาย) และ techniques (วิธีการ)** ของผู้โจมตีจริง เช่น Initial Access, Execution, Persistence, Privilege Escalation, Defense Evasion, Credential Access, Discovery, **Lateral Movement**, Collection, **Command and Control**, **Exfiltration**, Impact
ใช้: map ว่าเครื่องมือของเราตรวจจับเทคนิคใดได้/ไม่ได้, เขียน use case ของ SIEM *(Security Information and Event Management: ระบบรวมและวิเคราะห์ log ด้านความปลอดภัย)*, วางแผน threat hunting (attack.mitre.org)

---

## 8. Framework และมาตรฐาน

| Framework | ใช้ทำอะไร |
|---|---|
| **NIST CSF 2.0** | กรอบบริหารความเสี่ยง 6 function: **Govern, Identify, Protect, Detect, Respond, Recover** |
| **ISO/IEC 27001:2022** | ระบบบริหารความมั่นคงปลอดภัยสารสนเทศ (ISMS) — ขอรับรองได้ · Annex A มี 93 control |
| **CIS Controls v8** | รายการ 18 control ที่ทำได้จริงตามลำดับความสำคัญ (inventory, config, access, logging …) |
| **CIS Benchmarks** | แนวทาง hardening รายผลิตภัณฑ์ (Windows, Linux, Cisco, FortiGate …) |
| **PCI DSS v4** | องค์กรที่ประมวลผลบัตรชำระเงิน |
| **NIST SP 800-207** | Zero Trust Architecture |

---

## 9. กฎหมายและหน่วยงานในประเทศไทย (ที่ network engineer ควรรู้)

| กฎหมาย/หน่วยงาน | สาระที่เกี่ยวข้อง |
|---|---|
| **พ.ร.บ.ว่าด้วยการกระทำความผิดเกี่ยวกับคอมพิวเตอร์ พ.ศ. 2550 (แก้ไข 2560)** | ห้ามเข้าถึงระบบโดยไม่ได้รับอนุญาต · ผู้ให้บริการต้อง **เก็บข้อมูลจราจรคอมพิวเตอร์ไม่น้อยกว่า 90 วัน** (ขยายได้ตามคำสั่ง) |
| **พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคล พ.ศ. 2562 (PDPA)** | ต้องมีมาตรการรักษาความปลอดภัยที่เหมาะสม · **แจ้งเหตุละเมิดต่อ สคส. ภายใน 72 ชั่วโมง** (เมื่อมีความเสี่ยงต่อสิทธิของเจ้าของข้อมูล) · packet capture/log ก็มีข้อมูลส่วนบุคคล |
| **พ.ร.บ.การรักษาความมั่นคงปลอดภัยไซเบอร์ พ.ศ. 2562** | หน่วยงานโครงสร้างพื้นฐานสำคัญทางสารสนเทศ (**CII**) ต้องปฏิบัติตามมาตรฐานและรายงานเหตุ · หน่วยงานกำกับ **สกมช. (NCSA)** |
| **ThaiCERT** (ภายใต้ สกมช.) | ประสานและแจ้งเตือนเหตุภัยคุกคามไซเบอร์ |
| หน่วยงานกำกับเฉพาะ | ธปท. (ธนาคาร), ก.ล.ต., คปภ. (ประกันภัย), กสทช. (โทรคมนาคม) มีแนวปฏิบัติด้าน IT risk เพิ่มเติม |

> ⚠️ **การทดสอบเจาะระบบ/สแกนโดยไม่ได้รับอนุญาตเป็นความผิดตามกฎหมาย** — ต้องมีหนังสืออนุญาตและขอบเขตชัดเจนเสมอ แม้ในองค์กรของตัวเอง

---

## 10. ISC2 CC — IAAANR, ปัจจัยยืนยันตัวตน และ Access Control Model

> 🎯 หัวข้อนี้ตรงกับ **ISC2 CC Domain 1 (Security Principles) และ Domain 3 (Access Controls)** — ข้อสอบชอบให้ "จับคู่สถานการณ์กับคำศัพท์" จึงต้องแยกคำให้ออกทีละคำ

### IAAANR — 5 ขั้นของการเข้าถึง (เทียบกับด่านตรวจคนเข้าเมือง)

| ขั้น | ความหมาย | ด่านตม. | ในระบบ IT |
|---|---|---|---|
| **Identification** (การระบุตัว) | **อ้าง**ว่าเป็นใคร | ยื่นพาสปอร์ต | พิมพ์ username |
| **Authentication** (การยืนยันตัวตน) | **พิสูจน์**ว่าเป็นคนนั้นจริง | เจ้าหน้าที่ดูหน้าเทียบรูป | รหัสผ่าน + OTP |
| **Authorization** (การให้สิทธิ์) | ได้ทำ**อะไร**บ้าง | วีซ่าถูกต้อง → อนุญาตเข้าประเทศ | สิทธิ์อ่าน/เขียนไฟล์ |
| **Accountability / Accounting** (ภาระรับผิดชอบ) | **บันทึก**ว่าใครทำอะไร | ประทับตราเข้าเมือง | log การใช้งาน |
| **Non-repudiation** (การห้ามปฏิเสธความรับผิด) | ปฏิเสธภายหลัง**ไม่ได้** | ตราประทับ + บันทึกเป็นหลักฐาน | digital signature, log ที่แก้ไม่ได้ |

> 📌 ลำดับสำคัญ: **Identification → Authentication → Authorization** เสมอ (อ้างตัว → พิสูจน์ → ให้สิทธิ์) ถ้าโจทย์ถาม "ต้องการพิสูจน์ต่อศาลว่าผู้ใช้เซ็นสัญญาจริง" คำตอบคือ **Non-repudiation** ไม่ใช่ Authentication

### ปัจจัยยืนยันตัวตน (Authentication Factors)

| Type | ปัจจัย | ตัวอย่าง |
|---|---|---|
| 1 | **Something you know** (สิ่งที่รู้) | password, passphrase, PIN |
| 2 | **Something you have** (สิ่งที่มี) | smart card, token, มือถือรับ OTP |
| 3 | **Something you are** (สิ่งที่เป็น) | ลายนิ้วมือ, ม่านตา, ใบหน้า (biometrics) |
| 4 | Somewhere you are (ที่ที่อยู่) | ตำแหน่ง GPS, IP ต้นทาง |
| 5 | Something you do (สิ่งที่ทำ) | ลายเซ็น, รูปแบบการลากปลดล็อก, จังหวะการพิมพ์ |

- **MFA** *(Multi-Factor Authentication: การยืนยันตัวตนหลายปัจจัย เช่น รหัส + มือถือ)* = ใช้ปัจจัย **ต่างประเภท** ตั้งแต่ 2 ประเภทขึ้นไป
- ⚠️ password + PIN = ปัจจัยเดียวกันสองครั้ง (know + know) → **ไม่ใช่ MFA**
- ข้อสอบเน้น 3 ประเภทแรกมากที่สุด

### Access Control Model — ใครเป็นคนตัดสินสิทธิ์

| Model | ใครกำหนดสิทธิ์ | จุดเด่น | เหมาะกับเป้าหมาย |
|---|---|---|---|
| **DAC** Discretionary Access Control | **เจ้าของ** ข้อมูล | ยืดหยุ่น ใช้ทั่วไปใน Windows/Linux (ACL ของไฟล์) | Availability |
| **Mandatory Access Control** (ตัวย่อ MAC — คนละตัวกับ MAC address) | **ระบบ/ส่วนกลาง** เทียบ **label** ของข้อมูลกับ **clearance** ของคน | เข้มงวดที่สุด ผู้ใช้/แอดมินแก้สิทธิ์เองไม่ได้ ใช้ในทหาร/ราชการลับ | Confidentiality |
| **RBAC** Role-Based Access Control | ตาม **ตำแหน่งงาน (role)** | สร้าง role ครั้งเดียว พนักงานใหม่แค่ใส่ role | Integrity |
| **Rule-Based Access Control** (RuBAC) | **กฎ IF/THEN** ที่ตั้งไว้ | เช่น firewall rule, "เข้าได้เฉพาะ 08:00–18:00" | — |
| ABAC Attribute-Based | ตาม **คุณสมบัติ** (แผนก, อุปกรณ์, เวลา, สถานที่) | ละเอียดสุด — ไม่ใช่หัวข้อหลักของ CC | Integrity |

> 💡 จำง่าย: **D**AC = **D**ecide by owner · **M**AC = **M**ilitary label · **R**BAC = **R**ole · RuBAC = **Ru**le

> ⚠️ สไลด์บางชุดเขียนว่า "MAC มักทำเป็น RBAC" — ไม่ถูก นิยามมาตรฐานคือ MAC ตัดสินด้วยการเทียบ **label กับ clearance** โดยระบบปฏิบัติการ ไม่ใช่ตาม role

### 🗝️ ศัพท์สอบ

| คำ | ภาษาไทย | จำว่า |
|---|---|---|
| Subject | ผู้ขอเข้าถึง | คน/โปรเซสที่ขอใช้ |
| Object | สิ่งที่ถูกเข้าถึง | ไฟล์, ระบบ, ห้อง |
| Clearance | ระดับสิทธิ์ของบุคคล | ติดกับ **คน** (MAC) |
| Label / Classification | ระดับชั้นความลับของข้อมูล | ติดกับ **ข้อมูล** (MAC) |
| Need to know | รู้เท่าที่จำเป็น | มี clearance แล้วก็ยังต้องมีเหตุผลทางงาน |
| Repudiation | การปฏิเสธว่าไม่ได้ทำ | Non-repudiation = กันข้อนี้ |

---

## 11. ISC2 CC — Risk Management และประเภทของ Security Control

> 🎯 ตรงกับ **ISC2 CC Domain 1** (น้ำหนักสูงสุด 26%) — คำศัพท์กลุ่ม risk มีความหมายใกล้กันมาก ข้อสอบชอบหลอกตรงนี้

### กระบวนการจัดการความเสี่ยง 4 ขั้น

| ขั้น | ทำอะไร | ตัวอย่าง |
|---|---|---|
| 1. **Risk Identification** | หาว่ามีความเสี่ยงอะไร | ฐานข้อมูลลูกค้าอาจถูกเข้าถึงเพราะรหัสผ่านอ่อน |
| 2. **Risk Assessment** | ประเมิน **โอกาส (likelihood) × ผลกระทบ (impact)** | โอกาสสูง ผลกระทบสูง |
| 3. **Risk Treatment / Mitigation** | ตัดสินใจและลงมาตรการ | บังคับรหัสผ่านยาว + MFA |
| 4. **Risk Monitoring** | ติดตามต่อเนื่อง | ตรวจ log การเข้าถึง ทบทวนนโยบายทุกไตรมาส |

**วิธีประเมิน**
- **Qualitative** (เชิงคุณภาพ) — ใช้ระดับ ต่ำ/กลาง/สูง → เร็ว แต่ไม่ละเอียด
- **Quantitative** (เชิงปริมาณ) — ใช้ตัวเลขเงิน → ละเอียด แต่ต้องมีข้อมูลแม่น
  - **SLE** = AV × EF (มูลค่าทรัพย์สิน × สัดส่วนที่เสียหาย ต่อเหตุ 1 ครั้ง)
  - **ALE** = SLE × ARO (ความเสียหายต่อปี = ต่อครั้ง × จำนวนครั้งต่อปี)
- **Hybrid** — ผสมทั้งสองแบบ

**เลือกวิธีรับมือ (Risk Treatment) 4 แบบ** — ดูนิยามเต็มในหัวข้อ "การจัดการความเสี่ยง" ด้านบน
- ค่าป้องกัน **แพงกว่า** ความเสียหายที่อาจเกิด → **Accept**
- ซื้อประกัน / จ้าง outsource → **Transfer**
- เลิกทำกิจกรรมนั้นไปเลย → **Avoid**

### คำที่ต้องแยกให้ออก

| คำ | ความหมาย | ตัวอย่าง |
|---|---|---|
| **Risk Capacity** | ความเสี่ยง**สูงสุดที่รับไหว**ก่อนองค์กรล้ม | เสียได้ไม่เกิน 30 ล้านบาท |
| **Risk Appetite** | ความเสี่ยงที่**อยากรับ**เพื่อให้ได้เป้าหมาย | ยอมเสี่ยงระดับต่ำ–กลางเพื่อใช้เทคโนโลยีใหม่ |
| **Risk Tolerance** | ช่วง**เบี่ยงเบนที่ยอมได้**จาก appetite | งบโปรเจกต์บานได้ไม่เกิน 55% |
| **Inherent Risk** | ความเสี่ยงก่อนมี control | |
| **Residual Risk** | ความเสี่ยงที่**เหลือ**หลังใส่ control | ลงไฟร์วอลล์แล้ว เหลือ 10% |

> 📌 Capacity ≥ Appetite · Tolerance คือ "ระยะเผื่อ" รอบ appetite · Residual risk ไม่มีวันเป็น 0 — ผู้บริหารต้องรับทราบ (accept)

### ประเภทของ Control — 3 หมวด × 6 หน้าที่

**หมวด (ใช้อะไรควบคุม)**

| หมวด | คืออะไร | ตัวอย่าง |
|---|---|---|
| **Administrative / Managerial** (ด้านบริหาร) | นโยบาย กระบวนการ คน | policy, การอบรม, การตรวจประวัติ, แผน IR, **mandatory vacation** |
| **Technical / Logical** (ด้านเทคนิค) | ฮาร์ดแวร์/ซอฟต์แวร์ | firewall, encryption, antivirus, IDS/IPS, disk encryption |
| **Physical** (ด้านกายภาพ) | ของจับต้องได้ | ประตูล็อก, บัตรผ่าน, CCTV, รั้ว, ยาม |

**หน้าที่ (ทำงานตอนไหน)**

| หน้าที่ | ทำอะไร | ตัวอย่าง |
|---|---|---|
| **Preventive** (ป้องกัน) | หยุด**ก่อน**เกิด | least privilege, firewall, IPS, encryption, ล็อกประตู |
| **Detective** (ตรวจจับ) | **จับ**ระหว่าง/หลังเกิด | IDS, CCTV, log review, honeypot, mandatory vacation |
| **Deterrent** (ยับยั้ง) | ทำให้**ไม่อยาก**ลงมือ | ป้ายเตือน, warning banner ตอน login, ไฟส่องสว่าง |
| **Corrective** (แก้ไข) | **หยุดความเสียหาย**ที่กำลังเกิด | patch, แยกเครื่องออกจากเครือข่าย, antivirus ลบไวรัส |
| **Recovery** (กู้คืน) | **คืน**สภาพบริการ | restore backup, DR site |
| **Compensating** (ทดแทน) | ใช้แทน/เสริมเมื่อ control หลักทำไม่ได้หรือแพงเกิน | ระบบเก่าทำ MFA ไม่ได้ → แยก VLAN + jump host |

- **Safeguard** = มาตรการเชิงรุก ทำล่วงหน้า (proactive)
- **Countermeasure** = มาตรการตอบโต้หลังเกิดเหตุ (reactive)

> 💡 ข้อสอบชอบถาม "**Encryption Policy** เป็น control แบบไหน" → **Administrative** (เป็นเอกสาร) แต่ "**Disk Encryption**" → **Technical** (ระบบทำงานจริง)

### 🗝️ ศัพท์สอบ

| คำ | ภาษาไทย | จำว่า |
|---|---|---|
| Threat | ภัยคุกคาม | สิ่งที่อาจทำอันตราย เช่น malware |
| Threat Actor | ผู้ก่อภัย | **ใคร** ทำ เช่น hacker |
| Threat Vector | ช่องทางโจมตี | ทาง**ไหน** เช่น อีเมล phishing |
| Likelihood / Impact | โอกาส / ผลกระทบ | Risk = Likelihood × Impact |
| SLE / ARO / ALE | ความเสียหายต่อครั้ง / ความถี่ต่อปี / ความเสียหายต่อปี | ALE = SLE × ARO |
| Mandatory vacation | บังคับลาพักร้อน | คนอื่นมาทำงานแทน → **จับทุจริต** (detective) |

---

## 12. ISC2 CC — Governance, Policy, Privacy และ Code of Ethics

> 🎯 ตรงกับ **ISC2 CC Domain 1** — หัวข้อ "ไม่เทคนิค" ที่คนสาย network มักอ่านข้าม แต่ได้คะแนนง่ายถ้าจำศัพท์ได้

### Assurance ≠ Insurance ≠ Guarantee

| คำ | ความหมาย | ตัวอย่าง |
|---|---|---|
| **Assurance** | สร้าง**ความมั่นใจ**ว่าระบบปลอดภัยจริง | การตรวจประเมินความปลอดภัย, audit |
| **Insurance** | **โอน**ความเสี่ยงทางการเงิน | ประกันภัยไซเบอร์ |
| **Guarantee** | **รับประกัน**ผลลัพธ์สินค้า | รับประกันอุปกรณ์ 1 ปี |

### GRC — Governance, Risk, Compliance

- **Governance** (ธรรมาภิบาล) — โครงสร้าง คน นโยบาย ที่ทำให้ IT สอดคล้องกับเป้าหมายธุรกิจ
- **Risk** — ระบุและลดความเสี่ยง
- **Compliance** (การปฏิบัติตามข้อกำหนด) — ทำตามกฎหมาย ระเบียบ มาตรฐาน และนโยบายภายใน

### ลำดับชั้นของข้อกำหนด (จากบนลงล่าง)

| ระดับ | ใครออก | บังคับ? | ตัวอย่าง |
|---|---|---|---|
| **Law** กฎหมาย | รัฐ | ✅ บังคับตามกฎหมาย | PDPA, พ.ร.บ.คอมพิวเตอร์, พ.ร.บ.ไซเบอร์, GDPR, HIPAA |
| **Regulation** ระเบียบ/ประกาศ | หน่วยงานกำกับ | ✅ | ประกาศ ธปท. (ธนาคาร), ก.ล.ต. (หลักทรัพย์), คปภ. (ประกันภัย) |
| **Standard** มาตรฐาน | องค์กรมาตรฐาน/อุตสาหกรรม | เลือกใช้ (บังคับเมื่อทำสัญญา) | ISO/IEC 27001, PCI DSS (บัตรชำระเงิน) |
| **Policy** นโยบาย | องค์กรเอง | ✅ ภายในองค์กร | Acceptable Use Policy |

### เอกสารความปลอดภัยภายในองค์กร 4 ระดับ

| เอกสาร | ลักษณะ | บังคับ? | ตัวอย่าง |
|---|---|---|---|
| **Policy** นโยบาย | ภาพกว้าง **"อะไร/ทำไม"** ผู้บริหารลงนาม | ✅ | "ทุกบัญชีต้องใช้รหัสผ่านที่ปลอดภัย" |
| **Standard** มาตรฐาน | ข้อกำหนด**วัดได้** | ✅ | "รหัสผ่านยาว ≥ 12 ตัว มีอักขระพิเศษ" |
| **Procedure** ขั้นตอน | **ทีละขั้น** "ทำอย่างไร" | ✅ | ขั้นตอนตอบสนองเหตุ: แยกเครื่อง → เก็บหลักฐาน → แจ้ง |
| **Guideline** แนวทาง | **คำแนะนำ** | ❌ ไม่บังคับ | "แนะนำให้สำรองข้อมูลทุกวันและเก็บนอกสถานที่" |

> 💡 จำ: **Guideline = ไม่บังคับ** ตัวเดียว ที่เหลือบังคับหมด

### Privacy vs Security

- **Security** = **ปกป้อง**ข้อมูลจากภัย (กระจกกันกระสุน)
- **Privacy** = ใช้ข้อมูลส่วนบุคคล**อย่างถูกต้องและเป็นธรรม** — เก็บอะไร ใช้ทำอะไร เปิดเผยกับใคร (ฟิล์มกรองแสง: ควบคุมว่าใครมองเห็นอะไร)
- มี security แต่ไม่มี privacy ได้ — เช่น เข้ารหัสข้อมูลดีมาก แต่เอาไปขายต่อโดยไม่ขอความยินยอม

**Privacy by Design *(ฝังการปกป้องข้อมูลส่วนบุคคลไว้ตั้งแต่ขั้นออกแบบระบบ)* — 7 หลัก**

1. Proactive not Reactive — ป้องกันล่วงหน้า (ทำ PIA *(Privacy Impact Assessment: การประเมินผลกระทบด้านความเป็นส่วนตัว)* ตั้งแต่ออกแบบ)
2. Privacy as the Default — ค่าเริ่มต้นต้องปกป้องข้อมูล เก็บให้น้อยที่สุด
3. Privacy Embedded into Design — ฝังในสถาปัตยกรรม เช่น anonymization
4. Full Functionality (Positive-Sum) — ได้ทั้งความเป็นส่วนตัวและการใช้งาน
5. End-to-End Security — ปกป้องตลอดวงจรชีวิตข้อมูลจนลบทิ้ง
6. Visibility and Transparency — ตรวจสอบได้ มีนโยบายชัดเจน
7. Respect for User Privacy — ให้ผู้ใช้เลือก opt-out และให้ความยินยอมได้ง่าย

### ISC2 Code of Ethics (ข้อสอบออกแน่)

ผู้สอบต้องยอมรับก่อนสอบ และถ้าทำผิดอาจถูกเพิกถอน cert

**Preamble (คำนำ)** — ความปลอดภัยและสวัสดิภาพของสังคม ประโยชน์ส่วนรวม หน้าที่ต่อผู้ว่าจ้างและต่อกันเอง ต้องยึดจริยธรรมระดับสูงสุด

**4 Canons — เรียงตามลำดับความสำคัญ**

| ลำดับ | Canon | ตัวอย่าง |
|---|---|---|
| 1 (สูงสุด) | **Protect** society, the common good, necessary public trust and confidence, and the infrastructure | แจ้งช่องโหว่ระบบสาธารณะ ปกป้องโครงสร้างพื้นฐานสำคัญ |
| 2 | **Act** honorably, honestly, justly, responsibly, and legally | เปิดเผยผลประโยชน์ทับซ้อน ไม่เจาะระบบแม้ทำได้ |
| 3 | **Provide** diligent and competent service to principals | พัฒนาทักษะต่อเนื่อง ตอบเหตุรวดเร็ว |
| 4 | **Advance** and protect the profession | เป็นพี่เลี้ยงรุ่นน้อง แบ่งปันความรู้ |

> 💡 จำ **P-A-P-A** (Protect, Act, Provide, Advance) · ถ้าสองข้อขัดกัน **ข้อที่เลขน้อยกว่าชนะ** (สังคมมาก่อนผู้ว่าจ้าง) · ตัวลวงในข้อสอบ เช่น "Provide the profession good job opportunities" → **ไม่ใช่** canon

### Social Engineering และ Security Awareness

หลักจิตวิทยาที่ผู้โจมตีใช้ (ต้องสอนพนักงานให้รู้ทัน):

| หลัก | ตัวอย่างข้อความหลอก |
|---|---|
| **Authority** อ้างอำนาจ | "ผมผู้อำนวยการ ส่งไฟล์ให้ด่วน" |
| **Intimidation** ข่มขู่ | "ถ้าไม่ทำ บัญชีคุณจะถูกระงับ" |
| **Scarcity** ของมีจำกัด | "สิทธิ์เหลือ 3 ที่สุดท้าย" |
| **Urgency** เร่งรีบ | "ต้องโอนภายใน 10 นาที" |
| **Familiarity / Liking** ความคุ้นเคย | ทำตัวสนิทสนม อ้างชื่อเพื่อนร่วมงาน |
| **Trust / Social proof** | "ทุกคนในแผนกทำแล้ว" |

- วิธีที่ **"ได้ผลที่สุด"** ในการลด data breach ตามข้อสอบ = **อบรมพนักงาน (security awareness training)** เพราะต้นเหตุส่วนใหญ่คือคน
- ต้องอัปเดตเนื้อหาอบรมเสมอ เพราะ **ภัยคุกคามเปลี่ยนตลอด**

### 🗝️ ศัพท์สอบ

| คำ | ภาษาไทย | จำว่า |
|---|---|---|
| Due care | ความระมัดระวังตามสมควร | **ทำ** สิ่งที่ควรทำ (ลงมือ) |
| Due diligence | การตรวจสอบอย่างรอบคอบ | **ตรวจ/ศึกษา** ก่อนตัดสินใจ |
| PII | ข้อมูลที่ระบุตัวบุคคลได้ | ชื่อ, เลขบัตรประชาชน, เบอร์โทร |
| PIA | การประเมินผลกระทบด้านความเป็นส่วนตัว | ทำตั้งแต่ขั้นออกแบบ |
| Compliance | การปฏิบัติตามข้อกำหนด | ทำตามกฎหมาย/มาตรฐาน |
| Canon | หลักจรรยาบรรณ | ISC2 มี 4 ข้อ |

### Physical Security (Domain 3) — ภาพรวม

- **Tailgating** *(การเดินตามคนที่มีสิทธิ์เข้าพื้นที่หวงห้าม)* — เดินตามคนมีสิทธิ์เข้าพื้นที่ → ป้องกันด้วย **Mantrap** (ห้องสองประตู เปิดทีละบาน) หรือ **Turnstile** (ประตูหมุนทีละคน)
- **Bollard** *(เสากั้นกันรถพุ่งชน แต่ให้คนเดินผ่านได้)* — เสากั้นรถพุ่งชน · รั้วเตี้ย = ยับยั้ง รั้วสูง ~2.4 ม. = ป้องกัน
- **CPTED** *(Crime Prevention Through Environmental Design: การออกแบบสภาพแวดล้อมเพื่อป้องกันอาชญากรรม)* — ออกแบบอาคารให้มี natural surveillance, natural access control, natural territorial reinforcement
- **Two-person integrity** (สองคนจึงเข้าพื้นที่ได้) vs **Two-person control** (สองคนจึงทำการกระทำได้)
- **Compensating control** *(มาตรการทดแทนเมื่อ control หลักทำไม่ได้หรือแพงเกินไป)* — เช่น ใช้ยามเฝ้าแทนเมื่อติดตั้งระบบบัตรไม่ได้

> 📖 รายละเอียดเต็มพร้อมแบบทดสอบ: [CC-Track/physical-security.md](../CC-Track/physical-security.md)

---

## 13. เรื่องที่คนมักเข้าใจผิด

| ❌ | ✅ |
|---|---|
| มี firewall แล้วปลอดภัย | ต้องป้องกันหลายชั้น (defense in depth) |
| อยู่ในเครือข่ายภายในแล้วเชื่อถือได้ | Zero Trust — assume breach |
| CVSS สูงสุดต้อง patch ก่อนเสมอ | จัดลำดับตามความเสี่ยงจริง (exposure, KEV, asset) |
| Security เป็นงานของทีม security อย่างเดียว | network/system engineer เป็นผู้ทำ control ส่วนใหญ่ |
| ไม่มีใครสนใจโจมตีองค์กรเล็ก | การโจมตีส่วนใหญ่เป็นแบบอัตโนมัติ ไม่เลือกขนาด |

---

## 14. Cheat Sheet

```
CIA: Confidentiality · Integrity · Availability (+ authenticity, non-repudiation)
หลักการ: Defense in depth · Least privilege · Separation of duties · Zero Trust (assume breach) · ลด attack surface
Threat (ภัย) · Vulnerability (จุดอ่อน) · Exploit (วิธีใช้) · Risk = โอกาส × ผลกระทบ · Control (มาตรการ)
Risk treatment: Mitigate · Transfer · Avoid · Accept
CVE (หมายเลข) · CVSS 9-10 Critical · EPSS · CISA KEV (ถูกโจมตีจริง) · vendor PSIRT
Kill chain: Recon → Weaponize → Deliver → Exploit → Install → C2 → Actions
MITRE ATT&CK: tactics/techniques จริงของผู้โจมตี
NIST CSF 2.0 (Govern/Identify/Protect/Detect/Respond/Recover) · ISO 27001 · CIS Controls/Benchmarks
ไทย: พ.ร.บ.คอมฯ (log ≥ 90 วัน) · PDPA (แจ้ง 72 ชม.) · พ.ร.บ.ไซเบอร์ (CII, สกมช.)
```

---

## 15. แบบทดสอบ 10 ข้อ

1. CIA *(Confidentiality, Integrity, Availability: หลักความปลอดภัย 3 ด้าน: ลับ ถูกต้อง พร้อมใช้)* Triad คืออะไร DDoS *(Distributed Denial of Service: การโจมตีด้วย traffic มหาศาลจนบริการล่ม)* กระทบข้อใด
2. Defense in depth *(การป้องกันหลายชั้นซ้อนกัน)* คืออะไร ยกตัวอย่าง 4 ชั้น
3. Vulnerability กับ Risk ต่างกันอย่างไร
4. วิธีจัดการความเสี่ยง 4 แบบ
5. CVSS *(คะแนนความรุนแรงของช่องโหว่ 0–10)* 9.8 อยู่ระดับใด และควรพิจารณาอะไรเพิ่มในการจัดลำดับ patch
6. CISA KEV คืออะไร
7. การโจมตีแบบ lateral movement คืออะไร ป้องกันด้วยมาตรการด้านเครือข่ายใด
8. เรียง Cyber Kill Chain และบอกขั้นที่เครือข่ายช่วยตัดได้
9. NIST *(National Institute of Standards and Technology: สถาบันมาตรฐานสหรัฐฯ ผู้ออกเอกสาร SP 800 ด้าน security)* CSF 2.0 มี function อะไรบ้าง
10. กฎหมายไทยกำหนดให้เก็บ log จราจรคอมพิวเตอร์กี่วัน และ PDPA *(พ.ร.บ.คุ้มครองข้อมูลส่วนบุคคลของไทย)* กำหนดให้แจ้งเหตุละเมิดภายในกี่ชั่วโมง

<details><summary><b>เฉลย</b></summary>

1. Confidentiality, Integrity, Availability — DDoS กระทบ Availability
2. ป้องกันหลายชั้น เช่น firewall *(อุปกรณ์/ซอฟต์แวร์กรอง traffic ตามนโยบายความปลอดภัย)* ที่ขอบ, segmentation/NAC, EDR *(Endpoint Detection and Response: ระบบตรวจจับภัยบนเครื่องผู้ใช้/server)* บนเครื่อง, การเข้ารหัสข้อมูล + backup, monitoring
3. Vulnerability คือจุดอ่อน; Risk คือโอกาสที่ภัยจะใช้จุดอ่อนนั้นคูณผลกระทบที่เกิดกับ asset
4. Mitigate, Transfer, Avoid, Accept
5. Critical — พิจารณาว่าเปิดสู่อินเทอร์เน็ตหรือไม่, อยู่ใน KEV/มี exploit แล้วหรือไม่ (EPSS), ความสำคัญของ asset
6. รายการช่องโหว่ที่ถูกนำไปใช้โจมตีจริงแล้ว ควร patch เร่งด่วน
7. การเคลื่อนจากเครื่องที่ถูกยึดไปยังเครื่องอื่นภายใน — ป้องกันด้วย segmentation/micro-segmentation, จำกัด SMB/RDP/WinRM ข้ามวง, least privilege *(ให้สิทธิ์เท่าที่จำเป็นเท่านั้น)*
8. Recon → Weaponization → Delivery → Exploitation → Installation → C2 *(เครื่องสั่งการของผู้โจมตีที่มัลแวร์ติดต่อกลับ)* → Actions on Objectives — เครือข่ายช่วยมากที่ Delivery (filter/IPS), C2 (block/DNS filtering), Actions (egress filter/segmentation)
9. Govern, Identify, Protect, Detect, Respond, Recover
10. ไม่น้อยกว่า 90 วัน; 72 ชั่วโมง (เมื่อมีความเสี่ยงต่อสิทธิของเจ้าของข้อมูล)
</details>

---

➡️ ต่อไป: **Level 62 — Firewall: Stateful, NGFW, iptables/nftables**
