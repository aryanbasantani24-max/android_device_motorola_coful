#include <Library/MemoryMapLib.h>

/*
 * COFUL PORT BLOCKER:
 * The Moto G31 live LK memory map and reserved-memory layout have not yet
 * been captured. Returning an empty map is intentional: it allows the
 * platform package to be compiled for integration testing, but this library
 * is NOT boot-capable and must be replaced before any hardware execution.
 *
 * Never copy Barley's DRAM base/size, mblocks, framebuffer reservations or
 * handoff addresses into this device port.
 */
VOID
GetMemoryMap (
  OUT EFI_MEMORY_REGION_DESCRIPTOR **MemoryDescriptor,
  OUT UINT8                         *MemoryDescriptorCount
  )
{
  if (MemoryDescriptor != NULL) {
    *MemoryDescriptor = NULL;
  }

  if (MemoryDescriptorCount != NULL) {
    *MemoryDescriptorCount = 0;
  }
}
