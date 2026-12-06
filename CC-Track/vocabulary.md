# 🗝️ คำศัพท์ ISC2 CC — แยกตาม Domain

> วิธีใช้: ปิดคอลัมน์ขวาแล้วอธิบายเป็นภาษาตัวเองให้ได้ทุกคำ · คอลัมน์ **"ข้อสอบหลอกตรงไหน"** คือจุดที่ตัวเลือกมักวางกับดัก · คำที่มี ⭐ ออกบ่อยมาก
>
> คำอธิบายเพิ่มของศัพท์ทั่วไปดูที่ [GLOSSARY.md](../GLOSSARY.md) (A–Z ของทั้ง roadmap)

## Domain 1 — Security Principles (26%)

| คำ | ภาษาไทย | ความหมายสั้น | ข้อสอบหลอกตรงไหน |
|---|---|---|---|
| ⭐ Confidentiality | การรักษาความลับ | เฉพาะผู้มีสิทธิ์ที่เห็นข้อมูล | ฮาร์ดแวร์ cloud ใช้ซ้ำ → กระทบ C |
| ⭐ Integrity | ความถูกต้องครบถ้วน | ข้อมูลไม่ถูกแก้โดยไม่ได้รับอนุญาต | Separation of Duties → รักษา I |
| ⭐ Availability | ความพร้อมใช้งาน | ใช้ได้เมื่อต้องการ | backup → เพื่อ A เป็นหลัก |
| Authenticity | ความแท้จริง | ข้อมูลมาจากแหล่งที่อ้างจริง | |
| ⭐ Identification | การระบุตัว | อ้างว่าเป็นใคร (username) | มาก่อน authentication เสมอ |
| ⭐ Authentication | การยืนยันตัวตน | พิสูจน์ตัวตน | |
| ⭐ Authorization | การให้สิทธิ์ | ทำอะไรได้บ้าง | |
| Accountability | ภาระรับผิดชอบ | ติดตามได้ว่าใครทำ | บัญชี shared ทำลายข้อนี้ |
| ⭐ Non-repudiation | การห้ามปฏิเสธความรับผิด | ปฏิเสธภายหลังไม่ได้ | "พิสูจน์ต่อศาลว่าเซ็นจริง" = ข้อนี้ |
| MFA | การยืนยันตัวตนหลายปัจจัย | ≥ 2 **ประเภท** | password + PIN ไม่ใช่ MFA |
| Something you know / have / are | สิ่งที่รู้ / มี / เป็น | Type 1 / 2 / 3 | บัตร = have, ลายนิ้วมือ = are |
| Privacy | ความเป็นส่วนตัว | ใช้ข้อมูลส่วนบุคคลอย่างเป็นธรรม | ≠ security |
| PII | ข้อมูลที่ระบุตัวบุคคลได้ | | |
| Assurance | การสร้างความเชื่อมั่น | ตรวจแล้วมั่นใจว่าปลอดภัย | ≠ insurance ≠ guarantee |
| ⭐ Threat / Threat actor / Threat vector | ภัย / ผู้ก่อภัย / ช่องทาง | อะไร / ใคร / ทางไหน | |
| Vulnerability | ช่องโหว่ | จุดอ่อน | |
| ⭐ Risk | ความเสี่ยง | Likelihood × Impact | |
| Risk capacity | ขีดความสามารถรับความเสี่ยง | สูงสุดที่รับไหว | |
| ⭐ Risk appetite | ความเสี่ยงที่อยากรับ | ระดับที่ยอมเพื่อเป้าหมาย | |
| ⭐ Risk tolerance | ช่วงเบี่ยงเบนที่ยอมได้ | "ยอมให้เกินได้ 55%" | ไม่ใช่วิธีรับมือความเสี่ยง |
| Residual risk | ความเสี่ยงคงเหลือ | หลังใส่ control | ไม่มีวันเป็นศูนย์ |
| ⭐ Avoid / Transfer / Mitigate / Accept | หลีกเลี่ยง / โอน / ลด / ยอมรับ | | ค่าป้องกันแพงกว่าความเสียหาย → Accept |
| Qualitative / Quantitative | เชิงคุณภาพ / เชิงปริมาณ | สูง-กลาง-ต่ำ / ตัวเลขเงิน | |
| SLE · ARO · ALE | ความเสียหายต่อครั้ง · ความถี่ต่อปี · ต่อปี | ALE = SLE × ARO | |
| ⭐ Administrative / Technical / Physical control | ด้านบริหาร / เทคนิค / กายภาพ | | encryption **policy** = administrative |
| ⭐ Preventive / Detective / Deterrent / Corrective / Recovery / Compensating | ป้องกัน / ตรวจจับ / ยับยั้ง / แก้ไข / กู้คืน / ทดแทน | | ป้าย = deterrent, CCTV = detective |
| Safeguard / Countermeasure | มาตรการเชิงรุก / เชิงรับ | ก่อนเกิด / หลังเกิด | |
| Mandatory vacation | บังคับลาพักร้อน | ให้คนอื่นทำงานแทน | เป้าหมาย = **จับทุจริต** |
| Job rotation | หมุนเวียนงาน | | จับทุจริต + สำรองคน |
| GRC | ธรรมาภิบาล ความเสี่ยง การปฏิบัติตาม | | |
| Law / Regulation / Standard / Policy | กฎหมาย / ระเบียบ / มาตรฐาน / นโยบาย | | ISO 27001, PCI DSS = standard |
| ⭐ Policy / Standard / Procedure / Guideline | นโยบาย / มาตรฐาน / ขั้นตอน / แนวทาง | | **Guideline ไม่บังคับ** |
| Due care / Due diligence | ความระมัดระวังตามสมควร / การตรวจสอบอย่างรอบคอบ | ลงมือทำ / ศึกษาตรวจสอบ | |
| ⭐ Code of Ethics Canons | หลักจรรยาบรรณ 4 ข้อ | Protect → Act → Provide → Advance | ข้อแรกสำคัญสุด |

