[app]

# Название приложения
title = Mini Zoo

# Имя пакета (только латиница и цифры, без пробелов)
package.name = minizoo

# Домен пакета
package.domain = org.pamaksim15

# Папка с исходниками (точка = корень репозитория, где лежит main.py)
source.dir = .

# Какие файлы включать в сборку (добавь свои расширения ассетов, если есть)
source.include_exts = py,png,jpg,jpeg,webp,svg,html,css,js,json,ttf,ogg,wav,mp3

# Исключаем служебные папки
source.exclude_dirs = tests, bin, .git, .github, __pycache__, .buildozer

# Версия приложения
version = 1.3

# Зависимости (укажи дополнительные пакеты, если импортируешь их в Python)
requirements = python3,pywebview

# Ориентация экрана (landscape — альбомная, как на ПК; для портретной напиши portrait)
orientation = landscape

# Полноэкранный режим (1 = да, 0 = нет)
fullscreen = 1

# Разрешения Android (для локального WebView и сети)
android.permissions = INTERNET

# Целевой и минимальный API Android
android.api = 33
android.minapi = 24
android.ndk = 25b

# Архитектура (arm64-v8a для современных телефонов; для старых 32-бит добавь armeabi-v7a)
android.archs = arm64-v8a, armeabi-v7a

# Разрешить резервное копирование данных приложения
android.allow_backup = True

# Принимать лицензии Android SDK автоматически
android.accept_sdk_license = True

[buildozer]

# Уровень подробности логов (2 — удобно видеть ошибки при сборке)
log_level = 2

# Предупреждать, если запущено от root
warn_on_root = 0
