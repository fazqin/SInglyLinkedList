import json
import os

JSON_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")



class Node:
    def __init__(self, task_id, title, status="Pending"):
        self.id     = task_id
        self.title  = title
        self.status = status
        self.next   = None



class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    # load json
    def load_from_json(self):
        """Membaca semua task dari tasks.json dan memasukkannya ke linked list."""
        if not os.path.exists(JSON_FILE):
            return

        try:
            with open(JSON_FILE, "r") as f:
                data = json.load(f)

            for task in data.get("tasks", []):
                self.add_last(task["id"], task["title"], task["status"], silent=True)

            total = self.size
            if total > 0:
                print(f"[JSON] {total} task berhasil dimuat dari '{JSON_FILE}'")
        except (json.JSONDecodeError, KeyError):
            print("[JSON] File tasks.json rusak atau formatnya salah, memulai dengan list kosong.")

    # nyimpen list ke json
    def save_to_json(self):
        """Menyimpan seluruh isi linked list ke tasks.json."""
        tasks = []
        current = self.head
        while current:
            tasks.append({
                "id"    : current.id,
                "title" : current.title,
                "status": current.status
            })
            current = current.next

        with open(JSON_FILE, "w") as f:
            json.dump({"tasks": tasks}, f, indent=4)

    # tambah data di awal
    def add_first(self, task_id, title, status="Pending", silent=False):
        """Menambahkan node di awal linked list."""
        new_node      = Node(task_id, title, status)
        new_node.next = self.head
        self.head     = new_node
        self.size    += 1
        if not silent:
            print(f"Task '{title}' (ID: {task_id}) ditambahkan di AWAL")
            self.save_to_json()

    # tambah data di akhir
    def add_last(self, task_id, title, status="Pending", silent=False):
        """Menambahkan node di akhir linked list."""
        new_node = Node(task_id, title, status)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

        self.size += 1
        if not silent:
            print(f"Task '{title}' (ID: {task_id}) ditambahkan di AKHIR")
            self.save_to_json()

    # delete berdasarkan id
    def delete_by_id(self, task_id):
        """Menghapus node berdasarkan ID."""
        if self.head is None:
            print("Linked list kosong!")
            return

        if self.head.id == task_id:
            print(f"Menghapus task '{self.head.title}' (ID: {task_id})")
            self.head  = self.head.next
            self.size -= 1
            self.save_to_json()
            return

        current = self.head
        while current.next:
            if current.next.id == task_id:
                task_to_delete = current.next
                print(f"Menghapus task '{task_to_delete.title}' (ID: {task_id})")
                current.next  = current.next.next
                self.size    -= 1
                self.save_to_json()
                return
            current = current.next

        print(f"Task dengan ID {task_id} tidak ditemukan!")

    # search
    def search_by_id(self, task_id):
        """Mencari node berdasarkan ID."""
        current  = self.head
        position = 1

        while current:
            if current.id == task_id:
                print(f"\n DITEMUKAN!")
                print(f"   ID     : {current.id}")
                print(f"   Title  : {current.title}")
                print(f"   Status : {current.status}")
                print(f"   Posisi : {position}")
                return current
            current   = current.next
            position += 1

        print(f"Task dengan ID {task_id} tidak ditemukan!")
        return None

    # display all tapi yang statusnya pending atau doing
    def display_all(self):
        """Menampilkan task yang statusnya BUKAN 'Done'."""
        if self.head is None:
            print("\n TO DO LIST KOSONG")
            return

        # Filter hanya task yang belum Done
        pending_tasks = []
        current = self.head
        while current:
            if current.status.lower() != "done":
                pending_tasks.append(current)
            current = current.next

        if not pending_tasks:
            print("\n Semua task sudah selesai (Done)! Tidak ada task yang perlu dikerjakan.")
            return

        print("\n === TO DO LIST (Belum Selesai) ===")
        print("ID | Title                    | Status")
        print("-" * 42)

        for node in pending_tasks:
            print(f"{node.id:2d} | {node.title[:24]:<24} | {node.status}")

        print("-" * 42)
        print(f"  Total belum selesai: {len(pending_tasks)} task")

    # display all termasuk done
    def display_all_including_done(self):
        """Menampilkan SEMUA task termasuk yang sudah Done."""
        if self.head is None:
            print("\n TO DO LIST KOSONG")
            return

        print("\n === SEMUA TASK ===")
        print("ID | Title                    | Status")
        print("-" * 42)

        current  = self.head
        while current:
            label = f"{current.title[:24]:<24}"
            done_mark = " [v]" if current.status.lower() == "done" else ""
            print(f"{current.id:2d} | {label} | {current.status}{done_mark}")
            current = current.next

        print("-" * 42)
        print(f"  Total task: {self.size}")

    def mark_done(self, task_id):
        """Mengubah status task menjadi 'Done' berdasarkan ID."""
        current = self.head
        while current:
            if current.id == task_id:
                if current.status.lower() == "done":
                    print(f"Task '{current.title}' sudah berstatus Done sebelumnya.")
                else:
                    current.status = "Done"
                    print(f"Task '{current.title}' (ID: {task_id}) ditandai sebagai DONE!")
                    self.save_to_json()
                return
            current = current.next
        print(f"Task dengan ID {task_id} tidak ditemukan!")

    def get_size(self):
        """Menghitung jumlah node dalam linked list."""
        return self.size

    def is_empty(self):
        """Cek apakah linked list kosong."""
        return self.head is None


