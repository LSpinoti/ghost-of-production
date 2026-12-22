# prep.sh OWNER/REPO: clone and install, network on, real clock
r=$1; n=${r#*/}; cd /out; [ -d $n/src ] && exit 0; mkdir -p $n; cd $n
git clone -q --depth 1 https://github.com/$r src || { echo clone-failed > status; exit 1; }
virtualenv -q v; . v/bin/activate; cd src
for x in "[test]" "[tests]" "[testing]" "[dev]" "[all]" ""; do timeout 400 pip install ".$x" > ../pip.out 2>&1; cat ../pip.out >> ../prep.log; grep -q "does not provide the extra" ../pip.out || break; done
for f in $(ls requirements*.txt *requirements*.txt requirements/*.txt tests/requirements*/*.txt tests/requirements*.txt 2>/dev/null | grep -iE "test|dev|ci" | head -5); do timeout 300 pip install -q -r $f 2>>../prep.log; done
python - <<'P' > ../groups.txt 2>/dev/null
import tomllib; g=tomllib.load(open("pyproject.toml","rb")).get("dependency-groups",{})
for k,v in g.items():
    if any(s in k for s in ("test","dev")): print(*[x for x in v if isinstance(x,str)],sep="\n")
P
while read -r p; do [ -n "$p" ] && timeout 120 pip install -q "$p" 2>>../prep.log; done < ../groups.txt
pip install -q pytest pytest-timeout 2>>../prep.log
for m in $(grep -rhoE "^(import|from) (trustme|pretend|mock|pytest_httpbin|freezegun|time_machine|flaky|hypothesis|anyio|trio)\b" tests test testing src 2>/dev/null | awk "{print \$2}" | sort -u); do python -c "import $m" 2>/dev/null || pip install -q ${m//_/-} 2>>../prep.log; done
pip install -q --upgrade cryptography pyopenssl cffi 2>>../prep.log
pip install -q --no-deps . 2>>../prep.log
for i in 1 2 3 4; do m=$(python -m pytest -q --collect-only -o addopts= -o filterwarnings= 2>&1 | grep -oE "No module named '[^'.]+" | head -1 | cut -d\' -f2); [ -z "$m" ] && break; pip install -q $m 2>>../prep.log; done
git log -1 --format='%H %cs' > ../commit
