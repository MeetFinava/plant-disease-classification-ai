import { NavLink, Route, Routes } from 'react-router-dom';
import { LANGUAGES, useLanguage } from './i18n.jsx';
import Diagnose from './pages/Diagnose.jsx';
import Guide from './pages/Guide.jsx';
import Research from './pages/Research.jsx';

export default function App() {
  const { t, language, setLanguage } = useLanguage();

  return (
    <>
      <header className="topbar">
        <div className="wrap">
          <NavLink to="/" className="brand">
            <img src="/favicon.svg" alt="" width="28" height="28" />
            LeafCheck
          </NavLink>
          <nav>
            <NavLink to="/" end>
              {t.nav.diagnose}
            </NavLink>
            <NavLink to="/guide">{t.nav.guide}</NavLink>
            <NavLink to="/research">{t.nav.research}</NavLink>
          </nav>
          <select aria-label={t.language} value={language} onChange={(e) => setLanguage(e.target.value)}>
            {Object.entries(LANGUAGES).map(([code, name]) => (
              <option key={code} value={code}>
                {name}
              </option>
            ))}
          </select>
        </div>
      </header>
      <main>
        <Routes>
          <Route path="/guide" element={<Guide />} />
          <Route path="/research" element={<Research />} />
          <Route path="*" element={<Diagnose />} />
        </Routes>
      </main>
      <footer>
        <div className="wrap">
          <p>{t.disclaimer}</p>
          <p>
            <a href="https://github.com/MeetFinava/plant-disease-classification-ai">GitHub</a> ·{' '}
            <a href="https://meetfinava.vercel.app/en">Meet Finava</a>
          </p>
        </div>
      </footer>
    </>
  );
}
