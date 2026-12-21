# COFUL hardware baseline

Evidence source: this repository's `BoardConfig.mk` on the Android device-tree branch.

| Item | Current evidence | Confidence |
|---|---|---|
| Device codename | `coful` | Confirmed by device tree |
| Android board platform | `mt6768` | Confirmed by `TARGET_BOARD_PLATFORM` |
| Android target architecture | `arm64` | Confirmed |
| Runtime CPU variant | `cortex-a53` | Confirmed |
| Boot image header | v2 | Confirmed |
| Kernel base | `0x40078000` | Confirmed as Android boot-image configuration only |
| DTB | Included with Android boot image | Confirmed |
| RAM size and reserved regions | Not established from this file | Unknown |
| LK entry ABI / register handoff | Not established | Unknown |
| GICD/GICR addresses | Not established | Unknown |
| PMIC model and regulator map | Not established | Unknown |
| Display controller/panel handoff | Not established | Unknown |
| eMMC controller instance and pinmux | Not established | Unknown |

## Porting rule

Do not copy Barley's memory addresses, framebuffer, GIC, PMIC, or LK handoff into COFUL. Those values are board-specific. The MT6768 package is a silicon-family starting point, not proof that all MT6768-family boards share the same wiring or boot ABI.

The next required hardware evidence is a COFUL live device tree and boot-chain handoff information. The phone is currently unavailable, so those values remain explicitly unknown rather than guessed.
