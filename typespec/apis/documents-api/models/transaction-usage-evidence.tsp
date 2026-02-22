import "@typespec/http";

using TypeSpec.Http;

namespace DocumentsApi;

// ============================================================================
// Core Models - Usage Proof Request
// ============================================================================

@doc("Usage proof request - tracks proof requirements for transactions requiring tax benefit verification")
model TransactionUsageEvidence extends BaseEntity {
  @doc("Reference to the transaction that requires proof")
  transaction_id: uuid;

  @doc("Reference to the account of the client/customer")
  account_id: uuid;

  @doc("Reference to the client/customer")
  client_id: uuid;

  @doc("Reference to the tax fiscal benefit category")
  tax_benefit_id: uuid;

  @doc("Reference to the frankcompany benefit")
  benefit_id: uuid;

  @doc("Current status of the proof request")
  status: UsageProofStatus;
}

// ============================================================================
// Request/Response Models
// ============================================================================

@doc("Request to create a new transaction usage evidence (triggered when transaction requires proof)")
model TransactionUsageEvidenceCreate {
  @doc("Reference to the transaction that requires proof")
  transaction_id: uuid;

  @doc("Reference to the account of the client/customer")
  account_id: uuid;

  @doc("Reference to the client/customer")
  client_id: uuid;

  @doc("Reference to the tax fiscal benefit category")
  tax_benefit_id: uuid;

  @doc("Reference to the frankcompany benefit")
  benefit_id: uuid;

  @doc("Current status of the proof request")
  status: UsageProofStatus;
}

// ============================================================================
// API Endpoints - Usage Proof Requests
// ============================================================================

@route("/api/v1/transaction-usage-evidence")
@tag("Transaction Usage Evidence")
interface TransactionUsageEvidenceApi {
  @doc("List all transaction usage evidence with optional filters")
  @get
  list(
    @query status?: UsageProofStatus,
    @query client_id?: uuid,
    @query tax_benefit_id?: uuid,
    @query benefit_id?: uuid,
    @query transaction_id?: uuid,
    @query account_id?: uuid,
    @query limit?: int32 = 1,
    @query skip?: int32 = 20,
  ): TransactionUsageEvidence[] | ErrorResponse;

  @doc("Create a new usage proof request (triggered when a transaction requires proof)")
  @post
  create(@body body: TransactionUsageEvidenceCreate): {
    @statusCode statusCode: 201;
    @body body: TransactionUsageEvidence;
  };
}
