# typespec

TypeSpec API specifications for defining and documenting REST APIs in the monorepo. Generates
OpenAPI 3.0 specifications that serve as the single source of truth for API contracts, enabling
consistent documentation and client code generation across services.

## Usage

### Compile TypeSpec to OpenAPI

```bash
npm run tsp:compile
```

### Watch for changes

```bash
npm run tsp:watch
```

### Format TypeSpec files

```bash
npm run tsp:format
```

## Output

Generated OpenAPI specs are written to `typespec/output/`. These files are gitignored and should
be regenerated as needed.

## Generate Pydantic Models

Use `datamodel-codegen` to generate Pydantic models from the OpenAPI spec:

```bash
datamodel-codegen \
  --input typespec/output/TaxApi.openapi.yaml \
  --input-file-type openapi \
  --output packages/common-schemas/src/common_schemas/schemas/tax/models.py \
  --output-model-type pydantic_v2.BaseModel \
  --use-standard-collections \
  --target-python-version 3.11
```

This generates Python Pydantic models from the TypeSpec-generated OpenAPI specification, ensuring
type-safe data validation that matches the API contract.

## Adding New APIs

1. Create a new directory in `typespec/apis/<api-name>/`
2. Add a `main.tsp` file with service definition
3. Create model files in `typespec/apis/<api-name>/models/`
4. Import the new API in `typespec/main.tsp`
