## Moto G31 COFUL EDK2 platform integration target.
## Compile-only until COFUL LK handoff and memory map are implemented.
[Defines]
  PLATFORM_NAME                  = coful
  PLATFORM_GUID                  = 18B56E21-42B5-4D9D-9C5D-0C4B4E4D8F71
  PLATFORM_VERSION               = 0.1
  DSC_SPECIFICATION              = 0x00010005
  OUTPUT_DIRECTORY               = Build/cofulPkg
  SUPPORTED_ARCHITECTURES        = AARCH64
  BUILD_TARGETS                  = RELEASE|DEBUG
  SKUID_IDENTIFIER               = DEFAULT
  FLASH_DEFINITION               = cofulPkg/coful.fdf

!include MT6768Pkg/MT6768Pkg.dsc.inc

[PcdsFixedAtBuild]
  gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemManufacturer|"Motorola"
  gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemModel|"Moto G31"
  gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemRetailModel|"XT2173"
  gSiliciumPkgTokenSpaceGuid.PcdSmbiosSystemRetailSku|"coful"

[LibraryClasses]
  MemoryMapLib|cofulPkg/MemoryMapLib/MemoryMapLib.inf
  PlatformSecLib|MT6768Pkg/Library/PlatformSecLib/PlatformSecLib.inf

[Components]
  MdeModulePkg/Universal/SmbiosDxe/SmbiosDxe.inf
  SiliciumPkg/Drivers/SmBiosTableDxe/SmBiosTableDxe.inf
  MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf
  MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf
  ShellPkg/Application/Shell/Shell.inf
