import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { AnnotatorProvider } from './context/AnnotatorContext';
import LabelingPage from './pages/LabelingPage';
import AnalyticsPage from './pages/AnalyticsPage';
import Header from './components/Header';
import NotFoundPage from './pages/NotFoundPage';

function App() {
    return (
        <Router>
            <AnnotatorProvider>
                <div className="app-container">
                    <Header />
                    <main className="main-content">
                        <Routes>
                            <Route path="/" element={<LabelingPage />} />
                            <Route path="/analytics" element={<AnalyticsPage />} />
                            <Route path="*" element={<NotFoundPage />} />
                        </Routes>
                    </main>
                </div>
            </AnnotatorProvider>
        </Router>
    )
}

export default App;