## Domain 2 — BC, DR & Incident Response (10%)

| คำ | ภาษาไทย | ความหมายสั้น | ข้อสอบหลอกตรงไหน |
|---|---|---|---|
| ⭐ Event | เหตุการณ์ | สิ่งที่สังเกตได้ใด ๆ | login ไม่ผ่านหลายครั้ง = event |
| ⭐ Incident | เหตุการณ์ความมั่นคงปลอดภัย | กระทบ CIA จริง | ตรวจแล้วพบว่าบัญชีถูกยึด = incident |
| Breach | การรั่วไหล | ข้อมูลถูกเข้าถึงโดยไม่ได้รับอนุญาตแล้ว | |
| Intrusion | การบุกรุก | ภายนอกพยายาม/เข้าถึงโดยไม่ได้รับอนุญาต | |
| Exploit | การใช้ช่องโหว่ | | |
| ⭐ Zero-day | ช่องโหว่ศูนย์วัน | ยังไม่มีในฐานข้อมูล ยังไม่มี patch | |
| ⭐ IR phases | ขั้นตอนตอบสนองเหตุ | Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-incident | ข้อสอบให้เรียงลำดับ |
| Containment / Eradication | จำกัดวง / กำจัด | | |
| Chain of custody | ห่วงโซ่การครอบครองหลักฐาน | | |
| SOC | ศูนย์ปฏิบัติการความปลอดภัย | Tier 1 triage · Tier 2 สืบสวน · Tier 3 forensics | |
| ⭐ BCP | แผนความต่อเนื่องทางธุรกิจ | งาน **ธุรกิจ** เดินต่อ | ไม่ใช่งานของ IT ฝ่ายเดียว |
| ⭐ DRP | แผนกู้คืนจากภัยพิบัติ | กู้ **ระบบ IT** | คู่กับ backup และ checklist |
| BIA | การวิเคราะห์ผลกระทบทางธุรกิจ | หาว่าอะไรสำคัญ หยุดได้นานแค่ไหน | |
| ⭐ RTO | เป้าเวลากู้คืน | ระบบต้องกลับมาภายในเท่าไร | เวลา |
| ⭐ RPO | เป้าจุดกู้คืน | ยอมข้อมูลหายย้อนหลังเท่าไร | ข้อมูล |
| MTD | เวลาหยุดชะงักสูงสุดที่ยอมได้ | MTD ≥ RTO + WRT | |
| WRT | เวลาตรวจสอบหลังกู้คืน | | |
| MTBF / MTTR | เวลาเฉลี่ยระหว่างเสีย / เวลาเฉลี่ยในการซ่อม | | |
| Cold / Warm / Hot site | ศูนย์สำรองแบบเย็น / อุ่น / ร้อน | ช้า-ถูก → เร็ว-แพง | |
| Redundancy / HA / Fault tolerance | สำรอง / พร้อมใช้งานสูง / ทนทานต่อความผิดพลาด | downtime: อาจมี / น้อย / ศูนย์ | |
| Tabletop / Parallel / Full interruption | ซ้อมบนโต๊ะ / ทดสอบคู่ขนาน / ทดสอบหยุดระบบจริง | | full = เสี่ยงที่สุด |

