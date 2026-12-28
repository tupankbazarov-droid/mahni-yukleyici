[app]
title = Mahni Yukleyici
package.name = mahniyukleyici
package.domain = org.mahni
source.dir = .
source.include_exts = py
version = 0.1
requirements = python3,kivy,yt_dlp,certifi,openssl,android,charset_normalizer==3.4.4
orientation = portrait
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True
android.skip_update = True

[buildozer]
log_level = 2
warn_on_root = 1
