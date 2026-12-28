"""Exercise the first README snippets against loopback after building the JS SDK."""
import os
import shlex
import subprocess
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SDK = Path(__file__).resolve().parents[1] / "sdk"
KEY = "local-sdk-example-only"


class Models(BaseHTTPRequestHandler):
    def do_GET(self):
        self.server.requests.append((self.command, self.path, self.headers.get("Authorization")))
        self.send_response(self.server.status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"data":[{"id":"one"},{"id":"two"}]}' if self.server.status == 200
                         else b'{"error":"fixture-private-detail"}')

    do_POST = do_GET

    def log_message(self, *args):
        pass


def example(sdk, syntax):
    text = (SDK / sdk / "README.md").read_text(encoding="utf-8")
    first = text.split(f"```{syntax}\n", 1)[1].split("\n```", 1)[0]
    assert '"/v1/models"' in first and '"GET"' in first
    return first


def check_installation():
    env = dict(os.environ, PYTHONPATH=str(SDK / "python"), GOPROXY="off")
    env.pop("SANDBASE_API_KEY", None)
    for sdk in ("python", "typescript", "go"):
        readme = (SDK / sdk / "README.md").read_text(encoding="utf-8")
        section = readme.split("## Check your installation", 1)[1]
        command = section.split("```bash\n", 1)[1].split("\n```", 1)[0]
        expected = "github.com/sandbaseai/sandbase/sdk/go" if sdk == "go" else "SandBase"
        output = subprocess.check_output(shlex.split(command), cwd=SDK / sdk, env=env, text=True, timeout=30)
        assert output.strip() == expected, output
        print(sdk, "installation OK")


def check():
    with tempfile.TemporaryDirectory() as directory, ThreadingHTTPServer(("127.0.0.1", 0), Models) as server:
        work = Path(directory)
        (work / "main.go").write_text(example("go", "go"))
        (work / "check.mjs").write_text(example("typescript", "js"))
        (work / "dist").symlink_to(SDK / "typescript/dist", target_is_directory=True)
        env = dict(os.environ, SANDBASE_API_KEY=KEY, PYTHONPATH=str(SDK / "python"),
                   SANDBASE_BASE_URL=f"http://127.0.0.1:{server.server_port}", NO_PROXY="127.0.0.1",
                   no_proxy="127.0.0.1")
        subprocess.run(["go", "build", "-o", str(work / "check"), str(work / "main.go")],
                       cwd=SDK / "go", env=env, check=True)
        commands = [[sys.executable, "-c", example("python", "python")], ["node", "check.mjs"], ["./check"]]
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            for command in commands:
                server.requests = []
                for key in ("", "Bearer " + KEY):
                    result = subprocess.run(command, cwd=work, env=dict(env, SANDBASE_API_KEY=key),
                                            text=True, capture_output=True, timeout=15)
                    output = result.stdout + result.stderr
                    assert result.returncode and not server.requests and KEY not in output, command[0]
                    assert "https://sandbaseai.github.io/cli/api-key/#format" in output, command[0]
                    if not key:
                        assert "CLI sign-in" in output and "SANDBASE_API_KEY" in output
                for status in (200, 401):
                    server.status = status
                    server.requests = []
                    result = subprocess.run(command, cwd=work, env=env, text=True, capture_output=True, timeout=15)
                    assert server.requests == [("GET", "/v1/models", "Bearer " + KEY)], command[0]
                    output = result.stdout + result.stderr
                    assert KEY not in output and "fixture-private-detail" not in output
                    if status == 200:
                        assert result.returncode == 0 and result.stdout.strip() == "2 available models", output
                    else:
                        assert result.returncode != 0 and "401" in result.stderr
                        assert "https://sandbaseai.github.io/cli/api-key/#http-401" in result.stderr, output
                    print(command[0], status, "OK")
        finally:
            server.shutdown()


if __name__ == "__main__":
    check_installation()
    check()
