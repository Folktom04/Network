# วงออฟฟิศจำลองสำหรับทดสอบระบบสแกนอุปกรณ์

วงนี้มีอุปกรณ์ 24 ตัว 11 ประเภท (ไม่รวม PC กับ IoT) ในนั้น 6 ตัวตั้งใจให้มีปัญหา รันบนคอมเครื่องเดียว ไม่ต้องมี Docker หรือ VM แต่ละตัวมี IP ของตัวเอง และตอบสคริปต์ผ่าน SNMP, SSH หรือ HTTPS API จริง

> ⚠️ ฝึกกับวงนี้ก่อน ถ้าจะสแกนวงของบริษัทต้องได้รับอนุญาตจากผู้ดูแลก่อนเสมอ

## ในวงมีอะไรบ้าง

| วง | อุปกรณ์ | สคริปต์เห็นอะไร |
|---|---|---|
| 127.0.10.x จัดการอุปกรณ์ | Router Cisco, Switch Cisco 2 ตัว, Switch Aruba, FortiGate, Palo Alto, Wireless controller, UPS | ชื่อ รุ่น serial version |
| 127.0.20.x เซิร์ฟเวอร์ | Linux, Windows Server, ESXi, NAS Synology | ESXi กับ NAS ได้รุ่นและ serial · Linux กับ Windows ได้แค่ชื่อและระบบ |
| 127.0.30.x ผู้ใช้ | Printer, IP phone, PC 2 เครื่อง | Printer ครบ · phone ได้ชื่อกับรุ่น · PC ได้แค่ IP กับ MAC |
| 127.0.40.x กล้อง | กล้อง Axis, IoT sensor | กล้องได้รุ่นกับ version · sensor ได้แค่ IP กับ MAC |
| 127.0.50.x Wi-Fi | Access point | ชื่อกับรุ่น จาก switch ที่มันต่ออยู่ |
| 127.0.60.x สาขา | Router MikroTik, Switch Huawei | ชื่อ รุ่น serial version |

อุปกรณ์แต่ละตัวตอบไม่เท่ากันโดยตั้งใจ เพราะวงจริงก็เป็นแบบนี้ วงสาขากับ Wi-Fi ไม่ได้อยู่ในช่วงที่กวาด สคริปต์ต้องไล่จากเพื่อนบ้านของ switch (LLDP) ถึงจะเจอ

## อุปกรณ์ที่ตั้งใจให้มีปัญหา

วงที่ทำงานถูกหมดทดสอบอะไรไม่ได้ จึงใส่ปัญหาที่เจอบ่อยในวงจริงไว้ 6 แบบ

| อุปกรณ์ | ปัญหา | ผลที่ถูกต้อง |
|---|---|---|
| ACC-SW-3F 127.0.10.13 | เครื่องดับ | ไม่อยู่ในรายการอุปกรณ์ เหลือแค่ IP/MAC ค้างใน `hosts.csv` |
| ACC-SW-4F 127.0.10.14 | รหัส SNMP ไม่ตรง | SNMPv3 ขึ้นใน `errors.csv` ว่า Wrong SNMP PDU digest · ถ้าใช้ v2c จะเงียบ |
| ACC-SW-5F 127.0.10.15 | รหัส SSH ไม่ตรง | `discover` เจอครบ แต่ `collect` ขึ้น FAIL |
| ACC-SW-6F 127.0.10.16 | เปิดเครื่องอยู่แต่ปิด SNMP | ping ตอบ แต่ได้แค่ชื่อกับรุ่นจาก LLDP ไม่มี serial |
| SRV-OLD-01 127.0.20.30 | ตอบช้า 2.5 วินาที | ไม่เจอเมื่อใช้ `--timeout 1` แต่เจอเมื่อใช้ `--timeout 4` |
| ไม่มีชื่อ 127.0.30.99 | ข้อมูลไม่ครบ ไม่รู้จักยี่ห้อ | เจอเครื่อง ช่องชื่อกับรุ่นว่าง และสคริปต์ต้องไม่หยุดทำงาน |

ตอนเปิดวง ระบบสร้างไฟล์เฉลย `lab-run/answers.csv` ที่บอกผลที่ถูกต้องของทุกเครื่อง เปิดเทียบกับผลของสคริปต์ได้เลย

ลองหาเครื่องที่ตอบช้า (หลังทำข้อ 4 ด้านล่างแล้ว):
```powershell
python -m netcollect discover --snmp-version 3 --snmp-port 1161 --timeout 4 --subnet 127.0.20.30/32
```

## วิธีใช้บน Windows

**1. เตรียมเครื่อง (ครั้งเดียว)** ติดตั้ง Python 3.11 ขึ้นไปจาก python.org และติ๊ก *Add python.exe to PATH* จากนั้นเปิด PowerShell ในโฟลเดอร์ `netcollect` (โฟลเดอร์ที่มี `requirements.txt`)

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process Bypass
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
`Set-ExecutionPolicy -Scope Process` อนุญาตให้รันสคริปต์เฉพาะหน้าต่างนี้ ปิดหน้าต่างแล้วค่ากลับเป็นเหมือนเดิม

