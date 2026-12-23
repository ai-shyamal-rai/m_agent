import { useState } from "react";

const EMPTY_FORM = {
  company_name: "",
  company_website: "",
  industry_domain: "",
  operating_regions: "",
  contact_person: "",
  known_business_requirements: "",
  research_instructions: "",
  research_depth: "standard",
};

function getFormValues(values) {
  return Object.fromEntries(
    Object.keys(EMPTY_FORM).map((key) => [key, values?.[key] ?? EMPTY_FORM[key]]),
  );
}

function validate(values) {
  const errors = {};
  if (!values.company_name.trim() && !values.company_website.trim()) {
    errors.company_name = "Enter a company name or website to continue.";
  }
  if (values.company_website.trim()) {
    try {
      const website = new URL(values.company_website.trim());
      if (!website.protocol || !website.host) throw new Error("Invalid URL");
    } catch {
      errors.company_website = "Enter a valid website URL, including https://.";
    }
  }
  if (values.company_name.length > 255) {
    errors.company_name = "Company name must be 255 characters or fewer.";
  }
  if (values.company_website.length > 500) {
    errors.company_website = "Website must be 500 characters or fewer.";
  }
  if (values.industry_domain.length > 255) {
    errors.industry_domain = "Industry or domain must be 255 characters or fewer.";
  }
  if (values.contact_person.length > 255) {
    errors.contact_person = "Contact person must be 255 characters or fewer.";
  }
  if (!["standard", "detailed"].includes(values.research_depth)) {
    errors.research_depth = "Choose standard or detailed research.";
  }
  return errors;
}

