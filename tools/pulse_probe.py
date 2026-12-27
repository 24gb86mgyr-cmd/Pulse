#!/usr/bin/env python3
"""PULSE bench bring-up: scan and inspect an explicitly selected BLE watch.

No GATT writes, forced pairing, OTA commands, or health-data reads.
Scan output is local bench information; do not publish raw identifiers.
"""
import argparse
import asyncio
import json
import sys

# Standard Device Information Service fields; deliberately exclude serial number.
DIS = {
    "00002a29-0000-1000-8000-00805f9b34fb": "manufacturer",
    "00002a24-0000-1000-8000-00805f9b34fb": "model",
    "00002a26-0000-1000-8000-00805f9b34fb": "firmware",
    "00002a27-0000-1000-8000-00805f9b34fb": "hardware",
    "00002a28-0000-1000-8000-00805f9b34fb": "software",
}


def name_of(device, adv):
    return adv.local_name or device.name or ""


def matches(device, adv, names):
    return any(n.casefold() in name_of(device, adv).casefold() for n in names)


async def run(args):
    from bleak import BleakClient, BleakScanner

    found = await BleakScanner.discover(timeout=args.seconds, return_adv=True)
    if args.command == "scan":
        rows = [
            {
                "name": name_of(dev, adv),
                "local_identifier": dev.address,
                "rssi_dbm": adv.rssi,
                "advertised_service_uuids": sorted(adv.service_uuids or []),
                "manufacturer_company_ids": sorted(adv.manufacturer_data),
            }
            for dev, adv in found.values()
            if args.all or matches(dev, adv, args.name or ["TJ37", "MOYOUNG"])
        ]
        print(json.dumps(rows, indent=2))
        if not rows:
            print("No matching advertiser. Close Da Fit, disable phone Bluetooth temporarily, wake the watch, retry; use scan --all locally if necessary.", file=sys.stderr)
            return 2
        return 0

    targets = [
        (dev, adv) for dev, adv in found.values()
        if dev.address.casefold() == args.identifier.casefold()
    ]
    if len(targets) != 1:
        print("Selected identifier not found uniquely in this scan. Re-run scan on this host.", file=sys.stderr)
        return 2
    dev, adv = targets[0]
    report = {"name": name_of(dev, adv), "services": [], "device_information": {}}
    async with BleakClient(dev, timeout=20) as client:
        for service in client.services:
            entry = {"uuid": service.uuid, "characteristics": []}
            for char in service.characteristics:
                entry["characteristics"].append({
                    "uuid": char.uuid,
                    "properties": sorted(char.properties),
                })
                key = DIS.get(char.uuid.lower())
                if args.device_info and key and "read" in char.properties:
                    try:
                        raw = await client.read_gatt_char(char)
                        report["device_information"][key] = bytes(raw).decode("utf-8", errors="replace").rstrip("\x00")
                    except Exception as exc:
                        # Avoid including raw OS error text / identifiers in report.
                        report["device_information"][key] = {"error": type(exc).__name__}
            report["services"].append(entry)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="locally identify the watch")
    scan.add_argument("--name", action="append", help="case-insensitive name fragment; repeat as needed")
    scan.add_argument("--all", action="store_true", help="local-only view of all advertisers")
    inspect = sub.add_parser("inspect", help="enumerate GATT on one explicitly selected peripheral")
    inspect.add_argument("--identifier", required=True, help="host-local identifier from scan (UUID on macOS)")
    inspect.add_argument("--device-info", action="store_true", help="also read standard non-serial device information")
    for command in (scan, inspect):
        command.add_argument("--seconds", type=float, default=20.0)
    return p


def main():
    p = parser()
    args = p.parse_args()
    if not 1 <= args.seconds <= 120:
        p.error("--seconds must be between 1 and 120")
    try:
        return asyncio.run(run(args))
    except ModuleNotFoundError as exc:
        if exc.name == "bleak":
            print("Install Bleak in your virtual environment: python -m pip install bleak", file=sys.stderr)
            return 1
        raise
    except KeyboardInterrupt:
        return 130
    except Exception as exc:
        print(f"BLE operation failed ({type(exc).__name__}). Check Bluetooth permissions, radio availability, and companion-app connection.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
