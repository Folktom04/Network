# 🧪 ห้องแล็บวง LAN (LAN Lab Simulator)

หน้าเว็บจำลองเครือข่าย LAN แบบโต้ตอบ — ไฟล์เดียว เปิดในเบราว์เซอร์ได้ทันที ไม่ต้องติดตั้งอะไร

**เปิดใช้:** ดาวน์โหลด [`index.html`](index.html) แล้วดับเบิลคลิกเปิดในเบราว์เซอร์ (ใช้ได้ทั้งคอมและมือถือ) · ฉบับออนไลน์ (12 โจทย์ + อ่านก่อนลงมือ): https://claude.ai/artifact/V9RFh4X7MYAEu6R2heE3Z1

## ทำอะไรได้

| ส่วน | รายละเอียด |
|---|---|
| วางอุปกรณ์ | อุปกรณ์ปลายทาง (PC, โน้ตบุ๊ก, เซิร์ฟเวอร์, เครื่องพิมพ์, มือถือ, กล้อง IP, NAS ฯลฯ), ฮับ, รีพีตเตอร์, สวิตช์, AP, เราเตอร์, เราเตอร์ไร้สาย, ไฟร์วอลล์, โมเด็ม/ONU, อินเทอร์เน็ต |
| เดินสาย | UTP, ไฟเบอร์, Wi-Fi (ตรวจจำนวนพอร์ต/ความสามารถ Wi-Fi ของอุปกรณ์ให้) |
| ดูแพ็กเก็ตวิ่งจริงทีละ hop | DHCP (Discover/Offer, APIPA 169.254 เมื่อหา DHCP ไม่เจอ), Ping (Echo Request/Reply), Broadcast, ฮับ flood ทุกพอร์ต vs สวิตช์เรียนรู้ตาราง MAC, เราเตอร์หยุด broadcast, กฎไฟร์วอลล์ |
| เทอร์มินัล & สคริปต์ | พิมพ์คำสั่ง (`help` ดูทั้งหมด) หรือเขียนสคริปต์สร้างเครือข่าย/ทดสอบอัตโนมัติ มีสคริปต์ตัวอย่าง |
| เครือข่ายตัวอย่าง | ออฟฟิศ, บ้าน, Hub vs Switch, ลูป Broadcast, **ออฟฟิศ 24 อุปกรณ์ (ฝึกสแกน)** |
| **สแกนอุปกรณ์** | กวาดหา IP แล้วแสดงชื่อ รุ่น serial version เวลาที่เปิดเครื่อง และพอร์ต ใช้ได้กับทุกวงบนกระดาน |
| **เปิดผลสแกนจริง** | เปิด `devices.csv`, `found.csv` หรือไฟล์ของสคริปต์ที่เขียนเอง แล้วเทียบกับเฉลยของวงจำลอง |
| **โจทย์แก้ปัญหา (ticket)** | 13 เคสจากงานจริง แบ่งระดับ Easy / Medium / Hard / **Advanced** มีส่วน **📖 อ่านก่อนลงมือ** (ความรู้ที่ต้องใช้ + คำสั่งที่ช่วยได้ + ลิงก์บทเรียน) เป้าหมาย คำใบ้ จับเวลา และตรวจคำตอบ |

## โจทย์ในแล็บ ↔ บทเรียน

