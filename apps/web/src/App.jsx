
import { BrowserRouter, Routes, Route } from "react-router-dom";

import DashboardLayout from "./layouts/DashboardLayout";
import Overview from "./pages/Overview";
import Customers from "./pages/Customers";
import Sales from "./pages/Sales";
import Forecasting from "./pages/Forecasting";
import Inventory from "./pages/Inventory";
import Assistant from "./pages/Assistant";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<DashboardLayout />}>
          <Route path="/" element={<Overview />} />
          <Route path="/sales" element={<Sales />} />
          <Route path="/customers" element={<Customers />} />
          <Route path="/forecasting" element={<Forecasting />} />
          <Route path="/inventory" element={<Inventory />} />
          <Route path="/assistant" element={<Assistant />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
