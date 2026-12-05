#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/motorola/mt6897-common',
    'vendor/motorola/mt6897-common',
    'device/fcnt/fuji',
    'hardware/mediatek/libmtkperf_client',
    'hardware/mediatek',
    'hardware/motorola',
]


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    ('vendor.mediatek.hardware.videotelephony@1.0',): lib_fixup_vendor_suffix,
}

blob_fixups: blob_fixups_user_type = {
    ('vendor/lib64/mt6897/libcam.utils.sensorprovider.so', 'vendor/lib64/hw/android.hardware.sensors@2.X-subhal-mediatek.so'): blob_fixup()
        .add_needed('android.hardware.sensors@1.0-convert-shared.so'),
    'vendor/lib64/libstfactory-vendor.so': blob_fixup()
        .add_needed('libbase_shim.so'),
    ('vendor/lib64/hw/mt6897/android.hardware.camera.provider@2.6-impl-mediatek.so','vendor/lib64/mt6897/libmtkcam_stdutils.so'): blob_fixup()
        .replace_needed('libutils.so', 'libutils-v32.so')
        .add_needed('libbase_shim.so'),
    ('vendor/lib64/mt6897/lib3a.flash.so', 'vendor/lib64/mt6897/lib3a.ae.stat.so',
     'vendor/lib64/mt6897/lib3a.sensors.flicker.so', 'vendor/lib64/mt6897/lib3a.sensors.color.so',
     'vendor/lib64/lib3a.ae.pipe.so'): blob_fixup()
        .add_needed('liblog.so'),
    'vendor/bin/hw/android.hardware.biometrics.fingerprint-service.fpc': blob_fixup()
        .binary_regex_replace(b'/virtual', b'/default')
        .replace_needed('android.hardware.biometrics.common-V3-ndk.so', 'android.hardware.biometrics.common-V4-ndk.so')
        .replace_needed('android.hardware.biometrics.fingerprint-V3-ndk.so', 'android.hardware.biometrics.fingerprint-V4-ndk.so'),
    'vendor/etc/vintf/manifest/manifest_IMoto_AIDL_Fingerprint.xml': blob_fixup()
        .regex_replace('IFingerprint/virtual', 'IFingerprint/default'),
    'vendor/lib64/mt6897/libmtkcam_hal_aidl_common.so': blob_fixup()
        .replace_needed('android.hardware.camera.common-V2-ndk.so', 'android.hardware.camera.common-V1-ndk.so'),
    'vendor/lib64/mt6897/lib3a.ae.stat.so': blob_fixup()
        .add_needed('liblog.so'),
    ('vendor/lib64/mt6897/libmtkcam_grallocutils.so',
     'vendor/lib64/libmtkcam_grallocutils_aidlv1helper.so',
     'vendor/lib64/vendor.mediatek.hardware.camera.isphal-V1-ndk.so'): blob_fixup()
        .replace_needed('android.hardware.graphics.common-V4-ndk.so', 'android.hardware.graphics.common-V7-ndk.so')
        .replace_needed('android.hardware.graphics.allocator-V1-ndk.so', 'android.hardware.graphics.allocator-V2-ndk.so'),
    'vendor/etc/init/hw/init.vendor.st21nfc.rc': blob_fixup()
        .regex_replace('libnfc-nci-st-felica.conf', 'libnfc-hal-st-felica.conf'),
    'system_ext/lib64/libgpud_sys.so': blob_fixup()
        .replace_needed('android.hardware.graphics.common-V6-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
    'vendor/bin/moto_eSE_tool': blob_fixup()
        .replace_needed('lib_android_keymaster_keymint_utils.so', 'lib_android_keymaster_keymint_utils-v34.so')
        .replace_needed('libcppbor_external.so', 'libcppbor_external-v34.so')
        .replace_needed('libjc_keymint-thales.so', 'libjc_keymint-thales-v34.so')
        .replace_needed('libjc_keymint_transport-thales.so', 'libjc_keymint_transport-thales-v34.so')
        .replace_needed('libkeymint.so', 'libkeymint-v34.so'),
    'vendor/lib64/libtpa.so': blob_fixup()
        .replace_needed('lib_android_keymaster_keymint_utils.so', 'lib_android_keymaster_keymint_utils-v34.so')
        .replace_needed('libcppbor_external.so', 'libcppbor_external-v34.so')
        .replace_needed('libkeymint.so', 'libkeymint-v34.so'),
    'vendor/lib64/ese_weaver.so': blob_fixup()
        .replace_needed('libjc_weaver_transport.so', 'libjc_weaver_transport-v34.so'),
    'vendor/lib64/sensors.moto.so': blob_fixup()
        .replace_needed('libutils.so', 'libutils-v32.so')
        .add_needed('libbase_shim.so'),
    'vendor/etc/init/thermal-mediatek.rc': blob_fixup()
        .regex_replace('android.hardware.thermal-service.mediatek', 'android.hardware.thermal-service.mediatek.mt6897'),
}  # fmt: skip

module = ExtractUtilsModule(
    'fuji',
    'fcnt',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
    add_firmware_proprietary_file=True,
)

if __name__ == '__main__':
    utils = ExtractUtils.device_with_common(
        module, 'mt6897-common', 'motorola'
    )
    utils.run()
