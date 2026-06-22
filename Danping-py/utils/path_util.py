import os


def get_project_root() -> str:
    """
    获取工程所在的根目录
    :return: 项目根目录绝对路径字符串
    """
    # 当前文件的绝对路径
    current_file = os.path.abspath(__file__)
    # 获取当前文件所在文件夹（config目录）
    current_dir = os.path.dirname(current_file)
    # 再往上一级 = 项目根目录
    project_root = os.path.dirname(current_dir)
    return project_root


def get_abs_path(relative_path: str) -> str:
    """
    传入项目内相对路径，拼接生成完整绝对路径
    :param relative_path: 相对于项目根目录的路径，如 "prompts/summary.txt"
    :return: 文件/文件夹完整绝对路径
    """
    root = get_project_root()
    return os.path.join(root, relative_path)