"""สคริปต์กวาดหาอุปกรณ์แบบสั้นที่สุด ใช้เป็นจุดเริ่มต้นของระบบที่จะสร้างเอง

    python examples/mini_scan.py 127.0.10.0/24 127.0.20.0/24        # วงจำลอง (เปิด lab ไว้ก่อน)
    python examples/mini_scan.py 192.168.1.0/24 --port 161          # วงจริงที่ได้รับอนุญาตเท่านั้น

อ่านรหัส SNMP (community) จาก environment variable ชื่อ SNMP_COMMUNITY
"""
import argparse
import asyncio
import csv
import ipaddress
import os
import sys

from pysnmp.hlapi.v3arch.asyncio import (CommunityData, ContextData, ObjectIdentity, ObjectType, SnmpEngine,
                                         UdpTransportTarget, get_cmd)

# ข้อมูลที่ถามทุกเครื่อง: OID มาตรฐานที่แทบทุกยี่ห้อตอบ
OIDS = {
    "name": "1.3.6.1.2.1.1.5.0",         # sysName
    "description": "1.3.6.1.2.1.1.1.0",  # sysDescr: ยี่ห้อ/รุ่น/version มักอยู่ในข้อความนี้
    "location": "1.3.6.1.2.1.1.6.0",     # sysLocation
    "uptime": "1.3.6.1.2.1.1.3.0",       # sysUpTime หน่วย 1/100 วินาที
}


async def ask(engine, ip, args, limit):
    """ถามอุปกรณ์ 1 ตัว คืนค่า dict หรือ None ถ้าไม่ตอบ"""
    async with limit:                    # จำกัดจำนวนที่ถามพร้อมกัน
        target = await UdpTransportTarget.create((ip, args.port), timeout=1, retries=1)
        error, status, _, answers = await get_cmd(
            engine, CommunityData(os.environ["SNMP_COMMUNITY"], mpModel=1), target, ContextData(),
            *[ObjectType(ObjectIdentity(o)) for o in OIDS.values()], lookupMib=False)
    if error or status:
        return None
    row = {"ip": ip, **{key: " ".join(str(value).split()) for key, (_, value) in zip(OIDS, answers)}}
    row["uptime"] = f"{int(row['uptime']) // 8_640_000} days" if row["uptime"].isdigit() else ""
    return row


async def main(args):
    ips = [str(ip) for net in args.subnet for ip in ipaddress.ip_network(net).hosts()]
    engine, limit = SnmpEngine(), asyncio.Semaphore(100)
    rows = [r for r in await asyncio.gather(*(ask(engine, ip, args, limit) for ip in ips)) if r]
    engine.close_dispatcher()

    for r in rows:
        print(f"{r['ip']:<15} {r['name']:<14} {r['uptime']:<10} {r['description'][:70]}")
    with open(args.output, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, ["ip", *OIDS])
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nพบ {len(rows)} เครื่อง จาก {len(ips)} IP -> {args.output}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("subnet", nargs="+")
    p.add_argument("--port", type=int, default=1161)
    p.add_argument("--output", default="found.csv")
    arguments = p.parse_args()
    if "SNMP_COMMUNITY" not in os.environ:
        sys.exit("ยังไม่ได้ตั้ง SNMP_COMMUNITY")
    if sys.platform == "win32":          # loop แบบนี้ทำงานกับ UDP บน Windows ได้แน่นอนกว่า
        with asyncio.Runner(loop_factory=asyncio.SelectorEventLoop) as runner:
            runner.run(main(arguments))
    else:
        asyncio.run(main(arguments))
