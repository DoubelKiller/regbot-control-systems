.PHONY: check

check:
	python3 -B -m unittest -v test_models.py
	python3 position/replay.py
	python3 balance/check_design.py
