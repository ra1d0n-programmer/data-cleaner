#!/usr/bin/env python3
"""
Data Cleaner — Multi-language (RU/EN/ES/DE/FR/中文)
Author: Alexander Kulemin
"""

import csv
import os

LANG = {
    'ru': {
        'title': '🧹 DATA CLEANER',
        'menu': '1. Очистить CSV\n 2. Демо\n 3. Выйти',
        'enter': 'Путь к CSV: ',
        'not_found': '❌ Файл не найден',
        'cleaned': '✅ Очищено:',
        'stats': '   Строк: {} (с заголовком)\n   Удалено: {}',
        'demo': '📌 Создаю test.csv...',
        'demo_done': '📄 test.csv создан',
        'exit': '👋 Выход',
        'lang': 'Выберите язык (ru/en/es/de/fr/zh): '
    },
    'en': {
        'title': '🧹 DATA CLEANER',
        'menu': '1. Clean CSV\n 2. Demo\n 3. Exit',
        'enter': 'CSV path: ',
        'not_found': '❌ File not found',
        'cleaned': '✅ Cleaned:',
        'stats': '   Rows: {} (with header)\n   Removed: {}',
        'demo': '📌 Creating test.csv...',
        'demo_done': '📄 test.csv created',
        'exit': '👋 Exit',
        'lang': 'Select language (ru/en/es/de/fr/zh): '
    },
    'es': {
        'title': '🧹 DATA CLEANER',
        'menu': '1. Limpiar CSV\n 2. Demo\n 3. Salir',
        'enter': 'Ruta CSV: ',
        'not_found': '❌ No encontrado',
        'cleaned': '✅ Limpiado:',
        'stats': '   Filas: {} (con encabezado)\n   Eliminados: {}',
        'demo': '📌 Creando test.csv...',
        'demo_done': '📄 test.csv creado',
        'exit': '👋 Salir',
        'lang': 'Idioma (ru/en/es/de/fr/zh): '
    },
    'de': {
        'title': '🧹 DATA CLEANER',
        'menu': '1. CSV bereinigen\n 2. Demo\n 3. Beenden',
        'enter': 'CSV-Pfad: ',
        'not_found': '❌ Nicht gefunden',
        'cleaned': '✅ Bereinigt:',
        'stats': '   Zeilen: {} (mit Kopf)\n   Entfernt: {}',
        'demo': '📌 Erstelle test.csv...',
        'demo_done': '📄 test.csv erstellt',
        'exit': '👋 Beenden',
        'lang': 'Sprache (ru/en/es/de/fr/zh): '
    },
    'fr': {
        'title': '🧹 DATA CLEANER',
        'menu': '1. Nettoyer CSV\n 2. Démo\n 3. Quitter',
        'enter': 'Chemin CSV: ',
        'not_found': '❌ Introuvable',
        'cleaned': '✅ Nettoyé:',
        'stats': '   Lignes: {} (en-tête inclus)\n   Supprimés: {}',
        'demo': '📌 Création test.csv...',
        'demo_done': '📄 test.csv créé',
        'exit': '👋 Quitter',
        'lang': 'Langue (ru/en/es/de/fr/zh): '
    },
    'zh': {
        'title': '🧹 DATA CLEANER',
        'menu': '1. 清理CSV\n 2. 演示\n 3. 退出',
        'enter': 'CSV路径: ',
        'not_found': '❌ 文件未找到',
        'cleaned': '✅ 已清理:',
        'stats': '   行数: {} (含标题)\n   删除: {}',
        'demo': '📌 创建test.csv...',
        'demo_done': '📄 test.csv 已创建',
        'exit': '👋 退出',
        'lang': '选择语言 (ru/en/es/de/fr/zh): '
    }
}

def clean_csv(input_file, output_file=None, t=None):
    if t is None:
        t = LANG['en']
    if not os.path.exists(input_file):
        print(f"{t['not_found']}")
        return
    if output_file is None:
        name, ext = os.path.splitext(input_file)
        output_file = f"{name}_cleaned{ext}"

    cleaned = []
    seen = set()
    with open(input_file, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader, None)
        if header:
            cleaned.append(header)
        for row in reader:
            if not any(cell.strip() for cell in row):
                continue
            row = [cell.strip() for cell in row]
            key = tuple(row)
            if key in seen:
                continue
            seen.add(key)
            cleaned.append(row)

    with open(output_file, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(cleaned)

    print(f"{t['cleaned']} {output_file}")
    print(t['stats'].format(len(cleaned), len(cleaned) - len(seen) - 1))

def demo(t):
    print(t['demo'])
    with open("test.csv", "w", encoding="utf-8") as f:
        f.write("name,age,city\n")
        f.write("Alex,25,Moscow\n")
        f.write("Alex,25,Moscow\n")
        f.write(",,  \n")
        f.write("  Maria ,  30 ,  SPb  \n")
        f.write("John,  ,\n")
        f.write("  Maria,30,SPb\n")
    print(t['demo_done'])
    clean_csv("test.csv", "test_cleaned.csv", t)

def main():
    lang_code = input(LANG['en']['lang']).strip().lower()
    if lang_code not in LANG:
        lang_code = 'en'
    t = LANG[lang_code]

    print("=" * 60)
    print(f"      {t['title']}")
    print("      Author: Alexander Kulemin")
    print("=" * 60)

    while True:
        print("\n" + "-" * 40)
        print(t['menu'])
        print("-" * 40)
        choice = input("> ").strip()

        if choice == "1":
            path = input(t['enter']).strip()
            if path:
                clean_csv(path, t=t)
        elif choice == "2":
            demo(t)
        elif choice == "3":
            print(f"\n{t['exit']}")
            break
        else:
            print("❌")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋")