def main():
    todo_list = SinglyLinkedList()
    todo_list.load_from_json()          # Muat data dari JSON saat program start

    while True:
        print("\n" + "="*50)
        print(" TO DO LIST MANAGER (Singly Linked List)")
        print("="*50)
        print("1. Tambah Task di AWAL")
        print("2. Tambah Task di AKHIR")
        print("3. Hapus Task berdasarkan ID")
        print("4. Cari Task berdasarkan ID")
        print("5. Tampilkan Task Belum Selesai")
        print("6. Tampilkan SEMUA Task")
        print("7. Tandai Task sebagai DONE")
        print("8. Jumlah Task")
        print("0. KELUAR")
        print("-"*50)

        choice = input("Pilih menu (0-8): ").strip()

        if choice == '1':
            task_id = int(input("Masukkan ID task: "))
            title   = input("Masukkan judul task: ")
            status  = input("Status (Pending/Doing/Done) [default: Pending]: ") or "Pending"
            todo_list.add_first(task_id, title, status)

        elif choice == '2':
            task_id = int(input("Masukkan ID task: "))
            title   = input("Masukkan judul task: ")
            status  = input("Status (Pending/Doing/Done) [default: Pending]: ") or "Pending"
            todo_list.add_last(task_id, title, status)

        elif choice == '3':
            if todo_list.is_empty():
                print("List kosong!")
            else:
                todo_list.display_all_including_done()
                task_id = int(input("Masukkan ID task yang akan dihapus: "))
                todo_list.delete_by_id(task_id)

        elif choice == '4':
            if todo_list.is_empty():
                print("List kosong!")
            else:
                task_id = int(input("Masukkan ID task yang dicari: "))
                todo_list.search_by_id(task_id)

        elif choice == '5':
            todo_list.display_all()             # Hanya belum Done

        elif choice == '6':
            todo_list.display_all_including_done()  # Semua task

        elif choice == '7':
            if todo_list.is_empty():
                print("List kosong!")
            else:
                todo_list.display_all()
                task_id = int(input("Masukkan ID task yang ingin ditandai Done: "))
                todo_list.mark_done(task_id)

        elif choice == '8':
            print(f"Total jumlah task: {todo_list.get_size()}")

        elif choice == '0':
            print("\n Terima kasih telah menggunakan To Do List Manager!")
            print(f" Total task saat keluar: {todo_list.get_size()}")
            break

        else:
            print(" Pilihan tidak valid!")


if __name__ == "__main__":
    main()