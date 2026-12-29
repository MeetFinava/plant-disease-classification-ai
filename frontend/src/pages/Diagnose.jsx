import { useCallback, useEffect, useRef, useState } from 'react';
import { getModel, predict } from '../api.js';
import Icon from '../components/Icons.jsx';
import { crops, diseases, healthyName } from '../data/diseases.js';
import { LANGUAGES, useLanguage } from '../i18n.jsx';

// Written by ml/export_onnx.py from the held-out test set.
const SAMPLES = ['Apple___Apple_scab', 'Grape___Black_rot', 'Potato___Early_blight', 'Tomato___healthy'].map(
  (name) => `/samples/${name}.jpg`,
);

const percent = (value) => `${(value * 100).toFixed(value > 0.995 || value < 0.01 ? 1 : 0)}%`;

function conditionName(prediction, language) {
  if (prediction.healthy) return healthyName[language];
  return diseases[prediction.class_id]?.[language]?.[0] ?? prediction.condition;
}

export default function Diagnose() {
  const { t, language } = useLanguage();
  const [photo, setPhoto] = useState(null); // { file, url }
  const [crop, setCrop] = useState('');
  const [model, setModel] = useState(null);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [busy, setBusy] = useState(false);
  const [dragging, setDragging] = useState(false);
  const [focus, setFocus] = useState(false);
  const fileInput = useRef(null);
  const cameraInput = useRef(null);

  const cropIds = model ? model.crops.map((c) => c.id) : Object.keys(crops);

  useEffect(() => {
    getModel()
      .then(setModel)
      .catch(() => {});
  }, []);

  useEffect(() => () => photo && URL.revokeObjectURL(photo.url), [photo]);

  // Analyse whenever the photo or the crop changes; drop stale responses.
  useEffect(() => {
    if (!photo) return undefined;
    const controller = new AbortController();
    setBusy(true);
    setError(null);
    setResult(null);
    predict(photo.file, crop, controller.signal)
      .then((body) => {
        setResult(body);
        setBusy(false);
      })
      .catch((failure) => {
        if (failure.name === 'AbortError') return;
        setError(failure.code || 'server');
        setBusy(false);
      });
    return () => controller.abort();
  }, [photo, crop]);

  const open = useCallback((file) => {
    if (!file) return;
    setFocus(false);
    setPhoto({ file, url: URL.createObjectURL(file) });
  }, []);

  useEffect(() => {
    const onPaste = (event) => {
      const file = [...event.clipboardData.files].find((f) => f.type.startsWith('image/'));
      open(file);
    };
    window.addEventListener('paste', onPaste);
    return () => window.removeEventListener('paste', onPaste);
  }, [open]);

  const openSample = async (path) => {
    const blob = await (await fetch(path)).blob();
    open(new File([blob], 'sample.jpg', { type: blob.type }));
  };

  const reset = () => {
    setPhoto(null);
    setResult(null);
    setError(null);
    setBusy(false);
  };

  const onDrop = (event) => {
    event.preventDefault();
    setDragging(false);
    open(event.dataTransfer.files[0]);
  };

  const stats = [
    [Object.keys(crops).length, t.stats.crops],
    [Object.keys(diseases).length, t.stats.diseases],
    [Object.keys(LANGUAGES).length, t.stats.languages],
  ];

  return (
    <>
      <div className="hero">
        <div className="wrap">
          <p className="eyebrow">
            <Icon name="leaf" size={16} /> {t.badge}
          </p>
          <h1>{t.title}</h1>
          <p className="lead">{t.intro}</p>
          <dl className="stats">
            {stats.map(([value, label]) => (
              <div key={label}>
                <dt>{label}</dt>
                <dd>{value}</dd>
              </div>
            ))}
          </dl>
        </div>
      </div>

      <div className="wrap">
        <div className="workspace">
          <section className="card">
            {photo ? (
              <>
                <div className={`preview ${busy ? 'scanning' : ''}`}>
                  <img src={photo.url} alt="" />
                  {focus && result?.heatmap && <img src={result.heatmap} alt="" />}
                </div>
                <div className="row between">
                  {result?.heatmap ? (
                    <div className="segmented" role="group">
                      <button type="button" aria-pressed={!focus} onClick={() => setFocus(false)}>
                        {t.viewPhoto}
                      </button>
                      <button type="button" aria-pressed={focus} onClick={() => setFocus(true)}>
                        {t.viewFocus}
                      </button>
                    </div>
                  ) : (
                    <span />
                  )}
                  <button type="button" className="secondary" onClick={reset}>
                    {t.newPhoto}
                  </button>
                </div>
                {focus && <p className="hint">{t.focusHint}</p>}
              </>
            ) : (
              <div
                className={`dropzone ${dragging ? 'dragging' : ''}`}
                onDragOver={(e) => {
                  e.preventDefault();
                  setDragging(true);
                }}
                onDragLeave={() => setDragging(false)}
                onDrop={onDrop}
              >
                <span className="drop-icon">
                  <Icon name="upload" size={28} />
                </span>
                <p>
                  <strong>{t.drop}</strong>
                </p>
                <p className="hint">{t.formats}</p>
                <div className="row center">
                  <button type="button" onClick={() => fileInput.current.click()}>
                    {t.choose}
                  </button>
                  <button
                    type="button"
                    className="secondary touch-only"
                    onClick={() => cameraInput.current.click()}
                  >
                    <Icon name="camera" size={18} /> {t.camera}
                  </button>
                </div>
                <p className="hint no-touch">{t.paste}</p>
              </div>
            )}
            <input
              ref={fileInput}
              type="file"
              hidden
              accept="image/jpeg,image/png,image/webp"
              onChange={(e) => {
                open(e.target.files[0]);
                e.target.value = '';
              }}
            />
            <input
              ref={cameraInput}
              type="file"
              hidden
              accept="image/*"
              capture="environment"
              onChange={(e) => {
                open(e.target.files[0]);
                e.target.value = '';
              }}
            />

            <label className="field">
              {t.cropLabel}
              <select value={crop} onChange={(e) => setCrop(e.target.value)}>
                <option value="">{t.anyCrop}</option>
                {cropIds.map((id) => (
                  <option key={id} value={id}>
                    {crops[id]?.[language] ?? id}
                  </option>
                ))}
              </select>
            </label>

            {!photo && SAMPLES.length > 0 && (
              <div className="samples">
                <span>{t.samples}</span>
                {SAMPLES.map((path, i) => (
                  <button
                    key={path}
                    type="button"
                    onClick={() => openSample(path)}
                    aria-label={`${t.samples} ${i + 1}`}
                  >
                    <img src={path} alt="" />
                  </button>
                ))}
              </div>
            )}
            <p className="hint">{t.privacy}</p>
          </section>

          <section className="card" aria-live="polite">
            {busy && (
              <>
                <p className="hint">{t.analyzing}</p>
                <div className="skeleton title" />
                <div className="skeleton" />
                <div className="skeleton short" />
              </>
            )}
            {error && (
              <p className="status bad" role="alert">
                <Icon name="alert" /> {t.errors[error]}
              </p>
            )}
            {result && <Result result={result} />}
            {!busy && !error && !result && (
              <>
                <h2>{t.tipsTitle}</h2>
                <ul className="checklist">
                  {t.tips.map((tip) => (
                    <li key={tip}>
                      <Icon name="check" /> {tip}
                    </li>
                  ))}
                </ul>
              </>
            )}
            {result && model && (
              <p className="hint model-name">
                {t.modelLabel}: {model.name}
              </p>
            )}
          </section>
        </div>

        <h2 className="section-title">{t.howTitle}</h2>
        <ol className="steps">
          {t.steps.map(([title, text], i) => (
            <li key={title}>
              <span>{i + 1}</span>
              <h3>{title}</h3>
              <p>{text}</p>
            </li>
          ))}
        </ol>
      </div>
    </>
  );
}