## Domain 3 — Access Controls (22%)

| คำ | ภาษาไทย | ความหมายสั้น | ข้อสอบหลอกตรงไหน |
|---|---|---|---|
| ⭐ Least privilege | สิทธิ์น้อยที่สุดที่จำเป็น | | |
| ⭐ Segregation / Separation of duties | การแบ่งแยกหน้าที่ | ไม่ให้คนเดียวทำครบวงจร | |
| Need to know | รู้เท่าที่จำเป็น | | |
| Privilege creep | สิทธิ์สะสมเกินจำเป็น | | แก้ด้วย access review |
| ⭐ DAC | การควบคุมการเข้าถึงตามดุลยพินิจ | **เจ้าของ**กำหนดสิทธิ์ | "เจ้าของไฟล์เลือกว่าใครเข้าได้" |
| ⭐ Mandatory Access Control | การควบคุมการเข้าถึงแบบบังคับ | ระบบเทียบ **label กับ clearance** | เข้มสุด ใช้ในทหาร |
| ⭐ RBAC | การควบคุมตามบทบาท | ตาม **ตำแหน่งงาน** | |
| Rule-based AC | การควบคุมตามกฎ | IF/THEN เช่น firewall | |
| Clearance / Label | ระดับสิทธิ์บุคคล / ชั้นความลับข้อมูล | | |
| Privileged account / PAM | บัญชีสิทธิ์สูง / ระบบจัดการบัญชีสิทธิ์สูง | | |
| Shared account | บัญชีใช้ร่วม | | ทำลาย accountability |
| Service account | บัญชีบริการ | ให้ระบบใช้ ห้าม login | |
| ⭐ Tailgating / Piggybacking | การเดินตามเข้าพื้นที่ | | ป้องกันด้วย mantrap/turnstile |
| ⭐ Mantrap | ห้องกักสองประตู | ประตูเปิดได้ทีละบาน | |
| Turnstile | ประตูหมุน | ผ่านทีละคน | |
| Bollard | เสากั้นรถ | | |
| ⭐ CPTED | การป้องกันอาชญากรรมด้วยการออกแบบสภาพแวดล้อม | surveillance · access control · territorial reinforcement | "natural detection" ไม่ใช่ |
| ⭐ Two-person integrity / control | กฎสองคน (พื้นที่ / การกระทำ) | | |
| Escort / Visitor log / Badge | ผู้พาเดิน / สมุดผู้มาติดต่อ / บัตรผู้มาติดต่อ | | |
| Smart card / Magnetic stripe | บัตรชิป / บัตรแถบแม่เหล็ก | | แถบแม่เหล็กก๊อปปี้ง่าย |

