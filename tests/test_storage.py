from main import save_tasks, load_tasks

def test_save_and_load_tasks(tmp_path):
    path = tmp_path / "tasks.json"
    items = [
        {"text": "买牛奶", "done": False},
        {"text": "学习", "done": True},
    ]

    save_tasks(items, str(path))

    assert load_tasks(str(path)) == items

def test_load_tasks_returns_empty_list_when_file_missing(tmp_path):
    path = tmp_path / "not_exists.json"

    assert load_tasks(str(path)) == []