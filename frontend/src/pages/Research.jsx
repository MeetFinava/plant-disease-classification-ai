import { useEffect, useState } from 'react';
import { getMetrics } from '../api.js';
import { useLanguage } from '../i18n.jsx';

const TESTS = ['lab', 'new_background', 'field'];
const percent = (value) => `${(value * 100).toFixed(1)}%`;

export default function Research() {
  const { t, language } = useLanguage();
  const r = t.research;
  const [data, setData] = useState(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    getMetrics()
      .then(setData)
      .catch(() => setFailed(true));
  }, []);

  return (
    <div className="wrap page">
      <h1>{r.title}</h1>
      <p className="lead">{r.intro}</p>
      {failed && <p className="status warn">{r.unavailable}</p>}
      {!data && !failed && <p>{r.loading}</p>}
      {data && <Results data={data} r={r} language={language} />}
      <section className="card">
        <h2>{r.limitsTitle}</h2>
        <ul>
          {r.limits.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      </section>
    </div>
  );
}

function Results({ data, r }) {
  const probe = data.background_probe;
  const models = Object.entries(data.models);
  const { deployed } = data;
  const stats = [
    [r.probeBorder, probe.border_pixels_only_accuracy],
    [r.probeSwapped, probe.same_probe_after_background_swap],
    [r.probeChance, probe.random_guess],
  ];

  return (
    <>
      <section className="card">
        <h2>{r.probeTitle}</h2>
        <p>{r.probeText}</p>
        <div className="tiles">
          {stats.map(([label, value]) => (
            <div key={label}>
              <strong>{percent(value)}</strong>
              <span>{label}</span>
            </div>
          ))}
        </div>
      </section>

      <section className="card">
        <h2>{r.resultsTitle}</h2>
        <ul className="legend">
          {models.map(([key, model], i) => (
            <li key={key}>
              <i className={`series-${i + 1}`} />
              {model.name}
              {key === deployed.model && ` (${r.deployed})`}
            </li>
          ))}
        </ul>

        {TESTS.map((test) => (
          <figure key={test}>
            <figcaption>
              <strong>{r.tests[test]}</strong>
              <span className="hint">
                {r.testNotes[test]} ({models[0][1][test].n.toLocaleString()} {r.images})
              </span>
            </figcaption>
            {models.map(([key, model], i) => (
              <div
                className="bar"
                key={key}
                title={`${model.name}: ${percent(model[test].accuracy)} (95% CI ${model[test].accuracy_ci95.map(percent).join(' – ')})`}
              >
                <div>
                  <div className={`series-${i + 1}`} style={{ width: `${model[test].accuracy * 100}%` }} />
                </div>
                <span>{percent(model[test].accuracy)}</span>
              </div>
            ))}
          </figure>
        ))}

        <div className="scroll">
          <table>
            <thead>
              <tr>
                <th>{r.model}</th>
                {TESTS.map((test) => (
                  <th key={test}>{r.tests[test]}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {models.map(([key, model]) => (
                <tr key={key}>
                  <th>{model.name}</th>
                  {TESTS.map((test) => (
                    <td key={test}>
                      {percent(model[test].accuracy)}
                      <span className="hint"> F1 {percent(model[test].macro_f1)}</span>
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {deployed.field_with_threshold.accuracy_when_answered != null && (
          <p className="note">
            {r.whenSure
              .replace('{accuracy}', percent(deployed.field_with_threshold.accuracy_when_answered))
              .replace('{answered}', percent(deployed.field_with_threshold.answered))}
          </p>
        )}
      </section>
    </>
  );
}
