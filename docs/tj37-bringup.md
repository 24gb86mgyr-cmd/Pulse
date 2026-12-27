# PULSE / TJ37 — bench bring-up R00.1

**Goal:** transform an owned, non-worn watch into a Night-Heron desk/peripheral display with locally controlled software. No offensive behavior, medical claims, or deliberate destruction. Experimental firmware may brick the unit; that risk is acceptable to the hardware owner, but retain the stock firmware and recovery evidence where feasible.

## Evidence and unknowns

- Target TJ37; standard Device Information read confirmed firmware revision `JLQFNLST1.1`, manufacturer `MOYOUNG-V2`, software `MOY-8O92-2.0.1`.
- Two macOS scans and a direct connection succeeded; service discovery was completed and standard device information read. USB charging cable produced no observed USB enumeration change.
- Observed services: `180D`, `180F`, `180A`, `FEEA`, `FEE7`, `190E`, and `AE00`. On AE00, AE01 supports write-without-response and AE02 supports notify. This is a strong match for standard JieLi RCSP; FEEA and manufacturer string match MoYoung V2. This does not identify the exact silicon or establish OTA acceptance.
- SoC/CPU architecture, memory map, display/touch controllers, bootloader and firmware image format remain **unknown**. Next seek device target-information metadata and direct board identification before selecting an SDK. Never short unidentified pads or apply unverified voltages.
- The device is owner-authorized. Device-specific identifiers and any study-related data must remain private.

## A — Stock firmware discovery (no device writes)

From the repository root, on the operator's Mac or Linux BLE host:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install bleak
python tools/pulse_probe.py scan
```

Wake the watch. Close Da Fit and temporarily turn off Bluetooth on the companion phone if the watch is connected to it. Grant terminal Bluetooth access where needed. On macOS the identifier is a host-specific CoreBluetooth UUID, not necessarily the MAC on the watch screen.

If the scan names do not match, use `python tools/pulse_probe.py scan --all` locally, compare the scan with the watch on/off, and select only the owned target. Do not publish raw scans.

```sh
python tools/pulse_probe.py inspect --identifier 'HOST_LOCAL_IDENTIFIER' --device-info
```

The inspect command enumerates GATT and optionally reads only standard manufacturer, model, hardware, firmware and software fields. It does not write, pair explicitly, read health data, or invoke OTA. A successful connection does not establish firmware access; firmware update support does not establish a reversible flash path.

## B — Identify the board

Collect well-lit photos of front and rear housing, then, if the case can be opened safely, both sides of the PCB. Identify processor markings, any external flash, board revision, LCD/touch flex labels and battery connector. Disconnect the charger before opening; do not puncture or bend the lithium pouch, pry against it, or short pads. Stop if the enclosure is swollen, hot or difficult to separate without damaging the battery. Do not apply power to unidentified pads.

Use chip markings and board layout to select the toolchain:
- ESP32 family: confirm Espressif part number and boot/programming access before considering ESP-IDF or esptool.
- JieLi: identify exact family, update container and supported SDK; RCSP alone is not proof of a particular processor.
- Realtek or other: identify exact SoC, SDK, boot and image layout from vendor documentation.

## C — Firmware investigation

Archive an exact-match firmware package or obtain a read-only backup via a documented interface, if available. Record SHA-256 locally, image sizes, format, flash mapping, and recovery prerequisites. Do not publish opaque vendor firmware, device secrets, chip keys or raw dumps. Compare board-specific SDK support. Identify the smallest useful custom change first (e.g. a static PULSE splash or demo) rather than transplanting a random watch image.

If the target proves to be a bare-metal/RTOS device, "root" means control over application firmware or a documented boot/recovery interface, not a Linux root login. Stock firmware remains a viable integration route if replacement cannot be responsibly qualified.

## D — Night-Heron desk-node milestones

1. Stock first: repeatable local connection and display one authorized message.
2. Local display: custom watch face or supported visual resource, with recovery steps.
3. Native firmware: minimal display/button/touch/ BLE on the identified board, preserving charging and power behavior.
4. Integration: local approved status and message interface to NEXUS, independent of vendor cloud where possible.

Hardware execution, flashing and merge remain subject to HERON authority and existing coordination rules.

## References

- [Gadgetbridge MoYoung protocol](https://freeyourgadget.codeberg.page/gadgetbridge_org/internals/specifics/moyoung-protocol/) — V1/V2 protocol observations.
- [Gadgetbridge MoYoung devices](https://gadgetbridge.org/gadgets/wearables/moyoung/) — examples and supported features, not proof of TJ37 compatibility.
- [jphein/moyoung-watch](https://github.com/jphein/moyoung-watch) — separate Realtek-class MoYoung target; useful comparison, not an identified match.
- [JieLi OTA SDK](https://github.com/Jieli-Tech/Android-JL_OTA) — relevant only if target hardware/protocol is confirmed.
- [Bleak](https://bleak.readthedocs.io/) — cross-platform BLE transport.
