import { Navigate, Route, Routes } from "react-router-dom";

import MainLayout from "../components/layout/MainLayout";

import Dashboard from "../pages/Dashboard";
import NewAnalysis from "../pages/NewAnalysis";
import History from "../pages/History";
import MeetingDetails from "../pages/MeetingDetails";
import NotFound from "../pages/NotFound";
import Settings from "../pages/Settings";

export function AppRoutes() {
  return (
    <Routes>
      <Route element={<MainLayout />}>
        <Route path="/" element={<Dashboard />} />
        <Route path="/analyze" element={<NewAnalysis />} />
        <Route path="/history" element={<History />} />
        <Route path="/meetings/:meetingId" element={<MeetingDetails />} />
        <Route path="/settings" element={<Settings />} />

        <Route path="*" element={<NotFound />} />
      </Route>
    </Routes>
  );
}
