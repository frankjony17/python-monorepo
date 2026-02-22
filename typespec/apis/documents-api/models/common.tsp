import "@typespec/http";

using TypeSpec.Http;

namespace DocumentsApi;

@format("uuid")
scalar uuid extends string;

model BaseEntity {
  id: uuid;
  created_at: utcDateTime;
  updated_at: utcDateTime;
  deleted_at?: utcDateTime;
}

// ============================================================================
// Status Enums - Based on Product Flow from Asana
// ============================================================================

@doc("Usage proof request status - tracks the proof submission lifecycle")
enum UsageProofStatus {
  @doc("User has not uploaded the required document yet - displays with warning theme")
  Pending: "pending",

  @doc("Document has been submitted and is being reviewed by the Business Admin")
  UnderReview: "under_review",

  @doc("Document was approved - tax benefits will be applied")
  Approved: "approved",

  @doc("Document was rejected - a new valid proof must be submitted - displays with error theme")
  Rejected: "rejected",
}

// ============================================================================
// Error Responses
// ============================================================================

model ErrorResponse {
  type: string;
  title: string;
  status: int32;
  detail: string;
  instance?: string;
}

model ValidationErrorResponse extends ErrorResponse {
  errors: ValidationError[];
}

model ValidationError {
  field: string;
  message: string;
}
