tasks: list[str] = []


def main() -> None:
    while True:
        command = input("命令（add/list/quit）：").strip()

        if command == "quit":
            print("再见")
            break

        # TODO 1：command 是 "add"：
        # 用 input 读取待办内容，去掉首尾空格，
        # 用 tasks.append(...) 加入列表，并打印确认信息
        elif command == "add":
            todo = input().strip()
            tasks.append(todo)
            print(f"待办任务；{todo}")

        # TODO 2：command 是 "list"：
        # 没有任务就打印“暂无待办”；
        # 有任务就用 enumerate 按序号打印每条待办
        elif command == "list":
            if len(tasks) == 0:
                print("暂无待办")
            else:
                for index, task in enumerate(tasks):
                    print(f"{index + 1}. {task}")
        else:
            print(f"未知命令：{command}")

        # TODO 3：其他命令：
        # 打印“未知命令：xxx”，然后继续循环


if __name__ == "__main__":
    main()