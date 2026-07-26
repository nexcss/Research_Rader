import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout';
import Dashboard from './pages/Dashboard';
import LandingPage from './pages/LandingPage';
import PapersList from './pages/PapersList';
import AskPaper from './pages/AskPaper';
import Queries from './pages/Queries';
import Pipeline from './pages/Pipeline';
import Search from './pages/Search';
import UploadPaper from './pages/UploadPaper';
import './index.css';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<LandingPage />} />
        <Route element={<Layout />}>
          <Route path="dashboard" element={<Dashboard />} />
          <Route path="papers" element={<PapersList />} />
          <Route path="ask" element={<AskPaper />} />
          <Route path="queries" element={<Queries />} />
          <Route path="search" element={<Search />} />
          <Route path="pipeline" element={<Pipeline />} />
          <Route path="upload" element={<UploadPaper />} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}

export default App;
