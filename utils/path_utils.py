from pathlib import Path

from apps.project.models import Project


def project_path(id: int):
    """
    :param id:传入project_id获取其ident作为路径
    :return:
    """
    project = Project.objects.filter(id=id).first()
    if not project:
        return
    # 生成文档时会直接往 output_dir/bg 和 final_seitai 写文件，
    # 目录被清理或新项目首次生成时不能假定它已存在，这里统一兜底创建。
    base = Path.cwd() / 'media' / project.ident
    (base / 'output_dir' / 'bg').mkdir(parents=True, exist_ok=True)
    (base / 'final_seitai').mkdir(parents=True, exist_ok=True)
    return project.ident