## Domain 4 — Network Security (24%)

| คำ | ภาษาไทย | ความหมายสั้น | ข้อสอบหลอกตรงไหน |
|---|---|---|---|
| ⭐ OSI 7 layers | แบบจำลอง OSI | Physical → Data Link → Network → Transport → Session → Presentation → Application | สายเสีย = L1, SMTP = L7 |
| TCP/IP model | แบบจำลอง TCP/IP | Link · Internet · Transport · Application | |
| ⭐ IPv4 private | IP ภายใน (RFC 1918) | 10/8 · 172.16/12 · 192.168/16 | 172.30.x.x = private |
| IPv6 | IP รุ่น 6 | 128 bit เลขฐาน 16 คั่นด้วย : | 2606:4700::... = IPv6 |
| ⭐ Well-known ports | พอร์ตมาตรฐาน | 0–1023 | 443 = HTTPS |
| WEP / WPA2 / WPA3 | มาตรฐานความปลอดภัย Wi-Fi | WEP เลิกใช้ · WPA3 ล่าสุด | |
| Rogue AP / Evil twin | AP เถื่อน / AP ปลอมชื่อเหมือน | | |
| ⭐ Virus / Worm / Trojan / Ransomware | ไวรัส / หนอน / ม้าโทรจัน / มัลแวร์เรียกค่าไถ่ | ต้องรัน / แพร่เอง / backdoor / เข้ารหัส | |
| ⭐ DoS / DDoS | การโจมตีให้บริการใช้ไม่ได้ | โจมตี availability | |
| ⭐ MITM | การโจมตีแบบคนกลาง | | |
| Side-channel | การโจมตีช่องทางข้างเคียง | วิเคราะห์เวลา การใช้ไฟ คลื่น | |
| Replay | การส่งซ้ำ | | ป้องกันด้วย nonce/timestamp |
| ⭐ IDS / IPS | ระบบตรวจจับ / ป้องกันการบุกรุก | แจ้งเตือน / บล็อก | ป้องกันดีสุด = NIPS |
| HIDS / NIDS | แบบติดตั้งที่เครื่อง / แบบดูเครือข่าย | | |
| Signature / Anomaly | แบบลายเซ็น / แบบพฤติกรรมผิดปกติ | | signature จับ zero-day ไม่ได้ |
| ⭐ False positive / False negative | แจ้งเตือนผิด / หลุดการตรวจจับ | | FN อันตรายกว่า |
| ⭐ DMZ | เขตปลอดทหาร | โซนวาง server ที่ให้บริการภายนอก | |
| VLAN / Micro-segmentation | เครือข่ายเสมือน / แบ่งส่วนละเอียดระดับ workload | | |
| VPN | เครือข่ายส่วนตัวเสมือน | เข้ารหัสข้อมูลระหว่างส่ง | ครอบทุกแอป |
| NAC | การควบคุมการเข้าถึงเครือข่าย | ตรวจอุปกรณ์ก่อนให้เข้า | |
| ⭐ Defense in depth | การป้องกันหลายชั้น | | |
| ⭐ Zero Trust | ไม่ไว้ใจโดยปริยาย | ตรวจทุกครั้ง (NIST SP 800-207) | |
| Fail secure / Fail safe | ล้มเหลวแบบปลอดภัย (ล็อก) / แบบปลอดภัยต่อคน (เปิด) | | ประตูหนีไฟต้อง fail-safe |
| Blackout / Brownout / Surge | ไฟดับนาน / ไฟตกนาน / ไฟเกินนาน | สั้น: fault / sag / spike | |
| UPS / Generator | เครื่องสำรองไฟ / เครื่องปั่นไฟ | ระยะสั้น / ระยะยาว | |
| HVAC | ระบบปรับอากาศและระบายอากาศ | 18–27 °C ชื้น 40–60% | |
| MOU / MOA | บันทึกความเข้าใจ / บันทึกข้อตกลง | ไม่ผูกพัน / ผูกพันมากกว่า | |
| ⭐ IaaS / PaaS / SaaS | โครงสร้าง / แพลตฟอร์ม / ซอฟต์แวร์ เป็นบริการ | | ใช้แอปสำเร็จรูป = SaaS |
| Public / Private / Hybrid / Community cloud | | | community = กลุ่มที่มีข้อกำหนดร่วม |
| ⭐ Shared responsibility | ความรับผิดชอบร่วม | แบ่งงานความปลอดภัยผู้ให้บริการ-ลูกค้า | |
| SLA / MSP | ข้อตกลงระดับบริการ / ผู้ให้บริการดูแลระบบ | | |

