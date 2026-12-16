[app]
title = Nutrition Food Calculator
package.name = nutritionfoodcalculator
package.domain = id.nfc
source.dir = .
source.include_exts = py,png,jpg,kv,csv,json
source.exclude_dirs = tests, tools, bin, .buildozer, venv, __pycache__
source.exclude_patterns = *.db, README.md
version = 1.0.0

# Matplotlib & pandas sengaja TIDAK dimasukkan: recipe Android-nya berat/rawan gagal.
# Grafik di aplikasi digambar native Kivy; PDF/Excel memakai reportlab & openpyxl.
requirements = python3,kivy==2.3.0,kivymd==1.2.0,pillow,sqlite3,openpyxl,et_xmlfile,reportlab==3.6.13,plyer,pyjnius,android,androidstorage4kivy

orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/assets/icon.png
presplash.filename = %(source.dir)s/assets/presplash.png
presplash.color = #FFFFFF

android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE
android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.enable_androidx = True
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
