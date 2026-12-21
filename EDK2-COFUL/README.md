# EDK2 platform port for Motorola Moto G31 (COFUL)

This is the dedicated EDK2 platform-port workspace for the standard Motorola Moto G31 XT2173 (codename COFUL), targeting native ARM64 UEFI and ultimately Windows 11 ARM64.

## Silicon baseline

The COFUL Android device tree reports `TARGET_BOARD_PLATFORM := mt6768`. Project Silicium's Mu-Barley repository contains an MT6768 silicon package and a working reference platform for Lenovo Barley (MT6769H/MT8786 family). That is the reusable silicon-family starting point, not a COFUL firmware image.

Upstream silicon source: https://github.com/officialmelon/Mu-Barley/tree/main/Silicon/MediaTek/MT6768Pkg

## Build status

The upstream Barley reference build completed successfully in GitHub Actions run 50845042510. This proves that the reference source and CI dependency setup compile in the runner. It does not build or validate COFUL firmware.

## COFUL platform work

The COFUL-specific DSC/FDF, platform libraries, LK handoff, memory map, GIC configuration, PMIC mapping, display handoff and storage configuration are not yet implemented. Do not copy Lenovo Barley's board-specific constants into this port.

The device tree's `prebuilt/dtb.img` and `BoardConfig.mk` are the initial in-repository evidence. Values not established by those sources remain unknown until extracted and cross-checked.

## Safety

No image in this workspace is currently suitable for flashing. A COFUL image must not be published as bootable until it has a COFUL-specific build and controlled hardware validation.
