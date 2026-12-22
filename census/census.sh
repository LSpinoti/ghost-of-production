export PATH=/opt/homebrew/bin:$PATH; cd ~/ghost/census; docker build -q -t ghost/census:1 . >/dev/null; mkdir -p out
one(){ r=$1; n=${r#*/}; docker run --rm --cpus 1.5 --memory 1500m -v $PWD:/c:ro -v $PWD/out:/out ghost/census:1 timeout 900 bash /c/prep.sh $r >/dev/null 2>&1
docker run --rm --network none --cpus 1.5 --memory 1500m -v $PWD:/c:ro -v $PWD/out:/out ghost/census:1 python /c/age.py $n 2>&1 | tail -1; }
export -f one; xargs -P 2 -I{} bash -c 'one {}' < repos.txt | tee results.txt; echo DONE >> results.txt
