# วงแลนออฟฟิศตัวอย่าง (Packet Tracer 9.2)

ไฟล์แล็บ: `sample-office-lan.pkt` · สร้างและทดสอบใน Packet Tracer 9.2.0 (เวอร์ชันเก่ากว่าอาจเปิดไม่ได้)

![ผังวงแลน](sample-office-lan.jpg)

## อุปกรณ์และการเชื่อมต่อ

| จาก | พอร์ต | ไป | พอร์ต | ชนิด |
|---|---|---|---|---|
| R1 (2911) | G0/0 | SW1-CORE (2960) | G0/1 | trunk |
| SW1-CORE | G0/2 | SW2-STAFF (2960) | G0/1 | trunk |
| SW1-CORE | F0/24 | SW3-GUEST (2960) | F0/24 | trunk |
| SRV1 | F0 | SW1-CORE | F0/1 | VLAN 30 |
| PC1-STAFF, PC2-STAFF | F0 | SW2-STAFF | F0/1, F0/2 | VLAN 10 |
| PRN1 | F0 | SW2-STAFF | F0/10 | VLAN 10 |
| PC3-ACC | F0 | SW2-STAFF | F0/11 | VLAN 20 |
| PC4-GUEST, PC5-GUEST | F0 | SW3-GUEST | F0/1, F0/2 | VLAN 40 |

## VLAN และ IP

| VLAN | ใช้กับ | วง | Gateway (R1) | การแจก IP |
|---|---|---|---|---|
| 10 | พนักงาน | 192.168.10.0/24 | .1 | DHCP เริ่มที่ .21 · PRN1 = .10 |
| 20 | บัญชี | 192.168.20.0/24 | .1 | DHCP เริ่มที่ .21 |
| 30 | เซิร์ฟเวอร์ | 192.168.30.0/24 | .1 | SRV1 = .10 (static) |
| 40 | แขก | 192.168.40.0/24 | .1 | DHCP เริ่มที่ .21 |
| 99 | จัดการอุปกรณ์ | 192.168.99.0/24 | .1 | SW1 = .11, SW2 = .12, SW3 = .13 |

ACL `GUEST-IN` บน R1 G0/0.40 กันวงแขกไม่ให้เข้าวงภายใน และทุกอุปกรณ์ตั้งให้ส่ง syslog/NTP ไปที่ SRV1

## ลองเล่น

1. PC1-STAFF → Desktop → Command Prompt: `ping 192.168.30.10` ต้องผ่าน
2. PC4-GUEST: `ping 192.168.30.10` ต้องขึ้น Destination host unreachable
3. R1 → CLI: `show ip dhcp binding`, `show access-lists`, `show ip interface brief`
4. SW1-CORE → CLI: `show vlan brief`, `show interfaces trunk`

ถ้า ping แรกหลังเปิดไฟล์หายไป 1 แพ็กเก็ต เป็นเรื่องปกติ (รอ ARP) และรอประมาณ 30 วินาทีให้ไฟลิงก์เขียวก่อน

## สิ่งที่ยังไม่ได้ทำ

- ยังไม่มีรหัสผ่าน, SSH, port security, DHCP snooping
- พนักงานกับบัญชียังเข้าหากันได้
- ไม่มีอินเทอร์เน็ตจำลองและ DNS (เข้าเครื่องด้วย IP)
