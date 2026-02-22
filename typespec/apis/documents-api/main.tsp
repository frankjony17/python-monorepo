import "@typespec/http";
import "@typespec/openapi";

// Import models
import "./models/common.tsp";
import "./models/transaction-usage-evidence.tsp";

using TypeSpec.Http;
using TypeSpec.OpenAPI;

@service(#{ title: "Documents API" })
@info(#{ version: "1.0.0" })
@server("http://localhost:8000", "Development server")
namespace DocumentsApi;