**2. ทดสอบว่าทุกอย่างทำงาน**
```powershell
python -m netcollect lab selftest --topology office
```
บรรทัดสุดท้ายต้องขึ้น `checks passed` ครบทุกข้อ

**3. เปิดวงทิ้งไว้** ถ้า Windows Firewall ถาม เลือก Private networks แล้วอย่าปิดหน้าต่างนี้
```powershell
python -m netcollect lab start --topology office
```

**4. กวาดหาอุปกรณ์** เปิด PowerShell หน้าต่างที่สองในโฟลเดอร์เดิม
```powershell
Set-ExecutionPolicy -Scope Process Bypass
.venv\Scripts\Activate.ps1
. .\lab-run\lab.ps1
python -m netcollect discover --snmp-version 3 --snmp-port 1161 --timeout 1 -w 128 --subnet 127.0.10.0/24 --subnet 127.0.20.0/24 --subnet 127.0.30.0/24 --subnet 127.0.40.0/24 --seed 127.0.10.2 --scope 127.0.0.0/8 --arp --inventory-defaults lab-run/lab-inventory-defaults.yaml --inventory-out lab-run/inventory.yaml
```
ได้ตาราง IP, ชื่อ, ยี่ห้อ, รุ่น, serial, version, ประเภท และไฟล์ Excel ในโฟลเดอร์ `output`

**5. ดึงข้อมูลการทำงาน** (CPU, พอร์ต, routing, VPN) จากเครื่องที่ล็อกอินได้
```powershell
python -m netcollect collect -i lab-run/inventory.yaml
```
ผลต้องเจอปัญหาที่ใส่ไว้ เช่น ACC-SW-1F CPU 88% และสายเสียที่พอร์ต Gi1/0/5, EDGE-RTR-01 BGP ไม่ขึ้น และ ACC-SW-5F ขึ้น FAIL

บน Linux ใช้คำสั่งเดียวกัน เปลี่ยนแค่ `source .venv/bin/activate` และ `source lab-run/lab.env`

## ใช้กับสคริปต์ที่เขียนเอง

เปิดวงตามข้อ 3 และโหลดรหัสตามข้อ 4 แล้วรันตัวอย่างสั้น ๆ นี้
```powershell
python examples/mini_scan.py 127.0.10.0/24 127.0.20.0/24 127.0.30.0/24 127.0.40.0/24
```
[`examples/mini_scan.py`](examples/mini_scan.py) ทำ 3 อย่าง: ไล่ถามทุก IP → เก็บเครื่องที่ตอบ → บันทึก `found.csv` แก้ต่อเป็นระบบของตัวเองได้เลย

ค่าที่สคริปต์ต้องใช้กับวงนี้ (ใช้ได้เฉพาะ lab)

| ช่องทาง | พอร์ต | รหัส |
|---|---|---|
| SNMP v2c | UDP 1161 | community `lab-community` |
| SNMP v3 | UDP 1161 | user `labuser`, auth SHA `lab-auth-pass`, priv AES `lab-priv-pass` |
| SSH (Cisco) | TCP 2222 | `labadmin` / `lab-ssh-pass` |
| HTTPS API (FortiGate, Palo Alto) | TCP 8443 | token ใน `lab-run/lab.ps1` |

วงจริงใช้พอร์ตปกติ คือ SNMP 161, SSH 22, HTTPS 443

## เพิ่มอุปกรณ์เอง

คัดลอก `netcollect/lab/topology-office.yaml` เป็น `my-lab.yaml` แล้วเพิ่มใต้ `devices:` จากนั้นรัน `python -m netcollect lab start --topology my-lab.yaml`
```yaml
  - name: SW-JUNIPER-01
    kind: snmp                                  # อุปกรณ์อะไรก็ได้ที่ตอบ SNMP
    ip: 127.0.10.61                             # ต้องขึ้นต้นด้วย 127 และไม่ซ้ำ
    model: EX2300-24T
    serials: [JW0219123456]
    version: 20.4R3.8
    sys_object_id: 1.3.6.1.4.1.2636.1.1.1.2.131  # เลข 2636 = Juniper
    sys_descr: Juniper Networks, Inc. ex2300-24t Ethernet Switch, kernel JUNOS 20.4R3.8
    entity: true                                # ตอบรุ่น/serial แบบมาตรฐาน (ENTITY-MIB)
```

## ข้อจำกัด

- อย่าใช้ ping ตัดสินว่าเจอเครื่องหรือไม่ เพราะ IP 127.x ทุกตัวตอบ ping หมด วงนี้จึงใช้ SNMP กับตาราง ARP แทน
- อุปกรณ์ตอบคำถามได้ แต่ไม่ได้ส่งต่อข้อมูลจริง ถ้าจะฝึก routing หรือ VLAN ใช้ Packet Tracer
- ข้อมูลเป็นค่าสมมติที่จัดรูปแบบตามอุปกรณ์จริง ก่อนใช้กับวงจริงให้ลองกับเครื่องเดียวก่อน

⬅️ [LAB.md](LAB.md) · [DISCOVER.md](DISCOVER.md) · [README](README.md)
