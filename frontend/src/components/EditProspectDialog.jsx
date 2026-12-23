import { useEffect, useState } from "react";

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

function formValues(values) {
  return Object.fromEntries(
    Object.keys(EMPTY_FORM).map((key) => [key, values?.[key] ?? EMPTY_FORM[key]]),
  );
}

function validate(values) {
  const errors = {};
  if (!values.company_name.trim() && !values.company_website.trim()) {
    errors.company_name = "Enter a company name or website.";
  }
  if (values.company_website.trim()) {
    try {
      const url = new URL(values.company_website.trim());
      if (!url.protocol || !url.host) throw new Error("Invalid URL");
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
  return errors;
}

export default function EditProspectDialog({
  open = true,
  initialValues,
  onClose,
  onSave,
  saving = false,
  error = "",
}) {
  const [formData, setFormData] = useState(() => formValues(initialValues));
  const [validationErrors, setValidationErrors] = useState({});
  const [saveError, setSaveError] = useState("");

  useEffect(() => {
    if (open) {
      setFormData(formValues(initialValues));
      setValidationErrors({});
      setSaveError("");
    }
  }, [initialValues, open]);

  useEffect(() => {
    if (!open) return undefined;
    const handleKeyDown = (event) => {
      if (event.key === "Escape" && typeof onClose === "function") onClose();
    };
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [onClose, open]);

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
    setSaveError("");
  };

  const handleClose = () => {
    if (typeof onClose === "function") onClose();
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    const nextErrors = validate(formData);
    setValidationErrors(nextErrors);
    setSaveError("");
    if (Object.keys(nextErrors).length > 0) return;
    if (typeof onSave !== "function") {
      setSaveError("Changes could not be saved. Try again.");
      return;
    }
    try {
      await onSave({ ...formData });
    } catch (requestError) {
      setSaveError(requestError?.message || "Changes could not be saved. Try again.");
    }
  };

  if (!open) return null;

  const visibleError = saveError || error;

  return (
    <div className="ds-modal-backdrop" data-testid="edit-prospect-backdrop">
      <section
        className="ds-modal"
        role="dialog"
        aria-modal="true"
        aria-labelledby="edit-prospect-title"
        data-testid="edit-prospect-dialog"
      >
        <div className="ds-modal-head">
          <div>
            <h2 className="ds-h2" id="edit-prospect-title">Edit prospect details</h2>
            <p className="ds-muted">Correct supplied details or add known requirements. Generated claims remain unverified.</p>
          </div>
          <button
            type="button"
            className="ds-icon-btn"
            aria-label="Close"
            data-testid="edit-prospect-close-icon"
            onClick={handleClose}
          >
            <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round">
              <path d="m6 6 12 12M18 6 6 18" />
            </svg>
          </button>
        </div>
        <div className="ds-modal-body">
          <form className="ds-form" onSubmit={handleSubmit} noValidate>
            <div className="ds-form-grid">
              <div className="ds-field">
                <label htmlFor="edit-company-name">Company name or website<span className="req">*</span></label>
                <input
                  className="ds-input"
                  id="edit-company-name"
                  name="company_name"
                  type="text"
                  maxLength={255}
                  placeholder="Enter a company name or website"
                  value={formData.company_name}
                  onChange={handleChange}
                  aria-invalid={Boolean(validationErrors.company_name)}
                  aria-describedby={validationErrors.company_name ? "edit-company-name-error" : undefined}
                  data-testid="edit-company-name"
                />
                {validationErrors.company_name ? <small className="ds-field-error" id="edit-company-name-error" role="alert">{validationErrors.company_name}</small> : null}
              </div>
              <div className="ds-field">
                <label htmlFor="edit-company-website">Company website</label>
                <input
                  className="ds-input"
                  id="edit-company-website"
                  name="company_website"
                  type="url"
                  maxLength={500}
                  placeholder="https://"
                  value={formData.company_website}
                  onChange={handleChange}
                  aria-invalid={Boolean(validationErrors.company_website)}
                  aria-describedby={validationErrors.company_website ? "edit-company-website-error" : undefined}
                  data-testid="edit-company-website"
                />
                {validationErrors.company_website ? <small className="ds-field-error" id="edit-company-website-error" role="alert">{validationErrors.company_website}</small> : null}
              </div>
              <div className="ds-field">
                <label htmlFor="edit-industry-domain">Industry or domain</label>
                <input
                  className="ds-input"
                  id="edit-industry-domain"
                  name="industry_domain"
                  type="text"
                  maxLength={255}
                  placeholder="Add an industry or domain"
                  value={formData.industry_domain}
                  onChange={handleChange}
                  aria-invalid={Boolean(validationErrors.industry_domain)}
                  aria-describedby={validationErrors.industry_domain ? "edit-industry-domain-error" : undefined}
                  data-testid="edit-industry-domain"
                />
                {validationErrors.industry_domain ? <small className="ds-field-error" id="edit-industry-domain-error" role="alert">{validationErrors.industry_domain}</small> : null}
              </div>
              <div className="ds-field">
                <label htmlFor="edit-operating-regions">Country or operating regions<span className="req">*</span></label>
                <input
                  className="ds-input"
                  id="edit-operating-regions"
                  name="operating_regions"
                  type="text"
                  placeholder="Add the regions to prioritize"
                  value={formData.operating_regions}
                  onChange={handleChange}
                  data-testid="edit-operating-regions"
                />
              </div>
              <div className="ds-field">
                <label htmlFor="edit-contact-person">Contact person (optional)</label>
                <input
                  className="ds-input"
                  id="edit-contact-person"
                  name="contact_person"
                  type="text"
                  maxLength={255}
                  placeholder="Add a contact if known"
                  value={formData.contact_person}
                  onChange={handleChange}
                  aria-invalid={Boolean(validationErrors.contact_person)}
                  aria-describedby={validationErrors.contact_person ? "edit-contact-person-error" : undefined}
                  data-testid="edit-contact-person"
                />
                {validationErrors.contact_person ? <small className="ds-field-error" id="edit-contact-person-error" role="alert">{validationErrors.contact_person}</small> : null}
              </div>
              <div className="ds-field wide">
                <label htmlFor="edit-known-requirements">Known business requirements</label>
                <textarea
                  className="ds-textarea"
                  id="edit-known-requirements"
                  name="known_business_requirements"
                  placeholder="Add requirements shared or confirmed by the prospect"
                  value={formData.known_business_requirements}
                  onChange={handleChange}
                  data-testid="edit-known-requirements"
                />
              </div>
              <div className="ds-field wide">
                <label htmlFor="edit-research-instructions">Additional research instructions</label>
                <textarea
                  className="ds-textarea"
                  id="edit-research-instructions"
                  name="research_instructions"
                  placeholder="Add questions or areas to focus on"
                  value={formData.research_instructions}
                  onChange={handleChange}
                  data-testid="edit-research-instructions"
                />
              </div>
              <div className="ds-field">
                <label htmlFor="edit-research-depth">Research depth</label>
                <select
                  className="ds-select"
                  id="edit-research-depth"
                  name="research_depth"
                  value={formData.research_depth}
                  onChange={handleChange}
                  data-testid="edit-research-depth"
                >
                  <option value="standard">Standard</option>
                  <option value="detailed">Detailed</option>
                </select>
              </div>
            </div>
            {visibleError ? <div className="ds-alert tone-danger" role="alert" data-testid="edit-prospect-error">{visibleError}</div> : null}
            <div className="ds-form-foot">
              <button type="button" className="ds-btn secondary" data-testid="edit-prospect-cancel" onClick={handleClose}>Cancel</button>
              <button type="submit" className="ds-btn primary" disabled={saving} data-testid="edit-prospect-save">
                {saving ? "Saving changes…" : "Save changes"}
              </button>
            </div>
          </form>
        </div>
      </section>
    </div>
  );
}
