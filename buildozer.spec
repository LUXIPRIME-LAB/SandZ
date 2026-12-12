[app]
title = SandZ
package.name = sandz
package.domain = org.sandz
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0
requirements = python3,kivy,pyjnius,android
orientation = landscape
fullscreen = 1
android.permissions = SYSTEM_ALERT_WINDOW,FOREGROUND_SERVICE
android.api = 33
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
