const API_BASE = "/api";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    ...options,
    headers: {
      ...(options.body ? { "Content-Type": "application/json" } : {}),
      ...options.headers,
    },
  });

  if (response.status === 204) {
    return null;
  }

  const contentType = response.headers.get("content-type") || "";
  const body = contentType.includes("application/json")
    ? await response.json()
    : await response.text();

  if (!response.ok) {
    const detail = body && typeof body === "object" ? body.detail : null;
    const error = new Error(
      typeof detail === "string" ? detail : `Request failed (${response.status}).`,
    );
    error.status = response.status;
    error.errors = body && typeof body === "object" ? body.errors || [] : [];
    throw error;
  }

  return body;
}

function jsonRequest(method, data) {
  return { method, body: JSON.stringify(data) };
}

function withQuery(path, values) {
  const params = new URLSearchParams();
  Object.entries(values).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== "") {
      params.set(key, value);
    }
  });
  const query = params.toString();
  return query ? `${path}?${query}` : path;
}

export const api = {
  health: () => request("/health"),

  listProspectDrafts: (status) =>
    request(withQuery("/prospect-drafts", { status })),
  createProspectDraft: (data) =>
    request("/prospect-drafts", jsonRequest("POST", data)),
  getProspectDraft: (draftId) => request(`/prospect-drafts/${draftId}`),
  updateProspectDraft: (draftId, data) =>
    request(`/prospect-drafts/${draftId}`, jsonRequest("PUT", data)),
  deleteProspectDraft: (draftId) =>
    request(`/prospect-drafts/${draftId}`, { method: "DELETE" }),
  getDraftActivity: (draftId) =>
    request(`/prospect-drafts/${draftId}/activity`),
  generateReportFromDraft: (draftId) =>
    request(`/prospect-drafts/${draftId}/generate`, jsonRequest("POST", {})),

  listResearchReports: ({ status, q } = {}) =>
    request(withQuery("/research-reports", { status, q })),
  getReportStats: () => request("/research-reports/stats"),
  createResearchReport: (data) =>
    request("/research-reports", jsonRequest("POST", data)),
  getResearchReport: (reportId) =>
    request(`/research-reports/${reportId}`),
  updateResearchReport: (reportId, data) =>
    request(`/research-reports/${reportId}`, jsonRequest("PUT", data)),
  deleteResearchReport: (reportId) =>
    request(`/research-reports/${reportId}`, { method: "DELETE" }),
  generateResearchReport: (reportId) =>
    request(`/research-reports/${reportId}/generate`, jsonRequest("POST", {})),
  updateReviewStatus: (reportId, review_status) =>
    request(
      `/research-reports/${reportId}/review-status`,
      jsonRequest("PATCH", { review_status }),
    ),
  getReportActivity: (reportId) =>
    request(`/research-reports/${reportId}/activity`),
};
