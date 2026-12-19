# Usage:
#   make test                  run all tests
#   make test DAY=5            run one day's tests
#   make test DAY=5 PART=1     run one day's tests for one part
#   make run DAY=5             run one day's solution on its input
#   make all                   run every day's solution, pretty-printed

D = $(shell printf 'd%02d' $(DAY))

.PHONY: help test run all

help:
	@sed -n '2,6s/^# //p' $(MAKEFILE_LIST)

test:
ifdef DAY
ifdef PART
	uv run pytest tests/test_$(D).py -k part$(PART) -v -s
else
	uv run pytest tests/test_$(D).py -v -s
endif
else
	uv run pytest
endif

run:
	@test -n "$(DAY)" || { echo "DAY is required, e.g. make run DAY=5"; exit 1; }
	uv run python -m days.$(D)

all:
	@uv run python scripts/run_all.py
