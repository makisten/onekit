"""Install ONEKIT Free from this checkout. No network or administrator required."""
import argparse
from pathlib import Path
import shutil
import tempfile
from uuid import uuid4

FILES = ("SKILL.md","agents/openai.yaml","scripts/onekit.py","references/participate.md")

def install(host, home, update=False):
    root = home / {"codex":".agents","claude":".claude"}[host] / "skills"
    dest = root/"onekit"
    src = Path(__file__).resolve().parent/"onekit"
    if dest.is_symlink() or dest.exists() and not update:
        raise ValueError("이미 설치된 폴더가 있습니다. 기존 내용을 확인하세요.")
    if dest.exists():
        marker=dest/"scripts"/"onekit.py"
        if not marker.is_file() or not marker.read_text(encoding="utf-8").startswith('"""ONEKIT Free.'):
            raise ValueError("다른 스킬이 있어 교체할 수 없습니다.")
    root.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=root.parent) as tmp:
        stage=Path(tmp)/"onekit"
        for name in FILES:
            if (src/name).is_symlink() or not (src/name).resolve().is_relative_to(src):
                raise ValueError("설치 파일을 확인하세요.")
            (stage/name).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(src/name,stage/name)
        backup=None
        if dest.exists():
            backup=root.parent/("onekit-backup-"+uuid4().hex[:8])
            dest.rename(backup)
        try:
            stage.rename(dest)
        except OSError:
            if backup:
                backup.rename(dest)
            raise
        if backup:
            print("Backup:",backup)
    return dest

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("host",choices=("codex","claude"))
    cli.add_argument("--update",action="store_true")
    args=cli.parse_args()
    try:
        print("Installed:",install(args.host,Path.home(),args.update))
    except (OSError,ValueError) as e:
        cli.exit(1,str(e)+"\n")
