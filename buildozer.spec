[app]

# Название приложения
title = Mini Zoo

# Имя пакета (только латиница и цифры, без пробелов)
package.name = minizoo

# Домен пакета
package.domain = org.pamaksim15

# Папка с исходниками (точка = корень репозитория, где лежит main.py)
source.dir = .

# Какие файлы включать в сборку
source.include_exts = py,png,jpg,jpeg,webp,svg,html,css,js,json,ttf,ogg,wav,mp3

# Исключаем служебные и лишние папки
source.exclude_dirs = tests, bin, .git, .github, __pycache__, .buildozer

# Версия приложения
version = 1.3

# Зависимости Python
requirements = python3,pywebview

# Ориентация экрана (landscape — альбомная, portrait — книжная)
orientation = landscape

# Полноэкранный режим (1 = да, 0 = нет)
fullscreen = 1

# Разрешения Android
android.permissions = INTERNET

# Стабильные версии API, SDK, NDK и build-tools
android.api = 33
android.minapi = 24
android.sdk = 33
android.ndk = 25b
android.build_tools_version = 33.0.2

# Архитектуры процессоров
android.archs = arm64-v8a, armeabi-v7a

# Разрешить резервное копирование
android.allow_backup = True

# Принимать лицензии SDK автоматически
android.accept_sdk_license = True

[buildozer]

# Подробность логов (2 — удобно отлаживать)
log_level = 2

# Не предупреждать при запуске от root
warn_on_root = 0
