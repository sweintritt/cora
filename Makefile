.PHONY: clean test wheel

wheel:
	python -m build --wheel

clean:
	rm -rf build dist src/cora.egg-info

test:
	PYTHONPATH=src python -m unittest discover -s tests/ -v
