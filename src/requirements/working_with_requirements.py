from pathlib import Path
import sys
import subprocess
import requests
import re

# Файл requirements.txt в той же папке, где лежит скрипт
REQ_FILE = Path(__file__).resolve().parent / "requirements.txt"


def parse_package(pkg: str):
    match = re.match(r"^([a-zA-Z0-9_.-]+)(.*)$", pkg)
    if not match:
        raise ValueError("Некорректное имя пакета")
    return match.group(1), match.group(2)


def fetch_description(package: str) -> str:
    url = f"https://pypi.org/pypi/{package}/json"
    try:
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        summary = r.json()["info"]["summary"]
        return summary or "no description"
    except Exception:
        return "description not found"


def install_package(pkg: str):
    subprocess.run([sys.executable, "-m", "pip", "install", pkg], check=True)


def already_in_requirements(pkg_name: str) -> bool:
    if not REQ_FILE.exists():
        return False
    for line in REQ_FILE.read_text().splitlines():
        if line.strip().startswith(pkg_name):
            return True
    return False


def add_to_requirements(pkg: str, description: str):
    with REQ_FILE.open("a", encoding="utf-8") as f:
        f.write(f"\n{pkg}  # {description}\n")


def list_requirements():
    print("\n📜 Текущие пакеты в requirements.txt:")
    if not REQ_FILE.exists():
        print("  (файл не найден)")
        return

    lines = [line for line in REQ_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not lines:
        print("  (файл пуст)")
        return
    list_requirement = []
    i = 1
    for line in lines:
        if line.startswith("#"):
            continue
        if '#' in line:
            line = line.split('#')[0].strip()
        list_requirement.append((str(i), line))
        i += 1
    print(*map(lambda x: '. '.join(x), list_requirement), sep="\n")


def menu():
    print("Используется файл:", REQ_FILE.resolve())
    print("🚀 Менеджер requirements")
    while True:
        print("\nМеню:")
        print("  1️⃣  Установить пакет и добавить в requirements")
        print("  2️⃣  Показать текущие пакеты")
        print("  3️⃣  Выход")

        choice = input("Выберите действие (1/2/3): ").strip()

        if choice == "1":
            pkg = input("Введите имя пакета (с версией или без): ").strip()
            if not pkg:
                print("⚠ Пустой ввод, попробуйте снова.")
                continue

            try:
                name, _ = parse_package(pkg)
            except ValueError:
                print("❌ Некорректное имя пакета.")
                continue

            print(f"📦 Устанавливаем {pkg}...")
            try:
                install_package(pkg)
            except subprocess.CalledProcessError:
                print("❌ Ошибка при установке пакета.")
                continue

            if already_in_requirements(name):
                print("⚠ Пакет уже есть в requirements.txt")
                continue

            desc = fetch_description(name)
            add_to_requirements(pkg, desc)
            print(f"✅ {pkg} добавлен в requirements.txt")

        elif choice == "2":
            list_requirements()

        elif choice == "3":
            print("👋 Выход.")
            break

        else:
            print("❌ Неверный выбор, попробуйте снова.")


menu()
