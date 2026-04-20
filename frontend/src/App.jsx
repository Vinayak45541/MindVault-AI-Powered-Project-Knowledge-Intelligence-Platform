import { BrowserRouter as Router, Routes, Route } from "react-router-dom";

import EmployeeSelect from "./pages/EmployeeSelect";
import ProjectSelect from "./pages/ProjectSelect";
import Dashboard from "./pages/Dashboard";

function App() {

  return (

    <Router>

      <Routes>

        {/* Employee Page */}
        <Route
          path="/"
          element={<EmployeeSelect />}
        />

        {/* Project Selection */}
        <Route
          path="/projects/:empId"
          element={<ProjectSelect />}
        />

        {/* Dashboard */}
        <Route
          path="/dashboard/:projectId"
          element={<Dashboard />}
        />

      </Routes>

    </Router>

  );

}

export default App;