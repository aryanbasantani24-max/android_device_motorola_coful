# Moto G31 (COFUL) UEFI port

This directory is the COFUL UEFI bring-up workspace. The target is native ARM64 UEFI for the standard Motorola Moto G31 XT2173, with Windows 11 ARM64 as the intended OS target.

## Current state

- Target Android board platform: `mt6768` (from this device tree's `BoardConfig.mk`).
- CPU ABI: AArch64 / ARM64; Android runtime CPU variant: Cortex-A53.
- Existing Android boot image configuration: header v2; kernel base `0x40078000`; DTB is supplied with the boot image.
- Silicon reference: Project Silicium's `MT6768Pkg` in [Mu-Barley](https://github.com/officialmelon/Mu-Barley).
- **No COFUL UEFI firmware image exists yet.** The Barley firmware is a Lenovo Tab M11 reference build, not compatible with COFUL.

## Build validation

The GitHub Actions workflow in `.github/workflows/uefi-reference-build.yml` builds the upstream Barley reference platform to validate the EDK2/MT6768 build environment. Its output is explicitly reference-only and must never be flashed to a Moto G31.

## COFUL port stages

1. Validate the MT6768 silicon package against COFUL's exact SoC integration.
2. Add a dedicated COFUL platform package and build description; do not reuse Barley's board constants.
3. Implement/verify the LK-to-UEFI entry handoff, memory map, interrupt controller, clocks, GPIO and PMIC.
4. Bring up display and eMMC Block I/O.
5. Package the firmware in the boot format expected by COFUL's boot chain.
6. Test recovery/boot paths before attempting any OS boot.

## Safety

Do not flash the Barley reference image or any unverified COFUL image. A successful compile is not proof that firmware can boot on the phone.
