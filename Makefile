.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1594 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1594 demo
grafico:
	./bin/ara1594 grafico assets/grafico.svg
serve:
	./bin/ara1594 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1594 grafico /tmp/ara1594-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1594-grafico-check.svg
	./bin/ara1594 demo > /dev/null
	./bin/ara1594 organize exemplo/dados.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
