tasks: list[str] = []


def main() -> None:
    while True:
        command = input("命令（add/list/quit）：").strip()

        if command == "quit":
            print("再见")
            break

        elif command == "add":
            todo = input("待办内容").strip()
            if not todo:
                print("待办内容不能为空")
                continue
            tasks.append(todo)
            print(f"已添加：{todo}")

        elif command == "list":
            if len(tasks) == 0:
                print("暂无待办")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")
        else:
            print(f"未知命令：{command}")




if __name__ == "__main__":
    main()