| ระดับ | โจทย์ | บทที่เกี่ยวข้อง |
|---|---|---|
| Easy | เครื่องเดียวใช้งานไม่ได้ | [L04 สาย](../../lessons/L04-cabling-physical.md), [L30 Troubleshooting](../../lessons/L30-troubleshooting-methodology.md) |
| Easy | ตั้ง IP ผิดวง | [L08 IPv4](../../lessons/L08-ipv4-addressing.md), [L09 Subnetting](../../lessons/L09-subnetting.md) |
| Medium | IP ชนกัน | [L11 ARP](../../lessons/L11-arp.md), [L15 DHCP](../../lessons/L15-dhcp.md) |
| Medium | ได้ IP 169.254 ทั้งห้อง | [L15 DHCP](../../lessons/L15-dhcp.md) |
| Medium | เข้าเว็บไม่ได้ทั้งออฟฟิศ | [L62 Firewall](../../lessons/L62-firewall-ngfw.md), [L53 ACL](../../lessons/L53-acl.md) |
| Medium | ฮับพอร์ตเต็ม | [L05 อุปกรณ์เครือข่าย](../../lessons/L05-network-devices.md) |
| Medium | Wi-Fi ต่อได้แต่ไม่มีเน็ต | [L51 Wireless](../../lessons/L51-wireless-basics.md), [L15 DHCP](../../lessons/L15-dhcp.md) |
| Hard | อินเทอร์เน็ตล่มหลังย้ายอุปกรณ์ | [L30 Troubleshooting](../../lessons/L30-troubleshooting-methodology.md), [L17 NAT](../../lessons/L17-nat-pat.md) |
| Hard | ระบบสแกนเจออุปกรณ์ไม่ครบ | [L39 CDP/LLDP](../../lessons/L39-cdp-lldp-documentation.md), [L55 SNMP](../../lessons/L55-ntp-syslog-snmp.md), [L81 Python](../../lessons/L81-python-for-network.md) |
| Advanced | เปิดสาขาใหม่ เข้าเซิร์ฟเวอร์สำนักงานใหญ่ไม่ได้ (หลาย subnet, WAN/VPN) | [L41 Routing](../../lessons/L41-routing-table-static.md), [L57 WAN](../../lessons/L57-wan-technologies.md), [L58 IPsec](../../lessons/L58-ipsec-site-to-site.md) |
| Advanced | แขกเข้าเซิร์ฟเวอร์ภายในได้ (แยกวง Wi-Fi แขก) | [L32 VLAN](../../lessons/L32-vlan.md), [L52 WLAN](../../lessons/L52-wlan-enterprise.md), [L67 Segmentation](../../lessons/L67-segmentation-dmz.md) |
| Advanced | สายเส้นเดียวขาด เซิร์ฟเวอร์ล่มทั้งออฟฟิศ (Single Point of Failure) | [L35 STP](../../lessons/L35-stp.md), [L37 EtherChannel](../../lessons/L37-etherchannel-lacp.md), [L93 HA/DR](../../lessons/L93-ha-dr.md) |
| Advanced | ออกแบบออฟฟิศใหม่ตั้งแต่ศูนย์ (งานติดตั้งจริง) | [L40 Campus design](../../lessons/L40-campus-design.md), [L92 Design](../../lessons/L92-network-design-methodology.md), [L95 Documentation](../../lessons/L95-change-itil-documentation.md) |

## สแกนอุปกรณ์ในวง

วงออฟฟิศ 24 อุปกรณ์เป็นชุดเดียวกับ [netcollect](../netcollect/README.md) `lab start --topology office` คือ IP, ชื่อ, รุ่น และเครื่องที่มีปัญหา 6 ตัวเหมือนกัน

- **ฝึกบนเว็บ:** เลือกตัวอย่าง "ออฟฟิศ 24 อุปกรณ์" กด **เริ่มสแกน** แตะ IP ในตารางเพื่อดูรายละเอียด ลองเปลี่ยนเวลารอ, SNMP v2c/v3, การไล่เพื่อนบ้าน หรือถอดสายแล้วสแกนใหม่
- **ใช้กับสคริปต์จริง:** สคริปต์เข้ามาสแกนในหน้าเว็บไม่ได้ ให้รันกับวงของ netcollect บนคอม แล้วเปิดไฟล์ผลที่หน้านี้ ไฟล์ต้องมีคอลัมน์ `ip` ส่วน `name`, `model`, `serial`, `vendor`, `version`, `uptime` มีหรือไม่มีก็ได้ ไฟล์ถูกอ่านในเบราว์เซอร์เท่านั้น
- **คำสั่ง:** `tpl scan`, `scan`, `scan timeout 4`, `scan lldp on|off`, `scan snmp v3|v2c`, `fault <ชื่อ> <ชนิด|none>`

ข้อมูลอุปกรณ์อยู่ใน `const DV` ของ `index.html` ถ้าแก้ `topology-office.yaml` ต้องแก้ที่นี่ให้ตรงกันด้วย

> โจทย์ Easy–Hard ฝึกระดับ 1–3 ในแผน CCNA · โจทย์ Advanced ฝึกระดับ 4 (คิดแบบงานจริง: ออกแบบ แยกวง กันจุดเสียจุดเดียว)
> ในแล็บ IP ภายใน (192.168.x.x) ส่งข้ามอินเทอร์เน็ตไม่ได้ เหมือนของจริง — เชื่อมสาขาต้องใช้สาย WAN ตรง (แทน WAN/VPN)
> แล็บนี้เป็นแบบจำลองเพื่อเข้าใจหลักการ ไม่ใช่ Cisco IOS จริง — การฝึกคำสั่ง IOS ให้ใช้ Packet Tracer / GNS3 ต่อ
> ข้อมูลที่วาดไว้บันทึกในเบราว์เซอร์ของเครื่องที่เปิดเท่านั้น

⬅️ [README หลัก](../../README.md) · [แผน CCNA](../../CCNA-Dec-2026-plan.md) · [netcollect](../netcollect/README.md)