export default function ProspectForm({
  initialValues,
  onSaveDraft,
  onStartResearch,
  saving = false,
  error = "",
  successMessage = "",
}) {
  const [formData, setFormData] = useState(() => getFormValues(initialValues));
  const [validationErrors, setValidationErrors] = useState({});
  const [requestError, setRequestError] = useState("");
  const [activeAction, setActiveAction] = useState("");

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    setValidationErrors((prev) => {
      const { [name]: _omitted, ...rest } = prev;
      return rest;
    });
    setRequestError("");
  };

  const submit = async (action) => {
    const nextErrors = validate(formData);
    setValidationErrors(nextErrors);
    setRequestError("");
    if (Object.keys(nextErrors).length > 0) return;

    const callback = action === "draft" ? onSaveDraft : onStartResearch;
    if (typeof callback !== "function") {
      setRequestError("This action is unavailable. Try again later.");
      return;
    }

    setActiveAction(action);
    try {
      await callback({ ...formData });
    } catch (submissionError) {
      setRequestError(submissionError?.message || "Your details could not be saved. Try again.");
    } finally {
      setActiveAction("");
    }
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    await submit("research");
  };

  const handleSaveDraft = async () => {
    await submit("draft");
  };

  const isSaving = saving || activeAction !== "";
  const visibleError = requestError || error;

  return (
    <form className="ds-form" onSubmit={handleSubmit} noValidate data-testid="prospect-form">
      <div className="ds-form-grid">
        <div className="ds-field">
          <label htmlFor="company-name">Company name or website<span className="req">*</span></label>
          <input
            className="ds-input"
            id="company-name"
            name="company_name"
            type="text"
            maxLength={255}
            placeholder="Enter a company name or website"
            value={formData.company_name}
            onChange={handleChange}
            aria-invalid={Boolean(validationErrors.company_name)}
            aria-describedby={validationErrors.company_name ? "company-name-error" : undefined}
            data-testid="company-name"
          />
          {validationErrors.company_name ? <small className="ds-field-error" id="company-name-error" role="alert">{validationErrors.company_name}</small> : null}
        </div>
        <div className="ds-field">
          <label htmlFor="company-website">Company website</label>
          <input
            className="ds-input"
            id="company-website"
            name="company_website"
            type="url"
            maxLength={500}
            placeholder="https://"
            value={formData.company_website}
            onChange={handleChange}
            aria-invalid={Boolean(validationErrors.company_website)}
            aria-describedby={validationErrors.company_website ? "company-website-error" : undefined}
            data-testid="company-website"
          />
          {validationErrors.company_website ? <small className="ds-field-error" id="company-website-error" role="alert">{validationErrors.company_website}</small> : null}
        </div>
        <div className="ds-field">
          <label htmlFor="industry-domain">Industry or domain</label>
          <input
            className="ds-input"
            id="industry-domain"
            name="industry_domain"
            type="text"
            maxLength={255}
            placeholder="Add an industry or domain"
            value={formData.industry_domain}
            onChange={handleChange}
            aria-invalid={Boolean(validationErrors.industry_domain)}
            aria-describedby={validationErrors.industry_domain ? "industry-domain-error" : undefined}
            data-testid="industry-domain"
          />
          {validationErrors.industry_domain ? <small className="ds-field-error" id="industry-domain-error" role="alert">{validationErrors.industry_domain}</small> : null}
        </div>
        <div className="ds-field">
          <label htmlFor="operating-regions">Country or operating regions<span className="req">*</span></label>
          <input
            className="ds-input"
            id="operating-regions"
            name="operating_regions"
            type="text"
            placeholder="Add the regions to prioritize"
            value={formData.operating_regions}
            onChange={handleChange}
            data-testid="operating-regions"
          />
        </div>
        <div className="ds-field">
          <label htmlFor="contact-person">Contact person (optional)</label>
          <input
            className="ds-input"
            id="contact-person"
            name="contact_person"
            type="text"
            maxLength={255}
            placeholder="Add a contact if known"
            value={formData.contact_person}
            onChange={handleChange}
            aria-invalid={Boolean(validationErrors.contact_person)}
            aria-describedby={validationErrors.contact_person ? "contact-person-error" : undefined}
            data-testid="contact-person"
          />
          {validationErrors.contact_person ? <small className="ds-field-error" id="contact-person-error" role="alert">{validationErrors.contact_person}</small> : null}
        </div>
        <div className="ds-field wide">
          <label htmlFor="known-requirements">Known business requirements</label>
          <textarea
            className="ds-textarea"
            id="known-requirements"
            name="known_business_requirements"
            placeholder="Add requirements shared or confirmed by the prospect"
            value={formData.known_business_requirements}
            onChange={handleChange}
            data-testid="known-business-requirements"
          />
        </div>
        <div className="ds-field wide">
          <label htmlFor="research-instructions">Additional research instructions</label>
          <textarea
            className="ds-textarea"
            id="research-instructions"
            name="research_instructions"
            placeholder="Add questions or areas to focus on"
            value={formData.research_instructions}
            onChange={handleChange}
            data-testid="research-instructions"
          />
        </div>
        <div className="ds-field">
          <label htmlFor="research-depth">Research depth</label>
          <select
            className="ds-select"
            id="research-depth"
            name="research_depth"
            value={formData.research_depth}
            onChange={handleChange}
            aria-invalid={Boolean(validationErrors.research_depth)}
            aria-describedby={validationErrors.research_depth ? "research-depth-error" : undefined}
            data-testid="research-depth"
          >
            <option value="standard">Standard</option>
            <option value="detailed">Detailed</option>
          </select>
          {validationErrors.research_depth ? <small className="ds-field-error" id="research-depth-error" role="alert">{validationErrors.research_depth}</small> : null}
        </div>
      </div>
      {visibleError ? <div className="ds-alert tone-danger" role="alert" data-testid="prospect-form-error">{visibleError}</div> : null}
      {successMessage ? <div className="ds-alert tone-success" role="status" data-testid="prospect-form-success">{successMessage}</div> : null}
      <div className="ds-form-foot">
        <button
          type="button"
          className="ds-btn secondary"
          onClick={handleSaveDraft}
          disabled={isSaving}
          data-testid="save-draft"
        >
          {activeAction: action === "draft" ? "Saving draft…" : "Save draft"}
        </button>
        <button
          type="submit"
          className="ds-btn primary"
          disabled={isSaving}
          data-testid="start-research"
        >
          {activeAction === "research" || (saving && !activeAction) ? "Starting research…" : "Continue"}
        </button>
      </div>
    </form>
  );
}
