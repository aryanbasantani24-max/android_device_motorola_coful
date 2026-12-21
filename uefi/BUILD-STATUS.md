# Build status

- [x] Create isolated branch `uefi/coful-bringup`.
- [x] Record COFUL facts that are actually present in its Android BoardConfig.
- [x] Identify Project Silicium `MT6768Pkg` as the EDK2 silicon-family reference.
- [x] Add a CI job that compiles the upstream Lenovo Barley reference platform.
- [ ] Run and inspect the reference build result.
- [ ] Establish COFUL LK handoff and live memory map.
- [ ] Add the COFUL-specific DSC/FDF and platform libraries.
- [ ] Compile a COFUL-specific firmware image.
- [ ] Hardware boot validation.

**Important:** the CI job currently compiles Lenovo Barley as a toolchain/reference validation only. It does not generate Moto G31 firmware. No firmware from this workflow is safe to flash on COFUL.
