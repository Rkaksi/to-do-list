import json
import os

FILE_NAME = "tasks.json"
tasks = []

def load_tasks():
    global tasks
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            tasks = json.load(f)
    else:
        tasks = []

def save_tasks():
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=4)

def show_tasks():
    if not tasks:
        print("Henüz yapılacak iş yok.")
    else:
        print("Yapılacaklar Listesi:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task(task):
    tasks.append(task)
    save_tasks()
    print(f"'{task}' eklendi.")

def remove_task(index):
    try:
        removed = tasks.pop(index - 1)
        save_tasks()
        print(f"'{removed}' silindi.")
    except IndexError:
        print("Geçersiz numara.")

def main():
    load_tasks()
    while True:
        print("\nSeçenekler: [1] Göster [2] Ekle [3] Sil [4] Çıkış")
        choice = input("Seçimin: ")

        if choice == "1":
            show_tasks()
        elif choice == "2":
            task = input("Yeni görev: ")
            add_task(task)
        elif choice == "3":
            show_tasks()
            index = int(input("Silmek istediğin görev numarası: "))
            remove_task(index)
        elif choice == "4":
            print("Hoşçakal!")
            break
        else:
            print("Geçersiz seçim.")

if __name__ == "__main__":
    main()


