.PHONY: serve build all-in-one validate clean

serve:
	mkdocs serve

build:
	mkdocs build --strict

all-in-one:
	python scripts/build_all_in_one.py

validate:
	python scripts/validate_repo.py

clean:
	rm -rf site dist/Anima_Bible_All_in_One_v3.0-alpha.md
