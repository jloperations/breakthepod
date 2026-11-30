.PHONY: install up down test-units test-challenges
PY=.venv/bin/python
install:
	./install.sh
up:
	./scripts/up.sh
down:
	./scripts/down.sh
test-units:
	$(PY) tests/test_ui.py
	$(PY) tests/test_migrate.py
	$(PY) tests/test_badges.py
	$(PY) tests/test_i18n.py
	$(PY) tests/test_i18n_content.py
test-challenges:
	$(PY) tests/run_challenges.py $(ARGS)
