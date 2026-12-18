[app]

title = UAS Algoritma
package.name = uasalgoritma
package.domain = id.ardi
source.dir = .
source.include_exts = py,kv,png,jpg,atlas
source.exclude_dirs = .git,.venv,.buildozer,bin,__pycache__,tests
version = 1.0.0
requirements = python3,kivy==2.3.1
orientation = portrait
fullscreen = 0

android.api = 35
android.minapi = 23
android.ndk = 25b
android.archs = arm64-v8a
android.sdk_path = /usr/local/lib/android/sdk
android.accept_sdk_license = True
android.skip_update = True
p4a.branch = develop
p4a.commit = 2ebea90d9d7e965ef0754466abd185a41ab298aa
p4a.local_recipes = ./p4a-recipes

[buildozer]
log_level = 2
warn_on_root = 1
