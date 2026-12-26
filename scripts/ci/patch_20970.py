from pathlib import Path

p = Path("Dependencies/SideSign/Sources/DeveloperPortal/Authentication.swift")
src = p.read_text(encoding="utf-8")

# 1. Add "capp": "Xcode" and safe non-zero serial number into clientDictionary (cpd)
old_cpd = '            "svct": customHeaders.grandSlam.service,'
new_cpd = (
    '            "svct": customHeaders.grandSlam.service,\n'
    '            "capp": "Xcode",'
)
assert old_cpd in src, "old_cpd not found"
src = src.replace(old_cpd, new_cpd, 1)

old_srl = '            "X-Apple-I-SRL-NO": anisetteData.serialNumber,'
new_srl = (
    '            "X-Apple-I-SRL-NO": (anisetteData.serialNumber.isEmpty || anisetteData.serialNumber == "0") '
    '? "C02000000000" : anisetteData.serialNumber,'
)
assert old_srl in src, "old_srl not found"
src = src.replace(old_srl, new_srl, 1)

# 2. Add Apple Dec-2026 required Xcode headers & ensure <Mac OS X; in sendAuthenticationRequest
old_hdr = (
    '        let headers: [String: String] = [\n'
    '            "Content-Type": "text/x-xml-plist",\n'
    '            "X-MMe-Client-Info": anisetteData.clientInfo,\n'
    '            "Accept": "*/*",\n'
    '            "User-Agent": h.grandSlam.userAgent,\n'
    '            "Connection": "close"\n'
    '        ]'
)
new_hdr = (
    '        let safeClientInfo = anisetteData.clientInfo.replacingOccurrences(of: "<macOS;", with: "<Mac OS X;")\n'
    '        let safeSerial = (anisetteData.serialNumber.isEmpty || anisetteData.serialNumber == "0") ? "C02000000000" : anisetteData.serialNumber\n'
    '        let headers: [String: String] = [\n'
    '            "Content-Type": "text/x-xml-plist",\n'
    '            "X-MMe-Client-Info": safeClientInfo,\n'
    '            "Accept": "*/*",\n'
    '            "User-Agent": h.grandSlam.userAgent,\n'
    '            "X-Apple-Client-App-Name": "Xcode",\n'
    '            "X-Apple-I-Client-Bundle-Id": "com.apple.dt.Xcode",\n'
    '            "X-Xcode-Version": "27.0 (27A5218g)",\n'
    '            "X-Apple-App-Info": "com.apple.gs.xcode.auth",\n'
    '            "X-Apple-I-SRL-NO": safeSerial,\n'
    '            "Connection": "close"\n'
    '        ]'
)
assert old_hdr in src, "old_hdr not found"
src = src.replace(old_hdr, new_hdr, 1)

p.write_text(src, encoding="utf-8")
print("Patched Authentication.swift successfully!")
