DATA_FILE=data/data.yaml
SCHEMA=schema.yaml
OUT_FOLDER=build
ONTOLOGY_LABEL=terms.ttl
PYTHON_DEST=src/obsclass/peh.py
DUMP_EXAMPLE=scripts/example.py

.PHONY: build-ttl build-dataclasses

build-ttl: 
	echo "Building $(ONTOLOGY_LABEL)"
	uv run linkml-convert \
		--target-class Container \
		-s $(SCHEMA) \
		-o $(OUT_FOLDER)/$(ONTOLOGY_LABEL) \
		$(DATA_FILE)
	echo "Build completed successfully for $(ONTOLOGY_LABEL)"

build-dataclasses:
	echo "Building python"
	uv run gen-python $(SCHEMA) > $(PYTHON_DEST)
	echo "Built python"

dump-yaml:
	echo "Dumping YAML"
	uv run python3 $(DUMP_EXAMPLE)
	echo "Generated yaml"
 
clean:
	rm $(OUT_FOLDER)/*
	rm $(PYTHON_DEST)