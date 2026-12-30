import json

DATA_FILE = "task.json"


def load_tasks(path: str=DATA_FILE) -> list[dict]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []



def save_tasks(items: list[dict],path: str=DATA_FILE) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


tasks: list[dict] = load_tasks()


def main() -> None:
    while True:
        command = input("命令（add/list/done/delete/quit）：").strip()

        if command == "quit":
            print("再见")
            break

        elif command == "add":
            todo = input("待办内容:").strip()
            if not todo:
                print("待办内容不能为空")
                continue
            tasks.append({"text":todo, "done":False})
            save_tasks(tasks)
            print(f"已添加：{todo}")

        elif command == "done":
            if not tasks:
                print("暂无待办")
                continue
            raw = input("要完成的序号:").strip()
            try:
                number = int(raw)
            except ValueError:
                print("请输入数字序号")
                continue
            if number <=0 or number > len(tasks):
                print("序号超出范围")
                continue
            task = tasks[number - 1]

            if task["done"]:
                print("待办已完成")
                continue

            task["done"] = True
            save_tasks(tasks)
            print(f'已完成：{task["text"]}')


        elif command == "delete":
            if not tasks:
                print("暂无待办")
                continue

            raw = input("要删除的序号:").strip()
            try:
                number = int(raw)
            except ValueError:
                print("请输入数字序号")
                continue
            if number <=0 or number > len(tasks):
                print("序号超出范围")
                continue
            task = tasks.pop(number - 1)
            save_tasks(tasks)
            print(f"已删除:{task["text"]}")

        elif command == "list":
            if not tasks:
                print("暂无待办")
            else:
                for index, task in enumerate(tasks, start=1):
                    if task["done"]:
                        print(f"{index}. [x] {task['text']}")
                    else:
                        print(f"{index}. [ ] {task['text']}")
        else:
            print(f"未知命令：{command}")




if __name__ == "__main__":
    main()