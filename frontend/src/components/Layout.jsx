import { useCallback, useEffect, useMemo, useState } from "react";
import { Link, NavLink, Outlet, useLocation, useNavigate } from "react-router-dom";
import { api } from "../services/api.js";

function searchableText(value) {
  return String(value ?? "").toLocaleLowerCase();
}

export default function Layout() {
  const [searchOpen, setSearchOpen] = useState(false);
  const [searchQuery, setSearchQuery] = useState("");
  const [reports, setReports] = useState([]);
  const [drafts, setDrafts] = useState([]);
  const [searchLoading, setSearchLoading] = useState(false);
  const [searchError, setSearchError] = useState("");
  const location = useLocation();
  const navigate = useNavigate();

  const closeSearch = useCallback(() => {
    setSearchOpen(false);
    setSearchQuery("");
    setSearchError("");
  }, []);

  const openSearch = useCallback(() => {
    setSearchError("");
    setSearchOpen(true);
  }, []);

  useEffect(() => {
    const handleKeyDown = (event) => {
      if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
        event.preventDefault();
        openSearch();
      } else if (event.key === "Escape") {
        closeSearch();
      }
    };

    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [closeSearch, openSearch]);

  useEffect(() => {
    if (!searchOpen) return undefined;

    let active = true;
    const loadRecords = async () => {
      setSearchLoading(true);
      setSearchError("");
      const results = await Promise.allSettled([
        api.listResearchReports(),
        api.listProspectDrafts(),
      ]);
      if (!active) return;

      const failed = results.every((result) => result.status === "rejected");
      if (failed) {
        const firstError = results.find((result) => result.status === "rejected");
        setSearchError(firstError?.reason?.message || "Could not search records. Try again.");
        setReports([]);
        setDrafts([]);
      } else {
        const reportResult = results[0];
        const draftResult = results[1];
        setReports(
          reportResult.status === "fulfilled" && Array.isArray(reportResult.value?.items)
            ? reportResult.value.items
            : [],
        );
        setDrafts(
          draftResult.status === "fulfilled" && Array.isArray(draftResult.value?.items)
            ? draftResult.value.items
            : [],
        );
        if (reportResult.status === "rejected" || draftResult.status === "rejected") {
          setSearchError("Some records could not be searched. Try again to refresh them.");
        }
      }
      setSearchLoading(false);
    };

    loadRecords();
    return () => {
      active = false;
    };
  }, [searchOpen]);

  const query = searchQuery.trim();
  const screenResults = useMemo(() => {
    const screens = [
      { label: "Prospect Profile", path: "/" },
      { label: "Research reports", path: "/reports" },
    ];
    if (!query) return screens;
    return screens.filter((screen) => searchableText(screen.label).includes(searchableText(query)));
  }, [query]);

  const reportResults = useMemo(() => {
    if (!query) return [];
    return reports.filter((report) => searchableText(report?.company_name).includes(searchableText(query)));
  }, [query, reports]);

  const draftResults = useMemo(() => {
    if (!query) return [];
    return drafts.filter((draft) => searchableText(draft?.company_name).includes(searchableText(query)));
  }, [drafts, query]);

  const openResult = (path) => {
    closeSearch();
    navigate(path);
  };

  const handleBackdropClick = (event) => {
    if (event.target === event.currentTarget) closeSearch();
  };

  return (
    <div className="ds-root look-elevated btn-pill pattern-mesh">
      <div className="ds-app nav-top">
        <header className="ds-floatbar">
          <Link className="ds-brand" to="/" aria-label="Market Research home">
            <span className="ds-brand-mark has-logo">
              <svg className="ds-logo logo-layers" viewBox="0 0 32 32" aria-hidden="true">
                <path className="ds-logo-b" d="M16 13.5 28 20l-12 6.5L4 20z" />
                <path className="ds-logo-a" d="M16 4.5 28 11l-12 6.5L4 11z" />
              </svg>
            </span>
            <span className="ds-brand-name">Market Research</span>
          </Link>
          <div className="ds-float-nav">
            <nav className="ds-nav" aria-label="Main navigation">
              <NavLink
                to="/"
                end
                className={({ isActive }) => `ds-nav-item${isActive ? " active" : ""}`}
                aria-current={location.pathname === "/" ? "page" : undefined}
                data-testid="nav-prospect-profile"
              >
                <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                  <circle cx="12" cy="8" r="3" />
                  <path d="M5 20c.7-3.2 3.1-5 7-5s6.3 1.8 7 5" />
                </svg>
                <span>Prospect Profile</span>
              </NavLink>
              <NavLink
                to="/reports"
                className={({ isActive }) => `ds-nav-item${isActive ? " active" : ""}`}
                aria-current={location.pathname.startsWith("/reports") ? "page" : undefined}
                data-testid="nav-research-reports"
              >
                <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                  <path d="M7 3h7l4 4v14H7z" />
                  <path d="M14 3v5h5M10 12h5m-5 4h5" />
                </svg>
                <span>Research reports</span>
              </NavLink>
            </nav>
          </div>
          <div className="ds-topbar-right">
            <button
              type="button"
              className="ds-find"
              onClick={openSearch}
              aria-haspopup="dialog"
              data-testid="open-search"
            >
              <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round">
                <circle cx="10.8" cy="10.8" r="6.3" />
                <path d="m16 16 4.2 4.2" />
              </svg>
              <span>Search</span>
              <kbd>Ctrl K</kbd>
            </button>
            <div className="ds-user">
              <span className="ds-avatar av-1" aria-hidden="true">BD</span>
              <span className="ds-user-text">
                <b>Business Development Team</b>
                <small>Business development</small>
              </span>
            </div>
          </div>
        </header>
        <Outlet />
      </div>
      {searchOpen ? (
        <div className="ds-modal-backdrop" onClick={handleBackdropClick} data-testid="search-backdrop">
          <section
            className="ds-modal"
            role="dialog"
            aria-modal="true"
            aria-labelledby="search-title"
            data-testid="search-dialog"
          >
            <div className="ds-modal-head">
              <div>
                <h2 className="ds-h2" id="search-title">Search</h2>
                <p className="ds-muted">Find screens and prospect records by name.</p>
              </div>
              <button
                type="button"
                className="ds-icon-btn"
                aria-label="Close search"
                data-testid="close-search"
                onClick={closeSearch}
              >
                <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round">
                  <path d="m6 6 12 12M18 6 6 18" />
                </svg>
              </button>
            </div>
            <div className="ds-modal-body">
              <label className="ds-field" htmlFor="global-search-input">
                <span>Search screens and prospects</span>
                <input
                  className="ds-input"
                  id="global-search-input"
                  type="search"
                  autoFocus
                  value={searchQuery}
                  onChange={(event) => setSearchQuery(event.target.value)}
                  placeholder="Enter a screen or prospect name"
                  data-testid="global-search-input"
                />
              </label>
              {searchLoading ? <p className="ds-muted" role="status" data-testid="search-loading">Searching…</p> : null}
              {searchError ? (
                <div className="ds-alert tone-danger" role="alert" data-testid="search-error">
                  <i aria-hidden="true">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round">
                      <path d="M12 3 22 20H2L12 3Z" />
                      <path d="M12 9v5m0 3h.01" />
                    </svg>
                  </i>
                  <div><strong>{searchError}</strong></div>
                </div>
              ) : null}
              {!searchLoading && screenResults.length > 0 ? (
                <section className="ds-search-results" aria-label="Screens">
                  <h3 className="ds-h3">Screens</h3>
                  <ul className="ds-list">
                    {screenResults.map((screen) => (
                      <li key={screen.path}>
                        <button type="button" className="ds-list-button" onClick={() => openResult(screen.path)} data-testid="search-screen-result">
                          {screen.label}
                        </button>
                      </li>
                    ))}
                  </ul>
                </section>
              ) : null}
              {!searchLoading && query ? (
                <>
                  <section className="ds-search-results" aria-label="Research reports">
                    <h3 className="ds-h3">Research reports</h3>
                    {reportResults.length > 0 ? (
                      <ul className="ds-list">
                        {reportResults.map((report) => (
                          <li key={`report-${report.id}`}>
                            <button type="button" className="ds-list-button" onClick={() => openResult(`/reports/${report.id}`)} data-testid="search-report-result">
                              {report.company_name ?? "Unnamed prospect"}
                            </button>
                          </li>
                        ))}
                      </ul>
                    ) : <p className="ds-muted">No matching reports.</p>}
                  </section>
                  <section className="ds-search-results" aria-label="Prospect drafts">
                    <h3 className="ds-h3">Prospect drafts</h3>
                    {draftResults.length > 0 ? (
                      <ul className="ds-list">
                        {draftResults.map((draft) => (
                          <li key={`draft-${draft.id}`}>
                            <button type="button" className="ds-list-button" onClick={() => openResult(`/drafts/${draft.id}`)} data-testid="search-draft-result">
                              {draft.company_name ?? draft.company_website ?? "Unnamed prospect"}
                            </button>
                          </li>
                        ))}
                      </ul>
                    ) : <p className="ds-muted">No matching drafts.</p>}
                  </section>
                </>
              ) : null}
            </div>
          </section>
        </div>
      ) : null}
    </div>
  );
}
