"""Simple CLI To-Do List App

Features:
- Add task (deadline, name, subject)
- List tasks (sorted by deadline, shows overdue tasks)
- Delete tasks by index
- Tasks are persisted in "tasks.json"

Usage: python main.py
"""

import json
import os
from datetime import date, datetime
from typing import List, Dict, Any

STORAGE_FILE = "tasks.json"


def load_tasks() -> List[Dict[str, Any]]:
    if not os.path.exists(STORAGE_FILE):
        return []
    try:
        with open(STORAGE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except Exception:
        return []


def save_tasks(tasks: List[Dict[str, Any]]) -> None:
    with open(STORAGE_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def parse_date(s: str) -> date:
    """Try parse a date in YYYY-MM-DD format."""
    try:
        return date.fromisoformat(s)
    except Exception:
        raise ValueError("Format tanggal tidak valid. Gunakan YYYY-MM-DD.")


def add_task(tasks: List[Dict[str, Any]]) -> None:
    print("\n--- Tambah tugas baru ---")
    while True:
        try:
            raw = input("Tanggal deadline (YYYY-MM-DD): ").strip()
            deadline = parse_date(raw)
            break
        except ValueError as e:
            print(f"Error: {e}")

    name = input("Nama tugas: ").strip()
    subject = input("Mata pelajaran: ").strip()

    task = {
        "deadline": deadline.isoformat(),
        "name": name,
        "subject": subject,
        "created_at": datetime.now().isoformat(),
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Tugas berhasil ditambahkan dan disimpan. ✅\n")


def list_tasks(tasks: List[Dict[str, Any]]) -> None:
    print("\n--- Daftar Tugas ---")
    if not tasks:
        print("Belum ada tugas. Gunakan opsi tambah terlebih dahulu.\n")
        return

    # Sort by deadline
    def _key(t):
        try:
            return date.fromisoformat(t["deadline"])
        except Exception:
            return date.max

    tasks_sorted = sorted(tasks, key=_key)

    today = date.today()
    for i, t in enumerate(tasks_sorted, start=1):
        dl = t.get("deadline", "-")
        try:
            dl_date = date.fromisoformat(dl)
            overdue = dl_date < today
            dl_str = dl_date.isoformat()
        except Exception:
            overdue = False
            dl_str = dl

        marker = "(TERLAMBAT)" if overdue else ""
        print(f"{i}. [{dl_str}] {t.get('name','-')} - {t.get('subject','-')} {marker}")
    print("")


def delete_task(tasks: List[Dict[str, Any]]) -> None:
    print("\n--- Hapus tugas ---")
    if not tasks:
        print("Belum ada tugas untuk dihapus.\n")
        return

    list_tasks(tasks)
    while True:
        try:
            idx = int(input("Masukkan nomor tugas yang akan dihapus (0 untuk batal): ").strip())
            if idx == 0:
                print("Dibatalkan.\n")
                return
            if idx < 1 or idx > len(tasks):
                print("Nomor tidak valid. Coba lagi.")
                continue
            # tasks are displayed sorted, but stored in original order; remove by matching sorted list
            # compute sorted list and remove corresponding task from original list
            def _key(t):
                try:
                    return date.fromisoformat(t["deadline"])
                except Exception:
                    return date.max
            tasks_sorted = sorted(tasks, key=_key)
            task_to_remove = tasks_sorted[idx - 1]
            # find and remove first matching task in original list
            for j, t in enumerate(tasks):
                if t is task_to_remove or (t.get('name') == task_to_remove.get('name') and t.get('deadline') == task_to_remove.get('deadline') and t.get('subject') == task_to_remove.get('subject')):
                    removed = tasks.pop(j)
                    save_tasks(tasks)
                    print(f"Tugas '{removed.get('name')}' dihapus. ✅\n")
                    return
            print("Gagal menemukan tugas yang dipilih.\n")
            return
        except ValueError:
            print("Masukkan angka yang valid.")


def main_menu() -> None:
    tasks = load_tasks()
    while True:
        print("Pilih opsi:")
        print("1. Tambah tugas")
        print("2. Lihat daftar tugas")
        print("3. Hapus tugas")
        print("4. Keluar")
        choice = input("Masukkan pilihan (1-4): ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("Sampai jumpa! 👋")
            return
        else:
            print("Pilihan tidak dikenali. Coba lagi.\n")


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nDibatalkan oleh pengguna. Keluar.")
