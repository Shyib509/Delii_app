[app]

title = KSMB App
package.name = ksmb_app
package.domain = org.example

source.dir = .
source.include_exts = py,kv,sqlite,json,png,jpg
source.main = main.py

requirements = python3,kivy,pillow
orientation = portrait

icon.filename = %(source.dir)s/logo.png

android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = armeabi-v7a

version = 1.0
package.version = 1.0
