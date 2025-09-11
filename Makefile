.PHONY: run test smoke regression test-parallel clean

run:
	uvicorn app.main:app --reload --port 8000

test:
	pytest -q --cov=app --cov-report=xml --cov-report=html 	    --junitxml=reports/junit.xml --html=reports/report.html --self-contained-html 	    -m 'smoke or regression' tests

smoke:
	pytest -q -m smoke --cov=app --cov-report=term-missing --junitxml=reports/junit.xml

regression:
	pytest -q -m 'regression' --cov=app --cov-report=term-missing --junitxml=reports/junit.xml

test-parallel:
	pytest -q -n auto --dist loadscope --cov=app --cov-report=term 	    -m 'smoke or regression' tests

clean:
	rm -rf __pycache__ .pytest_cache htmlcov .venv drs.db reports .coverage coverage.xml
	mkdir -p reports
