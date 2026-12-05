#
# Copyright (C) The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

DEVICE_PATH := device/fcnt/fuji

# Bootloader
TARGET_BOOTLOADER_BOARD_NAME := fuji

# Fastboot
TARGET_BOARD_FASTBOOT_INFO_FILE := $(DEVICE_PATH)/fastboot-info.txt

# Kernel
BOARD_KERNEL_IMAGE_NAME := Image.lz4

TARGET_FORCE_PREBUILT_KERNEL := true
BOARD_PREBUILT_DTBIMAGE_DIR := $(DEVICE_PATH)-kernel/dtb
PRODUCT_COPY_FILES += \
	$(DEVICE_PATH)-kernel/$(BOARD_KERNEL_IMAGE_NAME):kernel

BOARD_SYSTEM_KERNEL_MODULES := $(wildcard $(DEVICE_PATH)-kernel/system/*.ko)
BOARD_SYSTEM_KERNEL_MODULES_LOAD := $(strip $(shell cat $(DEVICE_PATH)-kernel/modules.load.system))
BOARD_VENDOR_KERNEL_MODULES := $(wildcard $(DEVICE_PATH)-kernel/vendor/*.ko)
BOARD_VENDOR_KERNEL_MODULES_LOAD := $(strip $(shell cat $(DEVICE_PATH)-kernel/modules.load.vendor))
BOARD_VENDOR_RAMDISK_KERNEL_MODULES := $(wildcard $(DEVICE_PATH)-kernel/vendor_ramdisk/*.ko)
BOARD_VENDOR_RAMDISK_KERNEL_MODULES_LOAD := $(strip $(shell cat $(DEVICE_PATH)-kernel/modules.load.vendor_ramdisk))
BOARD_VENDOR_RAMDISK_RECOVERY_KERNEL_MODULES_LOAD := $(strip $(shell cat $(DEVICE_PATH)-kernel/modules.load.recovery))
BOOT_KERNEL_MODULES := $(BOARD_VENDOR_RAMDISK_KERNEL_MODULES_LOAD)

# Recovery touch modules (from vendor_dlkm)
RECOVERY_KERNEL_MODULES := \
    mmi_info \
    mmi_relay \
    sensors_class \
    touchscreen_u_mmi \
    focaltech_touch_v3_u_mmi

BOARD_VENDOR_RAMDISK_KERNEL_MODULES += $(addprefix $(DEVICE_PATH)-kernel/vendor/,$(addsuffix .ko,$(RECOVERY_KERNEL_MODULES)))
BOARD_VENDOR_RAMDISK_RECOVERY_KERNEL_MODULES_LOAD += $(RECOVERY_KERNEL_MODULES)

TARGET_NO_KERNEL_OVERRIDE := true
TARGET_KERNEL_SOURCE := $(DEVICE_PATH)-kernel/kernel-headers/

# Partitions
BOARD_SUPER_PARTITION_SIZE := 19327352832
BOARD_MOTOROLA_DYNAMIC_PARTITIONS_SIZE := 19125356832

# Properties
TARGET_VENDOR_PROP += $(DEVICE_PATH)/vendor.prop
TARGET_PRODUCT_PROP += $(DEVICE_PATH)/product.prop

# Security patch level
BOOT_SECURITY_PATCH := 2026-07-01
VENDOR_SECURITY_PATCH := $(BOOT_SECURITY_PATCH)

# SEPolicy
BOARD_VENDOR_SEPOLICY_DIRS += $(DEVICE_PATH)/sepolicy/vendor

# SKU
ODM_MANIFEST_SKUS += dn dns dnsf dsds n ns qsqs ss tsts
ODM_MANIFEST_DN_FILES := $(DEVICE_PATH)/sku/manifest_dn.xml
ODM_MANIFEST_DNS_FILES := $(DEVICE_PATH)/sku/manifest_dns.xml
ODM_MANIFEST_DNSF_FILES := $(DEVICE_PATH)/sku/manifest_dnsf.xml
ODM_MANIFEST_DSDS_FILES := $(DEVICE_PATH)/sku/manifest_dsds.xml
ODM_MANIFEST_N_FILES := $(DEVICE_PATH)/sku/manifest_n.xml
ODM_MANIFEST_NS_FILES := $(DEVICE_PATH)/sku/manifest_ns.xml
ODM_MANIFEST_QSQS_FILES := $(DEVICE_PATH)/sku/manifest_qsqs.xml
ODM_MANIFEST_SS_FILES := $(DEVICE_PATH)/sku/manifest_ss.xml
ODM_MANIFEST_TSTS_FILES := $(DEVICE_PATH)/sku/manifest_tsts.xml

# Verified Boot
BOARD_AVB_ROLLBACK_INDEX := 5
BOARD_AVB_VBMETA_SYSTEM_ROLLBACK_INDEX := 5

# Inherit from mt6897-common
include device/motorola/mt6897-common/BoardConfigCommon.mk

# Inherit the proprietary files
include vendor/fcnt/fuji/BoardConfigVendor.mk