## Domain 5 — Security Operations (18%)

| คำ | ภาษาไทย | ความหมายสั้น | ข้อสอบหลอกตรงไหน |
|---|---|---|---|
| ⭐ Symmetric / Asymmetric | กุญแจเดียว / คู่กุญแจ | | ส่งลับให้ผู้รับ = public key ของผู้รับ |
| ⭐ Hash | ฟังก์ชันแฮช | ทางเดียว ตรวจ integrity | ไม่ใช่ encryption |
| ⭐ Digital signature | ลายมือชื่อดิจิทัล | asymmetric + hash | ให้ non-repudiation |
| ⭐ Data at rest / in transit / in use | ข้อมูลที่เก็บ / กำลังส่ง / กำลังประมวลผล | | |
| FDE | การเข้ารหัสทั้งดิสก์ | | โน้ตบุ๊กหาย |
| Data lifecycle | วงจรชีวิตข้อมูล | Create → Store → Use → Share → Archive → Destroy | |
| Classification / Labeling | การจัดชั้นข้อมูล / การติดป้าย | | บัตรเครดิต = highly sensitive |
| ⭐ Clear / Purge / Destroy | ล้าง / กำจัด / ทำลาย (NIST 800-88) | | format ≠ ลบ |
| Degaussing | การล้างด้วยสนามแม่เหล็ก | | ใช้ไม่ได้กับ SSD |
| Data remanence | ข้อมูลตกค้าง | | |
| ⭐ SIEM | ระบบบริหารจัดการ log และเหตุการณ์ความปลอดภัย | รวม log + correlation | |
| Accountability / Traceability / Auditability | ระบุตัว / ต่อจุดเหตุการณ์ / ตรวจย้อนหลังได้ | เป้าหมาย 3 ข้อของ logging | traffic พุ่ง ต่อจุด = traceability |
| Ingress / Egress monitoring | เฝ้าขาเข้า / ขาออก | | egress = DLP |
| ⭐ DLP | การป้องกันข้อมูลรั่วไหล | | ปกป้องทุกสถานะ + กันรั่ว |
| ⭐ Baseline | ค่าตั้งมาตรฐานขั้นต่ำ | จุดเปรียบเทียบ | |
| Change control | การควบคุมการเปลี่ยนแปลง | | |
| ⭐ Patch management | การจัดการแพตช์ | ปิดช่องโหว่เร็วที่สุด | |
| Hardening | การเสริมความแข็งแรงระบบ | | |
| ⭐ AUP / BYOD policy | นโยบายการใช้งานที่ยอมรับได้ / ใช้อุปกรณ์ส่วนตัว | | มือถือส่วนตัว = BYOD |
| Social engineering | วิศวกรรมสังคม | authority · intimidation · scarcity · urgency · familiarity · trust | |
| ⭐ Security awareness training | การอบรมความตระหนักด้านความปลอดภัย | | วิธีลด breach ได้ผลที่สุด |

⬅️ กลับ: **[CC-Track](README.md)**
