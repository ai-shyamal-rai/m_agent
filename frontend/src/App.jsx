import { Route, Routes } from "react-router-dom";
import Layout from "./components/Layout.jsx";
import DraftDetailsPage from "./pages/DraftDetailsPage.jsx";
import ProspectProfilePage from "./pages/ProspectProfilePage.jsx";
import ResearchReportPage from "./pages/ResearchReportPage.jsx";
import ResearchReportsPage from "./pages/ResearchReportsPage.jsx";

function NotFoundPage() {
  return (
    <main className="ds-main">
      <div className="ds-page">
        <section className="ds-card">
          <div className="ds-card-body">
            <h1 className="ds-h1">Page not found</h1>
            <p className="ds-text ds-muted">This page is unavailable. Use the navigation to continue.</p>
          </div>
        </section>
      </div>
    </main>
  );
}

export default function App() {
  return (
    <Routes>
      <Route element={<Layout />}>
        <Route index element={<ProspectProfilePage />} />
        <Route path="reports" element={<ResearchReportsPage />} />
        <Route path="reports/:reportId" element={<ResearchReportPage />} />
        <Route path="drafts/:draftId" element={<DraftDetailsPage />} />
        <Route path="*" element={<NotFoundPage />} />
      </Route>
    </Routes>
  );
}