function Result({ result }) {
  const { t, language } = useLanguage();
  const [best, ...others] = result.predictions;

  if (result.status === 'not_a_leaf') {
    return (
      <>
        <p className="status warn">
          <Icon name="help" /> {t.notLeaf}
        </p>
        <p>{t.notLeafText}</p>
      </>
    );
  }

  const unsure = result.status === 'uncertain';
  const tone = unsure ? 'warn' : best.healthy ? 'good' : 'bad';
  const guide = diseases[best.class_id]?.[language];

  return (
    <div className="result">
      <p className={`status ${tone}`}>
        <Icon name={unsure ? 'help' : best.healthy ? 'check' : 'alert'} />
        {unsure ? t.uncertain : best.healthy ? t.healthy : t.diseased}
      </p>
      {unsure && <p>{t.uncertainText}</p>}
      {result.suggested_crop && (
        <p className="note">{t.otherCrop.replace('{crop}', crops[result.suggested_crop]?.[language])}</p>
      )}

      <div className="verdict">
        <div>
          <p className="hint">{crops[best.crop_id]?.[language] ?? best.crop}</p>
          <h2>{conditionName(best, language)}</h2>
        </div>
        <div
          className={`ring ${tone}`}
          style={{ '--value': best.confidence }}
          role="img"
          aria-label={`${t.confidence}: ${percent(best.confidence)}`}
        >
          <strong>{percent(best.confidence)}</strong>
          <span>{t.confidence}</span>
        </div>
      </div>

      {!unsure &&
        (guide ? (
          <>
            <h3>{t.symptoms}</h3>
            <p>{guide[1]}</p>
            <div className="advice">
              <h3>{t.action}</h3>
              <p>{guide[2]}</p>
            </div>
          </>
        ) : (
          <div className="advice">
            <p>{t.healthyAdvice}</p>
          </div>
        ))}

      {others.length > 0 && (
        <>
          <h3>{t.others}</h3>
          {others.map((p) => (
            <div className="meter" key={p.class_id}>
              <div>
                <span>
                  {crops[p.crop_id]?.[language] ?? p.crop}: {conditionName(p, language)}
                </span>
                <span>{percent(p.confidence)}</span>
              </div>
              <div className="track">
                <div style={{ width: `${p.confidence * 100}%` }} />
              </div>
            </div>
          ))}
        </>
      )}
    </div>
  );
}
