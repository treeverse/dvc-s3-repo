import argparse
import os
import pathlib
from subprocess import STDOUT, check_call, check_output

path = pathlib.Path(__file__).parent.absolute()
dvc = path / "dist" / "dvc" / "dvc"
completions = path / "build" / "completions"

parser = argparse.ArgumentParser()
parser.add_argument("pkg", choices=["deb", "rpm"], help="package type")
args = parser.parse_args()

completions.mkdir(parents=True, exist_ok=True)
for shell, name in (("bash", "dvc.bash"), ("zsh", "_dvc")):
    script = check_output([dvc, "completion", "-s", shell], text=True)
    (completions / name).write_text(script)

version = check_output([dvc, "--version"], text=True).strip()

check_call(
    ["nfpm", "package", "--config", "nfpm.yaml", "--packager", args.pkg],
    cwd=path,
    env={**os.environ, "DVC_PKG_VERSION": version},
    stderr=STDOUT,
)
