import logging
import os
import sys

from edk2toolext.environment import shell_environment
from edk2toolext.environment.uefi_build import UefiBuilder
from edk2toolext.invocables.edk2_platform_build import BuildSettingsManager, Edk2PlatformBuild
from edk2toolext.invocables.edk2_pr_eval import PrEvalSettingsManager
from edk2toolext.invocables.edk2_setup import RequiredSubmodule, SetupSettingsManager, Edk2PlatformSetup
from edk2toolext.invocables.edk2_update import UpdateSettingsManager, Edk2Update
from edk2toolext.invocables.edk2_parse import ParseSettingsManager

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACKAGES = (
    "Platforms/Motorola", "Common/Mu", "Common/Mu_OEM_Sample", "Mu_Basecore",
    "Silicon/MediaTek", "Silicon/Silicium", "Silicium-ACPI",
    "Silicium-ACPI/Platforms/Motorola", "Silicium-ACPI/SoCs/MediaTek"
)

class Settings(UpdateSettingsManager, SetupSettingsManager, PrEvalSettingsManager, ParseSettingsManager):
    def GetPackagesSupported(self): return ("cofulPkg",)
    def GetArchitecturesSupported(self): return ("AARCH64",)
    def GetTargetsSupported(self): return ("DEBUG", "RELEASE")
    def GetRequiredSubmodules(self):
        return [RequiredSubmodule(x, True) for x in (
            "Binaries", "Common/Mu", "Common/Mu_OEM_Sample", "Mu_Basecore",
            "Silicium-ACPI", "Silicon/Silicium/OpensslPkg/Library/OpensslLib/openssl")]
    def SetArchitectures(self, requested):
        if set(requested) - {"AARCH64"}: raise Exception("COFUL supports AARCH64 only")
        self.ActualArchitectures = requested
    def GetWorkspaceRoot(self): return ROOT
    def GetActiveScopes(self): return ("coful", "gcc_aarch64_linux", "edk2-build")
    def GetPackagesPath(self): return PACKAGES
    def GetPlatformDscAndConfig(self): return ("cofulPkg/coful.dsc", {})
    def GetName(self): return "coful"

class PlatformBuilder(UefiBuilder, BuildSettingsManager):
    def __init__(self): UefiBuilder.__init__(self)
    def GetWorkspaceRoot(self): return ROOT
    def GetPackagesPath(self):
        return [shell_environment.GetBuildVars().GetValue("FEATURE_CONFIG_PATH", "")] + list(PACKAGES)
    def GetActiveScopes(self): return ("coful", "gcc_aarch64_linux", "edk2-build")
    def GetName(self): return "cofulPkg"
    def GetLoggingLevel(self, loggerType): return logging.INFO
    def SetPlatformEnv(self):
        self.env.SetValue("PRODUCT_NAME", "coful", "COFUL platform")
        self.env.SetValue("ACTIVE_PLATFORM", "cofulPkg/coful.dsc", "COFUL platform")
        self.env.SetValue("TARGET_ARCH", "AARCH64", "COFUL architecture")
        self.env.SetValue("TOOL_CHAIN_TAG", "CLANGPDB", "EDK2 toolchain")
        self.env.SetValue("BUILDREPORTING", "TRUE", "Build report")
        return 0
    def PlatformPreBuild(self): return 0
    def PlatformPostBuild(self): return 0
    def FlashRomImage(self): return 0

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(add_help=False)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--update", action="store_true")
    group.add_argument("--setup", action="store_true")
    args, remaining = parser.parse_known_args()
    sys.argv = ["stuart", "-c", os.path.relpath(__file__)] + remaining
    if args.update: Edk2Update().Invoke()
    elif args.setup: Edk2PlatformSetup().Invoke()
    else: Edk2PlatformBuild().Invoke()
