# 📝 ข้อสอบฝึก ISC2 CC — 40 ข้อ

> แต่งขึ้นใหม่ตามแนวหัวข้อในสไลด์คอร์สทั้ง 5 Domain (ไม่ใช่ข้อสอบจริง) · ทำแบบจับเวลา ~70 วินาทีต่อข้อ แล้วค่อยเปิดเฉลย · ข้อที่ผิดให้กลับไปอ่านบทที่ระบุในเฉลย
>
> ⚠️ ห้ามใช้ "dumps" (ข้อสอบรั่ว) — ผิดเงื่อนไขของ ISC2 และขัด Code of Ethics

## Domain 1 — Security Principles (ข้อ 1–12)

> 📖 **อ่านก่อนทำ** — ทบทวนประเด็นเหล่านี้ก่อนลงมือตอบ
>
> - CIA Triad: Confidentiality (ความลับ) · Integrity (ไม่ถูกแก้) · Availability (ใช้งานได้เมื่อต้องการ)
> - IAAA: Identification → Authentication → Authorization → Accountability · Non-repudiation = ปฏิเสธไม่ได้ว่าทำ
> - ปัจจัยยืนยันตัวตน: สิ่งที่รู้ · สิ่งที่มี · สิ่งที่เป็น (MFA = ต่างประเภทกันอย่างน้อย 2)
> - Risk = Threat × Vulnerability (× Impact) · การจัดการ: Avoid · Mitigate · Transfer · Accept
> - Controls: Administrative (นโยบาย) · Technical/Logical · Physical · ลำดับเอกสาร: Policy → Standard → Procedure / Guideline
> - ISC2 Code of Ethics: ปกป้องสังคม → ซื่อสัตย์ → บริการที่ดีต่อนายจ้าง → พัฒนาวิชาชีพ
>
> อ่านเพิ่ม: [L61](../lessons/L61-security-fundamentals.md) · ศัพท์: [vocabulary.md Domain 1](vocabulary.md#domain-1--security-principles-26)

1. ผู้ให้บริการ cloud สร้างและลบ VM บ่อย ฮาร์ดแวร์เดียวกันถูกส่งต่อให้ลูกค้ารายอื่น ข้อใดได้รับผลกระทบ **มากที่สุด**
   A. Confidentiality B. Integrity C. Availability D. Authenticity
2. เป้าหมาย **หลัก** ของการสำรองข้อมูล (backup) คืออะไร
   A. Confidentiality B. Integrity C. Availability D. Non-repudiation
3. การแบ่งแยกหน้าที่ (Separation of Duties) ช่วยรักษาเป้าหมายใดเป็นหลัก
   A. Confidentiality B. Integrity C. Availability D. Privacy
4. ระบบสินเชื่อต้องการ **พิสูจน์ต่อศาล** ว่าลูกค้าเซ็นสัญญาจริง ต้องการคุณสมบัติใด
   A. Authentication B. Authorization C. Accounting D. Non-repudiation
5. ข้อใดเป็น MFA
   A. รหัสผ่าน + PIN B. รหัสผ่าน + คำถามลับ C. บัตรพนักงาน + ลายนิ้วมือ D. ลายนิ้วมือ + สแกนใบหน้า
6. ค่าติดตั้ง anti-malware **สูงกว่า** ความเสียหายที่ไวรัสอาจก่อ วิธีรับมือที่เหมาะที่สุดคือ
   A. Risk acceptance B. Risk transfer C. Risk avoidance D. Risk tolerance
7. โปรเจกต์ IT ใช้งบเกินประมาณ 50% และผู้บริหารประกาศว่ายอมรับได้ถึง 55% ข้อนี้คือแนวคิดใด
   A. Risk acceptance B. Risk transfer C. Risk mitigation D. Risk tolerance
8. control ประเภท **technical** ใดป้องกันข้อมูลรั่วเมื่อมือถือถูกขโมย
   A. Disk encryption B. Encryption policy C. SSD D. Mobile security policy
9. ป้าย "พื้นที่นี้มีกล้องวงจรปิด" เป็น control หน้าที่ใด
   A. Preventive B. Deterrent C. Corrective D. Recovery
10. เป้าหมายหลักของการ **บังคับลาพักร้อน** คือ
    A. จับการทุจริตของพนักงาน B. หาช่องโหว่ระบบ C. ทำตามกฎหมาย D. หาช่องโหว่ซอฟต์แวร์
11. ข้อใด **ไม่บังคับ** ปฏิบัติ
    A. Policy B. Standard C. Procedure D. Guideline
12. ข้อใด **ไม่ใช่** Canon ของ ISC2
    A. Protect society, the common good, necessary public trust and confidence, and the infrastructure
    B. Act honorably, honestly, justly, responsibly, and legally
    C. Provide diligent and competent service to principals
    D. Provide the profession good job opportunities

## Domain 2 — BC, DR & Incident Response (ข้อ 13–18)

> 📖 **อ่านก่อนทำ** — ทบทวนประเด็นเหล่านี้ก่อนลงมือตอบ
>
> - BC (Business Continuity) = ทำให้ธุรกิจเดินต่อระหว่างเหตุ · DR (Disaster Recovery) = กู้ระบบ IT กลับมา
> - BIA (Business Impact Analysis) ทำก่อน เพื่อรู้ว่าระบบไหนสำคัญ หยุดได้นานแค่ไหน
> - RPO = ข้อมูลหายได้มากสุดเท่าไร (ย้อนหลัง) · RTO = ต้องกลับมาภายในเวลาเท่าไร
> - DR site: Hot (พร้อมทันที แพง) · Warm · Cold (แค่สถานที่ ถูกสุด ช้าสุด)
> - Incident Response: Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-incident (lessons learned)
> - Event = เหตุการณ์ใดๆ · Incident = เหตุที่กระทบ CIA · Breach = ข้อมูลรั่วถึงผู้ไม่มีสิทธิ์
>
> อ่านเพิ่ม: [L70](../lessons/L70-incident-response-ddos.md) · [L93](../lessons/L93-ha-dr.md) · ศัพท์: [vocabulary.md Domain 2](vocabulary.md#domain-2--bc-dr--incident-response-10)

13. ผู้ใช้โทรมาแจ้งว่า login ด้วยรหัสที่ถูกต้องหลายครั้งแต่ไม่ผ่าน ณ ตอนนี้ถือเป็น
    A. Emergency B. Event C. Policy D. Disaster
14. ภายนอกพยายามเข้าระบบ IT ขององค์กรโดยไม่ได้รับอนุญาต เรียกว่า
    A. Exploit B. Intrusion C. Event D. Malware
15. ลำดับขั้นตอน Incident Response ที่ถูกต้องคือ
    A. Detection → Preparation → Post-incident → Containment
    B. Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-incident
    C. Containment → Post-incident → Preparation → Detection
    D. Post-incident → Detection → Containment → Preparation
16. ฝ่าย IT เป็นผู้รับผิดชอบสร้าง BCP ขององค์กรแต่เพียงผู้เดียว — จริงหรือเท็จ
17. ข้อใดใช้ใน DR แทบทุกครั้ง
    A. สุนัขเฝ้า B. Data backup C. พนักงานสัญญาจ้าง D. Anti-malware
18. ระบบหยุดได้นานที่สุด 8 ชั่วโมง ต้องใช้เวลาตรวจข้อมูลหลังระบบกลับมา 2 ชั่วโมง RTO ควรไม่เกินเท่าไร
    A. 10 ชม. B. 8 ชม. C. 6 ชม. D. 2 ชม.

## Domain 3 — Access Controls (ข้อ 19–26)

> 📖 **อ่านก่อนทำ** — ทบทวนประเด็นเหล่านี้ก่อนลงมือตอบ
>
> - Physical access: รั้ว ประตู badge กล้อง CCTV ยาม · mantrap กัน tailgating (เดินตามคนมีสิทธิ์เข้า)
> - Least privilege = ให้สิทธิ์น้อยที่สุดเท่าที่ต้องใช้ · Separation of duties = แยกคนทำ/คนอนุมัติ · Need to know
> - DAC = เจ้าของกำหนดสิทธิ์เอง · MAC = ระบบกำหนดตามชั้นความลับ · RBAC = สิทธิ์ตามบทบาท · ABAC = ตามคุณลักษณะ
> - บัญชี privileged ต้องควบคุมเข้ม · ทบทวนสิทธิ์สม่ำเสมอ ลบสิทธิ์ทันทีเมื่อย้าย/ลาออก (กัน privilege creep)
> - NAC ตรวจอุปกรณ์ก่อนให้เข้าเครือข่าย
>
> อ่านเพิ่ม: [physical-security.md](physical-security.md) · [L56](../lessons/L56-aaa-radius-tacacs.md) · [L61](../lessons/L61-security-fundamentals.md) · ศัพท์: [vocabulary.md Domain 3](vocabulary.md#domain-3--access-controls-22)

19. ระบบที่ **เจ้าของไฟล์** ตัดสินว่าใครเข้าถึงได้ คือ
    A. MAC B. RBAC C. DAC D. ABAC
20. หน่วยงานทหารต้องการให้ระบบเทียบ **ชั้นความลับของเอกสาร** กับ **ระดับสิทธิ์ของบุคคล** ควรใช้
    A. DAC B. Mandatory Access Control C. RBAC D. Rule-based
21. firewall ที่อนุญาต traffic ตามเงื่อนไข IF/THEN คือ model ใด
    A. DAC B. MAC C. RBAC D. Rule-based access control
22. นโยบาย "ห้ามเข้าห้องเก็บเทป backup คนเดียว ต้องมีอย่างน้อย 2 คน" คือ
    A. Two-person rule B. Two-person control C. Two-person restriction D. Two-person integrity
23. ข้อใด **ไม่ใช่** เป้าหมายของ CPTED
    A. Natural surveillance B. Natural detection C. Natural access control D. Natural territorial reinforcement
24. อุปกรณ์ใดป้องกัน tailgating ได้ดีที่สุด
    A. CCTV B. ป้ายเตือน C. Mantrap D. ไฟส่องสว่าง
25. บัญชีที่หลายคนใช้ร่วมกัน (shared account) ทำลายคุณสมบัติใดมากที่สุด
    A. Availability B. Accountability C. Confidentiality D. Performance
26. หลักการที่ว่า "นักบัญชีไม่ควรมีสิทธิ์แก้หน้าเว็บบริษัท" คือ
    A. Least privilege B. Defense in depth C. Fail secure D. Need to know

## Domain 4 — Network Security (ข้อ 27–34)

> 📖 **อ่านก่อนทำ** — ทบทวนประเด็นเหล่านี้ก่อนลงมือตอบ
>
> - ทบทวน OSI/TCP-IP และ port สำคัญ (L02, L03, L14) ข้อสอบถามบ่อย
> - ภัยคุกคาม: DoS/DDoS · MITM · phishing · malware (virus, worm, trojan, ransomware) · side-channel
> - IDS = ตรวจจับและแจ้งเตือน · IPS = อยู่ในเส้นทางและบล็อกได้ · Firewall กรองตาม rule
> - แยกวง: DMZ (เซิร์ฟเวอร์ที่ภายนอกเข้าได้) · VLAN · Micro-segmentation · VPN เข้ารหัสการเชื่อมต่อผ่านเน็ต
> - Cloud: SaaS / PaaS / IaaS · Public / Private / Hybrid / Community · Shared responsibility
>
> อ่านเพิ่ม: [L64](../lessons/L64-ids-ips.md) · [L67](../lessons/L67-segmentation-dmz.md) · [L78](../lessons/L78-cloud-aws-vpc.md) · ศัพท์: [vocabulary.md Domain 4](vocabulary.md#domain-4--network-security-24)

27. `2606:4700::6810:7b60` คือ
    A. MAC address B. IPv4 C. IPv6 D. URL
28. ข้อใดเป็น public IP
    A. 192.168.250.3 B. 200.349.1.23 C. 103.23.50.222 D. 172.30.16.255
29. อุปกรณ์ใด **ป้องกัน** การบุกรุกเครือข่ายได้ดีที่สุด
    A. Router B. HIDS C. NIPS D. Wi-Fi AP
30. การโจมตีใดคงการควบคุมเครื่องเหยื่อจากระยะไกลได้ดีที่สุด
    A. Phishing B. Trojan C. DDoS D. Social engineering
31. SMTP ทำงานที่ OSI layer ใด
    A. 7 B. 4 C. 3 D. 2
32. สายเครือข่ายเสียทำให้ใช้งานไม่ได้ ปัญหาอยู่ที่ layer ใด
    A. Transport B. Network C. Physical D. Application
33. บริการใดให้ซอฟต์แวร์สำเร็จรูปผ่านอินเทอร์เน็ต
    A. IaaS B. PaaS C. SaaS D. MSP
34. วิธีที่ **ดีที่สุด** ในการลดพื้นที่โจมตีทางเครือข่ายของระบบ
    A. ปิด port และ service ที่ไม่จำเป็น B. ไม่ให้มีบัญชีกลุ่ม C. ถอนซอฟต์แวร์ที่ติดมา D. ลบบัญชีผู้ใช้ที่ไม่ใช้

## Domain 5 — Security Operations (ข้อ 35–40)

> 📖 **อ่านก่อนทำ** — ทบทวนประเด็นเหล่านี้ก่อนลงมือตอบ
>
> - Symmetric = กุญแจเดียว เร็ว (AES) · Asymmetric = คู่กุญแจ public/private (RSA, ECC) · Hash = ทางเดียวตรวจ integrity (SHA-256)
> - Digital signature = hash แล้วเซ็นด้วย private key ของผู้ส่ง ให้ integrity + non-repudiation
> - Data lifecycle: Create → Store → Use → Share → Archive → Destroy · ทำลายด้วย clearing / purging / physical destruction
> - Logging + SIEM รวมและวิเคราะห์ log · DLP กันข้อมูลรั่ว · Configuration management + baseline + patch
> - นโยบาย: AUP (การใช้งานที่ยอมรับได้) · BYOD · Password · Change management · Security awareness training
>
> อ่านเพิ่ม: [L65](../lessons/L65-crypto-pki.md) · [L68](../lessons/L68-siem-logging.md) · [L95](../lessons/L95-change-itil-documentation.md) · ศัพท์: [vocabulary.md Domain 5](vocabulary.md#domain-5--security-operations-18)

35. ผู้ใช้เดินทางพร้อมโน้ตบุ๊กและกังวลว่าจะถูกขโมย เทคโนโลยีใดปกป้องข้อมูลในเครื่องได้ดีที่สุด
    A. HTTPS B. HTTP C. VPN D. FDE
36. พนักงาน WFH ต้องการปกป้องข้อมูลที่รับส่งกับบริษัท **ไม่ว่าจะใช้แอปใด**
    A. HTTPS B. HTTP C. VPN D. FDE
37. ต้องการทำลายข้อมูลในฮาร์ดดิสก์อย่างปลอดภัย **แต่ยังอยากใช้ดิสก์ต่อ**
    A. Overwriting B. Formatting C. Purging D. Physical destruction
38. ต้องการ **รวม ปกป้อง และวิเคราะห์** log ขององค์กร
    A. DBMS B. NIDS C. SIEM D. IAM
39. สืบสวน traffic ที่พุ่งผิดปกติ ต้องการ **เชื่อมโยง** event ต่าง ๆ เข้าด้วยกัน คุณสมบัติใดของ log สำคัญที่สุด
    A. Accountability B. Auditability C. Availability D. Traceability
40. พนักงานใหม่อยากใช้มือถือส่วนตัวทำงาน ควรอ่านนโยบายใด
    A. AUP B. BYOD policy C. Password policy D. Change management policy

<details><summary><b>เฉลย</b></summary>

1. **A** — ข้อมูลตกค้าง (data remanence) อาจหลุดถึงลูกค้ารายถัดไป ต้อง sanitize → L65
2. **C** — backup มีไว้กู้ข้อมูลให้กลับมาใช้ได้ → L61, L93
3. **B** — ไม่ให้คนเดียวแก้ข้อมูล/ทุจริตได้ครบวงจร → L56
4. **D** — ข้อนี้มีทุกอย่าง แต่สิ่งที่ถามคือ "พิสูจน์ต่อบุคคลที่สาม" → L61
5. **C** — have + are · ข้ออื่นเป็นปัจจัยประเภทเดียวกัน → L61
6. **A** → L61
7. **D** — ระบุระดับที่ยอมเบี่ยงเบนได้ชัดเจน → L61
8. **A** — B และ D เป็น administrative → L61
9. **B** — ป้ายไม่ได้หยุดใคร แค่ทำให้ไม่อยากลงมือ → L61
10. **A** → L61
11. **D** → L61
12. **D** — canon ที่ถูกคือ "Advance and protect the profession" → L61
13. **B** — ยังไม่ยืนยันว่ากระทบ CIA จึงยังเป็นแค่ event → L70
14. **B** → L70
15. **B** — ตาม NIST SP 800-61 → L70
16. **เท็จ** — BCP เป็นของทั้งองค์กร ฝ่ายธุรกิจและผู้บริหารเป็นเจ้าของ → L70, L93
17. **B** → L93
18. **C** — MTD ≥ RTO + WRT → 8 − 2 = 6 → L93
19. **C** → L61
20. **B** → L61
21. **D** → L61
22. **D** — เฉพาะเจาะจงกว่า two-person rule และเป็นเรื่องการเข้าพื้นที่ → physical-security.md
23. **B** → physical-security.md
24. **C** → physical-security.md
25. **B** — ระบุตัวคนทำไม่ได้ → L56
26. **A** → L56
27. **C** → L18
28. **C** — B ผิดเพราะ 349 เกิน 255 · A และ D เป็น private → L08
29. **C** — IPS แบบเครือข่ายบล็อกได้ · HIDS แค่ตรวจจับที่เครื่องเดียว → L64
30. **B** — Trojan ติดตั้ง backdoor → L64
31. **A** → L02
32. **C** → L02, L04
33. **C** → L78
34. **A** → L14
35. **D** — data at rest → L65
36. **C** — data in transit ครอบทุกแอป · HTTPS ครอบแค่เว็บ → L65
37. **C** — purge (เช่น crypto erase) ปลอดภัยกว่าการเขียนทับ และยังใช้ดิสก์ต่อได้ · format ยังกู้ข้อมูลได้ · ทำลายแล้วใช้ต่อไม่ได้ → L65
38. **C** → L68
39. **D** → L68
40. **B** → L95
</details>

⬅️ กลับ: **[CC-Track](README.md)**
