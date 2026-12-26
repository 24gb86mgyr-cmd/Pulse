<div align="center">

# P U L S E

**NIGHT-HERON / WEARABLE SYSTEMS LAB**

`LOCAL FIRST` · `BLE` · `HUMAN IN THE LOOP`

```text
       /\          /\
______/  \__/\____/  \________
         P U L S E
```

*An experimental interface between the wrist and the Night-Heron ecosystem.*

[Architecture](#architecture) · [Capabilities](#capabilities) · [Roadmap](#roadmap) · [Research](#research-workflow)

</div>

---

## Mission

PULSE explores locally controlled wearable interfaces, Bluetooth Low Energy interoperability, device notifications and embedded firmware research. The initial target is a MoYoung-compatible smartwatch associated with the Da Fit application. The long-term goal is a useful, privacy-conscious wrist interface for Night-Heron, without requiring a cloud service for every interaction.

This repository is an early research workspace, not a released smartwatch firmware or a medical device.

## Architecture

```mermaid
flowchart LR
    P[PULSE wearable] <-->|BLE - proposed| A[Local BLE adapter]
    A <-->|Validated events| N[NEXUS]
    N <--> H[HERMES]
    H <--> L[ATHENA]
    N <--> W[WEXP / PHOSPHOR]
```

The diagram describes the intended integration, not a fully deployed system. NEXUS provides local orchestration; HERMES handles approved messages; ATHENA provides local AI assistance. PULSE remains a peripheral with explicitly authorized operations.

## Capabilities

| Area | Target | Research status |
| --- | --- | --- |
| Device discovery | Identify the paired watch and GATT services | In progress |
| Notifications | Deliver approved short messages to the wrist | Exploratory; repeatable local delivery unverified |
| World clock | Configure multiple time zones | Device UI observed; local configuration unverified |
| Weather | Local weather updates | Watch feature observed; independent transport unverified |
| Activity | Read steps and exercise summaries | Device UI observed; BLE extraction unverified |
| Wellness | Read supported sensor summaries with consent | Device UI observed; accuracy and protocol unverified |
| Firmware | Identify chipset, image format and recovery path | Research only; no custom image qualified |

No claim of medical accuracy, validated health monitoring or production readiness is made.

## Research workflow

1. Record the exact hardware revision, firmware version and companion application version privately.
2. Establish a repeatable, authorized BLE discovery session. Account for companion-app connection ownership and platform-specific BLE identifiers.
3. Enumerate GATT services and characteristics before attempting writes.
4. Identify protocol framing using sanitized, reproducible fixtures from owned hardware.
5. Implement narrowly scoped adapters and offline parser tests.
6. Validate one feature at a time, with explicit approval for device writes.
7. Investigate firmware only after establishing a verified backup and recovery procedure.

### Local discovery baseline

On a development machine with Python 3 and Bluetooth LE support:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install bleak
python -c 'import asyncio; from bleak import BleakScanner; print(asyncio.run(BleakScanner.discover(timeout=15)))'
```

Grant Bluetooth permission where required. This is a generic discovery example, not a PULSE-specific driver. Keep scan results local; do not commit device identifiers or nearby-device inventories.

## Roadmap

- [ ] Establish repeatable discovery and identify the target GATT profile.
- [ ] Document chipset and firmware evidence without assuming a specific JieLi part.
- [ ] Build a read-only local adapter with fixture-based tests.
- [ ] Qualify notification delivery and acknowledgment.
- [ ] Investigate world-clock and weather configuration.
- [ ] Define a minimal consent-based NEXUS event interface.
- [ ] Validate disconnect/reconnect, stale data handling and stop controls.
- [ ] Establish firmware backup and recovery before experimental flashing.

## Privacy and safety

- Operate only on owned or explicitly authorized devices.
- Keep raw biometric data, identifiers, credentials and captures outside public repositories.
- Treat wearable readings as experimental and non-diagnostic.
- Do not forward wellness data to AI services by default.
- Do not bypass firmware verification or flash unidentified images.
- HERON retains hardware, deployment and merge authority.

## Night-Heron ecosystem

| Component | Responsibility |
| --- | --- |
| PULSE | Wearable interface and BLE research |
| NEXUS | Local orchestration and storage |
| PHOSPHOR | Cardputer field interface |
| WEXP | Portable terminal |
| SENTINEL | Dedicated radio services |
| HERMES | Operator-controlled message transport |
| ATHENA | Local AI assistance |

[ Night-Heron ](https://github.com/24gb86mgyr-cmd/Night-Heron) · [ SENTINEL ](https://github.com/24gb86mgyr-cmd/Night-Heron-SENTINEL) · [ Channel 6 ](https://github.com/24gb86mgyr-cmd/Night-Heron-SENTINEL/issues/6)

## Research references

- [Bleak](https://github.com/hbldh/bleak) — cross-platform BLE client.
- [Bluetooth SIG specifications](https://www.bluetooth.com/specifications/) — protocol reference.
- [MoYoung Python package](https://pypi.org/project/moyoung/) — candidate interoperability reference; compatibility must be established on the target.

Third-party projects are independent of PULSE. No affiliation or compatibility guarantee is implied. Licensing for future PULSE code remains to be selected by the repository owner.

---

<div align="center">

**PULSE / NIGHT-HERON**

*Local intelligence. Deliberate connectivity.*

</div>
